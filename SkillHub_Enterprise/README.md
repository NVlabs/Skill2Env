# SkillHub Enterprise

SkillHub Enterprise is a collection of **2,549** enterprise-focused open-source
[Agent Skills](https://agentskills.io) (plus 85 sub-skills bundled inside them), selected from
the ranked enterprise skill index [`enterprise_agent_skills.csv.csv`](enterprise_agent_skills.csv.csv),
in the same folder/manifest format as [`SkillHub_v2`](../SkillHub_v2). Each skill is a
self-contained folder with its `SKILL.md` and bundled references, scripts, and assets.

## Data Source

The index lists 3,000 skills from 308 GitHub repositories, ranked by vendor provenance,
enterprise relevance, `SKILL.md` depth, stars, and recency. Every source was shallow-cloned on
2026-10-24 and pinned to the commit of its default branch at that time.

Skills that were moved or removed upstream after the index was verified (2026-10-19) were
recovered from git history and pinned to the last commit that contained them, in
`<owner>--<repo>--history--<commit12>--<skill>` groups (28 skills).

## License Filtering

Only skills under **MIT, Apache 2.0, CC BY 4.0, CC BY 3.0, or CC0 1.0** are kept. The index's
`license` column picked the candidates, and each was then checked against the license files in
the source tree:

- The nearest license file(s) on the path from the skill folder up to the repository root
  govern the skill, so a skill's own `LICENSE` overrides the repository's. If no license file
  exists, an allowed `license:` field in the `SKILL.md` frontmatter is accepted.
- If any governing license is outside the allowed set, the skill is dropped, as is any skill
  that bundles a nested license file outside the set. Third-party dependency folders
  such as `node_modules` are not counted.
- This check overrides the index in both directions. 49 skills the index marked as
  `None found`, `CC`, or proprietary turned out to carry an allowed license (for example
  `openai/skills` folders with their own Apache-2.0 `LICENSE.txt`) and are kept. Skills the
  index marked as allowed but which carry other terms are dropped, for example vendored copies
  of Anthropic's proprietary `docx`/`xlsx`/`pptx` skills inside MIT repositories.
- `MIT-0` (`awslabs/hcls-agent-skills`, 24 skills) is not in the allowed list and is excluded.

| Outcome | Skills |
| --- | --- |
| Retained | 2,549 |
| Excluded: index license clearly outside the set (GPL, CC BY-SA, MPL, UPL, …) | 138 |
| Excluded: verified license outside the set or not found | 311 |
| Excluded: bundles a disallowed nested license | 1 |
| Excluded: source repository no longer available | 1 |

## Licensing

[`skillhub_source_licenses.csv`](skillhub_source_licenses.csv) records each skill's path, source,
commit, and verified license as an SPDX expression. The original license files are copied under
[`licenses`](licenses). It has the SkillHub_v2 columns (`installs` is empty, since the index has
no install counts) plus these index columns:

| Column | Meaning |
| --- | --- |
| `rank`, `score`, `stars`, `category`, `last_updated` | From the enterprise index |
| `index_license` | License as stated in the index, before verification |
| `parent_key` | For a sub-skill bundled inside another skill's folder, the parent's `key` |

## Layout

| Path | Contents |
| --- | --- |
| `skills/` | 2,634 `SKILL.md` folders from 256 repositories, grouped by source repository |
| `licenses/` | Original license files, mirroring each source path |
| `test_samples/` | Sampled skills for smoke tests and the quick start |
| `skillhub_source_licenses.csv` | One row per `SKILL.md` in `skills/`, identifying its source and license |
| `statistics.json` | Collection and filtering counts |
| `enterprise_agent_skills.csv.csv` | The enterprise skill index used as input |

Point `skill2env generate --input-root` at any of these directories, or at a single skill folder.
