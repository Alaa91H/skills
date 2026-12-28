# Roadmap

This roadmap is indicative; items are not commitments and carry no dates.

## Shipped in 1.1.0 (2026-12-28)

- Five new curated sources: Google Skills, Scientific Agent Skills, OpenAI Plugin Skills, Remotion Skills, and Taste Skill, bringing the collection to 19 sources and 1,264 skills.
- Schema version 2 with source tags, inherited skill tags, opt-in layout flags, path-based ids for colliding names within a source, and preferred-copy tracking for duplicate skill names across sources.
- Deterministic, self-contained search UI (`site/index.html`) with text search, category/source/tag filters, hide-duplicates toggle, chunked results, and audit summary, deployed to GitHub Pages.
- Static, informational script audit (`audit.json`) covering eight risky shell and script patterns, with findings summarised in the site footer.
- Category coverage table in the README marking categories Covered (2+ sources and 20+ skills) or Under-covered.
- Automatic sync-failure issue reporting using the `sync-failure` label, plus optional `NOASSERTION` license policy for sources without an upstream license.
- Release archives include `audit.json` and `site/index.html`.

## Shipped in 1.0.0 (2026-12-27)

- 14 curated upstream sources, 245 skills, flat and mirrored layouts, full attribution.
- Manifest-driven sync with sparse partial clones, content-digest change detection, atomic apply, and rollback.
- Offline validation of front matter, licenses, digests, catalog, README block, notices, and repository docs.
- Single CI workflow with validation, daily sync at 03:17 UTC, and tag-driven reproducible releases.

## Next

- Add per-category archives (for example `skills-design-v<version>.tar.gz`) next to the full release archive.
- Add an optional size budget per source in `check` so unexpectedly heavy upstream additions fail fast with a clear message.
- Add a `verify-release` helper that checks downloaded assets against their `.sha256` files and the recorded catalog digests.
- Expand under-covered categories reported by the README coverage table when suitable sources appear.

## Exploring

- Optional per-source pinning (tag or commit) for curated releases while daily sync continues to track branches.
- A generated license report that lists every license file with its checksum.
- Chunked or resumable archive output if the collection grows substantially.

## Non-goals

- Running or hosting a skill runtime, installer, or marketplace UI.
- Editing upstream skill content in place; fixes belong upstream and arrive through sync.
- Treating `NOASSERTION` sources as licensed: sources whose upstream declares no license are included only with attribution, a copyright notice, and removal on request; nothing is relicensed.
- Storing generated caches, evaluation output, or build artefacts in the repository.
