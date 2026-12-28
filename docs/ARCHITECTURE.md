# Architecture

This document describes how the collection is organised, how upstream content flows into the repository, and how releases are produced.

## Repository layout

| Path | Role |
| --- | --- |
| `sources.json` | Hand-maintained manifest: which repositories are curated, where their skills live upstream, and how they are mounted. |
| `skills/<source>/...` | Vendored skill packages copied from upstream by the sync tool. Never edited by hand. |
| `catalog.json` | Generated index: sources, skills, sizes, SHA-256 digests, upstream commits, sync timestamps. |
| `scripts/skills_sync.py` | `sync` (fetch, stage, swap, regenerate) and `check` (offline validation). |
| `scripts/release.py` | `build` (reproducible archive and checksum) and `notes` (changelog extraction). |
| `tests/` | Offline pytest suite for both scripts. |
| `.github/workflows/ci.yml` | The single workflow: `validate`, `sync`, and `release` jobs. |
| `README.md` | Human entry point; the collection index between `<!-- catalog:start -->` and `<!-- catalog:end -->` is generated. |
| `THIRD_PARTY_NOTICES.md`, `LICENSE`, `CHANGELOG.md` | Attribution, licensing, and release notes source. |
| `docs/` | Architecture, decisions, roadmap, and project status. |

Maintainer-local notes are kept out of version control through `.git/info/exclude`; they are not part of the repository and are excluded from release archives by the explicit allowlist in `scripts/release.py`.

## Data flow

```text
sources.json ──► sync (git sparse clone per source) ──► staging + scans
                                                          │
                              catalog.json ◄──────────────┤ digests, counts, commits, timestamps
                              README block ◄──────────────┘
                                      │
                              run_checks (same rules as `check`)
                                      │ pass
                              swap into repo, keep; fail: roll back
```

`check` is completely offline. It recomputes every scan from the files on disk and compares the result with `catalog.json`, the manifest, and the README block.

## Manifest (`sources.json`)

Top level: `schema_version` (currently `1`) and `sources` (non-empty list). Each source declares:

| Field | Rules |
| --- | --- |
| `id` | Lowercase letters, digits, and hyphens; unique; also the folder name under `skills/`. |
| `name` | Display name, one line, up to 80 characters. |
| `repo` | Upstream repository as `owner/name`. |
| `ref` | Branch name to follow (currently `main` for every source). |
| `category` | Grouping label shown in the README index. |
| `license` | SPDX identifier (`MIT`, `Apache-2.0`). |
| `summary` | One neutral sentence (max 300 characters) shown in the README. |
| `mounts` | Non-empty list of copy rules; only these files enter `skills/<id>/`. |

Mount modes:

- `children` — copy every immediate subdirectory of `src` to `dest/<child>`. Files directly under `src` are skipped. `exclude` lists child directory names to skip. Used for flat layouts such as `skills` → `""`.
- `tree` — copy the directory `src` recursively to `dest`, with optional `exclude` paths relative to `src`. Used where upstream-relative links must keep resolving (`addyosmani`, `coreyhaines31`).
- `file` — copy a single file `src` to `dest`. Used for `LICENSE`, notices, and support files such as `docs/agents.md`.

All paths are clean relative POSIX paths with no `..` segments. Mounts that write to a fixed destination may not collide or nest; multiple `children` mounts may share a destination when their child names are disjoint (for example `mattpocock` merges `skills/engineering` and `skills/productivity`).

The sparse checkout path set is derived from the mounts: directories are checked out directly, and a `file` mount adds its parent directory; root-level files are always present in cone mode.

## Sync pipeline

1. **Fetch.** For each selected source, run `git clone --depth 1 --filter=blob:none --sparse --single-branch --branch <ref>` and restrict the working tree with `git sparse-checkout set --cone <paths>`. Up to four sources are fetched in parallel (`--jobs`). Fetches happen in a temporary work directory outside the repository.
2. **Stage.** Copy the declared mounts into `<work>/stage/<id>/`. VCS directories and Python caches are skipped; symlinks are rejected. Text files (no NUL byte in the first 8 KiB) have CRLF normalized to LF, matching `.gitattributes` (`* text=auto eol=lf`), so digests are identical on every platform.
3. **Scan.** Every directory containing `SKILL.md` is treated as a skill. Nested skills are rejected. Front matter is parsed with PyYAML and validated. Digests are computed over files in sorted relative-path order as SHA-256 of repeated `path + NUL + decimal length + NUL + bytes + NUL`.
4. **Merge catalog.** A source keeps its previous `commit` and `synced_at` when its new content digest equals the recorded one; otherwise it takes the fetched `HEAD` commit and the current UTC timestamp. `updated_at` is the newest `synced_at`. Skills are ordered by source order and then relative path. The catalog is written as canonical JSON (two-space indent, UTF-8, trailing newline).
5. **Render README.** The block between the catalog markers is regenerated from the catalog: summary line, source table, and one collapsible skill list per source. If the existing block is already identical, the README is left untouched.
6. **Apply atomically.** Changed source folders and any stale entries under `skills/` are moved into a `.sync-backup-*` directory in the repository root; staged folders are copied in; `catalog.json` and `README.md` are replaced atomically. `run_checks` then validates the complete tree. If anything fails, the previous folders and files are restored and the command exits non-zero. The backup directory is always removed.
7. **Report.** A summary lists added, removed, or changed sources with short commit ranges, written to stdout and optionally to `--summary-file`. If nothing changed, no repository file is written.

