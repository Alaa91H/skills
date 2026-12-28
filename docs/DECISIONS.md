# Decisions

Architecture and curation decisions are recorded here with their context and consequences. Dates refer to the decision date.

## ADR-001: Vendor skills as regular files instead of submodules (2026-12-27)

**Context.** The collection must be usable offline, browsable on GitHub, packaged into one release archive, and reproducible from a recorded upstream commit.

**Decision.** Copy the selected upstream folders into `skills/<source>/...` and commit them. Do not use git submodules, package registries, or runtime downloads.

**Consequences.** Cloning the repository gives the complete collection. Digests and archive builds are deterministic. Upstream history is not carried along, so `catalog.json` records the upstream commit each source copy came from. Updates arrive as ordinary commits from the sync job.

## ADR-002: Manifest-driven mounts with two layout styles (2026-12-27)

**Context.** Upstream repositories keep their skills in different places (`skills/`, `plugins/<name>/skills/`, `.claude/skills/`), and some skills reference shared files by repository-relative paths.

**Decision.** `sources.json` declares explicit mount rules (`children`, `tree`, `file`). Most sources use a flat `skills/<source>/<skill>/` layout via `children` mounts. Two sources mirror their upstream layout under `skills/<source>/` because their content depends on it:

- `addyosmani`: `skills/` (26 skills), `agents/`, `references/`, and `docs/agents.md`. The `skills/accessibility-engineering/SKILL.md` file points to `../../agents/accessibility-auditor.md`, and the persona files link to `../docs/agents.md`.
- `coreyhaines31`: `skills/` (53 skills) and `tools/`. Twenty-eight links from skill files use `../../../tools/...`, so the `tools/` tree is kept beside `skills/`.

`nextlevelbuilder` skills are moved out of upstream `.claude/skills/` into the flat layout; no upstream file references that parent path. `expo` skills come from `plugins/expo/skills/` and the folder README is skipped.

**Consequences.** Relative links inside multi-skill sources resolve as they do upstream. The two mirrored sources need `tree` mounts and a slightly deeper folder path, which the generated index and `catalog.json` make explicit.

## ADR-003: Source selection criteria (2026-12-27)

**Context.** Many skill repositories exist. The goal is a focused set of widely used, well-maintained, clearly licensed packages rather than a mirror of everything available.

**Decision.** Include a repository when it meets all of the following: a clear top-level or per-skill license; self-contained `SKILL.md` packages; active maintenance (a push within two weeks of the selection date); strong adoption; and coverage that is not redundant with an already selected source from the same publisher. Fourteen repositories were selected: Anthropic Skills, Superpowers, Matt Pocock's Skills, Addy Osmani's Engineering Skills, Emil Kowalski's Design Engineering Skills, UI/UX Pro Max, Marketing Skills, Hugging Face Skills, Obsidian Skills, Humanizer, Cloudflare Security Audit, Cloudflare Developer Skills, Expo Skills, and Ponytail.

Excluded or deferred repositories:

| Repository | Reason |
| --- | --- |
| `openai/skills` | Upstream README declares the repository deprecated in favour of a successor plugin bundle. |
| `openai/plugins` | Large bundle (hundreds of skills, roughly 70 MB) without clear licensing at the repository root or in most skill folders. |
| `google/skills` | 251 skills, roughly 18 MB; broad vendor catalogue deferred to keep the first release focused. |
| K-Dense scientific collection | 177 skills, roughly 21 MB; specialized scientific computing content deferred. |
| `remotion-dev/skills` | No license file upstream. |
| `Leonxlnx/taste-skill` | Roughly 122 MB; too heavy for this repository. |
| `pbakaus/impeccable`, `Nutlope/hallmark`, `garrytan/gstack`, `affaan-m/ECC` | Plugin frameworks, bundles, or demo assets dominate the repository; deferred. |
| `mvanhorn/last30days-skill` | Single skill, roughly 20 MB. |
| Curated link lists | Not skill packages; excluded by policy. |

Within selected repositories, a few folders are intentionally omitted: `anthropics/skills/doc-coauthoring` (no license file in the upstream folder), `mattpocock/skills/{in-progress,misc,deprecated}`, `expo/skills/plugins/expo-experiments/`, and repository-level tooling, READMEs, and editor configuration.

**Consequences.** The collection stays at 14 sources and 245 skills in version 1.0.0, with every file traceable to an explicit license. Adding any deferred source later only requires a manifest entry, a notices update, and a sync.

## ADR-004: License policy (2026-12-27)

**Context.** Vendored content must remain legally intact while the repository itself needs a license for its tooling.

**Decision.** License original tooling, documentation, catalog structure, and configuration under MIT (`LICENSE`). Keep upstream licenses untouched: a root `LICENSE` per source folder, or per-skill `LICENSE.txt` for Anthropic skills. `check` enforces that every source or every skill folder carries a license file and that its text matches the declared license markers. Attribution and scope details live in `THIRD_PARTY_NOTICES.md`; `check` verifies that every manifest repository URL appears there.

**Consequences.** Redistributing a skill folder requires keeping its license file and notices. Upstream license changes are picked up on the next sync through the copied license files.

## ADR-005: Change detection by content digest, with atomic apply (2026-12-27)

