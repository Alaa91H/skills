# Decisions

Architecture and curation decisions are recorded here with their context and consequences. Dates refer to the decision date.

## ADR-001: Vendor skills as regular files instead of submodules (2026-12-27)

**Context.** The collection must be usable offline, browsable on GitHub, packaged into one release archive, and reproducible from a recorded upstream commit.

**Decision.** Copy the selected upstream folders into `skills/<source>/...` and commit them. Do not use git submodules, package registries, or runtime downloads.

**Consequences.** Cloning the repository gives the complete collection. Digests and archive builds are deterministic. Upstream history is not carried along, so `catalog.json` records the upstream commit each source copy came from. Updates arrive as ordinary commits from the sync job.

## ADR-002: Manifest-driven mounts with two layout styles (2026-12-27)

**Context.** Upstream repositories keep their skills in different places (`skills/`, `plugins/<name>/skills/`, `.claude/skills/`), and some skills reference shared files by repository-relative paths.

**Decision.** `sources.json` declares explicit mount rules (`children`, `tree`, `file`). Most sources use a flat `skills/<source>/<skill>/` layout via `children` mounts. Four sources preserve a deeper upstream layout under `skills/<source>/`:

- `addyosmani`: `skills/` (26 skills), `agents/`, `references/`, and `docs/agents.md`. The `skills/accessibility-engineering/SKILL.md` file points to `../../agents/accessibility-auditor.md`, and the persona files link to `../docs/agents.md`.
- `coreyhaines31`: `skills/` (53 skills) and `tools/`. Twenty-eight links from skill files use `../../../tools/...`, so the `tools/` tree is kept beside `skills/`.
- `google`: the upstream `skills/` tree is mounted as-is, preserving its six families (`ads`, `analytics`, `cloud`, `developers`, `identity`, `platform-devices`) beside `LICENSE`.
- `openai`: each plugin that ships skills is mounted as its own `tree` under `skills/openai/<plugin>/`, plus `.agents/skills/plugin-creator` at `skills/openai/plugin-creator/`. Plugins without a `skills/` folder are omitted, and three `AGENTS.md` files inside vendored plugin skill folders are excluded.

`nextlevelbuilder` skills are moved out of upstream `.claude/skills/` into the flat layout; no upstream file references that parent path. `expo` skills come from `plugins/expo/skills/` and the folder README is skipped.

**Consequences.** Relative links inside multi-skill sources resolve as they do upstream. The mirrored sources need `tree` mounts and a slightly deeper folder path, which the generated index and `catalog.json` make explicit.

## ADR-003: Source selection criteria (2026-12-27, expanded 2026-12-28)

**Context.** Many skill repositories exist. The goal is a focused set of widely used, well-maintained skill packages rather than a mirror of everything available. The first release kept 14 sources and deferred larger catalogues for size and licensing reasons; version 1.1.0 revisits those candidates with an explicit `NOASSERTION` policy for sources without a license file.

**Decision.** Include a repository when it provides self-contained `SKILL.md` packages, shows active maintenance and strong adoption, covers a domain without duplicating an already selected publisher, and either carries a clear top-level or per-skill license or is accepted under the `NOASSERTION` policy in ADR-004. Version 1.0.0 shipped 14 sources. Version 1.1.0 adds the five previously deferred repositories: `google/skills` (Apache-2.0), `K-Dense-AI/scientific-agent-skills` (MIT), `openai/plugins` (`NOASSERTION`), `remotion-dev/skills` (`NOASSERTION`), and `Leonxlnx/taste-skill` (MIT). The collection now has 19 sources and 1,264 skills.

Excluded or deferred repositories:

| Repository | Reason |
| --- | --- |
| `openai/skills` | Upstream README declares the repository deprecated in favour of a successor plugin bundle. |
| `pbakaus/impeccable`, `Nutlope/hallmark`, `garrytan/gstack`, `affaan-m/ECC` | Plugin frameworks, bundles, or demo assets dominate the repository; deferred. |
| `mvanhorn/last30days-skill` | Single skill, roughly 20 MB. |
| Curated link lists | Not skill packages; excluded by policy. |

