# Architecture

This document describes how the collection is organised, how upstream content flows into the repository, how the static audit and search site are produced, and how releases are published.

## Repository layout

| Path | Role |
| --- | --- |
| `sources.json` | Hand-maintained manifest: which repositories are curated, their tags and layout options, where their skills live upstream, and how they are mounted. |
| `my-skills/<skill>/...` | First-party skills authored by the repository owner. Hand-edited here; synced into `skills/alaa91h/` by the self-source mechanism below. |
| `skills/<source>/...` | Vendored skill packages copied from upstream by the sync tool. Never edited by hand. |
| `catalog.json` | Generated index: sources, skills, tags, duplicate preference, sizes, SHA-256 digests, upstream commits, sync timestamps. |
| `audit.json` | Generated informational scan of bundled script files for common risky patterns. |
| `site/index.html` | Generated self-contained search UI published to GitHub Pages. |
| `scripts/skills_sync.py` | `sync` (fetch, stage, swap, regenerate) and `check` (offline validation). |
| `scripts/release.py` | `build` (reproducible archive and checksum) and `notes` (changelog extraction). |
| `tests/` | Offline pytest suite for both scripts. |
| `.github/workflows/ci.yml` | The single workflow: `validate`, `sync`, `pages`, and `release` jobs. |
| `README.md` | Human entry point; the collection index between `<!-- catalog:start -->` and `<!-- catalog:end -->` is generated. |
| `THIRD_PARTY_NOTICES.md`, `LICENSE`, `CHANGELOG.md` | Attribution, licensing, and release notes source. |
| `docs/` | Architecture, decisions, roadmap, and project status. |

Maintainer-local notes are kept out of version control through `.git/info/exclude`; they are not part of the repository and are excluded from release archives by the explicit allowlist in `scripts/release.py`.

## First-party skills (`my-skills/`)

Skills authored by the repository owner live in `my-skills/`, one folder per skill, and enter the collection through an ordinary manifest entry: the `alaa91h` source names this repository itself (`Alaa91H/skills`) as its upstream and mounts `my-skills` with mode `children`, plus the root `LICENSE` as a file mount. No sync-tool special case is involved — the daily sync fetches this repository's `main`, copies each `my-skills/<skill>/` folder to `skills/alaa91h/<skill>/`, and catalogues, audits, and publishes it exactly like a third-party source, except that it is marked `preferred` and its content is original MIT-licensed work rather than vendored third-party content. Two consequences follow: a new or changed first-party skill must be committed and pushed before a sync can pick it up, and `skills/alaa91h/` must never be edited by hand, since the next sync overwrites it from `my-skills/`.

## Data flow

```text
sources.json ──► sync (git sparse clone per source) ──► staging + scans
                                                          │
                              catalog.json ◄──────────────┤ digests, counts, commits, timestamps, tags, duplicates
                              README block ◄──────────────┤
                              audit.json ◄────────────────┤ heuristic findings in script files
                              site/index.html ◄───────────┘ embedded catalog + audit summary
                                      │
                              run_checks (same rules as `check`)
                                      │ pass
                              swap into repo, keep; fail: roll back
```

`check` is completely offline. It recomputes every scan from the files on disk and compares the result with `catalog.json`, `audit.json`, `site/index.html`, the manifest, and the README block.

## Manifest (`sources.json`)

Top level: `schema_version` (`2`) and `sources` (non-empty list). Each source declares:

| Field | Rules |
| --- | --- |
| `id` | Lowercase letters, digits, and hyphens; unique; also the folder name under `skills/`. |
| `name` | Display name, one line, up to 80 characters. |
| `repo` | Upstream repository as `owner/name`. |
| `ref` | Branch name to follow (currently `main` for every source). |
| `category` | Grouping label shown in the README index and coverage table. |
| `license` | SPDX identifier (`MIT`, `Apache-2.0`), or `NOASSERTION` for sources whose upstream declares no license. |
| `summary` | One neutral sentence (max 300 characters) shown in the README. |
| `tags` | Non-empty list of up to 12 unique tags; lowercase letters, digits, and hyphens, max 32 characters. Used by the search UI and inherited by skills. |
| `mounts` | Non-empty list of copy rules; only these files enter `skills/<id>/`. |

Optional boolean flags (default `false`):