**Context.** Daily scheduled runs should not create commits or timestamp churn when upstream has not actually changed the vendored files, and a broken upstream must never leave the repository half-updated.

**Decision.** Each source is fetched into a temporary directory and scanned. A source keeps its recorded `commit` and `synced_at` when the new content digest equals the catalog value, even if upstream `HEAD` moved. Otherwise it records the fetched commit and the run timestamp. All new files are prepared before touching the repository; changes are then applied through backups, and `run_checks` must pass before backups are discarded. Any failure restores the previous folders, `catalog.json`, and `README.md`.

**Consequences.** A no-op sync produces no diff. Upstream commits that do not touch mounted files do not advance the recorded commit. Upstream breakage surfaces as a failed job with a clear error while the published collection remains valid.

## ADR-006: Line endings and digest definition (2026-12-27)

**Context.** Upstream text files occasionally use CRLF, and the repository is developed on Windows and Linux. CRLF differences would otherwise change digests between machines.

**Decision.** `.gitattributes` enforces LF in the working tree for text files. The sync tool applies the same rule while staging: files without a NUL byte in the first 8 KiB have CRLF converted to LF; other files are treated as binary and copied byte for byte. Digests are SHA-256 over sorted files as `relative path + NUL + decimal byte length + NUL + file bytes + NUL`.

**Consequences.** Digests and release archives are stable across operating systems. This is the only content transformation applied to upstream files; it is stated in `THIRD_PARTY_NOTICES.md`.

## ADR-007: Validation rules and tolerances (2026-12-27)

**Context.** The collection should fail loudly on malformed content without rejecting legitimate upstream files for cosmetic reasons.

**Decision.**

- `SKILL.md` front matter must parse to a mapping with `name` and `description`. `name` must be lowercase alphanumeric with hyphens, at most 64 characters, and equal to the folder name. This holds for all 245 vendored skills.
- `description` must be non-empty. Lengths above 1024 characters produce a warning; lengths above 2000 characters are errors. One upstream skill (`anthropics/claude-api`) is 1068 characters and is accepted with a warning rather than edited.
- Duplicate skill names across sources are allowed and warned about, because identity is the source-prefixed id (for example `mattpocock/prototype` and `emilkowalski/prototype`, or `obra/test-driven-development` and `addyosmani/test-driven-development`).
- Symlinks, VCS directories, nested skills, and tool-specific files such as `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.codex/`, `.cursor/`, or rule files are rejected in vendored trees.
- `README.md` must contain exactly one catalog marker pair, and the generated block must match a fresh render. `catalog.json` must be in canonical formatting.
- `docs/` is restricted to the four documentation files; `.github/workflows/` is restricted to `ci.yml`.

**Consequences.** Upstream drift that introduces invalid front matter, missing licenses, or tool configuration fails the sync and is visible immediately. Warnings are printed but do not fail the run.

## ADR-008: One workflow with three jobs and tag-only versions (2026-12-27)

**Context.** The repository needs continuous validation, a daily upstream refresh, and releases, with minimal moving parts and no version drift.

**Decision.** Use a single workflow, `.github/workflows/ci.yml`, with jobs `validate`, `sync`, and `release`. Validation runs on pushes, pull requests, tags, schedule, and dispatch. Sync runs on the daily schedule (`17 3 * * *`, 03:17 UTC) and manual dispatch on `main`, and pushes with `GITHUB_TOKEN` as `Alaa <143001551+Alaa91H@users.noreply.github.com>`. Releases run for `v*` tags, verify the tag commit is on `main`, and derive the version only from the tag. Channel and milestone semantics are handled through stable and pre-release suffixes in the tag itself. There is no version constant in the repository; `VERSION` exists only inside release archives.

**Consequences.** Workflow-token pushes do not trigger further workflow runs, so the sync job runs `check` itself after syncing. Scheduled runs may start a few minutes late under GitHub load. Release archives and notes are reproducible and tied to a tag on `main`.

## ADR-009: Toolchain and pinned versions (2026-12-27)

**Context.** The pipeline should use current, supported tooling.

**Decision.** Run CI on Python 3.15 (latest stable available in the setup-python manifest at the time of writing: 3.15.3). Pin runtime dependency `PyYAML==6.0.5` and development dependencies `pytest==9.2.0` and `ruff==0.17.8`. Use `actions/checkout@v7` (v7.0.1) and `actions/setup-python@v7` (v7.1.0), both verified as the latest major releases on 2026-12-27; pip caching uses `cache: pip` with `cache-dependency-path`. Older `pip-install` inputs from earlier setup-python releases are not used.

**Consequences.** Dependency updates are explicit pull requests. The code targets Python 3.11+ locally and is tested on 3.15 in CI.

## ADR-010: Maintainer-local files stay untracked via `.git/info/exclude` (2026-12-27)

**Context.** Some working notes are useful locally but must not be published with the repository or packaged in releases.

**Decision.** Keep those notes untracked and list them in `.git/info/exclude` instead of `.gitignore`, so the published ignore rules only describe build outputs and caches. Release archives use an explicit file allowlist, which provides a second guarantee that local notes cannot be packaged.

**Consequences.** Local notes never appear in commits, branches, tags, or archives. Any contributor cloning the repository simply does not have them.
