# Project Status

_Last verified: 2026-12-28 (UTC)_

## Summary

| Item | Status |
| --- | --- |
| Version | 1.1.0 ([`CHANGELOG.md`](../CHANGELOG.md)) |
| Sources | 19 curated upstream repositories |
| Skills | 1,264 vendored skill folders |
| Vendored size | 219.3 MB (229,974,322 bytes across 14,889 files) |
| Layout | Flat `skills/<source>/<skill>/` for most sources; upstream-mirrored layout for `addyosmani` and `coreyhaines31`; Google's six skill families preserved under `skills/google/`; one folder per plugin under `skills/openai/` |
| Validation | Offline `check`, pytest suite (188 tests), ruff lint and format checks |
| Automation | Single workflow [`.github/workflows/ci.yml`](../.github/workflows/ci.yml): `validate`, daily `sync` at 03:17 UTC with `sync-failure` issue reporting, GitHub Pages deploy, tag-driven `release` |
| Static audit | `audit.json` (11 informational findings: 4 high, 7 medium, 0 low; 2,169 script files scanned) |
| Coverage | 2 categories marked Covered, the rest Under-covered per the README coverage table |
| Branch model | `main` only |
| License | MIT for original work; upstream licenses retained per source; `NOASSERTION` notice for `openai/plugins` and `remotion-dev/skills` |

## Verified state

- `python scripts/skills_sync.py sync` fetched the 14 existing repositories plus 5 new sources into 1,264 skill folders (14,889 files, 229,974,322 bytes; last upstream update `2026-12-28T14:43:45Z`). Compared with 1.0.0, this adds 1,019 skills, 12,556 files, and 193,287,458 bytes. Five new sources: Google Skills (`google/skills`, 244 skills), Scientific Agent Skills (`K-Dense-AI/scientific-agent-skills`, 177), OpenAI Plugin Skills (`openai/plugins`, 567), Remotion Skills (`remotion-dev/skills`, 14), Taste Skill (`Leonxlnx/taste-skill`, 17).
- `python scripts/skills_sync.py check` passes on the generated tree. `pytest -q` passes (188 tests), and `ruff check .` plus `ruff format --check .` are clean.
- `python scripts/release.py build --tag v1.0.0` produced `skills-v1.0.0.tar.gz` and its `.sha256` checksum; the archive allowlist now also includes `audit.json` and `site/index.html` for 1.1.0.
- Generated artifacts `catalog.json`, `audit.json`, and `site/index.html` (self-contained search UI) pass exact-match validation and are published by the `pages` job.
- GitHub Actions run `validate` for every push and pull request, `sync` on the daily schedule and manual dispatch on `main`, `pages` after successful validation on `main`, and `release` for `v*` tags reachable from `main`.

## Expected warnings

- Two upstream descriptions exceed the 1024-character advisory limit: `skills/anthropics/claude-api/SKILL.md` (1068 characters) and `skills/openai/twilio-developer-kit/twilio-enterprise-knowledge/SKILL.md` (1071 characters). Both are below the 2000-character hard limit and kept verbatim.
- 60 skill names appear in more than one place (62 duplicate entries). Copies are kept; the first source in preferred-first order (`preferred: true` sources, then manifest order) and path order is marked as the preferred copy, and other copies record `duplicate_of`. 49 skills use path-based ids where names collide within one source or use a non-conforming upstream display name (`openai/zotero/zotero` with front matter `name: Zotero`).

## Known limitations

- Two sources (`openai/plugins`, `remotion-dev/skills`) publish no license file upstream and are recorded as `NOASSERTION`: copyright remains with the upstream authors, no license is granted by this repository, and the content is removed on request.
- The static security audit is heuristic and informational; its 11 findings (download piped to shell, `eval`, `shell=True`) are not proof of malicious code and do not block sync.
- Vendored content keeps upstream wording, including names such as `addyosmani/agent-skills`, its `agents/` folder and `docs/agents.md`, the `.claude/skills/` upstream source path flattened for `nextlevelbuilder`, and skill names such as `claude-api` and `ai-seo`. These are upstream identifiers required for attribution, links, or compatibility; authored project prose stays tool-neutral.
- The upstream commit recorded for a source advances only when its mounted content changes. Commits that touch only unmounted files are ignored until the content digest changes.
- An unreachable or invalid upstream fails the sync job; the published tree stays at the last validated state and the workflow comments on the open `sync-failure` issue or creates one.
- Scheduled sync commits are pushed with the workflow token, which does not trigger further workflow runs; the sync job therefore runs the full offline validation after applying changes.
- Release archives and notes are produced only for tags of the form `vMAJOR.MINOR.PATCH` (optional `-PRERELEASE` suffix) whose commit is an ancestor of `origin/main`.

## Next steps

See [`ROADMAP.md`](ROADMAP.md) for planned improvements and [`DECISIONS.md`](DECISIONS.md) for the reasoning behind the current design.