Within selected repositories, a few folders are intentionally omitted: `anthropics/skills/doc-coauthoring` (no license file in the upstream folder), `mattpocock/skills/{in-progress,misc,deprecated}`, `expo/skills/plugins/expo-experiments/`, the 16 `openai/plugins` plugins that have no `skills/` folder, three `AGENTS.md` files inside vendored plugin skills, and repository-level tooling, READMEs, editor configuration, and marketplace manifests.

**Consequences.** The collection grows to 19 sources and 1,264 skills in version 1.1.0 while keeping every file traceable to a declared license or an explicit `NOASSERTION` notice. Adding another source requires a manifest entry with tags and any layout flags, a notices update, and a sync.

## ADR-004: License policy (2026-12-27, amended 2026-12-28)

**Context.** Vendored content must remain legally intact while the repository itself needs a license for its tooling. Two selected upstream repositories (`openai/plugins` and `remotion-dev/skills`) publish no license file at their root or in their skill folders, yet their content is useful and widely referenced.

**Decision.** License original tooling, documentation, catalog structure, and configuration under MIT (`LICENSE`). Keep upstream licenses untouched: a root `LICENSE` (or `LICENSE.md`) per source folder, or per-skill `LICENSE.txt` for Anthropic skills. `check` enforces that every licensed source or every skill folder carries a license file and that its text matches the declared license markers. Sources whose upstream declares no license are marked `license: "NOASSERTION"` in `sources.json` and listed in `THIRD_PARTY_NOTICES.md` with the upstream URL, copyright statement, and removal-on-request commitment; `check` skips the license-file requirement for those sources and verifies the required notice wording. Attribution and scope details live in `THIRD_PARTY_NOTICES.md`; `check` verifies that every manifest repository URL appears there.

**Consequences.** Redistributing a licensed skill folder requires keeping its license file and notices. `NOASSERTION` content remains under the copyright of its upstream authors, grants no license from this repository, and is removed on request. Upstream license changes are picked up on the next sync through the copied license files; if a `NOASSERTION` upstream adds a license, the manifest and notices can be updated to match.

## ADR-005: Change detection by content digest, with atomic apply (2026-12-27)

**Context.** Daily scheduled runs should not create commits or timestamp churn when upstream has not actually changed the vendored files, and a broken upstream must never leave the repository half-updated.

**Decision.** Each source is fetched into a temporary directory and scanned. A source keeps its recorded `commit` and `synced_at` when the new content digest equals the catalog value, even if upstream `HEAD` moved. Otherwise it records the fetched commit and the run timestamp. All new files are prepared before touching the repository; changes are then applied through backups, and `run_checks` must pass before backups are discarded. Any failure restores the previous folders, `catalog.json`, `README.md`, `audit.json`, and `site/index.html`, and removes a newly created `site/` directory.

**Consequences.** A no-op sync produces no diff. Upstream commits that do not touch mounted files do not advance the recorded commit. Upstream breakage surfaces as a failed job with a clear error while the published collection remains valid.

## ADR-006: Line endings and digest definition (2026-12-27)

**Context.** Upstream text files occasionally use CRLF, and the repository is developed on Windows and Linux. CRLF differences would otherwise change digests between machines.

**Decision.** `.gitattributes` enforces LF in the working tree for text files. The sync tool applies the same rule while staging: files without a NUL byte in the first 8 KiB have CRLF converted to LF; other files are treated as binary and copied byte for byte. Digests are SHA-256 over sorted files as `relative path + NUL + decimal byte length + NUL + file bytes + NUL`.

**Consequences.** Digests and release archives are stable across operating systems. This is the only content transformation applied to upstream files; it is stated in `THIRD_PARTY_NOTICES.md`.

## ADR-007: Validation rules and tolerances (2026-12-27, amended 2026-12-28)

**Context.** The collection should fail loudly on malformed content without rejecting legitimate upstream files for cosmetic reasons.

