# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Serializable contracts for task creation and run bookkeeping."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path
from typing import Any, Dict, List, Optional


class ContractError(ValueError):
    """Raised when generated data violates a skill2env contract."""


@dataclass(frozen=True)
class FileRecord:
    path: str
    size: int
    sha256: str
    kind: str
    line_count: int = 0


@dataclass
class SkillBundle:
    id: str
    provider: str
    source_path: str
    root: Path
    entry_document: str
    name: str
    description: str
    license: str
    files: List[FileRecord]
    digest: str

    def provenance(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "provider": self.provider,
            "path": self.source_path,
            "entry_document": self.entry_document,
            "license": self.license,
            "bundle_digest": self.digest,
            "files": [asdict(item) for item in self.files],
        }


@dataclass(frozen=True)
class Artifact:
    """One public (``url``) or Skill-bundled (``path``) source suggested by the planner."""

    description: str
    url: Optional[str] = None
    path: Optional[str] = None
    revision: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Any) -> "Artifact":
        if not isinstance(data, dict):
            raise ContractError("artifact must be an object")
        description = _string(data.get("description", ""), "artifact.description")
        url = _optional_text(data.get("url"))
        path = _optional_text(data.get("path"))
        if not description or not (url or path):
            raise ContractError("artifact requires a description and a url or path")
        return cls(
            description=description,
            url=url,
            path=path,
            revision=_optional_text(data.get("revision")),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {key: value for key, value in asdict(self).items() if value is not None}


@dataclass(frozen=True)
class SkillRule:
    """One rule the Skill states for its result, with the passage that states it."""

    id: str
    rule: str
    source: str
    quote: str
    check: str = "program"

    @classmethod
    def from_dict(cls, data: Any) -> "SkillRule":
        if not isinstance(data, dict):
            raise ContractError("skill rule must be an object")
        values = {key: _required_string(data, key) for key in ("rule", "source", "quote")}
        check = _optional_text(data.get("check")) or "program"
        return cls(
            id=_slug(_optional_text(data.get("id")) or values["rule"]).replace("-", "_"),
            check="judgment" if check.casefold().startswith("judg") else "program",
            **values,
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _skill_rules(value: Any) -> tuple[SkillRule, ...]:
    """Keep the well-formed rules; a malformed one is dropped, not fatal."""
    rules = []
    for item in value if isinstance(value, list) else ():
        try:
            rules.append(SkillRule.from_dict(item))
        except ContractError:
            continue
    return tuple(rules)


@dataclass(frozen=True)
class Proposal:
    """One occasion of using the Skill, written by the planner for one creator."""

    id: str
    title: str
    capability: str
    environment: str
    problem: str
    difficulty: str
    base_criteria: tuple[str, ...]
    skill_rules: tuple[SkillRule, ...]
    skill_approach: str
    trigger: str = ""
    deliverable: str = ""
    artifacts: tuple[Artifact, ...] = ()

    @classmethod
    def from_dict(cls, data: Any) -> "Proposal":
        if not isinstance(data, dict):
            raise ContractError("proposal must be an object")
        values = {
            key: _required_string(data, key)
            for key in (
                "id",
                "title",
                "capability",
                "environment",
                "problem",
                "difficulty",
                "skill_approach",
            )
        }
        criteria = _text_tuple(data.get("base_criteria"))
        rules = _skill_rules(data.get("skill_rules"))
        if not criteria or not rules:
            raise ContractError(
                "proposal requires base_criteria and at least one quoted skill rule"
            )
        artifacts = []
        for item in data.get("artifacts") or ():
            try:
                artifacts.append(Artifact.from_dict(item))
            except ContractError:
                continue  # A malformed lead is dropped, not fatal.
        return cls(
            **values,
            base_criteria=criteria,
            skill_rules=rules,
            trigger=_optional_text(data.get("trigger")) or "",
            deliverable=_optional_text(data.get("deliverable")) or "",
            artifacts=tuple(artifacts),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "trigger": self.trigger,
            "capability": self.capability,
            "environment": self.environment,
            "artifacts": [artifact.to_dict() for artifact in self.artifacts],
            "problem": self.problem,
            "deliverable": self.deliverable,
            "difficulty": self.difficulty,
            "base_criteria": list(self.base_criteria),
            "skill_rules": [rule.to_dict() for rule in self.skill_rules],
            "skill_approach": self.skill_approach,
        }


@dataclass(frozen=True)
class Plan:
    """The planner's usage card for one Skill and the proposals that instantiate it."""

    skill_card: Dict[str, Any]
    notes: str
    proposals: tuple[Proposal, ...]

    @classmethod
    def from_dict(cls, data: Any, *, limit: int) -> "Plan":
        """Keep well-formed proposals (at most ``limit``) and make their ids unique."""
        if not isinstance(data, dict) or not isinstance(data.get("proposals"), list):
            raise ContractError("proposals.json must be an object with a proposals list")
        proposals: List[Proposal] = []
        seen: set[str] = set()
        rejected: List[str] = []
        for index, item in enumerate(data["proposals"]):
            try:
                proposal = Proposal.from_dict(item)
            except ContractError as exc:
                rejected.append(f"proposal {index}: {exc}")
                continue
            slug = _slug(proposal.id) or f"proposal-{index + 1}"
            unique, suffix = slug, 2
            while unique in seen:
                unique, suffix = f"{slug}-{suffix}", suffix + 1
            seen.add(unique)
            proposals.append(replace(proposal, id=unique))
            if len(proposals) >= limit:
                break
        if rejected and not proposals:
            raise ContractError("; ".join(rejected))
        return cls(
            skill_card=data["skill_card"] if isinstance(data.get("skill_card"), dict) else {},
            notes=_optional_text(data.get("notes")) or "",
            proposals=tuple(proposals),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "skill_card": self.skill_card,
            "notes": self.notes,
            "proposals": [proposal.to_dict() for proposal in self.proposals],
        }


@dataclass
class GenerationRecord:
    skill_id: str
    provider: str
    source_path: str
    status: str
    stage: str
    reason_code: Optional[str] = None
    reason: Optional[str] = None
    bundle_digest: Optional[str] = None
    task_dirs: List[str] = field(default_factory=list)
    attempts: List[Dict[str, Any]] = field(default_factory=list)
    generator_invocations: int = 0
    elapsed_seconds: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _required_string(data: Dict[str, Any], key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ContractError(f"{key} must be a non-empty string")
    return value.strip()


def _string(value: Any, key: str) -> str:
    if not isinstance(value, str):
        raise ContractError(f"{key} must be a string")
    return value.strip()


def _optional_text(value: Any) -> Optional[str]:
    return value.strip() if isinstance(value, str) and value.strip() else None


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")[:48].strip("-")


def _text_tuple(value: Any) -> tuple[str, ...]:
    if not isinstance(value, list):
        return ()
    return tuple(item.strip() for item in value if isinstance(item, str) and item.strip())
