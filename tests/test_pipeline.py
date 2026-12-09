# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Docker-free tests: fake planner/creator runner and fake Oracle/NOP auditor."""

from __future__ import annotations

import json
import random
from pathlib import Path

import pytest

from skill2env.axes import EXPERTISE, sample_axes
from skill2env.batch import BatchConfig, BatchRunner, create_batch_tracker, discover_skills
from skill2env.buildaudit import BuildAuditReport
from skill2env.generator import CreationRun, GeneratorError
from skill2env.models import ContractError, Plan, Proposal
from skill2env.prompts import creator_prompt, planner_prompt
from skill2env.task_config import validate_harbor_task_toml, write_authoritative_task_toml
from skill2env.validation import TaskPostChecker
from skill2env.bundle import load_skill_bundle


INSTRUCTION = "Fix the flaky test. The suite must pass in any order.\n"
SKILL_RULE = "Record the polluting test and the order that exposes it in FLAKY.md."
SKILL_ADVICE = "Fix the shared state at its source instead of reordering the suite."
RUBRIC = f"""## Base Metrics
- base_any_order: The suite passes in shuffled orders.
  > instruction.md: The suite must pass in any order.

## Skill Metrics
- skill_flaky_note: FLAKY.md names the polluting test and the exposing order.
  > SKILL.md: {SKILL_RULE}

## Judged Skill Checks
- judged_root_cause: The change removes the shared state rather than pinning the test order.
  > SKILL.md: {SKILL_ADVICE}
"""


def proposal_dict(index: int) -> dict:
    return {
        "id": f"Problem {index}",
        "title": f"Problem {index}",
        "capability": "root-cause tracing",
        "environment": "a small repository with a flaky test",
        "artifacts": [
            {"url": "https://github.com/example/repo", "revision": "abc", "description": "repo"},
            {"description": "malformed lead without url or path"},
        ],
        "problem": "find the polluting test",
        "difficulty": "the failure surfaces far from its cause",
        "trigger": "my test suite is flaky",
        "deliverable": "a fixed suite and FLAKY.md",
        "base_criteria": ["the suite passes in any order"],
        "skill_rules": [
            {"id": "flaky_note", "rule": "FLAKY.md names the polluter", "source": "SKILL.md",
             "quote": SKILL_RULE, "check": "program"},
            {"rule": "malformed rule without a quote"},
        ],
        "skill_approach": "bisect the test order",
    }


class FakeRunner:
    def __init__(self, proposals: int, *, fail_variant: int | None = None):
        self.proposals = proposals
        self.fail_variant = fail_variant
        self.created: list[tuple[str, str]] = []

    def plan(self, bundle, *, count, state_dir):
        data = {
            "skill_card": {"user": "a developer with a flaky suite", "kind": "builds_or_repairs_code"},
            "proposals": [proposal_dict(i % 2) for i in range(self.proposals)],
        }
        return Plan.from_dict(data, limit=count)

    def create(self, bundle, *, task_name, variant_index, state_dir, proposal, axes):
        if variant_index == self.fail_variant:
            raise GeneratorError("codex_failed", "boom")
        self.created.append((proposal.id, axes.expertise))
        workspace = Path(state_dir) / "workspaces" / task_name
        task = workspace / task_name
        for sub in ("environment", "tests", "solution"):
            (task / sub).mkdir(parents=True, exist_ok=True)
        (task / "instruction.md").write_text(INSTRUCTION)
        (task / "environment" / "Dockerfile").write_text("FROM python:3.12-slim-bookworm\n")
        (task / "tests" / "test.sh").write_text("#!/bin/bash\necho 1 > /logs/verifier/reward.txt\n")
        (task / "tests" / "rubric.md").write_text(RUBRIC)
        (task / "solution" / "solve.sh").write_text("#!/bin/bash\ntrue\n")
        return CreationRun(workspace, task, transcript="", prompt="prompt")


class FakeAuditor:
    def audit(self, task_dir, *, audit_dir):
        return BuildAuditReport(status="accepted", task_digest="d" * 64)


