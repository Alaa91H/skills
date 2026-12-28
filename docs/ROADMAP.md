# Roadmap

This roadmap is indicative; items are not commitments and carry no dates.

## Shipped in 1.0.0 (2026-12-27)

- 14 curated upstream sources, 245 skills, flat and mirrored layouts, full attribution.
- Manifest-driven sync with sparse partial clones, content-digest change detection, atomic apply, and rollback.
- Offline validation of front matter, licenses, digests, catalog, README block, notices, and repository docs.
- Single CI workflow with validation, daily sync at 03:17 UTC, and tag-driven reproducible releases.

## Next

- Expand coverage with deferred sources once their size and licensing fit the packaging model (for example the large vendor catalogues noted in [`DECISIONS.md`](DECISIONS.md)).
- Add a generated, category-grouped Markdown index page and, optionally, a static Pages site built from `catalog.json`.
- Add per-category archives (for example `skills-design-v<version>.tar.gz`) next to the full release archive.
- Add an optional size budget per source in `check` so unexpectedly heavy upstream additions fail fast with a clear message.
- Add a `verify-release` helper that checks downloaded assets against their `.sha256` files and the recorded catalog digests.

## Exploring

- Optional per-source pinning (tag or commit) for curated releases while daily sync continues to track branches.
- A generated license report that lists every license file with its checksum.
- Chunked or resumable archive output if the collection grows substantially.

## Non-goals

- Running or hosting a skill runtime, installer, or marketplace UI.
- Editing upstream skill content in place; fixes belong upstream and arrive through sync.
- Accepting sources without an explicit license.
- Storing generated caches, evaluation output, or build artefacts in the repository.
