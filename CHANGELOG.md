# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- First-party "My Skills" section: original skills authored by the repository owner live in `my-skills/` and are synced into the collection as the `alaa91h` source (the repository itself is that source's upstream), starting with the Global Engineering Intelligence System v4 (GEIS) skill.

## [1.1.0] - 2026-12-28

### Added

- Five additional curated sources: Google Skills (`google/skills`), Scientific Agent Skills (`K-Dense-AI/scientific-agent-skills`), OpenAI Plugin Skills (`openai/plugins`), Remotion Skills (`remotion-dev/skills`), and Taste Skill (`Leonxlnx/taste-skill`), bringing the collection to 19 sources and 1,264 skills.
- Schema version 2 for `sources.json` and `catalog.json`: per-source `tags`, optional `preferred`, `allow_mismatched_names`, and `allow_nested_skills` flags, and per-skill `tags`, `preferred`, and `duplicate_of` fields.
- Static, self-contained search UI at `site/index.html` with live text search, category/source/tag filters, a hide-duplicates toggle, chunked results, preferred/duplicate labels, GitHub links, audit summary, and a `<noscript>` notice.
- Static informational script audit at `audit.json` covering eight high-signal patterns (`base64-pipe-shell`, `chmod-777`, `download-pipe-shell`, `eval-call`, `os-system`, `powershell-iex`, `rm-rf-root`, `shell-true`), with severity and rule counts and bounded excerpts.
- GitHub Pages deployment job that publishes `site/index.html`, `catalog.json`, and `audit.json`.
- Automatic sync-failure reporting: a failed sync run comments on the open `sync-failure` issue or creates one with the run URL.
- README coverage table marking each category Covered (2+ sources and 20+ skills) or Under-covered, plus a Tags column on the source table and per-skill tags and duplicate notes.
- Preferred-copy resolution for duplicate skill names across sources, with path-based ids for names that collide within one source.
- `NOASSERTION` license policy for sources without an upstream license (`openai/plugins` and `remotion-dev/skills`), including required attribution, copyright, and removal-on-request notices.
- Release archives now include `audit.json` and `site/index.html`.

### Changed

- `sources.json` and `catalog.json` schema version is now 2; `check` validates tags, layout flags, duplicate metadata, `audit.json`, and `site/index.html` in addition to earlier checks.
- `sync --only` refreshes manifest-derived metadata for unselected sources and rebuilds the audit, README block, and site from all sources (staged for selected sources, on disk for the rest).
- The README and documentation now describe the static search UI, audit, coverage policy, and `NOASSERTION` handling.
- CI `sync` commits `audit.json` and `site/` alongside `skills/`, `catalog.json`, and `README.md`, with longer validate/sync timeouts for the larger collection.

### Security

- Added heuristic detection of piped remote downloads to shells, base64-decoded shell pipes, `eval`, `os.system`, PowerShell `Invoke-Expression`, `chmod 777`, `rm -rf /`, and `shell=True` in vendored script files; findings are informational and never block sync.

## [1.0.0] - 2026-12-27

### Added

- Curated collection of 245 skills vendored from 14 upstream repositories: Anthropic Skills, Superpowers, Matt Pocock's Skills, Addy Osmani's Engineering Skills, Emil Kowalski's Design Engineering Skills, UI/UX Pro Max, Marketing Skills, Hugging Face Skills, Obsidian Skills, Humanizer, Cloudflare Security Audit, Cloudflare Developer Skills, Expo Skills, and Ponytail.
- `sources.json` manifest describing every upstream repository, license, category, and mount rule.
- `scripts/skills_sync.py` with `sync` (sparse upstream fetch, staging, atomic swap with rollback, catalog and README generation) and `check` (offline validation of the manifest, front matter, licenses, digests, catalog, README block, documentation layout, and notices).
- `scripts/release.py` to build reproducible `skills-v<version>.tar.gz` archives with SHA-256 checksums and release notes extracted from this changelog; the version is derived only from the git tag.
- Single GitHub Actions workflow (`.github/workflows/ci.yml`) with three jobs: `validate` (lint, format check, tests, collection check), `sync` (daily at 03:17 UTC and on manual dispatch), and `release` (on `v*` tags that point at `main`).
- Offline pytest suite covering sync behaviour, rollback, catalog and README validation, and release packaging.
- Documentation set (architecture, decision records, roadmap, project status) and third-party attribution in `THIRD_PARTY_NOTICES.md`.

### Security

- Sync runs validate the staged result end-to-end and roll back on any error, so invalid upstream content is never committed.
- Vendored trees reject symlinks, VCS metadata, and tool-specific configuration files.

[Unreleased]: https://github.com/Alaa91H/skills/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/Alaa91H/skills/releases/tag/v1.1.0
[1.0.0]: https://github.com/Alaa91H/skills/releases/tag/v1.0.0
