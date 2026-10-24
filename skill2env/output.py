# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Publish public tasks and retain private creator state."""

from __future__ import annotations

import contextlib
import json
import os
import re
import secrets
import shutil
import stat
import string
from pathlib import Path
from typing import Any, Dict, Iterable

from .axes import TaskAxes
from .models import Proposal


def write_creator_state(
    state_dir: Path,
    *,
    task_name: str,
    transcript: str,
    prompt: str,
    proposal: Proposal,
    axes: TaskAxes,
) -> Path:
    """Persist private creator outputs outside the publishable task tree."""
    attempt = state_dir / "attempts" / task_name
    attempt.mkdir(parents=True, exist_ok=True)
    _write_json(attempt / "proposal.json", proposal.to_dict())
    _write_json(attempt / "axes.json", axes.to_dict())
    (attempt / "creator-transcript.jsonl").write_text(transcript, encoding="utf-8")
    (attempt / "creator-prompt.md").write_text(prompt + "\n", encoding="utf-8")
    return attempt


def remove_tree(path: Path, *, ignore_errors: bool = False) -> None:
    """Remove a directory tree, including read-only entries agents leave behind.

    Creators often stage rootfs trees with 0555 directories; plain rmtree cannot
    unlink their children, and ignore_errors would silently leak the workspace.
    """

    retried: set[str] = set()

    def make_writable_and_retry(function, failed_path, exc) -> None:
        if isinstance(exc, FileNotFoundError):
            return
        if failed_path in retried:
            if ignore_errors:
                return
            raise exc
        retried.add(failed_path)
        for target in (os.path.dirname(failed_path), failed_path):
            with contextlib.suppress(OSError):
                if not os.path.islink(target):
                    os.chmod(target, os.stat(target).st_mode | stat.S_IRWXU)
        # An unreadable directory was skipped entirely; walk it again now that
        # it is accessible. Anything else is a single unlink/rmdir to retry.
        if os.path.isdir(failed_path) and not os.path.islink(failed_path):
            shutil.rmtree(failed_path, onexc=make_writable_and_retry)
        else:
            try:
                function(failed_path)
            except FileNotFoundError:
                pass
            except OSError as retry_exc:
                make_writable_and_retry(function, failed_path, retry_exc)

    if not os.path.lexists(path):
        return
    shutil.rmtree(path, onexc=make_writable_and_retry)


def publish_task(*, candidate: Path, output_dir: Path, task_name: str) -> Path:
    """Atomically copy a checked candidate into the corpus."""
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / task_name
    staging = output_dir / f".{task_name}.tmp"
    if destination.exists():
        raise FileExistsError(f"task already exists: {destination}")
    if staging.exists():
        remove_tree(staging)
    shutil.copytree(candidate, staging, symlinks=True)
    staging.rename(destination)
    return destination


def write_corpus_manifest(output_dir: Path, attempts: Iterable[Dict[str, Any]]) -> Path:
    """Write the one compact public manifest for this corpus root."""
    root = output_dir.expanduser().resolve()
    entries = []
    for raw in attempts:
        entry = {
            key: raw.get(key)
            for key in (
                "task_name",
                "variant",
                "proposal_id",
                "status",
                "reason_code",
                "path",
                "digest",
                "axes",
            )
        }
        path = raw.get("path")
        if isinstance(path, str) and path:
            candidate = Path(path).expanduser().resolve()
            try:
                entry["path"] = candidate.relative_to(root).as_posix()
            except ValueError:
                entry["path"] = None
        entries.append(entry)
    path = root / "_corpus_manifest.json"
    _write_json(path, {"schema_version": "2.0", "attempts": entries})
    return path


def append_jsonl(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False, sort_keys=True) + "\n")


def safe_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "skill"


def format_task_name(skill_id: str) -> str:
    """Return a unique task directory / package short name for a Skill."""
    suffix = "".join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(8))
    return f"task_{safe_name(skill_id)}_{suffix}"


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