def make_skill(root: Path, *others: str) -> Path:
    for name in ("debugging", *others):
        skill = root / "skills" / name
        skill.mkdir(parents=True)
        body = f"{SKILL_RULE}\n{SKILL_ADVICE}\n" if name == "debugging" else "Body\n"
        (skill / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {name}\n---\n{body}")
    return root / "skills"


def run_batch(tmp_path: Path, runner: FakeRunner, tasks: int):
    source = make_skill(tmp_path)
    out, run_dir = tmp_path / "out", tmp_path / "run"
    specs = discover_skills(source, out, run_dir)
    config = BatchConfig(
        input_root=source,
        output_root=out,
        run_dir=run_dir,
        model="m",
        reasoning_effort="high",
        codex_version="0",
        generator_image="img",
        tasks_per_skill=tasks,
        max_parallel_workers=2,
    )
    tracker = create_batch_tracker(config, specs)
    batch = BatchRunner(config, specs, runner, tracker)
    batch.auditor = FakeAuditor()
    return batch.run(), out, tracker


def test_end_to_end_retains_every_proposal(tmp_path):
    runner = FakeRunner(proposals=3)
    summary, out, tracker = run_batch(tmp_path, runner, tasks=3)
    assert summary["retained_tasks"] == 3
    assert summary["acceptance_gate"]["passed"]
    # Duplicate planner ids are made unique.
    assert sorted(pid for pid, _ in runner.created) == ["problem-0", "problem-0-2", "problem-1"]
    assert all(level in EXPERTISE for _, level in runner.created)
    task_dirs = sorted(out.glob("debugging/task_*"))
    assert len(task_dirs) == 3
    config = validate_harbor_task_toml((task_dirs[0] / "task.toml").read_text())
    assert config.metadata["proposal_id"].startswith("problem-")
    assert set(config.metadata) >= {"tone", "expertise", "personality", "capability"}
    assert "complexity" not in config.metadata
    # The task's Skill is installed for the solver; with one Skill in the hub there is no distractor.
    assert config.metadata["required_skills"] == ["debugging"]
    assert config.metadata["distractor_skills"] == []
    assert (task_dirs[0] / "environment" / "skills" / "debugging" / "SKILL.md").is_file()
    status = json.loads((tracker.root / "status.json").read_text())
    assert status["counts"] == {"succeeded": 4}  # planner + 3 creators


def test_fewer_proposals_and_creator_failure(tmp_path):
    runner = FakeRunner(proposals=2, fail_variant=1)
    summary, _, tracker = run_batch(tmp_path, runner, tasks=4)
    assert summary["retained_tasks"] == 1
    assert not summary["acceptance_gate"]["passed"]
    assert summary["status_counts"] == {"retained_partial": 1}
    status = json.loads((tracker.root / "status.json").read_text())
    assert status["counts"] == {"succeeded": 2, "failed": 1, "skipped": 2}


def test_zero_proposals_skips_skill(tmp_path):
    summary, _, _ = run_batch(tmp_path, FakeRunner(proposals=0), tasks=2)
    assert summary["status_counts"] == {"skipped": 1}
    assert summary["retained_tasks"] == 0


def test_planner_failure_fails_skill(tmp_path):
    class BrokenPlanner(FakeRunner):
        def plan(self, bundle, *, count, state_dir):
            raise GeneratorError("planner_contract_failed", "no proposals.json")

    summary, _, _ = run_batch(tmp_path, BrokenPlanner(proposals=1), tasks=2)
    assert summary["status_counts"] == {"failed": 1}
    assert summary["failures"][0]["reason_code"] == "planner_contract_failed"


def test_plan_parsing():
    plan = Plan.from_dict({"proposals": [proposal_dict(0), {"id": "x"}]}, limit=5)
    assert len(plan.proposals) == 1
    assert len(plan.proposals[0].artifacts) == 1
    assert [rule.id for rule in plan.proposals[0].skill_rules] == ["flaky_note"]
    without_rules = {**proposal_dict(0), "skill_rules": []}
    with pytest.raises(ContractError):
        Plan.from_dict({"proposals": [without_rules]}, limit=5)
    with pytest.raises(ContractError):
        Plan.from_dict({"proposals": [{"id": "x"}]}, limit=5)
    with pytest.raises(ContractError):
        Plan.from_dict({"workflows": []}, limit=5)


def test_sample_axes_only_instruction_dimensions():
    axes = sample_axes(6, rng=random.Random(0))
    assert len(axes) == 6
    assert set(axes[0].to_dict()) == {"tone", "expertise", "personality"}


def test_rubric_check(tmp_path):
    runner = FakeRunner(proposals=1)
    source = make_skill(tmp_path)
    bundle = load_skill_bundle(source / "debugging")
    proposal = Plan.from_dict({"proposals": [proposal_dict(0)]}, limit=1).proposals[0]
    run = runner.create(
        bundle, task_name="task_x", variant_index=0, state_dir=tmp_path,
        proposal=proposal, axes=sample_axes(1)[0],
    )
    axes = sample_axes(1)[0]
    write_authoritative_task_toml(
        run.task_dir, task_name="task_x", bundle=bundle, proposal=proposal, axes=axes,
    )
    checker = TaskPostChecker()
    assert checker.check(run.task_dir, bundle=bundle).ok
    rubric = run.task_dir / "tests" / "rubric.md"

    def errors_for(text: str) -> str:
        rubric.write_text(text)
        report = checker.check(run.task_dir, bundle=bundle)
        assert not report.checks["rubric"]
        return "; ".join(report.errors)

    assert "must contain exactly the sections" in errors_for("## Good Signals\n- x\n")
    assert "has no quote line" in errors_for(RUBRIC.replace(f"  > SKILL.md: {SKILL_RULE}\n", ""))
    assert "quote not found in the Skill file" in errors_for(
        RUBRIC.replace(SKILL_RULE, "Always write a twelve page report about it.")
    )
    assert "not a passage of instruction.md" in errors_for(
        RUBRIC.replace("The suite must pass in any order.", "The suite must pass on Windows.")
    )
    assert "lacks the 'skill_' prefix" in errors_for(RUBRIC.replace("skill_flaky_note", "flaky_note"))
    # A skill rule the request already states cannot be a skill field.
    (run.task_dir / "instruction.md").write_text(INSTRUCTION + SKILL_RULE + "\n")
    assert "already states this skill rule" in errors_for(RUBRIC)


def test_reward_fields_must_match_rubric(tmp_path):
    from skill2env.validation import rubric_reward_fields

    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "rubric.md").write_text(RUBRIC)
    assert rubric_reward_fields(tmp_path) == {"base_any_order", "skill_flaky_note"}
    assert rubric_reward_fields(tmp_path / "missing") is None


