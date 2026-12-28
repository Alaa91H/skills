# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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

[Unreleased]: https://github.com/Alaa91H/skills/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/Alaa91H/skills/releases/tag/v1.0.0