| Flag | Effect |
| --- | --- |
| `preferred` | Put this source ahead of non-preferred sources when choosing the preferred copy of a duplicated skill name. |
| `allow_mismatched_names` | Permit a skill folder whose front matter `name` differs from its folder name or uses an upstream display name instead of a lowercase id (for example `Zotero` in `openai`); such sources may use any single-line name up to 64 characters, and non-conforming names receive path-based ids. |
| `allow_nested_skills` | Permit skill folders nested inside another skill folder (used where upstream ships sub-skills). |

Mount modes:

- `children` — copy every immediate subdirectory of `src` to `dest/<child>`. Files directly under `src` are skipped. `exclude` lists child directory names to skip. Used for flat layouts such as `skills` → `""`.
- `tree` — copy the directory `src` recursively to `dest`, with optional `exclude` paths relative to `src`. Used where upstream-relative links must keep resolving (`addyosmani`, `coreyhaines31`) or where a larger layout is preserved (`google`), and for per-plugin mounts from `openai/plugins`.
- `file` — copy a single file `src` to `dest`. Used for `LICENSE`, notices, and support files such as `docs/agents.md`.

All paths are clean relative POSIX paths with no `..` segments. Mounts that write to a fixed destination may not collide or nest; multiple `children` mounts may share a destination when their child names are disjoint (for example `mattpocock` merges `skills/engineering` and `skills/productivity`).

The sparse checkout path set is derived from the mounts: directories are checked out directly, and a `file` mount adds its parent directory; root-level files are always present in cone mode.

## Sync pipeline

1. **Fetch.** For each selected source, run `git clone --depth 1 --filter=blob:none --sparse --single-branch --branch <ref>` and restrict the working tree with `git sparse-checkout set --cone <paths>`. Up to four sources are fetched in parallel (`--jobs`). Fetches happen in a temporary work directory outside the repository.
2. **Stage.** Copy the declared mounts into `<work>/stage/<id>/`. VCS directories and Python caches are skipped; symlinks are rejected. Text files (no NUL byte in the first 8 KiB) have CRLF normalized to LF, matching `.gitattributes` (`* text=auto eol=lf`), so digests are identical on every platform.
3. **Scan.** Every directory containing `SKILL.md` is treated as a skill. Nested skills and name/folder mismatches are rejected unless the source opts in with `allow_nested_skills` or `allow_mismatched_names`. Sources opting in to mismatched names may also use upstream display names that are not lowercase ids. Front matter is parsed with PyYAML and validated. Digests are computed over files in sorted relative-path order as SHA-256 of repeated `path + NUL + decimal length + NUL + bytes + NUL`.
4. **Merge catalog.** A source keeps its previous `commit` and `synced_at` when its new content digest equals the recorded one; otherwise it takes the fetched `HEAD` commit and the current UTC timestamp. `updated_at` is the newest `synced_at`. Source entries record `tags` and `preferred`. Skill ids are `<source>/<frontmatter-name>` when the name is a valid lowercase id and unique within the source; otherwise they are `<source>/<relative-path>` so colliding or non-conforming names remain addressable. Skill `tags` combine source tags with valid intermediate directory names (excluding `skills` and `subskills`), capped at 12. Skills are ordered by source order and then relative path. Duplicate preference is resolved after all entries are assembled: sources are ordered preferred-first, then manifest order; within each source, path order decides. The first copy of a name is `preferred: true` with `duplicate_of: null`; later copies are `preferred: false` with `duplicate_of` pointing at the winner. The catalog is written as canonical JSON (two-space indent, UTF-8, trailing newline).
5. **Render README.** The block between the catalog markers is regenerated from the catalog: summary line, source table with a Tags column, a per-category coverage table, and one collapsible skill list per source with `Skill`, `Folder`, `Tags`, and `Notes` columns. If the existing block is already identical, the README is left untouched.
6. **Build audit and site.** Script files under the selected staged roots and under the existing on-disk roots of unselected sources are scanned for the configured patterns. `audit.json` is written in canonical JSON and `site/index.html` is rendered from the catalog and audit summary. `--only` also refreshes manifest-derived fields, skill tags, and duplicate flags for unselected sources from their existing catalog entries.
7. **Apply atomically.** Changed source folders and any stale entries under `skills/` are moved into a `.sync-backup-*` directory in the repository root; staged folders are copied in; `catalog.json`, `README.md`, `audit.json`, and `site/index.html` are replaced atomically. `run_checks` then validates the complete tree. If anything fails, the previous folders and files are restored (a newly created `site/` directory is removed) and the command exits non-zero. The backup directory is always removed.
8. **Report.** A summary lists added, removed, or changed sources with short commit ranges, written to stdout and optionally to `--summary-file`. If nothing changed, no repository file is written.