**Decision.**

- `SKILL.md` front matter must parse to a mapping with `name` and `description`. `name` must be lowercase alphanumeric with hyphens, at most 64 characters, and equal the folder name. A source with `allow_mismatched_names: true` may instead use any single-line upstream display name up to 64 characters (for example `Zotero` in `openai`), and names that are not valid lowercase ids receive path-based catalog ids. Nested skill folders are rejected unless the source sets `allow_nested_skills: true`. Only `openai` and `leonxlnx` use these opt-in flags.
- `description` must be non-empty. Lengths above 1024 characters produce a warning; lengths above 2000 characters are errors. Two upstream descriptions exceed the advisory limit (`anthropics/claude-api` at 1068 characters and `openai/twilio-developer-kit/twilio-enterprise-knowledge` at 1071) and are accepted with warnings rather than edited.
- Duplicate skill names are allowed and warned about. Within one source, colliding names get path-based ids (`<source>/<relative-path>`). Across sources, each name has one preferred copy (sources ordered preferred-first, then manifest order; path order within a source) and the other copies record `duplicate_of` pointing at it. The warning names the preferred copy. Examples include `mattpocock/prototype` and `emilkowalski/prototype`, or `obra/test-driven-development` and `addyosmani/test-driven-development`.
- Symlinks, VCS directories, and tool-specific files such as `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.codex/`, `.cursor/`, or rule files are rejected in vendored trees.
- `README.md` must contain exactly one catalog marker pair, and the generated block must match a fresh render. `catalog.json` and `audit.json` must be in canonical formatting and match fresh computations. `site/index.html` must match a fresh render from the catalog and audit.
- `docs/` is restricted to the four documentation files; `.github/workflows/` is restricted to `ci.yml`.
- `NOASSERTION` sources skip the license-file check but require notices with the URL on a line stating no license plus global copyright and removal-on-request wording.

**Consequences.** Upstream drift that introduces invalid front matter, missing licenses, unsupported layouts, or tool configuration fails the sync and is visible immediately. Warnings are printed but do not fail the run.

## ADR-008: One workflow with four jobs and tag-only versions (2026-12-27, amended 2026-12-28)

**Context.** The repository needs continuous validation, a daily upstream refresh, a published search page, visible sync failures, and releases, with minimal moving parts and no version drift.

**Decision.** Use a single workflow, `.github/workflows/ci.yml`, with jobs `validate`, `sync`, `pages`, and `release`. Validation runs on pushes, pull requests, tags, schedule, and dispatch. Sync runs on the daily schedule (`17 3 * * *`, 03:17 UTC) and manual dispatch on `main`, commits `skills/`, `catalog.json`, `README.md`, `audit.json`, and `site/` with `GITHUB_TOKEN` as `Alaa <143001551+Alaa91H@users.noreply.github.com>`, and, on failure, ensures a `sync-failure` label exists and comments on the open issue carrying that label or creates one with the run URL. Pages deploys `site/index.html`, `catalog.json`, and `audit.json` whenever validation succeeds on `main` for a push, or after a successful scheduled/dispatched sync. Releases run for `v*` tags, verify the tag commit is on `main`, and derive the version only from the tag. Channel and milestone semantics are handled through stable and pre-release suffixes in the tag itself. There is no version constant in the repository; `VERSION` exists only inside release archives.

**Consequences.** Workflow-token pushes do not trigger further workflow runs, so the sync job runs `check` itself after syncing. Scheduled runs may start a few minutes late under GitHub load. Sync failures are tracked in one issue labelled `sync-failure` with a comment per failed run. Release archives and notes are reproducible and tied to a tag on `main`.

## ADR-009: Toolchain and pinned versions (2026-12-27)

**Context.** The pipeline should use current, supported tooling.

