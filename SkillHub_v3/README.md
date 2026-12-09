# SkillHub v3

SkillHub v3 is a collection of **753** open-source [Agent Skills](https://agentskills.io)
(plus 4 sub-skills bundled inside one of them) sourced from [skills.sh](https://skills.sh/) and
selected for skill-bound task generation, in the same folder/manifest format as
[`SkillHub_v2`](../SkillHub_v2). Each skill is a self-contained folder with its `SKILL.md` and
bundled references, scripts, and assets.

## Data Source

Collected on 2026-12-04 from the skills.sh all-time leaderboard as listed on 2026-12-03 (9,907
entries). Skills with more than **10,000** installs qualified, giving 2,914 candidates from 372
sources. `installs` in the manifest is the leaderboard count of that day for every row.

## Selection

Each candidate was labelled for whether a task can be bound to the skill's own workflow: the
skill's scenario fits in a headless, offline container, its result is files or local state, and
at least two of its rules can be checked by a program in that result.

| Label | Skills | Meaning |
| --- | --- | --- |
| fit | 842 | Meets all three conditions |
| standin | 217 | Would need a local stand-in for a hosted service |
| weak | 610 | The skill's rules could only be judged, not checked |
| unfit | 1,245 | Hosted or GUI dependency, no deliverable, a stub, or about agents themselves |

Only `fit` skills are in this collection. The labels were assigned by a language model from
each skill's description, section headings, and dependency hints rather than a full reading of
the skill; a blind check of 24 random skills agreed with 22 of the labels.

## Filtering & Deduplication

Of the 842 `fit` skills, 89 were dropped:

- 77 are not under MIT, Apache 2.0/1.1, CC BY 4.0/3.0, or CC0 1.0 (38 BSD, 24 with no license
  found, 15 under other terms)
- 3 have an unavailable source
- 1 is not self-contained within its own folder
- 8 are near-duplicates (word 5-gram Jaccard similarity > 0.95) of a higher-install entry

## Provenance

- 628 skills are copied unchanged from [`SkillHub_v2`](../SkillHub_v2) and 11 from
  [`SkillHub_Enterprise`](../SkillHub_Enterprise), at the commits those collections pinned.
- 114 skills were fetched from GitHub on 2026-12-04; 14 of these no longer exist at the head of
  their repository and were recovered from its history.
- Two plugin-packaging copies of a `SKILL.md` (a nested duplicate with symlinked references)
  were removed from their skill folders.

Every snapshot group holds one commit. A `<owner>--<repo>--history--<commit>--<skill>` group
holds a single skill pinned to a commit other than the one its repository group uses: an older
commit for a recovered skill, or a newer one for a skill fetched after that group was taken.

## Licensing

[`skillhub_source_licenses.csv`](skillhub_source_licenses.csv) records each retained skill's
path, source, commit, install count, and license, with original license files copied under
[`licenses`](licenses). Sub-skill rows have no install count or index URL of their own.

## Layout

| Path | Contents |
| --- | --- |
| `skills/` | 753 skills, grouped by source repository |
| `test_samples/` | sampled skills for smoke tests and the quick start |
| `skillhub_source_licenses.csv` | One row per `SKILL.md` in `skills/` identifying sources and licenses |
| `statistics.json` | Collection, selection, and filtering counts |

Point `skill2env generate --input-root` at any of these directories, or at a single skill folder.