Guarantees:

- No partial state is committed: every failure path either leaves the working tree untouched or rolls it back.
- Runs are idempotent: repeating a sync without upstream changes produces no diff and does not advance timestamps.
- `--only ID` refreshes selected sources while keeping the vendored folders of the others; unselected catalog metadata, audit, and site are refreshed from the manifest and disk, and a full `check` still runs afterwards.

## Catalog (`catalog.json`)

Top level: `schema_version` (`2`), `updated_at`, `source_count`, `skill_count`, `total_files`, `total_bytes`, `sources`, `skills`.

Source entry: `id`, `name`, `repo`, `url`, `ref`, `category`, `license`, `summary`, `tags`, `preferred`, `path` (`skills/<id>`), `commit` (full 40-character SHA fetched for the content), `synced_at`, `skill_count`, `file_count`, `bytes`, and `digest` (whole source folder, including license and support files).

Skill entry: `id` (`<source>/<name>`, or `<source>/<relative-path>` for colliding or non-conforming names), `name` (front matter `name`), `source`, `path`, `description` (whitespace-collapsed front matter description), `tags`, `preferred`, `duplicate_of` (winner id or `null`), `file_count`, `bytes`, and `digest` (the skill folder only).

`file_count` and `bytes` include every regular file under the measured folder.

## Static audit (`audit.json`)

Schema version `1`, with `updated_at` (same as the catalog), `script_files_scanned`, `finding_count`, `findings_by_severity` (`high`, `medium`, `low` always present), `findings_by_rule` (triggered rules, sorted), and `findings` sorted by `(path, line, rule)`. Each finding has `path`, `rule`, `severity`, `line`, and a whitespace-collapsed `excerpt` of at most 160 characters.

Script files are recognised by extension (`.py`, `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.tsx`, `.sh`, `.bash`, `.zsh`, `.fish`, `.ps1`, `.psm1`, `.bat`, `.cmd`, `.rb`, `.pl`, `.php`, `.lua`, `.r`); files with a NUL byte in the first 8 KiB are skipped as binary. The eight heuristic rules are `base64-pipe-shell` (high), `chmod-777` (medium), `download-pipe-shell` (high), `eval-call` (medium), `os-system` (high), `powershell-iex` (high), `rm-rf-root` (high), and `shell-true` (high). The audit is informational only; it never blocks sync and is not a substitute for human review.

## Search site (`site/index.html`)

A single deterministic HTML file with inline CSS and JavaScript, no external assets, and a JSON payload embedded in `<script id="collection-data" type="application/json">` (with `<`, `>`, and `&` escaped as Unicode sequences). The payload holds the full catalog plus the audit summary. The page provides live text search (all whitespace-separated terms must match), category, source, and tag selects, a hide-duplicates checkbox, and reset; results render in chunks of 120 with a Load more button. Preferred and duplicate copies carry labels and notes; each skill links to its folder and `SKILL.md` on GitHub. The footer summarises script files scanned, total findings, per-severity counts, the per-rule list, and links to `audit.json` and the repository. The UI uses system fonts, supports light/dark colour schemes, includes labels and a live status region, and shows a `<noscript>` notice.

## Validation rules (`check`)