**Decision.** Run CI on Python 3.15 (latest stable available in the setup-python manifest at the time of writing: 3.15.3). Pin runtime dependency `PyYAML==6.0.5` and development dependencies `pytest==9.2.0` and `ruff==0.17.8`. Use `actions/checkout@v7` (v7.0.1) and `actions/setup-python@v7` (v7.1.0), both verified as the latest major releases on 2026-12-27; pip caching uses `cache: pip` with `cache-dependency-path`. Older `pip-install` inputs from earlier setup-python releases are not used.

**Consequences.** Dependency updates are explicit pull requests. The code targets Python 3.11+ locally and is tested on 3.15 in CI.

## ADR-010: Maintainer-local files stay untracked via `.git/info/exclude` (2026-12-27)

**Context.** Some working notes are useful locally but must not be published with the repository or packaged in releases.

**Decision.** Keep those notes untracked and list them in `.git/info/exclude` instead of `.gitignore`, so the published ignore rules only describe build outputs and caches. Release archives use an explicit file allowlist, which provides a second guarantee that local notes cannot be packaged.

**Consequences.** Local notes never appear in commits, branches, tags, or archives. Any contributor cloning the repository simply does not have them.

## ADR-011: Schema v2 tags, preferred duplicates, and search UI (2026-12-28)

**Context.** A 19-source, 1,264-skill collection is hard to browse by scrolling the README, duplicate names appear across sources, and some upstream layouts legitimately contain nested skills or folder names that differ from front matter.

**Decision.** Bump the manifest and catalog schema to version 2. Sources declare up to 12 tags and may opt in to `preferred`, `allow_mismatched_names`, and `allow_nested_skills`. Skill entries inherit source tags plus intermediate directory tags (excluding `skills` and `subskills`, capped at 12). Duplicate names keep all copies; the first copy in preferred-first source order and path order is the preferred copy, and later copies record `duplicate_of`. Generate a deterministic, self-contained `site/index.html` from `catalog.json` and the audit summary, with live text search, category/source/tag filters, hide-duplicates toggle, chunked rendering (120 per page), duplicate badges, GitHub links, and the audit summary in the footer. Publish it to GitHub Pages through the `pages` job. `check` verifies tags, duplicate fields, and exact site rendering.

**Consequences.** Browsing and filtering no longer require GitHub code search or cloning. The generated site has no external assets and works from a local file or any static host. Changing source tags or preference flags only requires a manifest edit followed by a sync (`--only` is enough to refresh metadata, audit, and site).

## ADR-012: Static security audit is informational (2026-12-28)

**Context.** Vendored skills include scripts from many upstream authors. Some patterns are worth flagging to reviewers, but heuristic matches are not proof of malicious code and vary legitimately across languages.

**Decision.** Scan bundled script files (recognised by extension, skipping NUL-binary files) with eight high-signal rules: `base64-pipe-shell` (high), `chmod-777` (medium), `download-pipe-shell` (high), `eval-call` (medium), `os-system` (high), `powershell-iex` (high), `rm-rf-root` (high), and `shell-true` (high). Write deterministic results to `audit.json` (schema version 1) with severity/rule counts and sorted findings carrying path, line, severity, rule, and a 160-character excerpt. Summarise the counts in the site footer and in the release archive. Findings never fail validation or sync.

**Consequences.** Reviewers get a stable, diffable summary of risky patterns without blocking upstream updates. The rules can be extended in `scripts/skills_sync.py`; changing them requires a sync to regenerate `audit.json` and the site. The audit is explicitly not a substitute for human review or a runtime sandbox.

## ADR-013: Coverage policy for categories (2026-12-28)

**Context.** Some domains are backed by only one source or a handful of skills, and users asked for an explicit statement of coverage rather than an implicit one.

**Decision.** Group skills by their source's `category` and render a `Coverage by category` table in the generated README block. A category is marked `Covered` when it has at least 2 sources and at least 20 skills; otherwise it is marked `Under-covered`. The label is informational: it does not block sync or require a minimum before adding a source.

**Consequences.** Gaps are visible in the README and guide future source selection, while specialized categories with a single authoritative source remain valid. The thresholds live as constants in `scripts/skills_sync.py` and can be tuned when the collection's shape changes.