def test_distractor_skills_are_installed(tmp_path):
    source = make_skill(tmp_path, "writing", "charts")
    out, run_dir = tmp_path / "out", tmp_path / "run"
    specs = [spec for spec in discover_skills(source, out, run_dir) if spec.relative == "debugging"]
    all_specs = discover_skills(source, out, run_dir)
    config = BatchConfig(
        input_root=source, output_root=out, run_dir=run_dir, model="m", reasoning_effort="high",
        codex_version="0", generator_image="img", tasks_per_skill=1, max_parallel_workers=1,
    )
    tracker = create_batch_tracker(config, specs)
    batch = BatchRunner(config, specs, FakeRunner(proposals=1), tracker)
    batch.specs = all_specs  # the other Skills are the distractor pool
    batch.auditor = FakeAuditor()
    batch._run_skill(specs[0])
    (task,) = out.glob("debugging/task_*")
    metadata = validate_harbor_task_toml((task / "task.toml").read_text()).metadata
    assert metadata["required_skills"] == ["debugging"]
    assert metadata["distractor_skills"] and set(metadata["distractor_skills"]) <= {"writing", "charts"}
    installed = sorted(path.name for path in (task / "environment" / "skills").iterdir())
    assert installed == sorted(["debugging", *metadata["distractor_skills"]])


def test_prompts_render(tmp_path):
    bundle = load_skill_bundle(make_skill(tmp_path) / "debugging")
    assert "up to 4 proposals" in planner_prompt(bundle=bundle, count=4)
    proposal = Proposal.from_dict(proposal_dict(0))
    text = creator_prompt(
        bundle=bundle, task_name="task_x", proposal=proposal, axes=sample_axes(1)[0]
    )
    assert "## Judged Skill Checks" in text and "base_criteria" in text and '"capability": "root-cause tracing"' in text
    assert "{" not in text.split("## Problem proposal")[0]  # no unformatted placeholders


def test_codex_error_message_extraction():
    from skill2env.generator import _CONTENT_FLAGGED, _codex_error_message

    transcript = "\n".join([
        '{"type":"turn.started"}',
        '{"type":"error","message":"stream hiccup"}',
        '{"type":"turn.failed","error":{"message":"This content was flagged for possible cybersecurity risk."}}',
    ])
    message = _codex_error_message(transcript)
    assert message.startswith("This content was flagged")
    assert _CONTENT_FLAGGED.search(message)
    assert _codex_error_message("not json") == ""


def test_remove_tree_handles_read_only_entries(tmp_path):
    from skill2env.output import remove_tree

    workspace = tmp_path / "workspace"
    rootfs = workspace / "scratch" / "rootfs" / "opt"
    rootfs.mkdir(parents=True)
    (rootfs / "README.md").write_text("pinned\n")
    (rootfs / "README.md").chmod(0o444)
    rootfs.chmod(0o555)
    locked = workspace / "locked"
    locked.mkdir()
    (locked / "secret").write_text("x\n")
    locked.chmod(0o000)
    (workspace / "scratch").chmod(0o555)

    remove_tree(workspace, ignore_errors=True)
    assert not workspace.exists()
    remove_tree(workspace)  # missing paths are a no-op


def test_model_capacity_error_is_retryable():
    from skill2env.generator import GeneratorError, retryable_codex_error

    exc = GeneratorError("codex_failed", "Selected model is at capacity. Please try a different model.")
    assert retryable_codex_error(exc)