- Manifest: schema version 2, unique ids, repo/ref syntax, summary length, tags format and uniqueness, optional flags as booleans, mount modes, safe paths, no overlapping fixed destinations.
- Required files exist (`README.md`, `LICENSE`, `CHANGELOG.md`, `THIRD_PARTY_NOTICES.md`, `sources.json`, `catalog.json`, `audit.json`, `site/index.html`, workflow, scripts, the four docs).
- `docs/` contains only the documented files, and `.github/workflows/` contains only `ci.yml`.
- `skills/` contains exactly the manifest source ids; no other entries.
- Vendored trees: no symlinks, no VCS or editor configuration paths, no system files, and no nested skills unless the source opts in.
- Front matter: `name` matches `^[a-z0-9]+(?:-[a-z0-9]+)*$`, is at most 64 characters, and equals the folder name; sources opting in to `allow_mismatched_names` may instead use any single-line name up to 64 characters, and non-conforming names receive path-based ids. `description` is non-empty, lengths above 1024 characters trigger an advisory warning, and lengths above 2000 characters are errors.
- Licenses: every source except `NOASSERTION` sources has a top-level `LICENSE*`/`COPYING*` file, or every skill folder has its own. Text must match the declared license (MIT or Apache-2.0 markers). `NOASSERTION` sources are skipped by the license-file check.
- Catalog: canonical formatting, schema version, source order equals the manifest, tags and preferred/duplicate fields match a fresh computation, metadata and statistics match a fresh scan, `updated_at` equals the newest `synced_at`, no missing, extra, duplicate, or reordered skills.
- README: exactly one marker pair, and the block equals a fresh render of the catalog.
- Audit: canonical formatting, schema, and content match a fresh scan of `skills/`.
- Site: exists and equals a fresh render from the catalog and audit.
- Notices: `THIRD_PARTY_NOTICES.md` references every source repository URL; each `NOASSERTION` URL line states "no license", and the file includes "copyright" and "request" notices.
- Duplicate skill names are allowed and reported as a warning naming the preferred copy.

## CI/CD (`.github/workflows/ci.yml`)

Triggers: pushes to `main`, pull requests to `main`, tags matching `v*`, the daily schedule (`17 3 * * *`, 03:17 UTC), and manual dispatch. Top-level permissions are read-only; jobs request only what they need. Concurrency is grouped by ref, cancelling superseded pull-request runs only; Pages deploys use their own `pages` concurrency group.

| Job | When | What it does |
| --- | --- | --- |
| `validate` | Always | Python 3.15 with pip caching; `ruff check`, `ruff format --check`, `pytest -q`, `python scripts/skills_sync.py check`. |
| `sync` | Schedule and manual dispatch on `main`, after `validate` | Checks out `main` with full history, runs `sync` with a summary file, runs `check`, then commits `skills/`, `catalog.json`, `README.md`, `audit.json`, and `site/` as `Alaa <143001551+Alaa91H@users.noreply.github.com>` with `chore(skills): sync upstream sources` plus the generated summary body, rebases on `origin/main`, and pushes to `main`. Nothing is committed when there is no diff. On failure, a final `if: failure()` step ensures a `sync-failure` label exists, then comments on the open issue carrying that label or creates one with the run URL. |
| `pages` | After `validate` and `sync` whenever validation succeeds on `main` for a push, or for a scheduled/dispatched run whose sync succeeded | Checks out `main`, configures Pages, copies `site/index.html`, `catalog.json`, and `audit.json` into `_site`, uploads the artifact, and deploys to the `github-pages` environment. |
| `release` | Tags `v*`, after `validate` | Verifies the tagged commit is an ancestor of `origin/main`, builds `dist/skills-<tag>.tar.gz` and `.sha256`, extracts release notes, and publishes the GitHub Release. Pre-release suffixes use `--prerelease --latest=false`. |

Pushes made with the workflow token do not trigger new workflow runs, so `sync` runs the full offline validation itself after applying changes.

## Release packaging

`scripts/release.py build --tag v<version>` validates the tag syntax and requires a matching, non-empty `CHANGELOG.md` section. The archive `skills-v<version>.tar.gz` contains a single top-level folder `skills-v<version>/` with:

- a generated `VERSION` file (never stored in the repository),
- `skills/` (all sources),
- `README.md`, `CHANGELOG.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`, `sources.json`, `catalog.json`, `audit.json`, `site/index.html`,
- `docs/ARCHITECTURE.md`, `docs/DECISIONS.md`, `docs/PROJECT_STATUS.md`, `docs/ROADMAP.md`.

Anything outside that allowlist — tests, scripts, workflow files, maintainer-local notes, caches — cannot enter the archive. Entries are sorted; metadata is normalized (mode `0644`, uid/gid `0`, empty owner names); timestamps come from `SOURCE_DATE_EPOCH` or the tag commit time, so identical inputs produce identical archives. The checksum file uses the standard `<sha256>  <filename>` format.