Guarantees:

- No partial state is committed: every failure path either leaves the working tree untouched or rolls it back.
- Runs are idempotent: repeating a sync without upstream changes produces no diff and does not advance timestamps.
- `--only ID` refreshes selected sources while keeping the catalog entries and folders of the others; a full `check` still runs afterwards.

## Catalog (`catalog.json`)

Top level: `schema_version`, `updated_at`, `source_count`, `skill_count`, `total_files`, `total_bytes`, `sources`, `skills`.

Source entry: `id`, `name`, `repo`, `url`, `ref`, `category`, `license`, `summary`, `path` (`skills/<id>`), `commit` (full 40-character SHA fetched for the content), `synced_at`, `skill_count`, `file_count`, `bytes`, and `digest` (whole source folder, including license and support files).

Skill entry: `id` (`<source>/<name>`), `name` (front matter `name`, equal to the folder name), `source`, `path`, `description` (whitespace-collapsed front matter description), `file_count`, `bytes`, and `digest` (the skill folder only).

`file_count` and `bytes` include every regular file under the measured folder.

## Validation rules (`check`)

- Manifest: schema version, unique ids, repo/ref syntax, summary length, mount modes, safe paths, no overlapping fixed destinations.
- Required files exist (`README.md`, `LICENSE`, `CHANGELOG.md`, `THIRD_PARTY_NOTICES.md`, `sources.json`, `catalog.json`, workflow, scripts, the four docs).
- `docs/` contains only the documented files, and `.github/workflows/` contains only `ci.yml`.
- `skills/` contains exactly the manifest source ids; no other entries.
- Vendored trees: no symlinks, no VCS or editor configuration paths, no system files, no nested skills.
- Front matter: `name` matches `^[a-z0-9]+(?:-[a-z0-9]+)*$`, is at most 64 characters, and equals the folder name; `description` is non-empty, lengths above 1024 characters trigger an advisory warning, and lengths above 2000 characters are errors.
- Licenses: every source has a top-level `LICENSE*`/`COPYING*` file, or every skill folder has its own. Text must match the declared license (MIT or Apache-2.0 markers).
- Catalog: canonical formatting, source order equals the manifest, metadata and statistics match a fresh scan, `updated_at` equals the newest `synced_at`, no missing, extra, duplicate, or reordered skills.
- README: exactly one marker pair, and the block equals a fresh render of the catalog.
- Notices: `THIRD_PARTY_NOTICES.md` references every source repository URL.
- Duplicate skill names across sources are allowed and reported as a warning; identity is the source-prefixed id.

## CI/CD (`.github/workflows/ci.yml`)

Triggers: pushes to `main`, pull requests to `main`, tags matching `v*`, the daily schedule (`17 3 * * *`, 03:17 UTC), and manual dispatch. Top-level permissions are read-only; jobs request only what they need. Concurrency is grouped by ref, cancelling superseded pull-request runs only.

| Job | When | What it does |
| --- | --- | --- |
| `validate` | Always | Python 3.15 with pip caching; `ruff check`, `ruff format --check`, `pytest -q`, `python scripts/skills_sync.py check`. |
| `sync` | Schedule and manual dispatch on `main`, after `validate` | Checks out `main` with full history, runs `sync` with a summary file, runs `check`, then commits `skills/`, `catalog.json`, and `README.md` as `Alaa <143001551+Alaa91H@users.noreply.github.com>` with `chore(skills): sync upstream sources` plus the generated summary body, rebases on `origin/main`, and pushes to `main`. Nothing is committed when there is no diff. |
| `release` | Tags `v*`, after `validate` | Verifies the tagged commit is an ancestor of `origin/main`, builds `dist/skills-<tag>.tar.gz` and `.sha256`, extracts release notes, and publishes the GitHub Release. Pre-release suffixes use `--prerelease --latest=false`. |

Pushes made with the workflow token do not trigger new workflow runs, so `sync` runs the full offline validation itself after applying changes.

## Release packaging

`scripts/release.py build --tag v<version>` validates the tag syntax and requires a matching, non-empty `CHANGELOG.md` section. The archive `skills-v<version>.tar.gz` contains a single top-level folder `skills-v<version>/` with:

- a generated `VERSION` file (never stored in the repository),
- `skills/` (all sources),
- `README.md`, `CHANGELOG.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`, `sources.json`, `catalog.json`,
- `docs/ARCHITECTURE.md`, `docs/DECISIONS.md`, `docs/PROJECT_STATUS.md`, `docs/ROADMAP.md`.

Anything outside that allowlist — tests, scripts, workflow files, maintainer-local notes, caches — cannot enter the archive. Entries are sorted; metadata is normalized (mode `0644`, uid/gid `0`, empty owner names); timestamps come from `SOURCE_DATE_EPOCH` or the tag commit time, so identical inputs produce identical archives. The checksum file uses the standard `<sha256>  <filename>` format.
