# Project Status

_Last verified: 2026-12-28 (UTC)_

## Summary

| Item | Status |
| --- | --- |
| Version | 1.0.0 ([`CHANGELOG.md`](../CHANGELOG.md)) |
| Sources | 14 curated upstream repositories |
| Skills | 245 vendored skill folders |
| Vendored size | 35.0 MB (36,686,864 bytes across 2,333 files) |
| Layout | Flat `skills/<source>/<skill>/` for most sources; upstream-mirrored layout for `addyosmani` and `coreyhaines31` |
| Validation | Offline `check`, pytest suite, ruff lint and format checks |
| Automation | Single workflow [`.github/workflows/ci.yml`](../.github/workflows/ci.yml): `validate`, daily `sync` at 03:17 UTC, tag-driven `release` |
| Branch model | `main` only |
| License | MIT for original work; upstream licenses retained per source |

## Verified state

- `python scripts/skills_sync.py sync` fetched the 14 repositories into 245 skill folders (2,333 files, 36,686,864 bytes; last upstream update `2026-12-28T03:20:31Z`). A follow-up run detected upstream updates in `mattpocock/skills` and `nextlevelbuilder/ui-ux-pro-max-skill` and refreshed them while keeping the same counts.
- `python scripts/skills_sync.py check` passes on the committed tree.
- `pytest -q` passes (165 tests), and `ruff check .` plus `ruff format --check .` are clean.
- `python scripts/release.py build --tag v1.0.0` produces `skills-v1.0.0.tar.gz` and its `.sha256` checksum; identical inputs and tag timestamp yield byte-identical archives.
- GitHub Actions run `validate` for every push and pull request, `sync` on the daily schedule and manual dispatch on `main`, and `release` for `v*` tags reachable from `main`.

## Expected warnings

- `skills/anthropics/claude-api/SKILL.md` has a 1068-character description, above the 1024-character advisory limit and below the 2000-character hard limit. The upstream text is kept verbatim.
- Two skill names exist in two sources each: `prototype` (`mattpocock/prototype`, `emilkowalski/prototype`) and `test-driven-development` (`obra/test-driven-development`, `addyosmani/test-driven-development`). Skill ids are source-prefixed, so both copies remain addressable.

## Known limitations

- Vendored content keeps upstream wording, including names such as `addyosmani/agent-skills`, its `agents/` folder and `docs/agents.md`, the `.claude/skills/` upstream source path flattened for `nextlevelbuilder`, and skill names such as `claude-api` and `ai-seo`. These are upstream identifiers required for attribution, links, or compatibility; authored project prose stays tool-neutral.
- The upstream commit recorded for a source advances only when its mounted content changes. Commits that touch only unmounted files are ignored until the content digest changes.
- An unreachable or invalid upstream fails the sync job; the published tree stays at the last validated state.
- Scheduled sync commits are pushed with the workflow token, which does not trigger further workflow runs; the sync job therefore runs the full offline validation after applying changes.
- Release archives and notes are produced only for tags of the form `vMAJOR.MINOR.PATCH` (optional `-PRERELEASE` suffix) whose commit is an ancestor of `origin/main`.

## Next steps

See [`ROADMAP.md`](ROADMAP.md) for planned improvements and [`DECISIONS.md`](DECISIONS.md) for the reasoning behind the current design.
