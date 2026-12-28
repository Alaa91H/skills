# Third-Party Notices

This repository combines original tooling and documentation with skill packages vendored from other open-source repositories. The original work in this repository (sync tooling, release tooling, documentation, catalog structure, and repository configuration) is licensed under the MIT License in [`LICENSE`](LICENSE). Vendored skill content is **not** relicensed: it remains under the license declared by its upstream repository, and the corresponding license text is retained inside each source folder.

## Source inventory

| Source | Upstream repository | License | Copyright | Vendored in |
| --- | --- | --- | --- | --- |
| Anthropic Skills | <https://github.com/anthropics/skills> | Apache-2.0 (per skill) | Anthropic | `skills/anthropics/` |
| Superpowers | <https://github.com/obra/superpowers> | MIT | Copyright (c) 2025 Jesse Vincent | `skills/obra/` |
| Matt Pocock's Skills | <https://github.com/mattpocock/skills> | MIT | Copyright (c) 2026 Matt Pocock | `skills/mattpocock/` |
| Addy Osmani's Engineering Skills | <https://github.com/addyosmani/agent-skills> | MIT | Copyright (c) 2025 Addy Osmani | `skills/addyosmani/` |
| Emil Kowalski's Design Engineering Skills | <https://github.com/emilkowalski/skills> | MIT | Copyright (c) 2026 Emil Kowalski | `skills/emilkowalski/` |
| UI/UX Pro Max | <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill> | MIT | Copyright (c) 2024 Next Level Builder | `skills/nextlevelbuilder/` |
| Marketing Skills | <https://github.com/coreyhaines31/marketingskills> | MIT | Copyright (c) 2025 Corey Haines | `skills/coreyhaines31/` |
| Hugging Face Skills | <https://github.com/huggingface/skills> | Apache-2.0 | Hugging Face | `skills/huggingface/` |
| Obsidian Skills | <https://github.com/obsidianmd/obsidian-skills> | MIT | Copyright (c) 2026 Steph Ango (@kepano) | `skills/obsidianmd/` |
| Humanizer | <https://github.com/blader/humanizer> | MIT | Copyright (c) 2025 Siqi Chen | `skills/blader/` |
| Cloudflare Security Audit | <https://github.com/cloudflare/security-audit-skill> | MIT | Copyright (c) 2025-2026 Cloudflare, Inc. | `skills/cloudflare-security/` |
| Cloudflare Developer Skills | <https://github.com/cloudflare/skills> | Apache-2.0 | Cloudflare, Inc. | `skills/cloudflare/` |
| Expo Skills | <https://github.com/expo/skills> | MIT | Copyright (c) 2025-present 650 Industries, Inc. (aka Expo) | `skills/expo/` |
| Ponytail | <https://github.com/DietrichGebert/ponytail> | MIT | Copyright (c) 2026 DietrichGebert | `skills/ponytail/` |

## Scope and modifications

Vendored content is copied from the upstream paths listed below together with the upstream license files. The only modifications made during vendoring are:

- text file line endings are normalized to LF, and
- files are placed under `skills/<source>/...` according to [`sources.json`](sources.json).

Skill content, scripts, references, and assets are otherwise unmodified. Repository-level tooling and documentation from the upstream projects (such as root READMEs, contributor guides, CI workflows, evaluation suites, and editor-specific configuration) are not vendored. Every upstream repository listed above is fetched on each sync from the branch named in [`sources.json`](sources.json); [`catalog.json`](catalog.json) records for each copy the last upstream commit that changed its mounted files, so commits touching only files outside the mounts do not advance it.

## Source notes

### Anthropic Skills — <https://github.com/anthropics/skills>

- License: Apache-2.0, supplied per skill as `LICENSE.txt` inside each vendored skill folder (the upstream repository has no root `LICENSE`).
- Vendored: 18 of the 19 skill folders under `skills/`. The `doc-coauthoring` folder is excluded because the upstream copy does not include a license file.
- The upstream `THIRD_PARTY_NOTICES.md` is retained at `skills/anthropics/THIRD_PARTY_NOTICES.md` and covers third-party components that may be used by these skills.

### Superpowers — <https://github.com/obra/superpowers>

- License: MIT, retained at `skills/obra/LICENSE`.
- Vendored: every skill folder under `skills/`.

### Matt Pocock's Skills — <https://github.com/mattpocock/skills>

- License: MIT, retained at `skills/mattpocock/LICENSE`.
- Vendored: the `skills/engineering/` (20 skills) and `skills/productivity/` (7 skills) folders. The upstream `in-progress`, `misc`, and `deprecated` folders are intentionally excluded.

### Addy Osmani's Engineering Skills — <https://github.com/addyosmani/agent-skills>

- License: MIT, retained at `skills/addyosmani/LICENSE`.
- Vendored: `skills/` (26 skills), plus the `agents/`, `references/`, and `docs/agents.md` support files those skills link to. The upstream layout is preserved under `skills/addyosmani/` so relative references keep working.

### Emil Kowalski's Design Engineering Skills — <https://github.com/emilkowalski/skills>

- License: MIT, retained at `skills/emilkowalski/LICENSE`.
- Vendored: every skill folder under `skills/`.

### UI/UX Pro Max — <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill>

- License: MIT, retained at `skills/nextlevelbuilder/LICENSE`.
- Vendored: the seven skill folders upstream keeps under `.claude/skills/`, placed flat under `skills/nextlevelbuilder/`; the repository's CLI, generator projects, and site assets are not vendored.

### Marketing Skills — <https://github.com/coreyhaines31/marketingskills>

- License: MIT, retained at `skills/coreyhaines31/LICENSE`.
- Vendored: `skills/` (53 skills) and the `tools/` directory they reference (integration registry, guides, and helper scripts). The upstream layout is preserved under `skills/coreyhaines31/` so relative references keep working.

### Hugging Face Skills — <https://github.com/huggingface/skills>

- License: Apache-2.0, retained at `skills/huggingface/LICENSE`.
- Vendored: every skill folder under `skills/`.

### Obsidian Skills — <https://github.com/obsidianmd/obsidian-skills>

- License: MIT, retained at `skills/obsidianmd/LICENSE`.
- Vendored: the seven skill folders under `plugins/obsidian/skills/`.

### Humanizer — <https://github.com/blader/humanizer>

- License: MIT, retained at `skills/blader/LICENSE`.
- Vendored: `skills/humanizer/`.

### Cloudflare Security Audit — <https://github.com/cloudflare/security-audit-skill>

- License: MIT, retained at `skills/cloudflare-security/LICENSE`.
- Vendored: `skills/security-audit/`.

### Cloudflare Developer Skills — <https://github.com/cloudflare/skills>

- License: Apache-2.0, retained at `skills/cloudflare/LICENSE`.
- Vendored: every skill folder under `skills/`.

### Expo Skills — <https://github.com/expo/skills>

- License: MIT, retained at `skills/expo/LICENSE`.
- Vendored: the 23 skill folders under `plugins/expo/skills/`. The folder's README and the separate `plugins/expo-experiments/` collection are not vendored.

### Ponytail — <https://github.com/DietrichGebert/ponytail>

- License: MIT, retained at `skills/ponytail/LICENSE`.
- Vendored: the seven skill folders under `skills/` (`plugin.json` and repository tooling are not copied).
