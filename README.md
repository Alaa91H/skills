# Skills

[![CI](https://github.com/Alaa91H/skills/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Alaa91H/skills/actions/workflows/ci.yml)
[![Daily sync](https://img.shields.io/badge/sync-daily%2003%3A17%20UTC-informational?logo=githubactions&logoColor=white)](https://github.com/Alaa91H/skills/blob/main/.github/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/Alaa91H/skills?sort=semver)](https://github.com/Alaa91H/skills/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A curated collection of widely used, high-quality skill packages gathered from leading open-source repositories. Every skill is vendored close to its upstream source, keeps its original license and attribution, and is refreshed by an automated daily sync. The collection also includes a first-party **My Skills** section: original skills authored by the repository owner in [`my-skills/`](my-skills/README.md), synced into `skills/alaa91h/` like any other source.

- **Daily sync workflow:** [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs every day at **03:17 UTC** and can also be started on demand from [Actions → CI](https://github.com/Alaa91H/skills/actions/workflows/ci.yml). A failed sync opens or updates a `sync-failure` issue with the run link.
- **Search UI:** a static, self-contained catalog browser is generated at [`site/index.html`](site/index.html) and published at [Alaa91H.github.io/skills](https://Alaa91H.github.io/skills/). It filters by free text, category, source, and tag, and can hide duplicate copies.
- **Catalog:** every skill is indexed in [`catalog.json`](catalog.json) with its source, folder, tags, description, duplicate status, size, and SHA-256 digest.
- **Static security audit:** [`audit.json`](audit.json) reports informational matches of common risky shell and script patterns in vendored script files.
- **Releases:** [`skills-v<version>.tar.gz`](https://github.com/Alaa91H/skills/releases/latest) archives with SHA-256 checksums, built from git tags.

## Collection

<!-- catalog:start -->
**20 sources · 1266 skills · 14,902 files · 219.6 MB** · Last upstream update: 2027-01-02

| Source | Category | Skills | License | Tags | Upstream | Synced |
| --- | --- | ---: | --- | --- | --- | --- |
| [Alaa's Skills](skills/alaa91h) | My Skills | 1 | MIT | my-skills, geis, engineering, research, arabic | [Alaa91H/skills](https://github.com/Alaa91H/skills) `4a40856` | 2027-01-02 |
| [Anthropic Skills](skills/anthropics) | Documents & Design | 18 | Apache-2.0 | documents, design, slides, spreadsheets, pdf | [anthropics/skills](https://github.com/anthropics/skills) `719bc4d` | 2026-12-28 |
| [Superpowers](skills/obra) | Software Engineering | 15 | MIT | software-engineering, planning, debugging, testing, code-review | [obra/superpowers](https://github.com/obra/superpowers) `522986d` | 2026-12-28 |
| [Matt Pocock's Skills](skills/mattpocock) | Software Engineering | 27 | MIT | software-engineering, productivity, planning, typescript | [mattpocock/skills](https://github.com/mattpocock/skills) `a4351dd` | 2026-12-28 |
| [Addy Osmani's Engineering Skills](skills/addyosmani) | Software Engineering | 26 | MIT | software-engineering, web-performance, testing, security, delivery | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `abeb209` | 2026-12-30 |
| [Emil Kowalski's Design Engineering Skills](skills/emilkowalski) | Design & Frontend | 17 | MIT | design, frontend, motion, interaction, animation | [emilkowalski/skills](https://github.com/emilkowalski/skills) `3ee2f06` | 2026-12-28 |
| [UI/UX Pro Max](skills/nextlevelbuilder) | Design & Frontend | 7 | MIT | design, ui-ux, frontend, charts, slides | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) `336a501` | 2026-12-28 |
| [Marketing Skills](skills/coreyhaines31) | Marketing & Growth | 53 | MIT | marketing, seo, copywriting, cro, analytics, pricing | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `47035bb` | 2026-12-29 |
| [Hugging Face Skills](skills/huggingface) | Data & ML | 18 | Apache-2.0 | ml, datasets, training, inference, spaces, gradio | [huggingface/skills](https://github.com/huggingface/skills) `a59341a` | 2026-12-31 |
| [Obsidian Skills](skills/obsidianmd) | Knowledge Management | 7 | MIT | obsidian, markdown, knowledge-management, cli | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) `43d0e1f` | 2026-12-28 |
| [Humanizer](skills/blader) | Writing & Communication | 1 | MIT | writing, editing, copy-editing | [blader/humanizer](https://github.com/blader/humanizer) `4440bf2` | 2026-12-31 |
| [Cloudflare Security Audit](skills/cloudflare-security) | Security | 1 | MIT | security, audit, vulnerability | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) `ff8913c` | 2026-12-28 |
| [Cloudflare Developer Skills](skills/cloudflare) | Cloud & Platform | 25 | Apache-2.0 | cloud, cloudflare, workers, storage, email, performance | [cloudflare/skills](https://github.com/cloudflare/skills) `632f781` | 2026-12-28 |
| [Expo Skills](skills/expo) | Mobile Development | 23 | MIT | mobile, react-native, expo, ios, android | [expo/skills](https://github.com/expo/skills) `759923e` | 2026-12-28 |
| [Ponytail](skills/ponytail) | Software Engineering | 7 | MIT | software-engineering, code-review, refactoring, audit | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) `c018488` | 2026-12-28 |
| [Google Skills](skills/google) | Google Cloud & Ads | 245 | Apache-2.0 | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers | [google/skills](https://github.com/google/skills) `6b178b3` | 2026-12-31 |
| [Scientific Agent Skills](skills/k-dense) | Scientific Research | 177 | MIT | science, research, bioinformatics, chemistry, data-analysis, biology, ml | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `cf1d86a` | 2026-12-28 |
| [OpenAI Plugin Skills](skills/openai) | OpenAI Ecosystem | 567 | NOASSERTION | openai, plugins, productivity, apps, security, cloud, design, data-analysis | [openai/plugins](https://github.com/openai/plugins) `e9ae26d` | 2026-12-28 |
| [Remotion Skills](skills/remotion-dev) | Media & Video | 14 | NOASSERTION | video, react, animation, media, programmatic-video | [remotion-dev/skills](https://github.com/remotion-dev/skills) `82b4a2d` | 2026-12-31 |
| [Taste Skill](skills/leonxlnx) | Design & Frontend | 17 | MIT | design, taste, frontend, illustration, image-generation, copywriting | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) `033b4aa` | 2026-12-28 |

### Coverage by category

| Category | Sources | Skills | Status |
| --- | ---: | ---: | --- |
| Cloud & Platform | 1 | 25 | Under-covered |
| Data & ML | 1 | 18 | Under-covered |
| Design & Frontend | 3 | 41 | Covered |
| Documents & Design | 1 | 18 | Under-covered |
| Google Cloud & Ads | 1 | 245 | Under-covered |
| Knowledge Management | 1 | 7 | Under-covered |
| Marketing & Growth | 1 | 53 | Under-covered |
| Media & Video | 1 | 14 | Under-covered |
| Mobile Development | 1 | 23 | Under-covered |
| My Skills | 1 | 1 | Under-covered |
| OpenAI Ecosystem | 1 | 567 | Under-covered |
| Scientific Research | 1 | 177 | Under-covered |
| Security | 1 | 1 | Under-covered |
| Software Engineering | 4 | 75 | Covered |
| Writing & Communication | 1 | 1 | Under-covered |

<details>
<summary><strong>Alaa's Skills</strong> — 1 skills · Original skills authored by the repository owner in my-skills/, starting with GEIS v4, an engineering and research operating system.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [global-engineering-intelligence-system](skills/alaa91h/global-engineering-intelligence-system/SKILL.md) | `skills/alaa91h/global-engineering-intelligence-system` | my-skills, geis, engineering, research, arabic |  |

</details>

<details>
<summary><strong>Anthropic Skills</strong> — 18 skills · Official skills for document processing, visual design, and technical authoring.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [academy-guide](skills/anthropics/academy-guide/SKILL.md) | `skills/anthropics/academy-guide` | documents, design, slides, spreadsheets, pdf |  |
| [algorithmic-art](skills/anthropics/algorithmic-art/SKILL.md) | `skills/anthropics/algorithmic-art` | documents, design, slides, spreadsheets, pdf |  |
| [brand-guidelines](skills/anthropics/brand-guidelines/SKILL.md) | `skills/anthropics/brand-guidelines` | documents, design, slides, spreadsheets, pdf |  |
| [canvas-design](skills/anthropics/canvas-design/SKILL.md) | `skills/anthropics/canvas-design` | documents, design, slides, spreadsheets, pdf |  |
| [claude-api](skills/anthropics/claude-api/SKILL.md) | `skills/anthropics/claude-api` | documents, design, slides, spreadsheets, pdf |  |
| [discernment-nudge](skills/anthropics/discernment-nudge/SKILL.md) | `skills/anthropics/discernment-nudge` | documents, design, slides, spreadsheets, pdf |  |
| [docx](skills/anthropics/docx/SKILL.md) | `skills/anthropics/docx` | documents, design, slides, spreadsheets, pdf |  |
| [frontend-design](skills/anthropics/frontend-design/SKILL.md) | `skills/anthropics/frontend-design` | documents, design, slides, spreadsheets, pdf |  |
| [internal-comms](skills/anthropics/internal-comms/SKILL.md) | `skills/anthropics/internal-comms` | documents, design, slides, spreadsheets, pdf |  |
| [mcp-builder](skills/anthropics/mcp-builder/SKILL.md) | `skills/anthropics/mcp-builder` | documents, design, slides, spreadsheets, pdf |  |
| [pdf](skills/anthropics/pdf/SKILL.md) | `skills/anthropics/pdf` | documents, design, slides, spreadsheets, pdf |  |
| [pptx](skills/anthropics/pptx/SKILL.md) | `skills/anthropics/pptx` | documents, design, slides, spreadsheets, pdf |  |
| [skill-creator](skills/anthropics/skill-creator/SKILL.md) | `skills/anthropics/skill-creator` | documents, design, slides, spreadsheets, pdf |  |
| [slack-gif-creator](skills/anthropics/slack-gif-creator/SKILL.md) | `skills/anthropics/slack-gif-creator` | documents, design, slides, spreadsheets, pdf |  |
| [theme-factory](skills/anthropics/theme-factory/SKILL.md) | `skills/anthropics/theme-factory` | documents, design, slides, spreadsheets, pdf |  |
| [web-artifacts-builder](skills/anthropics/web-artifacts-builder/SKILL.md) | `skills/anthropics/web-artifacts-builder` | documents, design, slides, spreadsheets, pdf |  |
| [webapp-testing](skills/anthropics/webapp-testing/SKILL.md) | `skills/anthropics/webapp-testing` | documents, design, slides, spreadsheets, pdf |  |
| [xlsx](skills/anthropics/xlsx/SKILL.md) | `skills/anthropics/xlsx` | documents, design, slides, spreadsheets, pdf |  |

</details>

<details>
<summary><strong>Superpowers</strong> — 15 skills · A structured software development methodology covering planning, implementation, debugging, review, and delivery.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [brainstorming](skills/obra/brainstorming/SKILL.md) | `skills/obra/brainstorming` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [diagnosing-superpowers](skills/obra/diagnosing-superpowers/SKILL.md) | `skills/obra/diagnosing-superpowers` | software-engineering, planning, debugging, testing, code-review |  |
| [dispatching-parallel-agents](skills/obra/dispatching-parallel-agents/SKILL.md) | `skills/obra/dispatching-parallel-agents` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [executing-plans](skills/obra/executing-plans/SKILL.md) | `skills/obra/executing-plans` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [finishing-a-development-branch](skills/obra/finishing-a-development-branch/SKILL.md) | `skills/obra/finishing-a-development-branch` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [receiving-code-review](skills/obra/receiving-code-review/SKILL.md) | `skills/obra/receiving-code-review` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [requesting-code-review](skills/obra/requesting-code-review/SKILL.md) | `skills/obra/requesting-code-review` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [subagent-driven-development](skills/obra/subagent-driven-development/SKILL.md) | `skills/obra/subagent-driven-development` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [systematic-debugging](skills/obra/systematic-debugging/SKILL.md) | `skills/obra/systematic-debugging` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [test-driven-development](skills/obra/test-driven-development/SKILL.md) | `skills/obra/test-driven-development` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [using-git-worktrees](skills/obra/using-git-worktrees/SKILL.md) | `skills/obra/using-git-worktrees` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [using-superpowers](skills/obra/using-superpowers/SKILL.md) | `skills/obra/using-superpowers` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [verification-before-completion](skills/obra/verification-before-completion/SKILL.md) | `skills/obra/verification-before-completion` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [writing-plans](skills/obra/writing-plans/SKILL.md) | `skills/obra/writing-plans` | software-engineering, planning, debugging, testing, code-review | preferred copy |
| [writing-skills](skills/obra/writing-skills/SKILL.md) | `skills/obra/writing-skills` | software-engineering, planning, debugging, testing, code-review | preferred copy |

</details>

<details>
<summary><strong>Matt Pocock's Skills</strong> — 27 skills · Practical engineering and productivity workflows for planning, coding, reviewing, and explaining technical work.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [ask-matt](skills/mattpocock/ask-matt/SKILL.md) | `skills/mattpocock/ask-matt` | software-engineering, productivity, planning, typescript |  |
| [code-review](skills/mattpocock/code-review/SKILL.md) | `skills/mattpocock/code-review` | software-engineering, productivity, planning, typescript | preferred copy |
| [codebase-design](skills/mattpocock/codebase-design/SKILL.md) | `skills/mattpocock/codebase-design` | software-engineering, productivity, planning, typescript |  |
| [diagnosing-bugs](skills/mattpocock/diagnosing-bugs/SKILL.md) | `skills/mattpocock/diagnosing-bugs` | software-engineering, productivity, planning, typescript |  |
| [domain-modeling](skills/mattpocock/domain-modeling/SKILL.md) | `skills/mattpocock/domain-modeling` | software-engineering, productivity, planning, typescript |  |
| [grill-me](skills/mattpocock/grill-me/SKILL.md) | `skills/mattpocock/grill-me` | software-engineering, productivity, planning, typescript |  |
| [grill-with-docs](skills/mattpocock/grill-with-docs/SKILL.md) | `skills/mattpocock/grill-with-docs` | software-engineering, productivity, planning, typescript |  |
| [grilling](skills/mattpocock/grilling/SKILL.md) | `skills/mattpocock/grilling` | software-engineering, productivity, planning, typescript |  |
| [handoff](skills/mattpocock/handoff/SKILL.md) | `skills/mattpocock/handoff` | software-engineering, productivity, planning, typescript |  |
| [implement](skills/mattpocock/implement/SKILL.md) | `skills/mattpocock/implement` | software-engineering, productivity, planning, typescript |  |
| [implement-spec](skills/mattpocock/implement-spec/SKILL.md) | `skills/mattpocock/implement-spec` | software-engineering, productivity, planning, typescript |  |
| [improve-codebase-architecture](skills/mattpocock/improve-codebase-architecture/SKILL.md) | `skills/mattpocock/improve-codebase-architecture` | software-engineering, productivity, planning, typescript |  |
| [pr](skills/mattpocock/pr/SKILL.md) | `skills/mattpocock/pr` | software-engineering, productivity, planning, typescript |  |
| [prototype](skills/mattpocock/prototype/SKILL.md) | `skills/mattpocock/prototype` | software-engineering, productivity, planning, typescript | preferred copy |
| [research](skills/mattpocock/research/SKILL.md) | `skills/mattpocock/research` | software-engineering, productivity, planning, typescript | preferred copy |
| [retro](skills/mattpocock/retro/SKILL.md) | `skills/mattpocock/retro` | software-engineering, productivity, planning, typescript |  |
| [setup-matt-pocock-skills](skills/mattpocock/setup-matt-pocock-skills/SKILL.md) | `skills/mattpocock/setup-matt-pocock-skills` | software-engineering, productivity, planning, typescript |  |
| [tdd](skills/mattpocock/tdd/SKILL.md) | `skills/mattpocock/tdd` | software-engineering, productivity, planning, typescript |  |
| [teach](skills/mattpocock/teach/SKILL.md) | `skills/mattpocock/teach` | software-engineering, productivity, planning, typescript |  |
| [to-questionnaire](skills/mattpocock/to-questionnaire/SKILL.md) | `skills/mattpocock/to-questionnaire` | software-engineering, productivity, planning, typescript |  |
| [to-spec](skills/mattpocock/to-spec/SKILL.md) | `skills/mattpocock/to-spec` | software-engineering, productivity, planning, typescript |  |
| [to-tickets](skills/mattpocock/to-tickets/SKILL.md) | `skills/mattpocock/to-tickets` | software-engineering, productivity, planning, typescript |  |
| [triage](skills/mattpocock/triage/SKILL.md) | `skills/mattpocock/triage` | software-engineering, productivity, planning, typescript |  |
| [wait-what](skills/mattpocock/wait-what/SKILL.md) | `skills/mattpocock/wait-what` | software-engineering, productivity, planning, typescript |  |
| [wayfinder](skills/mattpocock/wayfinder/SKILL.md) | `skills/mattpocock/wayfinder` | software-engineering, productivity, planning, typescript |  |
| [wizard](skills/mattpocock/wizard/SKILL.md) | `skills/mattpocock/wizard` | software-engineering, productivity, planning, typescript |  |
| [writing-for-agents](skills/mattpocock/writing-for-agents/SKILL.md) | `skills/mattpocock/writing-for-agents` | software-engineering, productivity, planning, typescript |  |

</details>

<details>
<summary><strong>Addy Osmani's Engineering Skills</strong> — 26 skills · Production-focused engineering playbooks covering planning, implementation, testing, performance, security, and delivery.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [accessibility-engineering](skills/addyosmani/skills/accessibility-engineering/SKILL.md) | `skills/addyosmani/skills/accessibility-engineering` | software-engineering, web-performance, testing, security, delivery |  |
| [api-and-interface-design](skills/addyosmani/skills/api-and-interface-design/SKILL.md) | `skills/addyosmani/skills/api-and-interface-design` | software-engineering, web-performance, testing, security, delivery |  |
| [browser-testing-with-devtools](skills/addyosmani/skills/browser-testing-with-devtools/SKILL.md) | `skills/addyosmani/skills/browser-testing-with-devtools` | software-engineering, web-performance, testing, security, delivery |  |
| [ci-cd-and-automation](skills/addyosmani/skills/ci-cd-and-automation/SKILL.md) | `skills/addyosmani/skills/ci-cd-and-automation` | software-engineering, web-performance, testing, security, delivery |  |
| [code-review-and-quality](skills/addyosmani/skills/code-review-and-quality/SKILL.md) | `skills/addyosmani/skills/code-review-and-quality` | software-engineering, web-performance, testing, security, delivery |  |
| [code-simplification](skills/addyosmani/skills/code-simplification/SKILL.md) | `skills/addyosmani/skills/code-simplification` | software-engineering, web-performance, testing, security, delivery |  |
| [constraint-driven-development](skills/addyosmani/skills/constraint-driven-development/SKILL.md) | `skills/addyosmani/skills/constraint-driven-development` | software-engineering, web-performance, testing, security, delivery |  |
| [context-engineering](skills/addyosmani/skills/context-engineering/SKILL.md) | `skills/addyosmani/skills/context-engineering` | software-engineering, web-performance, testing, security, delivery |  |
| [debugging-and-error-recovery](skills/addyosmani/skills/debugging-and-error-recovery/SKILL.md) | `skills/addyosmani/skills/debugging-and-error-recovery` | software-engineering, web-performance, testing, security, delivery |  |
| [deprecation-and-migration](skills/addyosmani/skills/deprecation-and-migration/SKILL.md) | `skills/addyosmani/skills/deprecation-and-migration` | software-engineering, web-performance, testing, security, delivery |  |
| [documentation-and-adrs](skills/addyosmani/skills/documentation-and-adrs/SKILL.md) | `skills/addyosmani/skills/documentation-and-adrs` | software-engineering, web-performance, testing, security, delivery |  |
| [doubt-driven-development](skills/addyosmani/skills/doubt-driven-development/SKILL.md) | `skills/addyosmani/skills/doubt-driven-development` | software-engineering, web-performance, testing, security, delivery |  |
| [frontend-ui-engineering](skills/addyosmani/skills/frontend-ui-engineering/SKILL.md) | `skills/addyosmani/skills/frontend-ui-engineering` | software-engineering, web-performance, testing, security, delivery |  |
| [git-workflow-and-versioning](skills/addyosmani/skills/git-workflow-and-versioning/SKILL.md) | `skills/addyosmani/skills/git-workflow-and-versioning` | software-engineering, web-performance, testing, security, delivery |  |
| [idea-refine](skills/addyosmani/skills/idea-refine/SKILL.md) | `skills/addyosmani/skills/idea-refine` | software-engineering, web-performance, testing, security, delivery |  |
| [incremental-implementation](skills/addyosmani/skills/incremental-implementation/SKILL.md) | `skills/addyosmani/skills/incremental-implementation` | software-engineering, web-performance, testing, security, delivery |  |
| [interview-me](skills/addyosmani/skills/interview-me/SKILL.md) | `skills/addyosmani/skills/interview-me` | software-engineering, web-performance, testing, security, delivery |  |
| [observability-and-instrumentation](skills/addyosmani/skills/observability-and-instrumentation/SKILL.md) | `skills/addyosmani/skills/observability-and-instrumentation` | software-engineering, web-performance, testing, security, delivery |  |
| [performance-optimization](skills/addyosmani/skills/performance-optimization/SKILL.md) | `skills/addyosmani/skills/performance-optimization` | software-engineering, web-performance, testing, security, delivery |  |
| [planning-and-task-breakdown](skills/addyosmani/skills/planning-and-task-breakdown/SKILL.md) | `skills/addyosmani/skills/planning-and-task-breakdown` | software-engineering, web-performance, testing, security, delivery |  |
| [security-and-hardening](skills/addyosmani/skills/security-and-hardening/SKILL.md) | `skills/addyosmani/skills/security-and-hardening` | software-engineering, web-performance, testing, security, delivery |  |
| [shipping-and-launch](skills/addyosmani/skills/shipping-and-launch/SKILL.md) | `skills/addyosmani/skills/shipping-and-launch` | software-engineering, web-performance, testing, security, delivery |  |
| [source-driven-development](skills/addyosmani/skills/source-driven-development/SKILL.md) | `skills/addyosmani/skills/source-driven-development` | software-engineering, web-performance, testing, security, delivery |  |
| [spec-driven-development](skills/addyosmani/skills/spec-driven-development/SKILL.md) | `skills/addyosmani/skills/spec-driven-development` | software-engineering, web-performance, testing, security, delivery |  |
| [test-driven-development](skills/addyosmani/skills/test-driven-development/SKILL.md) | `skills/addyosmani/skills/test-driven-development` | software-engineering, web-performance, testing, security, delivery | duplicate of [test-driven-development](skills/obra/test-driven-development/SKILL.md) |
| [using-agent-skills](skills/addyosmani/skills/using-agent-skills/SKILL.md) | `skills/addyosmani/skills/using-agent-skills` | software-engineering, web-performance, testing, security, delivery |  |

</details>

<details>
<summary><strong>Emil Kowalski's Design Engineering Skills</strong> — 17 skills · Interface design, motion, and interaction craft for web and mobile products.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [animate-expo](skills/emilkowalski/animate-expo/SKILL.md) | `skills/emilkowalski/animate-expo` | design, frontend, motion, interaction, animation |  |
| [animation-vocabulary](skills/emilkowalski/animation-vocabulary/SKILL.md) | `skills/emilkowalski/animation-vocabulary` | design, frontend, motion, interaction, animation |  |
| [apple-design](skills/emilkowalski/apple-design/SKILL.md) | `skills/emilkowalski/apple-design` | design, frontend, motion, interaction, animation |  |
| [ask-emil](skills/emilkowalski/ask-emil/SKILL.md) | `skills/emilkowalski/ask-emil` | design, frontend, motion, interaction, animation |  |
| [ask-sonner](skills/emilkowalski/ask-sonner/SKILL.md) | `skills/emilkowalski/ask-sonner` | design, frontend, motion, interaction, animation |  |
| [break-ui](skills/emilkowalski/break-ui/SKILL.md) | `skills/emilkowalski/break-ui` | design, frontend, motion, interaction, animation |  |
| [choreograph](skills/emilkowalski/choreograph/SKILL.md) | `skills/emilkowalski/choreograph` | design, frontend, motion, interaction, animation |  |
| [emil-design-eng](skills/emilkowalski/emil-design-eng/SKILL.md) | `skills/emilkowalski/emil-design-eng` | design, frontend, motion, interaction, animation |  |
| [fix-layout-shift](skills/emilkowalski/fix-layout-shift/SKILL.md) | `skills/emilkowalski/fix-layout-shift` | design, frontend, motion, interaction, animation |  |
| [gestures](skills/emilkowalski/gestures/SKILL.md) | `skills/emilkowalski/gestures` | design, frontend, motion, interaction, animation |  |
| [improve-animations](skills/emilkowalski/improve-animations/SKILL.md) | `skills/emilkowalski/improve-animations` | design, frontend, motion, interaction, animation |  |
| [learn-taste](skills/emilkowalski/learn-taste/SKILL.md) | `skills/emilkowalski/learn-taste` | design, frontend, motion, interaction, animation |  |
| [mobile-native](skills/emilkowalski/mobile-native/SKILL.md) | `skills/emilkowalski/mobile-native` | design, frontend, motion, interaction, animation |  |
| [pick-ui-library](skills/emilkowalski/pick-ui-library/SKILL.md) | `skills/emilkowalski/pick-ui-library` | design, frontend, motion, interaction, animation |  |
| [prototype](skills/emilkowalski/prototype/SKILL.md) | `skills/emilkowalski/prototype` | design, frontend, motion, interaction, animation | duplicate of [prototype](skills/mattpocock/prototype/SKILL.md) |
| [ui-research](skills/emilkowalski/ui-research/SKILL.md) | `skills/emilkowalski/ui-research` | design, frontend, motion, interaction, animation |  |
| [write-swift](skills/emilkowalski/write-swift/SKILL.md) | `skills/emilkowalski/write-swift` | design, frontend, motion, interaction, animation |  |

</details>

<details>
<summary><strong>UI/UX Pro Max</strong> — 7 skills · Design intelligence for polished interfaces across web, mobile, and slides, backed by searchable style and component datasets.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [banner-design](skills/nextlevelbuilder/banner-design/SKILL.md) | `skills/nextlevelbuilder/banner-design` | design, ui-ux, frontend, charts, slides |  |
| [brand](skills/nextlevelbuilder/brand/SKILL.md) | `skills/nextlevelbuilder/brand` | design, ui-ux, frontend, charts, slides |  |
| [design](skills/nextlevelbuilder/design/SKILL.md) | `skills/nextlevelbuilder/design` | design, ui-ux, frontend, charts, slides |  |
| [design-system](skills/nextlevelbuilder/design-system/SKILL.md) | `skills/nextlevelbuilder/design-system` | design, ui-ux, frontend, charts, slides |  |
| [slides](skills/nextlevelbuilder/slides/SKILL.md) | `skills/nextlevelbuilder/slides` | design, ui-ux, frontend, charts, slides |  |
| [ui-styling](skills/nextlevelbuilder/ui-styling/SKILL.md) | `skills/nextlevelbuilder/ui-styling` | design, ui-ux, frontend, charts, slides |  |
| [ui-ux-pro-max](skills/nextlevelbuilder/ui-ux-pro-max/SKILL.md) | `skills/nextlevelbuilder/ui-ux-pro-max` | design, ui-ux, frontend, charts, slides |  |

</details>

<details>
<summary><strong>Marketing Skills</strong> — 53 skills · Go-to-market playbooks for positioning, copywriting, SEO, conversion, analytics, pricing, and growth.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [ab-testing](skills/coreyhaines31/skills/ab-testing/SKILL.md) | `skills/coreyhaines31/skills/ab-testing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [ad-creative](skills/coreyhaines31/skills/ad-creative/SKILL.md) | `skills/coreyhaines31/skills/ad-creative` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [ads](skills/coreyhaines31/skills/ads/SKILL.md) | `skills/coreyhaines31/skills/ads` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [ai-seo](skills/coreyhaines31/skills/ai-seo/SKILL.md) | `skills/coreyhaines31/skills/ai-seo` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [analytics](skills/coreyhaines31/skills/analytics/SKILL.md) | `skills/coreyhaines31/skills/analytics` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [aso](skills/coreyhaines31/skills/aso/SKILL.md) | `skills/coreyhaines31/skills/aso` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [attribution](skills/coreyhaines31/skills/attribution/SKILL.md) | `skills/coreyhaines31/skills/attribution` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [churn-prevention](skills/coreyhaines31/skills/churn-prevention/SKILL.md) | `skills/coreyhaines31/skills/churn-prevention` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [co-marketing](skills/coreyhaines31/skills/co-marketing/SKILL.md) | `skills/coreyhaines31/skills/co-marketing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [cold-email](skills/coreyhaines31/skills/cold-email/SKILL.md) | `skills/coreyhaines31/skills/cold-email` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [community-marketing](skills/coreyhaines31/skills/community-marketing/SKILL.md) | `skills/coreyhaines31/skills/community-marketing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [competitor-profiling](skills/coreyhaines31/skills/competitor-profiling/SKILL.md) | `skills/coreyhaines31/skills/competitor-profiling` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [competitors](skills/coreyhaines31/skills/competitors/SKILL.md) | `skills/coreyhaines31/skills/competitors` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [content-strategy](skills/coreyhaines31/skills/content-strategy/SKILL.md) | `skills/coreyhaines31/skills/content-strategy` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [conversion-tracking](skills/coreyhaines31/skills/conversion-tracking/SKILL.md) | `skills/coreyhaines31/skills/conversion-tracking` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [copy-editing](skills/coreyhaines31/skills/copy-editing/SKILL.md) | `skills/coreyhaines31/skills/copy-editing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [copywriting](skills/coreyhaines31/skills/copywriting/SKILL.md) | `skills/coreyhaines31/skills/copywriting` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [cro](skills/coreyhaines31/skills/cro/SKILL.md) | `skills/coreyhaines31/skills/cro` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [customer-research](skills/coreyhaines31/skills/customer-research/SKILL.md) | `skills/coreyhaines31/skills/customer-research` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [directory-submissions](skills/coreyhaines31/skills/directory-submissions/SKILL.md) | `skills/coreyhaines31/skills/directory-submissions` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [emails](skills/coreyhaines31/skills/emails/SKILL.md) | `skills/coreyhaines31/skills/emails` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [events](skills/coreyhaines31/skills/events/SKILL.md) | `skills/coreyhaines31/skills/events` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [free-tools](skills/coreyhaines31/skills/free-tools/SKILL.md) | `skills/coreyhaines31/skills/free-tools` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [image](skills/coreyhaines31/skills/image/SKILL.md) | `skills/coreyhaines31/skills/image` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [influencer-marketing](skills/coreyhaines31/skills/influencer-marketing/SKILL.md) | `skills/coreyhaines31/skills/influencer-marketing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [launch](skills/coreyhaines31/skills/launch/SKILL.md) | `skills/coreyhaines31/skills/launch` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [lead-magnets](skills/coreyhaines31/skills/lead-magnets/SKILL.md) | `skills/coreyhaines31/skills/lead-magnets` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [link-building](skills/coreyhaines31/skills/link-building/SKILL.md) | `skills/coreyhaines31/skills/link-building` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [marketing-council](skills/coreyhaines31/skills/marketing-council/SKILL.md) | `skills/coreyhaines31/skills/marketing-council` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [marketing-ideas](skills/coreyhaines31/skills/marketing-ideas/SKILL.md) | `skills/coreyhaines31/skills/marketing-ideas` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [marketing-loops](skills/coreyhaines31/skills/marketing-loops/SKILL.md) | `skills/coreyhaines31/skills/marketing-loops` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [marketing-plan](skills/coreyhaines31/skills/marketing-plan/SKILL.md) | `skills/coreyhaines31/skills/marketing-plan` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [marketing-psychology](skills/coreyhaines31/skills/marketing-psychology/SKILL.md) | `skills/coreyhaines31/skills/marketing-psychology` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [offers](skills/coreyhaines31/skills/offers/SKILL.md) | `skills/coreyhaines31/skills/offers` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [onboarding](skills/coreyhaines31/skills/onboarding/SKILL.md) | `skills/coreyhaines31/skills/onboarding` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [paywalls](skills/coreyhaines31/skills/paywalls/SKILL.md) | `skills/coreyhaines31/skills/paywalls` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [popups](skills/coreyhaines31/skills/popups/SKILL.md) | `skills/coreyhaines31/skills/popups` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [pricing](skills/coreyhaines31/skills/pricing/SKILL.md) | `skills/coreyhaines31/skills/pricing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [product-marketing](skills/coreyhaines31/skills/product-marketing/SKILL.md) | `skills/coreyhaines31/skills/product-marketing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [programmatic-seo](skills/coreyhaines31/skills/programmatic-seo/SKILL.md) | `skills/coreyhaines31/skills/programmatic-seo` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [prospecting](skills/coreyhaines31/skills/prospecting/SKILL.md) | `skills/coreyhaines31/skills/prospecting` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [public-relations](skills/coreyhaines31/skills/public-relations/SKILL.md) | `skills/coreyhaines31/skills/public-relations` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [referrals](skills/coreyhaines31/skills/referrals/SKILL.md) | `skills/coreyhaines31/skills/referrals` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [reverse-engineer-marketing](skills/coreyhaines31/skills/reverse-engineer-marketing/SKILL.md) | `skills/coreyhaines31/skills/reverse-engineer-marketing` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [revops](skills/coreyhaines31/skills/revops/SKILL.md) | `skills/coreyhaines31/skills/revops` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [sales-enablement](skills/coreyhaines31/skills/sales-enablement/SKILL.md) | `skills/coreyhaines31/skills/sales-enablement` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [schema](skills/coreyhaines31/skills/schema/SKILL.md) | `skills/coreyhaines31/skills/schema` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [seo-audit](skills/coreyhaines31/skills/seo-audit/SKILL.md) | `skills/coreyhaines31/skills/seo-audit` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [signup](skills/coreyhaines31/skills/signup/SKILL.md) | `skills/coreyhaines31/skills/signup` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [site-architecture](skills/coreyhaines31/skills/site-architecture/SKILL.md) | `skills/coreyhaines31/skills/site-architecture` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [sms](skills/coreyhaines31/skills/sms/SKILL.md) | `skills/coreyhaines31/skills/sms` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [social](skills/coreyhaines31/skills/social/SKILL.md) | `skills/coreyhaines31/skills/social` | marketing, seo, copywriting, cro, analytics, pricing |  |
| [video](skills/coreyhaines31/skills/video/SKILL.md) | `skills/coreyhaines31/skills/video` | marketing, seo, copywriting, cro, analytics, pricing |  |

</details>

<details>
<summary><strong>Hugging Face Skills</strong> — 18 skills · Workflows for the Hugging Face ecosystem: datasets, training, Spaces, Gradio, and cloud deployments.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [hf-cli](skills/huggingface/hf-cli/SKILL.md) | `skills/huggingface/hf-cli` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-cloud-aws-context-discovery](skills/huggingface/hf-cloud-aws-context-discovery/SKILL.md) | `skills/huggingface/hf-cloud-aws-context-discovery` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-cloud-python-env-setup](skills/huggingface/hf-cloud-python-env-setup/SKILL.md) | `skills/huggingface/hf-cloud-python-env-setup` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-cloud-sagemaker-deployment-planner](skills/huggingface/hf-cloud-sagemaker-deployment-planner/SKILL.md) | `skills/huggingface/hf-cloud-sagemaker-deployment-planner` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-cloud-sagemaker-iam-preflight](skills/huggingface/hf-cloud-sagemaker-iam-preflight/SKILL.md) | `skills/huggingface/hf-cloud-sagemaker-iam-preflight` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-cloud-sagemaker-production-defaults](skills/huggingface/hf-cloud-sagemaker-production-defaults/SKILL.md) | `skills/huggingface/hf-cloud-sagemaker-production-defaults` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-cloud-serving-image-selection](skills/huggingface/hf-cloud-serving-image-selection/SKILL.md) | `skills/huggingface/hf-cloud-serving-image-selection` | ml, datasets, training, inference, spaces, gradio |  |
| [hf-mem](skills/huggingface/hf-mem/SKILL.md) | `skills/huggingface/hf-mem` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-datasets](skills/huggingface/huggingface-datasets/SKILL.md) | `skills/huggingface/huggingface-datasets` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-gradio](skills/huggingface/huggingface-gradio/SKILL.md) | `skills/huggingface/huggingface-gradio` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-papers](skills/huggingface/huggingface-papers/SKILL.md) | `skills/huggingface/huggingface-papers` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-spaces](skills/huggingface/huggingface-spaces/SKILL.md) | `skills/huggingface/huggingface-spaces` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-trackio](skills/huggingface/huggingface-trackio/SKILL.md) | `skills/huggingface/huggingface-trackio` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-vision-trainer](skills/huggingface/huggingface-vision-trainer/SKILL.md) | `skills/huggingface/huggingface-vision-trainer` | ml, datasets, training, inference, spaces, gradio |  |
| [huggingface-zerogpu](skills/huggingface/huggingface-zerogpu/SKILL.md) | `skills/huggingface/huggingface-zerogpu` | ml, datasets, training, inference, spaces, gradio |  |
| [train-sentence-transformers](skills/huggingface/train-sentence-transformers/SKILL.md) | `skills/huggingface/train-sentence-transformers` | ml, datasets, training, inference, spaces, gradio |  |
| [transformers-js](skills/huggingface/transformers-js/SKILL.md) | `skills/huggingface/transformers-js` | ml, datasets, training, inference, spaces, gradio |  |
| [trl-training](skills/huggingface/trl-training/SKILL.md) | `skills/huggingface/trl-training` | ml, datasets, training, inference, spaces, gradio |  |

</details>

<details>
<summary><strong>Obsidian Skills</strong> — 7 skills · Authoring and automation for Obsidian vaults, Markdown extensions, Bases, JSON Canvas, and CLI workflows.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [defuddle](skills/obsidianmd/defuddle/SKILL.md) | `skills/obsidianmd/defuddle` | obsidian, markdown, knowledge-management, cli |  |
| [json-canvas](skills/obsidianmd/json-canvas/SKILL.md) | `skills/obsidianmd/json-canvas` | obsidian, markdown, knowledge-management, cli |  |
| [knap](skills/obsidianmd/knap/SKILL.md) | `skills/obsidianmd/knap` | obsidian, markdown, knowledge-management, cli |  |
| [obsidian-bases](skills/obsidianmd/obsidian-bases/SKILL.md) | `skills/obsidianmd/obsidian-bases` | obsidian, markdown, knowledge-management, cli |  |
| [obsidian-cli](skills/obsidianmd/obsidian-cli/SKILL.md) | `skills/obsidianmd/obsidian-cli` | obsidian, markdown, knowledge-management, cli |  |
| [obsidian-headless](skills/obsidianmd/obsidian-headless/SKILL.md) | `skills/obsidianmd/obsidian-headless` | obsidian, markdown, knowledge-management, cli |  |
| [obsidian-markdown](skills/obsidianmd/obsidian-markdown/SKILL.md) | `skills/obsidianmd/obsidian-markdown` | obsidian, markdown, knowledge-management, cli |  |

</details>

<details>
<summary><strong>Humanizer</strong> — 1 skills · Editing checklist that removes formulaic patterns and restores a natural, varied writing voice.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [humanizer](skills/blader/humanizer/SKILL.md) | `skills/blader/humanizer` | writing, editing, copy-editing |  |

</details>

<details>
<summary><strong>Cloudflare Security Audit</strong> — 1 skills · Multi-phase security audit methodology with independently verified, machine-readable findings.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [security-audit](skills/cloudflare-security/security-audit/SKILL.md) | `skills/cloudflare-security/security-audit` | security, audit, vulnerability |  |

</details>

<details>
<summary><strong>Cloudflare Developer Skills</strong> — 25 skills · Build, deploy, and operate on Cloudflare: Workers, Durable Objects, storage, email, and performance tooling.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [agents-sdk](skills/cloudflare/agents-sdk/SKILL.md) | `skills/cloudflare/agents-sdk` | cloud, cloudflare, workers, storage, email, performance | preferred copy |
| [artifacts](skills/cloudflare/artifacts/SKILL.md) | `skills/cloudflare/artifacts` | cloud, cloudflare, workers, storage, email, performance |  |
| [basin](skills/cloudflare/basin/SKILL.md) | `skills/cloudflare/basin` | cloud, cloudflare, workers, storage, email, performance |  |
| [cf-cli](skills/cloudflare/cf-cli/SKILL.md) | `skills/cloudflare/cf-cli` | cloud, cloudflare, workers, storage, email, performance |  |
| [cloudflare](skills/cloudflare/cloudflare/SKILL.md) | `skills/cloudflare/cloudflare` | cloud, cloudflare, workers, storage, email, performance | preferred copy |
| [cloudflare-app-bootstrap](skills/cloudflare/cloudflare-app-bootstrap/SKILL.md) | `skills/cloudflare/cloudflare-app-bootstrap` | cloud, cloudflare, workers, storage, email, performance |  |
| [cloudflare-email-service](skills/cloudflare/cloudflare-email-service/SKILL.md) | `skills/cloudflare/cloudflare-email-service` | cloud, cloudflare, workers, storage, email, performance |  |
| [cloudflare-one](skills/cloudflare/cloudflare-one/SKILL.md) | `skills/cloudflare/cloudflare-one` | cloud, cloudflare, workers, storage, email, performance |  |
| [cloudflare-one-migrations](skills/cloudflare/cloudflare-one-migrations/SKILL.md) | `skills/cloudflare/cloudflare-one-migrations` | cloud, cloudflare, workers, storage, email, performance |  |
| [durable-objects](skills/cloudflare/durable-objects/SKILL.md) | `skills/cloudflare/durable-objects` | cloud, cloudflare, workers, storage, email, performance | preferred copy |
| [flagship](skills/cloudflare/flagship/SKILL.md) | `skills/cloudflare/flagship` | cloud, cloudflare, workers, storage, email, performance |  |
| [frameworks-on-cloudflare](skills/cloudflare/frameworks-on-cloudflare/SKILL.md) | `skills/cloudflare/frameworks-on-cloudflare` | cloud, cloudflare, workers, storage, email, performance |  |
| [gateway-workers](skills/cloudflare/gateway-workers/SKILL.md) | `skills/cloudflare/gateway-workers` | cloud, cloudflare, workers, storage, email, performance |  |
| [k2](skills/cloudflare/k2/SKILL.md) | `skills/cloudflare/k2` | cloud, cloudflare, workers, storage, email, performance |  |
| [nextjs-on-cloudflare](skills/cloudflare/nextjs-on-cloudflare/SKILL.md) | `skills/cloudflare/nextjs-on-cloudflare` | cloud, cloudflare, workers, storage, email, performance |  |
| [programmable-flow-protection](skills/cloudflare/programmable-flow-protection/SKILL.md) | `skills/cloudflare/programmable-flow-protection` | cloud, cloudflare, workers, storage, email, performance |  |
| [sandbox-migrate-to-next](skills/cloudflare/sandbox-migrate-to-next/SKILL.md) | `skills/cloudflare/sandbox-migrate-to-next` | cloud, cloudflare, workers, storage, email, performance |  |
| [sandbox-next](skills/cloudflare/sandbox-next/SKILL.md) | `skills/cloudflare/sandbox-next` | cloud, cloudflare, workers, storage, email, performance |  |
| [sandbox-stable](skills/cloudflare/sandbox-stable/SKILL.md) | `skills/cloudflare/sandbox-stable` | cloud, cloudflare, workers, storage, email, performance |  |
| [turnstile-spin](skills/cloudflare/turnstile-spin/SKILL.md) | `skills/cloudflare/turnstile-spin` | cloud, cloudflare, workers, storage, email, performance |  |
| [web-perf](skills/cloudflare/web-perf/SKILL.md) | `skills/cloudflare/web-perf` | cloud, cloudflare, workers, storage, email, performance | preferred copy |
| [workers-best-practices](skills/cloudflare/workers-best-practices/SKILL.md) | `skills/cloudflare/workers-best-practices` | cloud, cloudflare, workers, storage, email, performance | preferred copy |
| [workers-development](skills/cloudflare/workers-development/SKILL.md) | `skills/cloudflare/workers-development` | cloud, cloudflare, workers, storage, email, performance |  |
| [workers-profiling](skills/cloudflare/workers-profiling/SKILL.md) | `skills/cloudflare/workers-profiling` | cloud, cloudflare, workers, storage, email, performance |  |
| [wrangler](skills/cloudflare/wrangler/SKILL.md) | `skills/cloudflare/wrangler` | cloud, cloudflare, workers, storage, email, performance | preferred copy |

</details>

<details>
<summary><strong>Expo Skills</strong> — 23 skills · React Native and Expo workflows: routing, UI, animations, native modules, builds, updates, and store delivery.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [eas-app-stores](skills/expo/eas-app-stores/SKILL.md) | `skills/expo/eas-app-stores` | mobile, react-native, expo, ios, android |  |
| [eas-hosting](skills/expo/eas-hosting/SKILL.md) | `skills/expo/eas-hosting` | mobile, react-native, expo, ios, android |  |
| [eas-observe](skills/expo/eas-observe/SKILL.md) | `skills/expo/eas-observe` | mobile, react-native, expo, ios, android |  |
| [eas-simulator](skills/expo/eas-simulator/SKILL.md) | `skills/expo/eas-simulator` | mobile, react-native, expo, ios, android |  |
| [eas-update](skills/expo/eas-update/SKILL.md) | `skills/expo/eas-update` | mobile, react-native, expo, ios, android |  |
| [eas-update-insights](skills/expo/eas-update-insights/SKILL.md) | `skills/expo/eas-update-insights` | mobile, react-native, expo, ios, android |  |
| [eas-workflows](skills/expo/eas-workflows/SKILL.md) | `skills/expo/eas-workflows` | mobile, react-native, expo, ios, android |  |
| [expo-animation](skills/expo/expo-animation/SKILL.md) | `skills/expo/expo-animation` | mobile, react-native, expo, ios, android |  |
| [expo-app-clip](skills/expo/expo-app-clip/SKILL.md) | `skills/expo/expo-app-clip` | mobile, react-native, expo, ios, android |  |
| [expo-brownfield](skills/expo/expo-brownfield/SKILL.md) | `skills/expo/expo-brownfield` | mobile, react-native, expo, ios, android |  |
| [expo-data-fetching](skills/expo/expo-data-fetching/SKILL.md) | `skills/expo/expo-data-fetching` | mobile, react-native, expo, ios, android |  |
| [expo-design-system](skills/expo/expo-design-system/SKILL.md) | `skills/expo/expo-design-system` | mobile, react-native, expo, ios, android |  |
| [expo-dev-client](skills/expo/expo-dev-client/SKILL.md) | `skills/expo/expo-dev-client` | mobile, react-native, expo, ios, android | preferred copy |
| [expo-dom](skills/expo/expo-dom/SKILL.md) | `skills/expo/expo-dom` | mobile, react-native, expo, ios, android |  |
| [expo-examples](skills/expo/expo-examples/SKILL.md) | `skills/expo/expo-examples` | mobile, react-native, expo, ios, android |  |
| [expo-module](skills/expo/expo-module/SKILL.md) | `skills/expo/expo-module` | mobile, react-native, expo, ios, android | preferred copy |
| [expo-native-ui](skills/expo/expo-native-ui/SKILL.md) | `skills/expo/expo-native-ui` | mobile, react-native, expo, ios, android |  |
| [expo-overview](skills/expo/expo-overview/SKILL.md) | `skills/expo/expo-overview` | mobile, react-native, expo, ios, android |  |
| [expo-project-structure](skills/expo/expo-project-structure/SKILL.md) | `skills/expo/expo-project-structure` | mobile, react-native, expo, ios, android |  |
| [expo-router](skills/expo/expo-router/SKILL.md) | `skills/expo/expo-router` | mobile, react-native, expo, ios, android |  |
| [expo-ui](skills/expo/expo-ui/SKILL.md) | `skills/expo/expo-ui` | mobile, react-native, expo, ios, android |  |
| [expo-upgrade](skills/expo/expo-upgrade/SKILL.md) | `skills/expo/expo-upgrade` | mobile, react-native, expo, ios, android |  |
| [expo-web-to-native](skills/expo/expo-web-to-native/SKILL.md) | `skills/expo/expo-web-to-native` | mobile, react-native, expo, ios, android |  |

</details>

<details>
<summary><strong>Ponytail</strong> — 7 skills · A lean-engineering lens for reviews and audits: the smallest sufficient change, less bloat, and explicit trade-offs.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [ponytail](skills/ponytail/ponytail/SKILL.md) | `skills/ponytail/ponytail` | software-engineering, code-review, refactoring, audit |  |
| [ponytail-audit](skills/ponytail/ponytail-audit/SKILL.md) | `skills/ponytail/ponytail-audit` | software-engineering, code-review, refactoring, audit |  |
| [ponytail-debt](skills/ponytail/ponytail-debt/SKILL.md) | `skills/ponytail/ponytail-debt` | software-engineering, code-review, refactoring, audit |  |
| [ponytail-gain](skills/ponytail/ponytail-gain/SKILL.md) | `skills/ponytail/ponytail-gain` | software-engineering, code-review, refactoring, audit |  |
| [ponytail-help](skills/ponytail/ponytail-help/SKILL.md) | `skills/ponytail/ponytail-help` | software-engineering, code-review, refactoring, audit |  |
| [ponytail-review](skills/ponytail/ponytail-review/SKILL.md) | `skills/ponytail/ponytail-review` | software-engineering, code-review, refactoring, audit |  |
| [ponytail-task-to-pr](skills/ponytail/ponytail-task-to-pr/SKILL.md) | `skills/ponytail/ponytail-task-to-pr` | software-engineering, code-review, refactoring, audit |  |

</details>

<details>
<summary><strong>Google Skills</strong> — 245 skills · Google skills for Google Cloud, Google Ads, Analytics, and developer workflows.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [data-manager-api-audience-ingestion](skills/google/ads/data-manager-api-audience-ingestion/SKILL.md) | `skills/google/ads/data-manager-api-audience-ingestion` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [data-manager-api-event-ingestion](skills/google/ads/data-manager-api-event-ingestion/SKILL.md) | `skills/google/ads/data-manager-api-event-ingestion` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [data-manager-api-setup](skills/google/ads/data-manager-api-setup/SKILL.md) | `skills/google/ads/data-manager-api-setup` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [data-manager-api-troubleshooting](skills/google/ads/data-manager-api-troubleshooting/SKILL.md) | `skills/google/ads/data-manager-api-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-ads-api-account-diagnostics](skills/google/ads/google-ads-api-account-diagnostics/SKILL.md) | `skills/google/ads/google-ads-api-account-diagnostics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-ads-api-mcp-setup](skills/google/ads/google-ads-api-mcp-setup/SKILL.md) | `skills/google/ads/google-ads-api-mcp-setup` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-ads-api-quickstart](skills/google/ads/google-ads-api-quickstart/SKILL.md) | `skills/google/ads/google-ads-api-quickstart` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-ads-ios-app-promotion-developer](skills/google/ads/google-ads-ios-app-promotion-developer/SKILL.md) | `skills/google/ads/google-ads-ios-app-promotion-developer` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-mobile-ads-android-migrate-to-next-gen](skills/google/ads/google-mobile-ads-android-migrate-to-next-gen/SKILL.md) | `skills/google/ads/google-mobile-ads-android-migrate-to-next-gen` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-mobile-ads-banner](skills/google/ads/google-mobile-ads-banner/SKILL.md) | `skills/google/ads/google-mobile-ads-banner` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-mobile-ads-get-started](skills/google/ads/google-mobile-ads-get-started/SKILL.md) | `skills/google/ads/google-mobile-ads-get-started` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-mobile-ads-interstitial](skills/google/ads/google-mobile-ads-interstitial/SKILL.md) | `skills/google/ads/google-mobile-ads-interstitial` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-mobile-ads-rewarded](skills/google/ads/google-mobile-ads-rewarded/SKILL.md) | `skills/google/ads/google-mobile-ads-rewarded` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-mobile-ads-validate](skills/google/ads/google-mobile-ads-validate/SKILL.md) | `skills/google/ads/google-mobile-ads-validate` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-publisher-tag-migrate-to-setconfig](skills/google/ads/google-publisher-tag-migrate-to-setconfig/SKILL.md) | `skills/google/ads/google-publisher-tag-migrate-to-setconfig` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [ima-dai-sdk](skills/google/ads/ima-dai-sdk/SKILL.md) | `skills/google/ads/ima-dai-sdk` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [ima-sdk-client-side](skills/google/ads/ima-sdk-client-side/SKILL.md) | `skills/google/ads/ima-sdk-client-side` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, ads |  |
| [google-analytics-admin-api-basics](skills/google/analytics/google-analytics-admin-api-basics/SKILL.md) | `skills/google/analytics/google-analytics-admin-api-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-analytics-data-api-basics](skills/google/analytics/google-analytics-data-api-basics/SKILL.md) | `skills/google/analytics/google-analytics-data-api-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-access-audit](skills/google/cloud/agent-platform-access-audit/SKILL.md) | `skills/google/cloud/agent-platform-access-audit` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-agent-registry](skills/google/cloud/agent-platform-agent-registry/SKILL.md) | `skills/google/cloud/agent-platform-agent-registry` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-alert-configuration](skills/google/cloud/agent-platform-alert-configuration/SKILL.md) | `skills/google/cloud/agent-platform-alert-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-architecture](skills/google/cloud/agent-platform-architecture/SKILL.md) | `skills/google/cloud/agent-platform-architecture` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-autorater-customization](skills/google/cloud/agent-platform-autorater-customization/SKILL.md) | `skills/google/cloud/agent-platform-autorater-customization` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-deploy](skills/google/cloud/agent-platform-deploy/SKILL.md) | `skills/google/cloud/agent-platform-deploy` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-endpoint-management](skills/google/cloud/agent-platform-endpoint-management/SKILL.md) | `skills/google/cloud/agent-platform-endpoint-management` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-eval-flywheel](skills/google/cloud/agent-platform-eval-flywheel/SKILL.md) | `skills/google/cloud/agent-platform-eval-flywheel` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-inference](skills/google/cloud/agent-platform-inference/SKILL.md) | `skills/google/cloud/agent-platform-inference` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-migrate-from-ai-studio](skills/google/cloud/agent-platform-migrate-from-ai-studio/SKILL.md) | `skills/google/cloud/agent-platform-migrate-from-ai-studio` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-model-registry](skills/google/cloud/agent-platform-model-registry/SKILL.md) | `skills/google/cloud/agent-platform-model-registry` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-prompt-management](skills/google/cloud/agent-platform-prompt-management/SKILL.md) | `skills/google/cloud/agent-platform-prompt-management` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-rag-engine-management](skills/google/cloud/agent-platform-rag-engine-management/SKILL.md) | `skills/google/cloud/agent-platform-rag-engine-management` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-semantic-governance](skills/google/cloud/agent-platform-semantic-governance/SKILL.md) | `skills/google/cloud/agent-platform-semantic-governance` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-skill-registry](skills/google/cloud/agent-platform-skill-registry/SKILL.md) | `skills/google/cloud/agent-platform-skill-registry` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-troubleshooting](skills/google/cloud/agent-platform-troubleshooting/SKILL.md) | `skills/google/cloud/agent-platform-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-tuning](skills/google/cloud/agent-platform-tuning/SKILL.md) | `skills/google/cloud/agent-platform-tuning` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [agent-platform-tuning-management](skills/google/cloud/agent-platform-tuning-management/SKILL.md) | `skills/google/cloud/agent-platform-tuning-management` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [alloydb-basics](skills/google/cloud/alloydb-basics/SKILL.md) | `skills/google/cloud/alloydb-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [api-gateway-backend-security-and-rate-limiting](skills/google/cloud/api-gateway-backend-security-and-rate-limiting/SKILL.md) | `skills/google/cloud/api-gateway-backend-security-and-rate-limiting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [api-gateway-mcp-server](skills/google/cloud/api-gateway-mcp-server/SKILL.md) | `skills/google/cloud/api-gateway-mcp-server` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [api-gateway-openapi-spec-authoring](skills/google/cloud/api-gateway-openapi-spec-authoring/SKILL.md) | `skills/google/cloud/api-gateway-openapi-spec-authoring` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [api-gateway-troubleshooting](skills/google/cloud/api-gateway-troubleshooting/SKILL.md) | `skills/google/cloud/api-gateway-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [apigee-agent-gateway-governance](skills/google/cloud/apigee-agent-gateway-governance/SKILL.md) | `skills/google/cloud/apigee-agent-gateway-governance` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [application-design-center-design-deploy](skills/google/cloud/application-design-center-design-deploy/SKILL.md) | `skills/google/cloud/application-design-center-design-deploy` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [application-integration-authoring](skills/google/cloud/application-integration-authoring/SKILL.md) | `skills/google/cloud/application-integration-authoring` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [application-integration-basics](skills/google/cloud/application-integration-basics/SKILL.md) | `skills/google/cloud/application-integration-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [application-integration-troubleshooting](skills/google/cloud/application-integration-troubleshooting/SKILL.md) | `skills/google/cloud/application-integration-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [artifact-registry-troubleshooting](skills/google/cloud/artifact-registry-troubleshooting/SKILL.md) | `skills/google/cloud/artifact-registry-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [assured-workloads-basics](skills/google/cloud/assured-workloads-basics/SKILL.md) | `skills/google/cloud/assured-workloads-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [assuredworkloads-environment-assessor](skills/google/cloud/assuredworkloads-environment-assessor/SKILL.md) | `skills/google/cloud/assuredworkloads-environment-assessor` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [assuredworkloads-frameworks-author](skills/google/cloud/assuredworkloads-frameworks-author/SKILL.md) | `skills/google/cloud/assuredworkloads-frameworks-author` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [assuredworkloads-frameworks-navigator](skills/google/cloud/assuredworkloads-frameworks-navigator/SKILL.md) | `skills/google/cloud/assuredworkloads-frameworks-navigator` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [assuredworkloads-violation-assessor](skills/google/cloud/assuredworkloads-violation-assessor/SKILL.md) | `skills/google/cloud/assuredworkloads-violation-assessor` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [assuredworkloads-violation-remediation](skills/google/cloud/assuredworkloads-violation-remediation/SKILL.md) | `skills/google/cloud/assuredworkloads-violation-remediation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-ai-ml](skills/google/cloud/bigquery-ai-ml/SKILL.md) | `skills/google/cloud/bigquery-ai-ml` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-basics](skills/google/cloud/bigquery-basics/SKILL.md) | `skills/google/cloud/bigquery-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-bigframes](skills/google/cloud/bigquery-bigframes/SKILL.md) | `skills/google/cloud/bigquery-bigframes` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-migration-data-exporter](skills/google/cloud/bigquery-migration-data-exporter/SKILL.md) | `skills/google/cloud/bigquery-migration-data-exporter` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-migration-data-loader](skills/google/cloud/bigquery-migration-data-loader/SKILL.md) | `skills/google/cloud/bigquery-migration-data-loader` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-migration-metadata-extractor](skills/google/cloud/bigquery-migration-metadata-extractor/SKILL.md) | `skills/google/cloud/bigquery-migration-metadata-extractor` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-migration-sql-translator](skills/google/cloud/bigquery-migration-sql-translator/SKILL.md) | `skills/google/cloud/bigquery-migration-sql-translator` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-migration-validator](skills/google/cloud/bigquery-migration-validator/SKILL.md) | `skills/google/cloud/bigquery-migration-validator` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-observability](skills/google/cloud/bigquery-observability/SKILL.md) | `skills/google/cloud/bigquery-observability` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-optimization](skills/google/cloud/bigquery-optimization/SKILL.md) | `skills/google/cloud/bigquery-optimization` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-search](skills/google/cloud/bigquery-search/SKILL.md) | `skills/google/cloud/bigquery-search` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-troubleshooting](skills/google/cloud/bigquery-troubleshooting/SKILL.md) | `skills/google/cloud/bigquery-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigquery-udfs](skills/google/cloud/bigquery-udfs/SKILL.md) | `skills/google/cloud/bigquery-udfs` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [bigtable-basics](skills/google/cloud/bigtable-basics/SKILL.md) | `skills/google/cloud/bigtable-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-armor-crs-rule-upgrader](skills/google/cloud/cloud-armor-crs-rule-upgrader/SKILL.md) | `skills/google/cloud/cloud-armor-crs-rule-upgrader` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-build-basics](skills/google/cloud/cloud-build-basics/SKILL.md) | `skills/google/cloud/cloud-build-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-databases-onboarding](skills/google/cloud/cloud-databases-onboarding/SKILL.md) | `skills/google/cloud/cloud-databases-onboarding` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-logging-configuration-basics](skills/google/cloud/cloud-logging-configuration-basics/SKILL.md) | `skills/google/cloud/cloud-logging-configuration-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-logging-cross-project-configuration](skills/google/cloud/cloud-logging-cross-project-configuration/SKILL.md) | `skills/google/cloud/cloud-logging-cross-project-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-logging-finops](skills/google/cloud/cloud-logging-finops/SKILL.md) | `skills/google/cloud/cloud-logging-finops` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-logging-query-generation](skills/google/cloud/cloud-logging-query-generation/SKILL.md) | `skills/google/cloud/cloud-logging-query-generation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-alert-configuration](skills/google/cloud/cloud-monitoring-alert-configuration/SKILL.md) | `skills/google/cloud/cloud-monitoring-alert-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-chart-generation](skills/google/cloud/cloud-monitoring-chart-generation/SKILL.md) | `skills/google/cloud/cloud-monitoring-chart-generation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-list-time-series-request](skills/google/cloud/cloud-monitoring-list-time-series-request/SKILL.md) | `skills/google/cloud/cloud-monitoring-list-time-series-request` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-metric-anomaly](skills/google/cloud/cloud-monitoring-metric-anomaly/SKILL.md) | `skills/google/cloud/cloud-monitoring-metric-anomaly` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-metric-selection](skills/google/cloud/cloud-monitoring-metric-selection/SKILL.md) | `skills/google/cloud/cloud-monitoring-metric-selection` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-notification-channels-configuration](skills/google/cloud/cloud-monitoring-notification-channels-configuration/SKILL.md) | `skills/google/cloud/cloud-monitoring-notification-channels-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-monitoring-promql-query](skills/google/cloud/cloud-monitoring-promql-query/SKILL.md) | `skills/google/cloud/cloud-monitoring-promql-query` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-network-insights](skills/google/cloud/cloud-network-insights/SKILL.md) | `skills/google/cloud/cloud-network-insights` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-operator](skills/google/cloud/cloud-operator/SKILL.md) | `skills/google/cloud/cloud-operator` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-operator-admin-setup](skills/google/cloud/cloud-operator-admin-setup/SKILL.md) | `skills/google/cloud/cloud-operator-admin-setup` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-operator-setup](skills/google/cloud/cloud-operator-setup/SKILL.md) | `skills/google/cloud/cloud-operator-setup` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-operator-share-context](skills/google/cloud/cloud-operator-share-context/SKILL.md) | `skills/google/cloud/cloud-operator-share-context` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-run-alert-configuration](skills/google/cloud/cloud-run-alert-configuration/SKILL.md) | `skills/google/cloud/cloud-run-alert-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-run-basics](skills/google/cloud/cloud-run-basics/SKILL.md) | `skills/google/cloud/cloud-run-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-sql-basics](skills/google/cloud/cloud-sql-basics/SKILL.md) | `skills/google/cloud/cloud-sql-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [cloud-trace-querying](skills/google/cloud/cloud-trace-querying/SKILL.md) | `skills/google/cloud/cloud-trace-querying` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-future-reservations](skills/google/cloud/compute-future-reservations/SKILL.md) | `skills/google/cloud/compute-future-reservations` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-host-events-troubleshooting](skills/google/cloud/compute-host-events-troubleshooting/SKILL.md) | `skills/google/cloud/compute-host-events-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-log-troubleshooting](skills/google/cloud/compute-log-troubleshooting/SKILL.md) | `skills/google/cloud/compute-log-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-mig-autoscaling-troubleshooting](skills/google/cloud/compute-mig-autoscaling-troubleshooting/SKILL.md) | `skills/google/cloud/compute-mig-autoscaling-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-mig-healthcheck-troubleshooting](skills/google/cloud/compute-mig-healthcheck-troubleshooting/SKILL.md) | `skills/google/cloud/compute-mig-healthcheck-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-on-demand-reservations](skills/google/cloud/compute-on-demand-reservations/SKILL.md) | `skills/google/cloud/compute-on-demand-reservations` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-resource-availability-troubleshooting](skills/google/cloud/compute-resource-availability-troubleshooting/SKILL.md) | `skills/google/cloud/compute-resource-availability-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-spot-capacity-advice](skills/google/cloud/compute-spot-capacity-advice/SKILL.md) | `skills/google/cloud/compute-spot-capacity-advice` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [compute-vm-creation](skills/google/cloud/compute-vm-creation/SKILL.md) | `skills/google/cloud/compute-vm-creation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [datalineage-bigquery-asset-impact-analysis](skills/google/cloud/datalineage-bigquery-asset-impact-analysis/SKILL.md) | `skills/google/cloud/datalineage-bigquery-asset-impact-analysis` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [datalineage-summary](skills/google/cloud/datalineage-summary/SKILL.md) | `skills/google/cloud/datalineage-summary` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [dbt-sf-to-bq-translator](skills/google/cloud/dbt-sf-to-bq-translator/SKILL.md) | `skills/google/cloud/dbt-sf-to-bq-translator` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [detection-engineering-coverage-evaluation](skills/google/cloud/detection-engineering-coverage-evaluation/SKILL.md) | `skills/google/cloud/detection-engineering-coverage-evaluation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developer-device-platform-basics](skills/google/cloud/developer-device-platform-basics/SKILL.md) | `skills/google/cloud/developer-device-platform-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developer-device-platform-device-run](skills/google/cloud/developer-device-platform-device-run/SKILL.md) | `skills/google/cloud/developer-device-platform-device-run` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developer-device-platform-device-streaming](skills/google/cloud/developer-device-platform-device-streaming/SKILL.md) | `skills/google/cloud/developer-device-platform-device-streaming` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developing-genkit-dart](skills/google/cloud/developing-genkit-dart/SKILL.md) | `skills/google/cloud/developing-genkit-dart` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developing-genkit-go](skills/google/cloud/developing-genkit-go/SKILL.md) | `skills/google/cloud/developing-genkit-go` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developing-genkit-js](skills/google/cloud/developing-genkit-js/SKILL.md) | `skills/google/cloud/developing-genkit-js` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [developing-genkit-python](skills/google/cloud/developing-genkit-python/SKILL.md) | `skills/google/cloud/developing-genkit-python` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [earth-engine-basics](skills/google/cloud/earth-engine-basics/SKILL.md) | `skills/google/cloud/earth-engine-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [firebase-basics](skills/google/cloud/firebase-basics/SKILL.md) | `skills/google/cloud/firebase-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gcloud](skills/google/cloud/gcloud/SKILL.md) | `skills/google/cloud/gcloud` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gemini-agents-api](skills/google/cloud/gemini-agents-api/SKILL.md) | `skills/google/cloud/gemini-agents-api` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gemini-api](skills/google/cloud/gemini-api/SKILL.md) | `skills/google/cloud/gemini-api` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gemini-interactions-api](skills/google/cloud/gemini-interactions-api/SKILL.md) | `skills/google/cloud/gemini-interactions-api` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gemini-live-api](skills/google/cloud/gemini-live-api/SKILL.md) | `skills/google/cloud/gemini-live-api` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-handle-disruption-gpu-tpu](skills/google/cloud/gke-ai-troubleshooting-handle-disruption-gpu-tpu/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-handle-disruption-gpu-tpu` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-jobset-interruption](skills/google/cloud/gke-ai-troubleshooting-jobset-interruption/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-jobset-interruption` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-node-unresponsive-timeout](skills/google/cloud/gke-ai-troubleshooting-node-unresponsive-timeout/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-node-unresponsive-timeout` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-dynamic-slices-monitoring](skills/google/cloud/gke-ai-troubleshooting-tpu-dynamic-slices-monitoring/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-dynamic-slices-monitoring` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-metrics-monitoring](skills/google/cloud/gke-ai-troubleshooting-tpu-metrics-monitoring/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-metrics-monitoring` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-mxla-hang](skills/google/cloud/gke-ai-troubleshooting-tpu-mxla-hang/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-mxla-hang` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-partition-overlap](skills/google/cloud/gke-ai-troubleshooting-tpu-partition-overlap/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-partition-overlap` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-performance-degradation](skills/google/cloud/gke-ai-troubleshooting-tpu-performance-degradation/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-performance-degradation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-reservation-stockout](skills/google/cloud/gke-ai-troubleshooting-tpu-reservation-stockout/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-reservation-stockout` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-slice-mig-stuck-updating](skills/google/cloud/gke-ai-troubleshooting-tpu-slice-mig-stuck-updating/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-slice-mig-stuck-updating` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-vbar-oom](skills/google/cloud/gke-ai-troubleshooting-tpu-vbar-oom/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-vbar-oom` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-ai-troubleshooting-tpu-vm-repair-stuck](skills/google/cloud/gke-ai-troubleshooting-tpu-vm-repair-stuck/SKILL.md) | `skills/google/cloud/gke-ai-troubleshooting-tpu-vm-repair-stuck` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-alert-configuration](skills/google/cloud/gke-alert-configuration/SKILL.md) | `skills/google/cloud/gke-alert-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-app-onboarding](skills/google/cloud/gke-app-onboarding/SKILL.md) | `skills/google/cloud/gke-app-onboarding` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-backup-dr](skills/google/cloud/gke-backup-dr/SKILL.md) | `skills/google/cloud/gke-backup-dr` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-basics](skills/google/cloud/gke-basics/SKILL.md) | `skills/google/cloud/gke-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-batch-hpc](skills/google/cloud/gke-batch-hpc/SKILL.md) | `skills/google/cloud/gke-batch-hpc` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-capacity-triage](skills/google/cloud/gke-capacity-triage/SKILL.md) | `skills/google/cloud/gke-capacity-triage` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-cluster-autoscaler](skills/google/cloud/gke-cluster-autoscaler/SKILL.md) | `skills/google/cloud/gke-cluster-autoscaler` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-cluster-creation](skills/google/cloud/gke-cluster-creation/SKILL.md) | `skills/google/cloud/gke-cluster-creation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-compute-classes](skills/google/cloud/gke-compute-classes/SKILL.md) | `skills/google/cloud/gke-compute-classes` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-cost-analysis](skills/google/cloud/gke-cost-analysis/SKILL.md) | `skills/google/cloud/gke-cost-analysis` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-cost-optimization](skills/google/cloud/gke-cost-optimization/SKILL.md) | `skills/google/cloud/gke-cost-optimization` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-custom-golden-image-discovery](skills/google/cloud/gke-custom-golden-image-discovery/SKILL.md) | `skills/google/cloud/gke-custom-golden-image-discovery` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-golden-path](skills/google/cloud/gke-golden-path/SKILL.md) | `skills/google/cloud/gke-golden-path` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-inference](skills/google/cloud/gke-inference/SKILL.md) | `skills/google/cloud/gke-inference` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-kueue-troubleshooting](skills/google/cloud/gke-kueue-troubleshooting/SKILL.md) | `skills/google/cloud/gke-kueue-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-manifest-generation](skills/google/cloud/gke-manifest-generation/SKILL.md) | `skills/google/cloud/gke-manifest-generation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-multitenancy](skills/google/cloud/gke-multitenancy/SKILL.md) | `skills/google/cloud/gke-multitenancy` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-networking](skills/google/cloud/gke-networking/SKILL.md) | `skills/google/cloud/gke-networking` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-node-notready](skills/google/cloud/gke-node-notready/SKILL.md) | `skills/google/cloud/gke-node-notready` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-observability](skills/google/cloud/gke-observability/SKILL.md) | `skills/google/cloud/gke-observability` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-platform-security](skills/google/cloud/gke-platform-security/SKILL.md) | `skills/google/cloud/gke-platform-security` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-productionize](skills/google/cloud/gke-productionize/SKILL.md) | `skills/google/cloud/gke-productionize` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-reliability](skills/google/cloud/gke-reliability/SKILL.md) | `skills/google/cloud/gke-reliability` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-service-networking](skills/google/cloud/gke-service-networking/SKILL.md) | `skills/google/cloud/gke-service-networking` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-statefulset-without-probes](skills/google/cloud/gke-statefulset-without-probes/SKILL.md) | `skills/google/cloud/gke-statefulset-without-probes` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-storage](skills/google/cloud/gke-storage/SKILL.md) | `skills/google/cloud/gke-storage` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-storage-troubleshooting](skills/google/cloud/gke-storage-troubleshooting/SKILL.md) | `skills/google/cloud/gke-storage-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-unprotected-statefulset](skills/google/cloud/gke-unprotected-statefulset/SKILL.md) | `skills/google/cloud/gke-unprotected-statefulset` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-upgrades](skills/google/cloud/gke-upgrades/SKILL.md) | `skills/google/cloud/gke-upgrades` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-workload-identity](skills/google/cloud/gke-workload-identity/SKILL.md) | `skills/google/cloud/gke-workload-identity` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-workload-scaling](skills/google/cloud/gke-workload-scaling/SKILL.md) | `skills/google/cloud/gke-workload-scaling` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-workload-scaling-troubleshooting](skills/google/cloud/gke-workload-scaling-troubleshooting/SKILL.md) | `skills/google/cloud/gke-workload-scaling-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-workload-security](skills/google/cloud/gke-workload-security/SKILL.md) | `skills/google/cloud/gke-workload-security` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gke-workload-troubleshooting](skills/google/cloud/gke-workload-troubleshooting/SKILL.md) | `skills/google/cloud/gke-workload-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-agents-cli-onboarding](skills/google/cloud/google-agents-cli-onboarding/SKILL.md) | `skills/google/cloud/google-agents-cli-onboarding` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cicd-deploy](skills/google/cloud/google-cicd-deploy/SKILL.md) | `skills/google/cloud/google-cicd-deploy` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cicd-pipeline-design](skills/google/cloud/google-cicd-pipeline-design/SKILL.md) | `skills/google/cloud/google-cicd-pipeline-design` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cicd-release-orchestration](skills/google/cloud/google-cicd-release-orchestration/SKILL.md) | `skills/google/cloud/google-cicd-release-orchestration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cicd-terraform](skills/google/cloud/google-cicd-terraform/SKILL.md) | `skills/google/cloud/google-cicd-terraform` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-filestore-auditing](skills/google/cloud/google-cloud-filestore-auditing/SKILL.md) | `skills/google/cloud/google-cloud-filestore-auditing` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-filestore-autoscale](skills/google/cloud/google-cloud-filestore-autoscale/SKILL.md) | `skills/google/cloud/google-cloud-filestore-autoscale` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-filestore-log-troubleshooting](skills/google/cloud/google-cloud-filestore-log-troubleshooting/SKILL.md) | `skills/google/cloud/google-cloud-filestore-log-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-filestore-nfs-browser](skills/google/cloud/google-cloud-filestore-nfs-browser/SKILL.md) | `skills/google/cloud/google-cloud-filestore-nfs-browser` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-global-frontend-configuration](skills/google/cloud/google-cloud-global-frontend-configuration/SKILL.md) | `skills/google/cloud/google-cloud-global-frontend-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-networking-observability](skills/google/cloud/google-cloud-networking-observability/SKILL.md) | `skills/google/cloud/google-cloud-networking-observability` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-recipe-auth](skills/google/cloud/google-cloud-recipe-auth/SKILL.md) | `skills/google/cloud/google-cloud-recipe-auth` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-recipe-foundation-builder](skills/google/cloud/google-cloud-recipe-foundation-builder/SKILL.md) | `skills/google/cloud/google-cloud-recipe-foundation-builder` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-recipe-onboarding](skills/google/cloud/google-cloud-recipe-onboarding/SKILL.md) | `skills/google/cloud/google-cloud-recipe-onboarding` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-release-radar](skills/google/cloud/google-cloud-release-radar/SKILL.md) | `skills/google/cloud/google-cloud-release-radar` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-scc-query](skills/google/cloud/google-cloud-scc-query/SKILL.md) | `skills/google/cloud/google-cloud-scc-query` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-scc-remediation](skills/google/cloud/google-cloud-scc-remediation/SKILL.md) | `skills/google/cloud/google-cloud-scc-remediation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-slo-alert-configuration](skills/google/cloud/google-cloud-slo-alert-configuration/SKILL.md) | `skills/google/cloud/google-cloud-slo-alert-configuration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-agentic-ai-bidirectional-streaming](skills/google/cloud/google-cloud-solution-agentic-ai-bidirectional-streaming/SKILL.md) | `skills/google/cloud/google-cloud-solution-agentic-ai-bidirectional-streaming` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-agentic-ai-borderless-data-lakehouse](skills/google/cloud/google-cloud-solution-agentic-ai-borderless-data-lakehouse/SKILL.md) | `skills/google/cloud/google-cloud-solution-agentic-ai-borderless-data-lakehouse` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-agentic-ai-data-science-workflow](skills/google/cloud/google-cloud-solution-agentic-ai-data-science-workflow/SKILL.md) | `skills/google/cloud/google-cloud-solution-agentic-ai-data-science-workflow` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-agentic-analytics-spark-knowledge-catalog](skills/google/cloud/google-cloud-solution-agentic-analytics-spark-knowledge-catalog/SKILL.md) | `skills/google/cloud/google-cloud-solution-agentic-analytics-spark-knowledge-catalog` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-architecture](skills/google/cloud/google-cloud-solution-architecture/SKILL.md) | `skills/google/cloud/google-cloud-solution-architecture` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-build-deploy-agents](skills/google/cloud/google-cloud-solution-build-deploy-agents/SKILL.md) | `skills/google/cloud/google-cloud-solution-build-deploy-agents` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-event-driven-decoupling](skills/google/cloud/google-cloud-solution-event-driven-decoupling/SKILL.md) | `skills/google/cloud/google-cloud-solution-event-driven-decoupling` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-graph-ml](skills/google/cloud/google-cloud-solution-graph-ml/SKILL.md) | `skills/google/cloud/google-cloud-solution-graph-ml` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-guided-gke-ai-migration](skills/google/cloud/google-cloud-solution-guided-gke-ai-migration/SKILL.md) | `skills/google/cloud/google-cloud-solution-guided-gke-ai-migration` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-hybrid-search-alloydb](skills/google/cloud/google-cloud-solution-hybrid-search-alloydb/SKILL.md) | `skills/google/cloud/google-cloud-solution-hybrid-search-alloydb` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-multi-agent-security](skills/google/cloud/google-cloud-solution-multi-agent-security/SKILL.md) | `skills/google/cloud/google-cloud-solution-multi-agent-security` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-n-tier-serverless-web-app](skills/google/cloud/google-cloud-solution-n-tier-serverless-web-app/SKILL.md) | `skills/google/cloud/google-cloud-solution-n-tier-serverless-web-app` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-rag-enterprise-search-gke-sqldb](skills/google/cloud/google-cloud-solution-rag-enterprise-search-gke-sqldb/SKILL.md) | `skills/google/cloud/google-cloud-solution-rag-enterprise-search-gke-sqldb` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-solution-telco-dtwin-readiness](skills/google/cloud/google-cloud-solution-telco-dtwin-readiness/SKILL.md) | `skills/google/cloud/google-cloud-solution-telco-dtwin-readiness` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-storage-basics](skills/google/cloud/google-cloud-storage-basics/SKILL.md) | `skills/google/cloud/google-cloud-storage-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-storage-bucket-architect](skills/google/cloud/google-cloud-storage-bucket-architect/SKILL.md) | `skills/google/cloud/google-cloud-storage-bucket-architect` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-storage-diagnostic](skills/google/cloud/google-cloud-storage-diagnostic/SKILL.md) | `skills/google/cloud/google-cloud-storage-diagnostic` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-storage-fuse](skills/google/cloud/google-cloud-storage-fuse/SKILL.md) | `skills/google/cloud/google-cloud-storage-fuse` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-waf-cost-optimization](skills/google/cloud/google-cloud-waf-cost-optimization/SKILL.md) | `skills/google/cloud/google-cloud-waf-cost-optimization` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-waf-operational-excellence](skills/google/cloud/google-cloud-waf-operational-excellence/SKILL.md) | `skills/google/cloud/google-cloud-waf-operational-excellence` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-waf-performance-optimization](skills/google/cloud/google-cloud-waf-performance-optimization/SKILL.md) | `skills/google/cloud/google-cloud-waf-performance-optimization` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-waf-reliability](skills/google/cloud/google-cloud-waf-reliability/SKILL.md) | `skills/google/cloud/google-cloud-waf-reliability` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-waf-security](skills/google/cloud/google-cloud-waf-security/SKILL.md) | `skills/google/cloud/google-cloud-waf-security` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [google-cloud-waf-sustainability](skills/google/cloud/google-cloud-waf-sustainability/SKILL.md) | `skills/google/cloud/google-cloud-waf-sustainability` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [graph-flow-gnn](skills/google/cloud/graph-flow-gnn/SKILL.md) | `skills/google/cloud/graph-flow-gnn` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [iam-helper-for-code-aware-access](skills/google/cloud/iam-helper-for-code-aware-access/SKILL.md) | `skills/google/cloud/iam-helper-for-code-aware-access` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [iam-helper-for-policy-management](skills/google/cloud/iam-helper-for-policy-management/SKILL.md) | `skills/google/cloud/iam-helper-for-policy-management` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [iam-helper-for-policy-simulator](skills/google/cloud/iam-helper-for-policy-simulator/SKILL.md) | `skills/google/cloud/iam-helper-for-policy-simulator` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [iam-helper-for-privileged-access-management](skills/google/cloud/iam-helper-for-privileged-access-management/SKILL.md) | `skills/google/cloud/iam-helper-for-privileged-access-management` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [iam-helper-for-troubleshooting](skills/google/cloud/iam-helper-for-troubleshooting/SKILL.md) | `skills/google/cloud/iam-helper-for-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [iap-agent-platform-troubleshooting](skills/google/cloud/iap-agent-platform-troubleshooting/SKILL.md) | `skills/google/cloud/iap-agent-platform-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [integration-connectors-network-troubleshooting](skills/google/cloud/integration-connectors-network-troubleshooting/SKILL.md) | `skills/google/cloud/integration-connectors-network-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [integration-connectors-troubleshooting](skills/google/cloud/integration-connectors-troubleshooting/SKILL.md) | `skills/google/cloud/integration-connectors-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [managed-airflow-dag-authoring](skills/google/cloud/managed-airflow-dag-authoring/SKILL.md) | `skills/google/cloud/managed-airflow-dag-authoring` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [managed-airflow-dag-troubleshooting](skills/google/cloud/managed-airflow-dag-troubleshooting/SKILL.md) | `skills/google/cloud/managed-airflow-dag-troubleshooting` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [managed-airflow-migrations](skills/google/cloud/managed-airflow-migrations/SKILL.md) | `skills/google/cloud/managed-airflow-migrations` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [managed-airflow-recommendations](skills/google/cloud/managed-airflow-recommendations/SKILL.md) | `skills/google/cloud/managed-airflow-recommendations` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [mldiagnostics-byo-profile](skills/google/cloud/mldiagnostics-byo-profile/SKILL.md) | `skills/google/cloud/mldiagnostics-byo-profile` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [mldiagnostics-infra-setup](skills/google/cloud/mldiagnostics-infra-setup/SKILL.md) | `skills/google/cloud/mldiagnostics-infra-setup` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [mldiagnostics-mlrun-discovery](skills/google/cloud/mldiagnostics-mlrun-discovery/SKILL.md) | `skills/google/cloud/mldiagnostics-mlrun-discovery` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [mldiagnostics-profile-capture](skills/google/cloud/mldiagnostics-profile-capture/SKILL.md) | `skills/google/cloud/mldiagnostics-profile-capture` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [mldiagnostics-run-analysis](skills/google/cloud/mldiagnostics-run-analysis/SKILL.md) | `skills/google/cloud/mldiagnostics-run-analysis` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [pathways-workload](skills/google/cloud/pathways-workload/SKILL.md) | `skills/google/cloud/pathways-workload` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-cases](skills/google/cloud/secops-cases/SKILL.md) | `skills/google/cloud/secops-cases` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-detection-engineering](skills/google/cloud/secops-detection-engineering/SKILL.md) | `skills/google/cloud/secops-detection-engineering` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-hunt](skills/google/cloud/secops-hunt/SKILL.md) | `skills/google/cloud/secops-hunt` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-investigate](skills/google/cloud/secops-investigate/SKILL.md) | `skills/google/cloud/secops-investigate` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-logging-best-practices](skills/google/cloud/secops-logging-best-practices/SKILL.md) | `skills/google/cloud/secops-logging-best-practices` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-siem-data-architecture](skills/google/cloud/secops-siem-data-architecture/SKILL.md) | `skills/google/cloud/secops-siem-data-architecture` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [secops-triage](skills/google/cloud/secops-triage/SKILL.md) | `skills/google/cloud/secops-triage` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [servicehealth-incident-correlation](skills/google/cloud/servicehealth-incident-correlation/SKILL.md) | `skills/google/cloud/servicehealth-incident-correlation` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [spanner-basics](skills/google/cloud/spanner-basics/SKILL.md) | `skills/google/cloud/spanner-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [spanner-graph-query-tuning](skills/google/cloud/spanner-graph-query-tuning/SKILL.md) | `skills/google/cloud/spanner-graph-query-tuning` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [spanner-graph-schema-best-practices](skills/google/cloud/spanner-graph-schema-best-practices/SKILL.md) | `skills/google/cloud/spanner-graph-schema-best-practices` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [spanner-relational-to-graph](skills/google/cloud/spanner-relational-to-graph/SKILL.md) | `skills/google/cloud/spanner-relational-to-graph` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [workload-manager-basics](skills/google/cloud/workload-manager-basics/SKILL.md) | `skills/google/cloud/workload-manager-basics` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [finding-google-skills](skills/google/developers/finding-google-skills/SKILL.md) | `skills/google/developers/finding-google-skills` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [gerrit-code-review](skills/google/developers/gerrit-code-review/SKILL.md) | `skills/google/developers/gerrit-code-review` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [migrate-to-rust](skills/google/developers/migrate-to-rust/SKILL.md) | `skills/google/developers/migrate-to-rust` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [retrieving-developer-knowledge](skills/google/developers/retrieving-developer-knowledge/SKILL.md) | `skills/google/developers/retrieving-developer-knowledge` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers |  |
| [dpop-adoption](skills/google/identity/dpop-adoption/SKILL.md) | `skills/google/identity/dpop-adoption` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, identity |  |
| [sign-in-with-google-web](skills/google/identity/sign-in-with-google-web/SKILL.md) | `skills/google/identity/sign-in-with-google-web` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, identity |  |
| [litert-google-tensor](skills/google/platform-devices/litert-google-tensor/SKILL.md) | `skills/google/platform-devices/litert-google-tensor` | google-cloud, google-ads, google-analytics, cloud, advertising, analytics, developers, platform-devices |  |

</details>

<details>
<summary><strong>Scientific Agent Skills</strong> — 177 skills · Scientific workflows spanning bioinformatics, chemistry, biology, data analysis, and research automation.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [13c-metabolic-flux](skills/k-dense/13c-metabolic-flux/SKILL.md) | `skills/k-dense/13c-metabolic-flux` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [adaptyv](skills/k-dense/adaptyv/SKILL.md) | `skills/k-dense/adaptyv` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [aeon](skills/k-dense/aeon/SKILL.md) | `skills/k-dense/aeon` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [alphagenome](skills/k-dense/alphagenome/SKILL.md) | `skills/k-dense/alphagenome` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [analytical-method-validation](skills/k-dense/analytical-method-validation/SKILL.md) | `skills/k-dense/analytical-method-validation` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [anndata](skills/k-dense/anndata/SKILL.md) | `skills/k-dense/anndata` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [arbor](skills/k-dense/arbor/SKILL.md) | `skills/k-dense/arbor` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [arboreto](skills/k-dense/arboreto/SKILL.md) | `skills/k-dense/arboreto` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [astropy](skills/k-dense/astropy/SKILL.md) | `skills/k-dense/astropy` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [autoskill](skills/k-dense/autoskill/SKILL.md) | `skills/k-dense/autoskill` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [benchling-integration](skills/k-dense/benchling-integration/SKILL.md) | `skills/k-dense/benchling-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [bgpt-paper-search](skills/k-dense/bgpt-paper-search/SKILL.md) | `skills/k-dense/bgpt-paper-search` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [bids](skills/k-dense/bids/SKILL.md) | `skills/k-dense/bids` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [biopython](skills/k-dense/biopython/SKILL.md) | `skills/k-dense/biopython` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [bioservices](skills/k-dense/bioservices/SKILL.md) | `skills/k-dense/bioservices` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [bulk-rnaseq](skills/k-dense/bulk-rnaseq/SKILL.md) | `skills/k-dense/bulk-rnaseq` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [cantera](skills/k-dense/cantera/SKILL.md) | `skills/k-dense/cantera` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [cellprofiler](skills/k-dense/cellprofiler/SKILL.md) | `skills/k-dense/cellprofiler` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [cellxgene-census](skills/k-dense/cellxgene-census/SKILL.md) | `skills/k-dense/cellxgene-census` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [cirq](skills/k-dense/cirq/SKILL.md) | `skills/k-dense/cirq` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [citation-management](skills/k-dense/citation-management/SKILL.md) | `skills/k-dense/citation-management` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [clinical-decision-support](skills/k-dense/clinical-decision-support/SKILL.md) | `skills/k-dense/clinical-decision-support` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [clinical-reports](skills/k-dense/clinical-reports/SKILL.md) | `skills/k-dense/clinical-reports` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [cobrapy](skills/k-dense/cobrapy/SKILL.md) | `skills/k-dense/cobrapy` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [consciousness-council](skills/k-dense/consciousness-council/SKILL.md) | `skills/k-dense/consciousness-council` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [dask](skills/k-dense/dask/SKILL.md) | `skills/k-dense/dask` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [database-lookup](skills/k-dense/database-lookup/SKILL.md) | `skills/k-dense/database-lookup` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [datalad](skills/k-dense/datalad/SKILL.md) | `skills/k-dense/datalad` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [datamol](skills/k-dense/datamol/SKILL.md) | `skills/k-dense/datamol` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [deepchem](skills/k-dense/deepchem/SKILL.md) | `skills/k-dense/deepchem` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [deepspot-m](skills/k-dense/deepspot-m/SKILL.md) | `skills/k-dense/deepspot-m` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [deeptools](skills/k-dense/deeptools/SKILL.md) | `skills/k-dense/deeptools` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [depmap](skills/k-dense/depmap/SKILL.md) | `skills/k-dense/depmap` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [dhdna-profiler](skills/k-dense/dhdna-profiler/SKILL.md) | `skills/k-dense/dhdna-profiler` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [diffdock](skills/k-dense/diffdock/SKILL.md) | `skills/k-dense/diffdock` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [dnanexus-integration](skills/k-dense/dnanexus-integration/SKILL.md) | `skills/k-dense/dnanexus-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [esm](skills/k-dense/esm/SKILL.md) | `skills/k-dense/esm` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [etetoolkit](skills/k-dense/etetoolkit/SKILL.md) | `skills/k-dense/etetoolkit` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [exa-search](skills/k-dense/exa-search/SKILL.md) | `skills/k-dense/exa-search` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [experimental-design](skills/k-dense/experimental-design/SKILL.md) | `skills/k-dense/experimental-design` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [exploratory-data-analysis](skills/k-dense/exploratory-data-analysis/SKILL.md) | `skills/k-dense/exploratory-data-analysis` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [fictiv](skills/k-dense/fictiv/SKILL.md) | `skills/k-dense/fictiv` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [flowio](skills/k-dense/flowio/SKILL.md) | `skills/k-dense/flowio` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [flowkit](skills/k-dense/flowkit/SKILL.md) | `skills/k-dense/flowkit` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [fluidsim](skills/k-dense/fluidsim/SKILL.md) | `skills/k-dense/fluidsim` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [folklore-variant-evidence](skills/k-dense/folklore-variant-evidence/SKILL.md) | `skills/k-dense/folklore-variant-evidence` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [generate-image](skills/k-dense/generate-image/SKILL.md) | `skills/k-dense/generate-image` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [geniml](skills/k-dense/geniml/SKILL.md) | `skills/k-dense/geniml` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [genomic-coordinates](skills/k-dense/genomic-coordinates/SKILL.md) | `skills/k-dense/genomic-coordinates` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [genomic-intelligence](skills/k-dense/genomic-intelligence/SKILL.md) | `skills/k-dense/genomic-intelligence` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [geomaster](skills/k-dense/geomaster/SKILL.md) | `skills/k-dense/geomaster` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [geopandas](skills/k-dense/geopandas/SKILL.md) | `skills/k-dense/geopandas` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [get-available-resources](skills/k-dense/get-available-resources/SKILL.md) | `skills/k-dense/get-available-resources` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [gget](skills/k-dense/gget/SKILL.md) | `skills/k-dense/gget` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [ginkgo-cloud-lab](skills/k-dense/ginkgo-cloud-lab/SKILL.md) | `skills/k-dense/ginkgo-cloud-lab` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [glycoengineering](skills/k-dense/glycoengineering/SKILL.md) | `skills/k-dense/glycoengineering` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [gtars](skills/k-dense/gtars/SKILL.md) | `skills/k-dense/gtars` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [histolab](skills/k-dense/histolab/SKILL.md) | `skills/k-dense/histolab` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [hugging-science](skills/k-dense/hugging-science/SKILL.md) | `skills/k-dense/hugging-science` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [hypogenic](skills/k-dense/hypogenic/SKILL.md) | `skills/k-dense/hypogenic` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [hypothesis-generation](skills/k-dense/hypothesis-generation/SKILL.md) | `skills/k-dense/hypothesis-generation` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [imaging-data-commons](skills/k-dense/imaging-data-commons/SKILL.md) | `skills/k-dense/imaging-data-commons` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [infographics](skills/k-dense/infographics/SKILL.md) | `skills/k-dense/infographics` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [iso-standards-readiness](skills/k-dense/iso-standards-readiness/SKILL.md) | `skills/k-dense/iso-standards-readiness` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [lab-hardware-cad](skills/k-dense/lab-hardware-cad/SKILL.md) | `skills/k-dense/lab-hardware-cad` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [labarchive-integration](skills/k-dense/labarchive-integration/SKILL.md) | `skills/k-dense/labarchive-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [lamindb](skills/k-dense/lamindb/SKILL.md) | `skills/k-dense/lamindb` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [latchbio-integration](skills/k-dense/latchbio-integration/SKILL.md) | `skills/k-dense/latchbio-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [latex-posters](skills/k-dense/latex-posters/SKILL.md) | `skills/k-dense/latex-posters` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [liteparse](skills/k-dense/liteparse/SKILL.md) | `skills/k-dense/liteparse` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [literature-review](skills/k-dense/literature-review/SKILL.md) | `skills/k-dense/literature-review` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [mageck](skills/k-dense/mageck/SKILL.md) | `skills/k-dense/mageck` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [marine-carbonate-chemistry](skills/k-dense/marine-carbonate-chemistry/SKILL.md) | `skills/k-dense/marine-carbonate-chemistry` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [markdown-mermaid-writing](skills/k-dense/markdown-mermaid-writing/SKILL.md) | `skills/k-dense/markdown-mermaid-writing` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [market-research-reports](skills/k-dense/market-research-reports/SKILL.md) | `skills/k-dense/market-research-reports` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [markitdown](skills/k-dense/markitdown/SKILL.md) | `skills/k-dense/markitdown` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [matchms](skills/k-dense/matchms/SKILL.md) | `skills/k-dense/matchms` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [matlab](skills/k-dense/matlab/SKILL.md) | `skills/k-dense/matlab` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [matplotlib](skills/k-dense/matplotlib/SKILL.md) | `skills/k-dense/matplotlib` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [medchem](skills/k-dense/medchem/SKILL.md) | `skills/k-dense/medchem` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [modal](skills/k-dense/modal/SKILL.md) | `skills/k-dense/modal` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [molecular-dynamics](skills/k-dense/molecular-dynamics/SKILL.md) | `skills/k-dense/molecular-dynamics` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [molfeat](skills/k-dense/molfeat/SKILL.md) | `skills/k-dense/molfeat` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [ncats-arax](skills/k-dense/ncats-arax/SKILL.md) | `skills/k-dense/ncats-arax` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [networkx](skills/k-dense/networkx/SKILL.md) | `skills/k-dense/networkx` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [neurokit2](skills/k-dense/neurokit2/SKILL.md) | `skills/k-dense/neurokit2` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [neuropixels-analysis](skills/k-dense/neuropixels-analysis/SKILL.md) | `skills/k-dense/neuropixels-analysis` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [nextflow](skills/k-dense/nextflow/SKILL.md) | `skills/k-dense/nextflow` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [nmrglue](skills/k-dense/nmrglue/SKILL.md) | `skills/k-dense/nmrglue` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [nwb-conversion](skills/k-dense/nwb-conversion/SKILL.md) | `skills/k-dense/nwb-conversion` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [omero-integration](skills/k-dense/omero-integration/SKILL.md) | `skills/k-dense/omero-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [onekgpd](skills/k-dense/onekgpd/SKILL.md) | `skills/k-dense/onekgpd` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [ontology-term-resolution](skills/k-dense/ontology-term-resolution/SKILL.md) | `skills/k-dense/ontology-term-resolution` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [open-notebook](skills/k-dense/open-notebook/SKILL.md) | `skills/k-dense/open-notebook` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [openpiv](skills/k-dense/openpiv/SKILL.md) | `skills/k-dense/openpiv` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [opentrons-integration](skills/k-dense/opentrons-integration/SKILL.md) | `skills/k-dense/opentrons-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [optimize-for-gpu](skills/k-dense/optimize-for-gpu/SKILL.md) | `skills/k-dense/optimize-for-gpu` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pacsomatic](skills/k-dense/pacsomatic/SKILL.md) | `skills/k-dense/pacsomatic` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [paper-lookup](skills/k-dense/paper-lookup/SKILL.md) | `skills/k-dense/paper-lookup` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [paperclip](skills/k-dense/paperclip/SKILL.md) | `skills/k-dense/paperclip` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [paperzilla](skills/k-dense/paperzilla/SKILL.md) | `skills/k-dense/paperzilla` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [parallel-web](skills/k-dense/parallel-web/SKILL.md) | `skills/k-dense/parallel-web` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pathml](skills/k-dense/pathml/SKILL.md) | `skills/k-dense/pathml` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pathogen-variant-surveillance](skills/k-dense/pathogen-variant-surveillance/SKILL.md) | `skills/k-dense/pathogen-variant-surveillance` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pathway-enrichment](skills/k-dense/pathway-enrichment/SKILL.md) | `skills/k-dense/pathway-enrichment` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [peer-review](skills/k-dense/peer-review/SKILL.md) | `skills/k-dense/peer-review` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pennylane](skills/k-dense/pennylane/SKILL.md) | `skills/k-dense/pennylane` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [phylogenetics](skills/k-dense/phylogenetics/SKILL.md) | `skills/k-dense/phylogenetics` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pi-agent](skills/k-dense/pi-agent/SKILL.md) | `skills/k-dense/pi-agent` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pkpd-modeling](skills/k-dense/pkpd-modeling/SKILL.md) | `skills/k-dense/pkpd-modeling` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [polars](skills/k-dense/polars/SKILL.md) | `skills/k-dense/polars` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [polars-bio](skills/k-dense/polars-bio/SKILL.md) | `skills/k-dense/polars-bio` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pptx-posters](skills/k-dense/pptx-posters/SKILL.md) | `skills/k-dense/pptx-posters` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [primekg](skills/k-dense/primekg/SKILL.md) | `skills/k-dense/primekg` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [primer-design](skills/k-dense/primer-design/SKILL.md) | `skills/k-dense/primer-design` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [protocolsio-integration](skills/k-dense/protocolsio-integration/SKILL.md) | `skills/k-dense/protocolsio-integration` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pufferlib](skills/k-dense/pufferlib/SKILL.md) | `skills/k-dense/pufferlib` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pybamm](skills/k-dense/pybamm/SKILL.md) | `skills/k-dense/pybamm` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pycalphad](skills/k-dense/pycalphad/SKILL.md) | `skills/k-dense/pycalphad` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pydeseq2](skills/k-dense/pydeseq2/SKILL.md) | `skills/k-dense/pydeseq2` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pydicom](skills/k-dense/pydicom/SKILL.md) | `skills/k-dense/pydicom` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pyhealth](skills/k-dense/pyhealth/SKILL.md) | `skills/k-dense/pyhealth` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pylabrobot](skills/k-dense/pylabrobot/SKILL.md) | `skills/k-dense/pylabrobot` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pymatgen](skills/k-dense/pymatgen/SKILL.md) | `skills/k-dense/pymatgen` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pymc](skills/k-dense/pymc/SKILL.md) | `skills/k-dense/pymc` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pymoo](skills/k-dense/pymoo/SKILL.md) | `skills/k-dense/pymoo` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pyopenms](skills/k-dense/pyopenms/SKILL.md) | `skills/k-dense/pyopenms` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pysam](skills/k-dense/pysam/SKILL.md) | `skills/k-dense/pysam` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pytdc](skills/k-dense/pytdc/SKILL.md) | `skills/k-dense/pytdc` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pytorch-lightning](skills/k-dense/pytorch-lightning/SKILL.md) | `skills/k-dense/pytorch-lightning` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [pyzotero](skills/k-dense/pyzotero/SKILL.md) | `skills/k-dense/pyzotero` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [qiime2-amplicon](skills/k-dense/qiime2-amplicon/SKILL.md) | `skills/k-dense/qiime2-amplicon` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [qiskit](skills/k-dense/qiskit/SKILL.md) | `skills/k-dense/qiskit` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [qutip](skills/k-dense/qutip/SKILL.md) | `skills/k-dense/qutip` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [rdkit](skills/k-dense/rdkit/SKILL.md) | `skills/k-dense/rdkit` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [relion](skills/k-dense/relion/SKILL.md) | `skills/k-dense/relion` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [relsa-severity-assessment](skills/k-dense/relsa-severity-assessment/SKILL.md) | `skills/k-dense/relsa-severity-assessment` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [research-grants](skills/k-dense/research-grants/SKILL.md) | `skills/k-dense/research-grants` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [research-lookup](skills/k-dense/research-lookup/SKILL.md) | `skills/k-dense/research-lookup` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [rowan](skills/k-dense/rowan/SKILL.md) | `skills/k-dense/rowan` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scanpy](skills/k-dense/scanpy/SKILL.md) | `skills/k-dense/scanpy` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scholar-evaluation](skills/k-dense/scholar-evaluation/SKILL.md) | `skills/k-dense/scholar-evaluation` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scientific-brainstorming](skills/k-dense/scientific-brainstorming/SKILL.md) | `skills/k-dense/scientific-brainstorming` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scientific-critical-thinking](skills/k-dense/scientific-critical-thinking/SKILL.md) | `skills/k-dense/scientific-critical-thinking` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scientific-schematics](skills/k-dense/scientific-schematics/SKILL.md) | `skills/k-dense/scientific-schematics` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scientific-slides](skills/k-dense/scientific-slides/SKILL.md) | `skills/k-dense/scientific-slides` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scientific-visualization](skills/k-dense/scientific-visualization/SKILL.md) | `skills/k-dense/scientific-visualization` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scientific-writing](skills/k-dense/scientific-writing/SKILL.md) | `skills/k-dense/scientific-writing` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scikit-bio](skills/k-dense/scikit-bio/SKILL.md) | `skills/k-dense/scikit-bio` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scikit-learn](skills/k-dense/scikit-learn/SKILL.md) | `skills/k-dense/scikit-learn` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scikit-survival](skills/k-dense/scikit-survival/SKILL.md) | `skills/k-dense/scikit-survival` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scvelo](skills/k-dense/scvelo/SKILL.md) | `skills/k-dense/scvelo` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [scvi-tools](skills/k-dense/scvi-tools/SKILL.md) | `skills/k-dense/scvi-tools` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [seaborn](skills/k-dense/seaborn/SKILL.md) | `skills/k-dense/seaborn` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [shap](skills/k-dense/shap/SKILL.md) | `skills/k-dense/shap` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [simpy](skills/k-dense/simpy/SKILL.md) | `skills/k-dense/simpy` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [stable-baselines3](skills/k-dense/stable-baselines3/SKILL.md) | `skills/k-dense/stable-baselines3` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [statistical-analysis](skills/k-dense/statistical-analysis/SKILL.md) | `skills/k-dense/statistical-analysis` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [statistical-power](skills/k-dense/statistical-power/SKILL.md) | `skills/k-dense/statistical-power` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [statsmodels](skills/k-dense/statsmodels/SKILL.md) | `skills/k-dense/statsmodels` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [sympy](skills/k-dense/sympy/SKILL.md) | `skills/k-dense/sympy` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [tamarind](skills/k-dense/tamarind/SKILL.md) | `skills/k-dense/tamarind` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [tellurium](skills/k-dense/tellurium/SKILL.md) | `skills/k-dense/tellurium` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [tiledbvcf](skills/k-dense/tiledbvcf/SKILL.md) | `skills/k-dense/tiledbvcf` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [timesfm-forecasting](skills/k-dense/timesfm-forecasting/SKILL.md) | `skills/k-dense/timesfm-forecasting` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [torch-geometric](skills/k-dense/torch-geometric/SKILL.md) | `skills/k-dense/torch-geometric` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [torchdrug](skills/k-dense/torchdrug/SKILL.md) | `skills/k-dense/torchdrug` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [transformers](skills/k-dense/transformers/SKILL.md) | `skills/k-dense/transformers` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [treatment-plans](skills/k-dense/treatment-plans/SKILL.md) | `skills/k-dense/treatment-plans` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [umap-learn](skills/k-dense/umap-learn/SKILL.md) | `skills/k-dense/umap-learn` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [uncertainty-and-units](skills/k-dense/uncertainty-and-units/SKILL.md) | `skills/k-dense/uncertainty-and-units` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [usfiscaldata](skills/k-dense/usfiscaldata/SKILL.md) | `skills/k-dense/usfiscaldata` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [vaex](skills/k-dense/vaex/SKILL.md) | `skills/k-dense/vaex` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [venue-templates](skills/k-dense/venue-templates/SKILL.md) | `skills/k-dense/venue-templates` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [waypoint-bio](skills/k-dense/waypoint-bio/SKILL.md) | `skills/k-dense/waypoint-bio` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [what-if-oracle](skills/k-dense/what-if-oracle/SKILL.md) | `skills/k-dense/what-if-oracle` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |
| [zarr-python](skills/k-dense/zarr-python/SKILL.md) | `skills/k-dense/zarr-python` | science, research, bioinformatics, chemistry, data-analysis, biology, ml |  |

</details>

<details>
<summary><strong>OpenAI Plugin Skills</strong> — 567 skills · Skills published in OpenAI's plugin marketplace: product, engineering, data, design, productivity, security, and SaaS integrations.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [adobe-batch-edit-photos](skills/openai/adobe/adobe-batch-edit-photos/SKILL.md) | `skills/openai/adobe/adobe-batch-edit-photos` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, adobe |  |
| [adobe-create-mockups](skills/openai/adobe/adobe-create-mockups/SKILL.md) | `skills/openai/adobe/adobe-create-mockups` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, adobe |  |
| [adobe-create-social-variations](skills/openai/adobe/adobe-create-social-variations/SKILL.md) | `skills/openai/adobe/adobe-create-social-variations` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, adobe |  |
| [adobe-design-from-template](skills/openai/adobe/adobe-design-from-template/SKILL.md) | `skills/openai/adobe/adobe-design-from-template` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, adobe |  |
| [adobe-edit-quick-cut](skills/openai/adobe/adobe-edit-quick-cut/SKILL.md) | `skills/openai/adobe/adobe-edit-quick-cut` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, adobe |  |
| [adobe-retouch-portraits](skills/openai/adobe/adobe-retouch-portraits/SKILL.md) | `skills/openai/adobe/adobe-retouch-portraits` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, adobe |  |
| [airtable-cli](skills/openai/airtable/airtable-cli/SKILL.md) | `skills/openai/airtable/airtable-cli` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, airtable |  |
| [airtable-filters](skills/openai/airtable/airtable-filters/SKILL.md) | `skills/openai/airtable/airtable-filters` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, airtable |  |
| [airtable-overview](skills/openai/airtable/airtable-overview/SKILL.md) | `skills/openai/airtable/airtable-overview` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, airtable |  |
| [boltz-check-status](skills/openai/boltz-api-cli/boltz-check-status/SKILL.md) | `skills/openai/boltz-api-cli/boltz-check-status` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-cli-setup](skills/openai/boltz-api-cli/boltz-cli-setup/SKILL.md) | `skills/openai/boltz-api-cli/boltz-cli-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-protein-design](skills/openai/boltz-api-cli/boltz-protein-design/SKILL.md) | `skills/openai/boltz-api-cli/boltz-protein-design` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-protein-screen](skills/openai/boltz-api-cli/boltz-protein-screen/SKILL.md) | `skills/openai/boltz-api-cli/boltz-protein-screen` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-small-molecule-adme](skills/openai/boltz-api-cli/boltz-small-molecule-adme/SKILL.md) | `skills/openai/boltz-api-cli/boltz-small-molecule-adme` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-small-molecule-design](skills/openai/boltz-api-cli/boltz-small-molecule-design/SKILL.md) | `skills/openai/boltz-api-cli/boltz-small-molecule-design` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-small-molecule-screen](skills/openai/boltz-api-cli/boltz-small-molecule-screen/SKILL.md) | `skills/openai/boltz-api-cli/boltz-small-molecule-screen` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [boltz-structure-and-binding](skills/openai/boltz-api-cli/boltz-structure-and-binding/SKILL.md) | `skills/openai/boltz-api-cli/boltz-structure-and-binding` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, boltz-api-cli |  |
| [ios-app-intents](skills/openai/build-ios-apps/ios-app-intents/SKILL.md) | `skills/openai/build-ios-apps/ios-app-intents` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [ios-debugger-agent](skills/openai/build-ios-apps/ios-debugger-agent/SKILL.md) | `skills/openai/build-ios-apps/ios-debugger-agent` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [ios-ettrace-performance](skills/openai/build-ios-apps/ios-ettrace-performance/SKILL.md) | `skills/openai/build-ios-apps/ios-ettrace-performance` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [ios-memgraph-leaks](skills/openai/build-ios-apps/ios-memgraph-leaks/SKILL.md) | `skills/openai/build-ios-apps/ios-memgraph-leaks` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [ios-simulator-browser](skills/openai/build-ios-apps/ios-simulator-browser/SKILL.md) | `skills/openai/build-ios-apps/ios-simulator-browser` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [swiftui-liquid-glass](skills/openai/build-ios-apps/swiftui-liquid-glass/SKILL.md) | `skills/openai/build-ios-apps/swiftui-liquid-glass` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [swiftui-performance-audit](skills/openai/build-ios-apps/swiftui-performance-audit/SKILL.md) | `skills/openai/build-ios-apps/swiftui-performance-audit` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [swiftui-ui-patterns](skills/openai/build-ios-apps/swiftui-ui-patterns/SKILL.md) | `skills/openai/build-ios-apps/swiftui-ui-patterns` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [swiftui-view-refactor](skills/openai/build-ios-apps/swiftui-view-refactor/SKILL.md) | `skills/openai/build-ios-apps/swiftui-view-refactor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-ios-apps |  |
| [appkit-interop](skills/openai/build-macos-apps/appkit-interop/SKILL.md) | `skills/openai/build-macos-apps/appkit-interop` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [build-run-debug](skills/openai/build-macos-apps/build-run-debug/SKILL.md) | `skills/openai/build-macos-apps/build-run-debug` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [liquid-glass](skills/openai/build-macos-apps/liquid-glass/SKILL.md) | `skills/openai/build-macos-apps/liquid-glass` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [packaging-notarization](skills/openai/build-macos-apps/packaging-notarization/SKILL.md) | `skills/openai/build-macos-apps/packaging-notarization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [signing-entitlements](skills/openai/build-macos-apps/signing-entitlements/SKILL.md) | `skills/openai/build-macos-apps/signing-entitlements` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [swiftpm-macos](skills/openai/build-macos-apps/swiftpm-macos/SKILL.md) | `skills/openai/build-macos-apps/swiftpm-macos` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [swiftui-patterns](skills/openai/build-macos-apps/swiftui-patterns/SKILL.md) | `skills/openai/build-macos-apps/swiftui-patterns` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [telemetry](skills/openai/build-macos-apps/telemetry/SKILL.md) | `skills/openai/build-macos-apps/telemetry` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [test-triage](skills/openai/build-macos-apps/test-triage/SKILL.md) | `skills/openai/build-macos-apps/test-triage` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [view-refactor](skills/openai/build-macos-apps/view-refactor/SKILL.md) | `skills/openai/build-macos-apps/view-refactor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [window-management](skills/openai/build-macos-apps/window-management/SKILL.md) | `skills/openai/build-macos-apps/window-management` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-macos-apps |  |
| [frontend-app-builder](skills/openai/build-web-apps/frontend-app-builder/SKILL.md) | `skills/openai/build-web-apps/frontend-app-builder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-apps |  |
| [frontend-testing-debugging](skills/openai/build-web-apps/frontend-testing-debugging/SKILL.md) | `skills/openai/build-web-apps/frontend-testing-debugging` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-apps |  |
| [react-best-practices](skills/openai/build-web-apps/react-best-practices/SKILL.md) | `skills/openai/build-web-apps/react-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-apps | preferred copy |
| [shadcn](skills/openai/build-web-apps/shadcn-best-practices/SKILL.md) | `skills/openai/build-web-apps/shadcn-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-apps | preferred copy |
| [stripe-best-practices](skills/openai/build-web-apps/stripe-best-practices/SKILL.md) | `skills/openai/build-web-apps/stripe-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-apps | preferred copy |
| [supabase-postgres-best-practices](skills/openai/build-web-apps/supabase-best-practices/SKILL.md) | `skills/openai/build-web-apps/supabase-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-apps | preferred copy |
| [accessibility-and-inclusive-visualization](skills/openai/build-web-data-visualization/accessibility-and-inclusive-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/accessibility-and-inclusive-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [canvas2d-data-visualization](skills/openai/build-web-data-visualization/canvas2d-data-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/canvas2d-data-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [d3-data-visualization](skills/openai/build-web-data-visualization/d3-data-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/d3-data-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [dashboards-and-real-time-visualization](skills/openai/build-web-data-visualization/dashboards-and-real-time-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/dashboards-and-real-time-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [data-visualization](skills/openai/build-web-data-visualization/data-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/data-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [gantt-chart-visualization](skills/openai/build-web-data-visualization/gantt-chart-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/gantt-chart-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [geospatial-and-cartographic-visualization](skills/openai/build-web-data-visualization/geospatial-and-cartographic-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/geospatial-and-cartographic-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [grammar-of-graphics-and-declarative-visualization](skills/openai/build-web-data-visualization/grammar-of-graphics-and-declarative-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/grammar-of-graphics-and-declarative-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [node-link-and-diagram-layout](skills/openai/build-web-data-visualization/node-link-and-diagram-layout/SKILL.md) | `skills/openai/build-web-data-visualization/node-link-and-diagram-layout` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [react-and-nextjs-data-visualization](skills/openai/build-web-data-visualization/react-and-nextjs-data-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/react-and-nextjs-data-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [reports-pdfs-and-slide-automation](skills/openai/build-web-data-visualization/reports-pdfs-and-slide-automation/SKILL.md) | `skills/openai/build-web-data-visualization/reports-pdfs-and-slide-automation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [scrollytelling-and-parallax-data-visualization](skills/openai/build-web-data-visualization/scrollytelling-and-parallax-data-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/scrollytelling-and-parallax-data-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [statistical-and-uncertainty-visualization](skills/openai/build-web-data-visualization/statistical-and-uncertainty-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/statistical-and-uncertainty-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [testing-data-visualizations](skills/openai/build-web-data-visualization/testing-data-visualizations/SKILL.md) | `skills/openai/build-web-data-visualization/testing-data-visualizations` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [threejs-data-visualization](skills/openai/build-web-data-visualization/threejs-data-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/threejs-data-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [typescript-data-visualization-engineering](skills/openai/build-web-data-visualization/typescript-data-visualization-engineering/SKILL.md) | `skills/openai/build-web-data-visualization/typescript-data-visualization-engineering` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [uml-and-software-architecture-visualization](skills/openai/build-web-data-visualization/uml-and-software-architecture-visualization/SKILL.md) | `skills/openai/build-web-data-visualization/uml-and-software-architecture-visualization` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [visualization-strategy-and-critique](skills/openai/build-web-data-visualization/visualization-strategy-and-critique/SKILL.md) | `skills/openai/build-web-data-visualization/visualization-strategy-and-critique` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, build-web-data-visualization |  |
| [canva-brand-check](skills/openai/canva/canva-brand-check/SKILL.md) | `skills/openai/canva/canva-brand-check` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-branded-presentation](skills/openai/canva/canva-branded-presentation/SKILL.md) | `skills/openai/canva/canva-branded-presentation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-bulk-create](skills/openai/canva/canva-bulk-create/SKILL.md) | `skills/openai/canva/canva-bulk-create` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-design-feedback](skills/openai/canva/canva-design-feedback/SKILL.md) | `skills/openai/canva/canva-design-feedback` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-edit-design](skills/openai/canva/canva-edit-design/SKILL.md) | `skills/openai/canva/canva-edit-design` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-implement-feedback](skills/openai/canva/canva-implement-feedback/SKILL.md) | `skills/openai/canva/canva-implement-feedback` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-resize-for-social-media](skills/openai/canva/canva-resize-for-social-media/SKILL.md) | `skills/openai/canva/canva-resize-for-social-media` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [canva-translate-design](skills/openai/canva/canva-translate-design/SKILL.md) | `skills/openai/canva/canva-translate-design` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, canva |  |
| [connect-chatcut-desktop](skills/openai/chatcut/connect-chatcut-desktop/SKILL.md) | `skills/openai/chatcut/connect-chatcut-desktop` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, chatcut |  |
| [circleci-builds](skills/openai/circleci/builds/SKILL.md) | `skills/openai/circleci/builds` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, circleci |  |
| [chunk](skills/openai/circleci/chunk/SKILL.md) | `skills/openai/circleci/chunk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, circleci |  |
| [circleci-cli](skills/openai/circleci/cli/SKILL.md) | `skills/openai/circleci/cli` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, circleci |  |
| [circleci-config](skills/openai/circleci/config/SKILL.md) | `skills/openai/circleci/config` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, circleci |  |
| [agents-sdk](skills/openai/cloudflare/agents-sdk/SKILL.md) | `skills/openai/cloudflare/agents-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare | duplicate of [agents-sdk](skills/cloudflare/agents-sdk/SKILL.md) |
| [building-ai-agent-on-cloudflare](skills/openai/cloudflare/building-ai-agent-on-cloudflare/SKILL.md) | `skills/openai/cloudflare/building-ai-agent-on-cloudflare` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare |  |
| [building-mcp-server-on-cloudflare](skills/openai/cloudflare/building-mcp-server-on-cloudflare/SKILL.md) | `skills/openai/cloudflare/building-mcp-server-on-cloudflare` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare |  |
| [cloudflare](skills/openai/cloudflare/cloudflare/SKILL.md) | `skills/openai/cloudflare/cloudflare` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare | duplicate of [cloudflare](skills/cloudflare/cloudflare/SKILL.md) |
| [durable-objects](skills/openai/cloudflare/durable-objects/SKILL.md) | `skills/openai/cloudflare/durable-objects` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare | duplicate of [durable-objects](skills/cloudflare/durable-objects/SKILL.md) |
| [sandbox-sdk](skills/openai/cloudflare/sandbox-sdk/SKILL.md) | `skills/openai/cloudflare/sandbox-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare |  |
| [web-perf](skills/openai/cloudflare/web-perf/SKILL.md) | `skills/openai/cloudflare/web-perf` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare | duplicate of [web-perf](skills/cloudflare/web-perf/SKILL.md) |
| [workers-best-practices](skills/openai/cloudflare/workers-best-practices/SKILL.md) | `skills/openai/cloudflare/workers-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare | duplicate of [workers-best-practices](skills/cloudflare/workers-best-practices/SKILL.md) |
| [wrangler](skills/openai/cloudflare/wrangler/SKILL.md) | `skills/openai/cloudflare/wrangler` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, cloudflare | duplicate of [wrangler](skills/cloudflare/wrangler/SKILL.md) |
| [code-review](skills/openai/coderabbit/coderabbit-review/SKILL.md) | `skills/openai/coderabbit/coderabbit-review` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, coderabbit | duplicate of [code-review](skills/mattpocock/code-review/SKILL.md) |
| [assess-patch-risk](skills/openai/codex-security/assess-patch-risk/SKILL.md) | `skills/openai/codex-security/assess-patch-risk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [attack-path-analysis](skills/openai/codex-security/attack-path-analysis/SKILL.md) | `skills/openai/codex-security/attack-path-analysis` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [check-skills](skills/openai/codex-security/check-skills/SKILL.md) | `skills/openai/codex-security/check-skills` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [cloud-findings](skills/openai/codex-security/cloud-findings/SKILL.md) | `skills/openai/codex-security/cloud-findings` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security |  |
| [deep-security-scan](skills/openai/codex-security/deep-security-scan/SKILL.md) | `skills/openai/codex-security/deep-security-scan` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [define-security-policy](skills/openai/codex-security/define-security-policy/SKILL.md) | `skills/openai/codex-security/define-security-policy` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [finding-discovery](skills/openai/codex-security/finding-discovery/SKILL.md) | `skills/openai/codex-security/finding-discovery` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [fix-finding](skills/openai/codex-security/fix-finding/SKILL.md) | `skills/openai/codex-security/fix-finding` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [propose-security-hardening](skills/openai/codex-security/propose-security-hardening/SKILL.md) | `skills/openai/codex-security/propose-security-hardening` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [publish-findings](skills/openai/codex-security/publish-findings/SKILL.md) | `skills/openai/codex-security/publish-findings` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security |  |
| [resolve-dependency-alert](skills/openai/codex-security/resolve-dependency-alert/SKILL.md) | `skills/openai/codex-security/resolve-dependency-alert` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [security-diff-scan](skills/openai/codex-security/security-diff-scan/SKILL.md) | `skills/openai/codex-security/security-diff-scan` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [security-scan](skills/openai/codex-security/security-scan/SKILL.md) | `skills/openai/codex-security/security-scan` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [threat-model](skills/openai/codex-security/threat-model/SKILL.md) | `skills/openai/codex-security/threat-model` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [threat-model-visualize](skills/openai/codex-security/threat-model-visualize/SKILL.md) | `skills/openai/codex-security/threat-model-visualize` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [track-findings](skills/openai/codex-security/track-findings/SKILL.md) | `skills/openai/codex-security/track-findings` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security |  |
| [triage-finding](skills/openai/codex-security/triage-finding/SKILL.md) | `skills/openai/codex-security/triage-finding` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [validation](skills/openai/codex-security/validation/SKILL.md) | `skills/openai/codex-security/validation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [verify-fix](skills/openai/codex-security/verify-fix/SKILL.md) | `skills/openai/codex-security/verify-fix` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [vulnerability-writeup](skills/openai/codex-security/vulnerability-writeup/SKILL.md) | `skills/openai/codex-security/vulnerability-writeup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, codex-security | preferred copy |
| [intake](skills/openai/creative-production/intake/SKILL.md) | `skills/openai/creative-production/intake` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, creative-production |  |
| [produce](skills/openai/creative-production/produce/SKILL.md) | `skills/openai/creative-production/produce` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, creative-production |  |
| [analyze-data-quality](skills/openai/data-analytics/analyze-data-quality/SKILL.md) | `skills/openai/data-analytics/analyze-data-quality` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [build-dashboard](skills/openai/data-analytics/build-dashboard/SKILL.md) | `skills/openai/data-analytics/build-dashboard` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [build-report](skills/openai/data-analytics/build-report/SKILL.md) | `skills/openai/data-analytics/build-report` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [report-to-google-doc](skills/openai/data-analytics/build-report/report-to-google-doc/SKILL.md) | `skills/openai/data-analytics/build-report/report-to-google-doc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics, build-report |  |
| [report-to-google-slides](skills/openai/data-analytics/build-report/report-to-google-slides/SKILL.md) | `skills/openai/data-analytics/build-report/report-to-google-slides` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics, build-report |  |
| [report-to-pdf](skills/openai/data-analytics/build-report/report-to-pdf/SKILL.md) | `skills/openai/data-analytics/build-report/report-to-pdf` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics, build-report |  |
| [create-data-context](skills/openai/data-analytics/create-data-context/SKILL.md) | `skills/openai/data-analytics/create-data-context` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [design-kpis](skills/openai/data-analytics/design-kpis/SKILL.md) | `skills/openai/data-analytics/design-kpis` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [gather-business-context](skills/openai/data-analytics/gather-business-context/SKILL.md) | `skills/openai/data-analytics/gather-business-context` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [index](skills/openai/data-analytics/index/SKILL.md) | `skills/openai/data-analytics/index` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics | preferred copy |
| [jupyter-notebooks](skills/openai/data-analytics/jupyter-notebooks/SKILL.md) | `skills/openai/data-analytics/jupyter-notebooks` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [kpi-reporting](skills/openai/data-analytics/kpi-reporting/SKILL.md) | `skills/openai/data-analytics/kpi-reporting` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [market-sizing](skills/openai/data-analytics/market-sizing/SKILL.md) | `skills/openai/data-analytics/market-sizing` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [metric-diagnostics](skills/openai/data-analytics/metric-diagnostics/SKILL.md) | `skills/openai/data-analytics/metric-diagnostics` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [product-business-analysis](skills/openai/data-analytics/product-business-analysis/SKILL.md) | `skills/openai/data-analytics/product-business-analysis` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [publish-artifact-to-sites](skills/openai/data-analytics/publish-artifact-to-sites/SKILL.md) | `skills/openai/data-analytics/publish-artifact-to-sites` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [validate-data](skills/openai/data-analytics/validate-data/SKILL.md) | `skills/openai/data-analytics/validate-data` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [visualize-data](skills/openai/data-analytics/visualize-data/SKILL.md) | `skills/openai/data-analytics/visualize-data` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, data-analytics |  |
| [csr-hosted-assessment](skills/openai/daybreak-red-team/csr-hosted-assessment/SKILL.md) | `skills/openai/daybreak-red-team/csr-hosted-assessment` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, daybreak-red-team |  |
| [csr-prepare-campaign](skills/openai/daybreak-red-team/csr-prepare-campaign/SKILL.md) | `skills/openai/daybreak-red-team/csr-prepare-campaign` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, daybreak-red-team |  |
| [csr-run-campaign](skills/openai/daybreak-red-team/csr-run-campaign/SKILL.md) | `skills/openai/daybreak-red-team/csr-run-campaign` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, daybreak-red-team |  |
| [csr-support-bundle](skills/openai/daybreak-red-team/csr-support-bundle/SKILL.md) | `skills/openai/daybreak-red-team/csr-support-bundle` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, daybreak-red-team |  |
| [csr-view-saved-run](skills/openai/daybreak-red-team/csr-view-saved-run/SKILL.md) | `skills/openai/daybreak-red-team/csr-view-saved-run` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, daybreak-red-team |  |
| [assess-patch-risk](skills/openai/defense-factory/assess-patch-risk/SKILL.md) | `skills/openai/defense-factory/assess-patch-risk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [assess-patch-risk](skills/openai/codex-security/assess-patch-risk/SKILL.md) |
| [attack-path-analysis](skills/openai/defense-factory/attack-path-analysis/SKILL.md) | `skills/openai/defense-factory/attack-path-analysis` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [attack-path-analysis](skills/openai/codex-security/attack-path-analysis/SKILL.md) |
| [chain-findings](skills/openai/defense-factory/chain-findings/SKILL.md) | `skills/openai/defense-factory/chain-findings` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory |  |
| [check-skills](skills/openai/defense-factory/check-skills/SKILL.md) | `skills/openai/defense-factory/check-skills` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [check-skills](skills/openai/codex-security/check-skills/SKILL.md) |
| [deep-security-scan](skills/openai/defense-factory/deep-security-scan/SKILL.md) | `skills/openai/defense-factory/deep-security-scan` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [deep-security-scan](skills/openai/codex-security/deep-security-scan/SKILL.md) |
| [define-security-policy](skills/openai/defense-factory/define-security-policy/SKILL.md) | `skills/openai/defense-factory/define-security-policy` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [define-security-policy](skills/openai/codex-security/define-security-policy/SKILL.md) |
| [encryption-pqc-audit](skills/openai/defense-factory/encryption-pqc-audit/SKILL.md) | `skills/openai/defense-factory/encryption-pqc-audit` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory |  |
| [finding-discovery](skills/openai/defense-factory/finding-discovery/SKILL.md) | `skills/openai/defense-factory/finding-discovery` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [finding-discovery](skills/openai/codex-security/finding-discovery/SKILL.md) |
| [fix-finding](skills/openai/defense-factory/fix-finding/SKILL.md) | `skills/openai/defense-factory/fix-finding` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [fix-finding](skills/openai/codex-security/fix-finding/SKILL.md) |
| [fix-finding-multipass](skills/openai/defense-factory/fix-finding-multipass/SKILL.md) | `skills/openai/defense-factory/fix-finding-multipass` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory |  |
| [optimize-container](skills/openai/defense-factory/optimize-container/SKILL.md) | `skills/openai/defense-factory/optimize-container` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory |  |
| [propose-security-hardening](skills/openai/defense-factory/propose-security-hardening/SKILL.md) | `skills/openai/defense-factory/propose-security-hardening` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [propose-security-hardening](skills/openai/codex-security/propose-security-hardening/SKILL.md) |
| [resolve-dependency-alert](skills/openai/defense-factory/resolve-dependency-alert/SKILL.md) | `skills/openai/defense-factory/resolve-dependency-alert` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [resolve-dependency-alert](skills/openai/codex-security/resolve-dependency-alert/SKILL.md) |
| [security-diff-scan](skills/openai/defense-factory/security-diff-scan/SKILL.md) | `skills/openai/defense-factory/security-diff-scan` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [security-diff-scan](skills/openai/codex-security/security-diff-scan/SKILL.md) |
| [security-references](skills/openai/defense-factory/security-references/SKILL.md) | `skills/openai/defense-factory/security-references` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory |  |
| [security-scan](skills/openai/defense-factory/security-scan/SKILL.md) | `skills/openai/defense-factory/security-scan` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [security-scan](skills/openai/codex-security/security-scan/SKILL.md) |
| [threat-model](skills/openai/defense-factory/threat-model/SKILL.md) | `skills/openai/defense-factory/threat-model` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [threat-model](skills/openai/codex-security/threat-model/SKILL.md) |
| [threat-model-visualize](skills/openai/defense-factory/threat-model-visualize/SKILL.md) | `skills/openai/defense-factory/threat-model-visualize` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [threat-model-visualize](skills/openai/codex-security/threat-model-visualize/SKILL.md) |
| [triage-finding](skills/openai/defense-factory/triage-finding/SKILL.md) | `skills/openai/defense-factory/triage-finding` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [triage-finding](skills/openai/codex-security/triage-finding/SKILL.md) |
| [validation](skills/openai/defense-factory/validation/SKILL.md) | `skills/openai/defense-factory/validation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [validation](skills/openai/codex-security/validation/SKILL.md) |
| [verify-fix](skills/openai/defense-factory/verify-fix/SKILL.md) | `skills/openai/defense-factory/verify-fix` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [verify-fix](skills/openai/codex-security/verify-fix/SKILL.md) |
| [vulnerability-writeup](skills/openai/defense-factory/vulnerability-writeup/SKILL.md) | `skills/openai/defense-factory/vulnerability-writeup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, defense-factory | duplicate of [vulnerability-writeup](skills/openai/codex-security/vulnerability-writeup/SKILL.md) |
| [clean-up-dropbox-content](skills/openai/dropbox/clean-up-dropbox-content/SKILL.md) | `skills/openai/dropbox/clean-up-dropbox-content` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, dropbox |  |
| [collect-files-with-request](skills/openai/dropbox/collect-files-with-request/SKILL.md) | `skills/openai/dropbox/collect-files-with-request` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, dropbox |  |
| [find-dropbox-content](skills/openai/dropbox/find-dropbox-content/SKILL.md) | `skills/openai/dropbox/find-dropbox-content` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, dropbox |  |
| [inspect-dropbox-file](skills/openai/dropbox/inspect-dropbox-file/SKILL.md) | `skills/openai/dropbox/inspect-dropbox-file` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, dropbox |  |
| [organize-dropbox-folder](skills/openai/dropbox/organize-dropbox-folder/SKILL.md) | `skills/openai/dropbox/organize-dropbox-folder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, dropbox |  |
| [share-dropbox-content](skills/openai/dropbox/share-dropbox-content/SKILL.md) | `skills/openai/dropbox/share-dropbox-content` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, dropbox |  |
| [building-native-ui](skills/openai/expo/building-native-ui/SKILL.md) | `skills/openai/expo/building-native-ui` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [codex-expo-run-actions](skills/openai/expo/codex-expo-run-actions/SKILL.md) | `skills/openai/expo/codex-expo-run-actions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [expo-api-routes](skills/openai/expo/expo-api-routes/SKILL.md) | `skills/openai/expo/expo-api-routes` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [expo-cicd-workflows](skills/openai/expo/expo-cicd-workflows/SKILL.md) | `skills/openai/expo/expo-cicd-workflows` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [expo-deployment](skills/openai/expo/expo-deployment/SKILL.md) | `skills/openai/expo/expo-deployment` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [expo-dev-client](skills/openai/expo/expo-dev-client/SKILL.md) | `skills/openai/expo/expo-dev-client` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo | duplicate of [expo-dev-client](skills/expo/expo-dev-client/SKILL.md) |
| [expo-module](skills/openai/expo/expo-module/SKILL.md) | `skills/openai/expo/expo-module` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo | duplicate of [expo-module](skills/expo/expo-module/SKILL.md) |
| [expo-tailwind-setup](skills/openai/expo/expo-tailwind-setup/SKILL.md) | `skills/openai/expo/expo-tailwind-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [expo-ui-jetpack-compose](skills/openai/expo/expo-ui-jetpack-compose/SKILL.md) | `skills/openai/expo/expo-ui-jetpack-compose` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [expo-ui-swift-ui](skills/openai/expo/expo-ui-swift-ui/SKILL.md) | `skills/openai/expo/expo-ui-swift-ui` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [native-data-fetching](skills/openai/expo/native-data-fetching/SKILL.md) | `skills/openai/expo/native-data-fetching` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [upgrading-expo](skills/openai/expo/upgrading-expo/SKILL.md) | `skills/openai/expo/upgrading-expo` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [use-dom](skills/openai/expo/use-dom/SKILL.md) | `skills/openai/expo/use-dom` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, expo |  |
| [figma-code-connect](skills/openai/figma/figma-code-connect/SKILL.md) | `skills/openai/figma/figma-code-connect` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-create-new-file](skills/openai/figma/figma-create-new-file/SKILL.md) | `skills/openai/figma/figma-create-new-file` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-design-to-code](skills/openai/figma/figma-design-to-code/SKILL.md) | `skills/openai/figma/figma-design-to-code` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-generate-design](skills/openai/figma/figma-generate-design/SKILL.md) | `skills/openai/figma/figma-generate-design` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-generate-diagram](skills/openai/figma/figma-generate-diagram/SKILL.md) | `skills/openai/figma/figma-generate-diagram` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-generate-library](skills/openai/figma/figma-generate-library/SKILL.md) | `skills/openai/figma/figma-generate-library` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-implement-motion](skills/openai/figma/figma-implement-motion/SKILL.md) | `skills/openai/figma/figma-implement-motion` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-swiftui](skills/openai/figma/figma-swiftui/SKILL.md) | `skills/openai/figma/figma-swiftui` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-use](skills/openai/figma/figma-use/SKILL.md) | `skills/openai/figma/figma-use` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-use-figjam](skills/openai/figma/figma-use-figjam/SKILL.md) | `skills/openai/figma/figma-use-figjam` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-use-motion](skills/openai/figma/figma-use-motion/SKILL.md) | `skills/openai/figma/figma-use-motion` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [figma-use-slides](skills/openai/figma/figma-use-slides/SKILL.md) | `skills/openai/figma/figma-use-slides` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, figma |  |
| [game-playtest](skills/openai/game-studio/game-playtest/SKILL.md) | `skills/openai/game-studio/game-playtest` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [game-studio](skills/openai/game-studio/game-studio/SKILL.md) | `skills/openai/game-studio/game-studio` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [game-ui-frontend](skills/openai/game-studio/game-ui-frontend/SKILL.md) | `skills/openai/game-studio/game-ui-frontend` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [phaser-2d-game](skills/openai/game-studio/phaser-2d-game/SKILL.md) | `skills/openai/game-studio/phaser-2d-game` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [react-three-fiber-game](skills/openai/game-studio/react-three-fiber-game/SKILL.md) | `skills/openai/game-studio/react-three-fiber-game` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [sprite-pipeline](skills/openai/game-studio/sprite-pipeline/SKILL.md) | `skills/openai/game-studio/sprite-pipeline` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [three-webgl-game](skills/openai/game-studio/three-webgl-game/SKILL.md) | `skills/openai/game-studio/three-webgl-game` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [web-3d-asset-pipeline](skills/openai/game-studio/web-3d-asset-pipeline/SKILL.md) | `skills/openai/game-studio/web-3d-asset-pipeline` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [web-game-foundations](skills/openai/game-studio/web-game-foundations/SKILL.md) | `skills/openai/game-studio/web-game-foundations` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, game-studio |  |
| [google-docs](skills/openai/google-drive/google-docs/SKILL.md) | `skills/openai/google-drive/google-docs` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, google-drive |  |
| [google-drive](skills/openai/google-drive/google-drive/SKILL.md) | `skills/openai/google-drive/google-drive` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, google-drive |  |
| [google-drive-comments](skills/openai/google-drive/google-drive-comments/SKILL.md) | `skills/openai/google-drive/google-drive-comments` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, google-drive |  |
| [google-sheets](skills/openai/google-drive/google-sheets/SKILL.md) | `skills/openai/google-drive/google-sheets` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, google-drive |  |
| [google-slides](skills/openai/google-drive/google-slides/SKILL.md) | `skills/openai/google-drive/google-slides` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, google-drive |  |
| [faceless-channel](skills/openai/higgsfield/faceless-channel/SKILL.md) | `skills/openai/higgsfield/faceless-channel` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, higgsfield |  |
| [narrator](skills/openai/higgsfield/narrator/SKILL.md) | `skills/openai/higgsfield/narrator` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, higgsfield |  |
| [subtitles](skills/openai/higgsfield/subtitles/SKILL.md) | `skills/openai/higgsfield/subtitles` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, higgsfield |  |
| [gsap](skills/openai/hyperframes/gsap/SKILL.md) | `skills/openai/hyperframes/gsap` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, hyperframes |  |
| [hyperframes](skills/openai/hyperframes/hyperframes/SKILL.md) | `skills/openai/hyperframes/hyperframes` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, hyperframes |  |
| [hyperframes-cli](skills/openai/hyperframes/hyperframes-cli/SKILL.md) | `skills/openai/hyperframes/hyperframes-cli` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, hyperframes |  |
| [hyperframes-registry](skills/openai/hyperframes/hyperframes-registry/SKILL.md) | `skills/openai/hyperframes/hyperframes-registry` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, hyperframes |  |
| [website-to-hyperframes](skills/openai/hyperframes/website-to-hyperframes/SKILL.md) | `skills/openai/hyperframes/website-to-hyperframes` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, hyperframes |  |
| [alphafold-skill](skills/openai/life-science-research/alphafold-skill/SKILL.md) | `skills/openai/life-science-research/alphafold-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [bgee-skill](skills/openai/life-science-research/bgee-skill/SKILL.md) | `skills/openai/life-science-research/bgee-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [bindingdb-skill](skills/openai/life-science-research/bindingdb-skill/SKILL.md) | `skills/openai/life-science-research/bindingdb-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [biobankjapan-phewas-skill](skills/openai/life-science-research/biobankjapan-phewas-skill/SKILL.md) | `skills/openai/life-science-research/biobankjapan-phewas-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [biorxiv-skill](skills/openai/life-science-research/biorxiv-skill/SKILL.md) | `skills/openai/life-science-research/biorxiv-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [biostudies-arrayexpress-skill](skills/openai/life-science-research/biostudies-arrayexpress-skill/SKILL.md) | `skills/openai/life-science-research/biostudies-arrayexpress-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [cbioportal-skill](skills/openai/life-science-research/cbioportal-skill/SKILL.md) | `skills/openai/life-science-research/cbioportal-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [cellxgene-skill](skills/openai/life-science-research/cellxgene-skill/SKILL.md) | `skills/openai/life-science-research/cellxgene-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [chebi-skill](skills/openai/life-science-research/chebi-skill/SKILL.md) | `skills/openai/life-science-research/chebi-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [chembl-skill](skills/openai/life-science-research/chembl-skill/SKILL.md) | `skills/openai/life-science-research/chembl-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [civic-skill](skills/openai/life-science-research/civic-skill/SKILL.md) | `skills/openai/life-science-research/civic-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [clinicaltrials-skill](skills/openai/life-science-research/clinicaltrials-skill/SKILL.md) | `skills/openai/life-science-research/clinicaltrials-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [clinvar-variation-skill](skills/openai/life-science-research/clinvar-variation-skill/SKILL.md) | `skills/openai/life-science-research/clinvar-variation-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [efo-ontology-skill](skills/openai/life-science-research/efo-ontology-skill/SKILL.md) | `skills/openai/life-science-research/efo-ontology-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [encode-skill](skills/openai/life-science-research/encode-skill/SKILL.md) | `skills/openai/life-science-research/encode-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ensembl-skill](skills/openai/life-science-research/ensembl-skill/SKILL.md) | `skills/openai/life-science-research/ensembl-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [epigraphdb-skill](skills/openai/life-science-research/epigraphdb-skill/SKILL.md) | `skills/openai/life-science-research/epigraphdb-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [eqtl-catalogue-skill](skills/openai/life-science-research/eqtl-catalogue-skill/SKILL.md) | `skills/openai/life-science-research/eqtl-catalogue-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [eva-skill](skills/openai/life-science-research/eva-skill/SKILL.md) | `skills/openai/life-science-research/eva-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [finngen-phewas-skill](skills/openai/life-science-research/finngen-phewas-skill/SKILL.md) | `skills/openai/life-science-research/finngen-phewas-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [genebass-gene-burden-skill](skills/openai/life-science-research/genebass-gene-burden-skill/SKILL.md) | `skills/openai/life-science-research/genebass-gene-burden-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [gnomad-graphql-skill](skills/openai/life-science-research/gnomad-graphql-skill/SKILL.md) | `skills/openai/life-science-research/gnomad-graphql-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [gtex-eqtl-skill](skills/openai/life-science-research/gtex-eqtl-skill/SKILL.md) | `skills/openai/life-science-research/gtex-eqtl-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [gwas-catalog-skill](skills/openai/life-science-research/gwas-catalog-skill/SKILL.md) | `skills/openai/life-science-research/gwas-catalog-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [hmdb-skill](skills/openai/life-science-research/hmdb-skill/SKILL.md) | `skills/openai/life-science-research/hmdb-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [human-protein-atlas-skill](skills/openai/life-science-research/human-protein-atlas-skill/SKILL.md) | `skills/openai/life-science-research/human-protein-atlas-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ipd-skill](skills/openai/life-science-research/ipd-skill/SKILL.md) | `skills/openai/life-science-research/ipd-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [locus-to-gene-mapper-skill](skills/openai/life-science-research/locus-to-gene-mapper-skill/SKILL.md) | `skills/openai/life-science-research/locus-to-gene-mapper-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [metabolights-skill](skills/openai/life-science-research/metabolights-skill/SKILL.md) | `skills/openai/life-science-research/metabolights-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [mgnify-skill](skills/openai/life-science-research/mgnify-skill/SKILL.md) | `skills/openai/life-science-research/mgnify-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ncbi-blast-skill](skills/openai/life-science-research/ncbi-blast-skill/SKILL.md) | `skills/openai/life-science-research/ncbi-blast-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ncbi-clinicaltables-skill](skills/openai/life-science-research/ncbi-clinicaltables-skill/SKILL.md) | `skills/openai/life-science-research/ncbi-clinicaltables-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ncbi-datasets-skill](skills/openai/life-science-research/ncbi-datasets-skill/SKILL.md) | `skills/openai/life-science-research/ncbi-datasets-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ncbi-entrez-skill](skills/openai/life-science-research/ncbi-entrez-skill/SKILL.md) | `skills/openai/life-science-research/ncbi-entrez-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ncbi-pmc-skill](skills/openai/life-science-research/ncbi-pmc-skill/SKILL.md) | `skills/openai/life-science-research/ncbi-pmc-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [opentargets-skill](skills/openai/life-science-research/opentargets-skill/SKILL.md) | `skills/openai/life-science-research/opentargets-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [pharmgkb-skill](skills/openai/life-science-research/pharmgkb-skill/SKILL.md) | `skills/openai/life-science-research/pharmgkb-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [pride-skill](skills/openai/life-science-research/pride-skill/SKILL.md) | `skills/openai/life-science-research/pride-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [proteomexchange-skill](skills/openai/life-science-research/proteomexchange-skill/SKILL.md) | `skills/openai/life-science-research/proteomexchange-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [pubchem-pug-skill](skills/openai/life-science-research/pubchem-pug-skill/SKILL.md) | `skills/openai/life-science-research/pubchem-pug-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [quickgo-skill](skills/openai/life-science-research/quickgo-skill/SKILL.md) | `skills/openai/life-science-research/quickgo-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [rcsb-pdb-skill](skills/openai/life-science-research/rcsb-pdb-skill/SKILL.md) | `skills/openai/life-science-research/rcsb-pdb-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [reactome-skill](skills/openai/life-science-research/reactome-skill/SKILL.md) | `skills/openai/life-science-research/reactome-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [research-router-skill](skills/openai/life-science-research/research-router-skill/SKILL.md) | `skills/openai/life-science-research/research-router-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [rhea-skill](skills/openai/life-science-research/rhea-skill/SKILL.md) | `skills/openai/life-science-research/rhea-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [rnacentral-skill](skills/openai/life-science-research/rnacentral-skill/SKILL.md) | `skills/openai/life-science-research/rnacentral-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [string-skill](skills/openai/life-science-research/string-skill/SKILL.md) | `skills/openai/life-science-research/string-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [tpmi-phewas-skill](skills/openai/life-science-research/tpmi-phewas-skill/SKILL.md) | `skills/openai/life-science-research/tpmi-phewas-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [ukb-topmed-phewas-skill](skills/openai/life-science-research/ukb-topmed-phewas-skill/SKILL.md) | `skills/openai/life-science-research/ukb-topmed-phewas-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [uniprot-skill](skills/openai/life-science-research/uniprot-skill/SKILL.md) | `skills/openai/life-science-research/uniprot-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, life-science-research |  |
| [magicpath](skills/openai/magicpath/magicpath/SKILL.md) | `skills/openai/magicpath/magicpath` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, magicpath |  |
| [dashboard-expert](skills/openai/mixpanel-headless/dashboard-expert/SKILL.md) | `skills/openai/mixpanel-headless/dashboard-expert` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, mixpanel-headless |  |
| [mixpanel-auth](skills/openai/mixpanel-headless/mixpanel-auth/SKILL.md) | `skills/openai/mixpanel-headless/mixpanel-auth` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, mixpanel-headless |  |
| [mixpanelyst](skills/openai/mixpanel-headless/mixpanelyst/SKILL.md) | `skills/openai/mixpanel-headless/mixpanelyst` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, mixpanel-headless |  |
| [mixpanel-headless-setup](skills/openai/mixpanel-headless/setup/SKILL.md) | `skills/openai/mixpanel-headless/setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, mixpanel-headless |  |
| [ngs-amplicon-microbiome](skills/openai/ngs-analysis/ngs-amplicon-microbiome/SKILL.md) | `skills/openai/ngs-analysis/ngs-amplicon-microbiome` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-analysis-router](skills/openai/ngs-analysis/ngs-analysis-router/SKILL.md) | `skills/openai/ngs-analysis/ngs-analysis-router` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-atacseq-peaks-qc](skills/openai/ngs-analysis/ngs-atacseq-peaks-qc/SKILL.md) | `skills/openai/ngs-analysis/ngs-atacseq-peaks-qc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-bcl-to-fastq](skills/openai/ngs-analysis/ngs-bcl-to-fastq/SKILL.md) | `skills/openai/ngs-analysis/ngs-bcl-to-fastq` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-bulk-rnaseq](skills/openai/ngs-analysis/ngs-bulk-rnaseq/SKILL.md) | `skills/openai/ngs-analysis/ngs-bulk-rnaseq` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-bulk-rnaseq-counts-qc](skills/openai/ngs-analysis/ngs-bulk-rnaseq-counts-qc/SKILL.md) | `skills/openai/ngs-analysis/ngs-bulk-rnaseq-counts-qc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-bulk-rnaseq-differential-expression](skills/openai/ngs-analysis/ngs-bulk-rnaseq-differential-expression/SKILL.md) | `skills/openai/ngs-analysis/ngs-bulk-rnaseq-differential-expression` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-chip-cutrun-peaks-qc](skills/openai/ngs-analysis/ngs-chip-cutrun-peaks-qc/SKILL.md) | `skills/openai/ngs-analysis/ngs-chip-cutrun-peaks-qc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-dna-germline-variants](skills/openai/ngs-analysis/ngs-dna-germline-variants/SKILL.md) | `skills/openai/ngs-analysis/ngs-dna-germline-variants` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-dna-somatic-variants](skills/openai/ngs-analysis/ngs-dna-somatic-variants/SKILL.md) | `skills/openai/ngs-analysis/ngs-dna-somatic-variants` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-dna-umi-panel-variants](skills/openai/ngs-analysis/ngs-dna-umi-panel-variants/SKILL.md) | `skills/openai/ngs-analysis/ngs-dna-umi-panel-variants` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-dna-variant-calling](skills/openai/ngs-analysis/ngs-dna-variant-calling/SKILL.md) | `skills/openai/ngs-analysis/ngs-dna-variant-calling` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-epigenomics-peaks](skills/openai/ngs-analysis/ngs-epigenomics-peaks/SKILL.md) | `skills/openai/ngs-analysis/ngs-epigenomics-peaks` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-fastq-qc](skills/openai/ngs-analysis/ngs-fastq-qc/SKILL.md) | `skills/openai/ngs-analysis/ngs-fastq-qc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-runtime-env](skills/openai/ngs-analysis/ngs-runtime-env/SKILL.md) | `skills/openai/ngs-analysis/ngs-runtime-env` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-scrna-seq](skills/openai/ngs-analysis/ngs-scrna-seq/SKILL.md) | `skills/openai/ngs-analysis/ngs-scrna-seq` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [ngs-shotgun-metagenomics](skills/openai/ngs-analysis/ngs-shotgun-metagenomics/SKILL.md) | `skills/openai/ngs-analysis/ngs-shotgun-metagenomics` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [scrna-seq-qc](skills/openai/ngs-analysis/scrna-seq-qc/SKILL.md) | `skills/openai/ngs-analysis/scrna-seq-qc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, ngs-analysis |  |
| [notion-knowledge-capture](skills/openai/notion/notion-knowledge-capture/SKILL.md) | `skills/openai/notion/notion-knowledge-capture` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, notion |  |
| [notion-meeting-intelligence](skills/openai/notion/notion-meeting-intelligence/SKILL.md) | `skills/openai/notion/notion-meeting-intelligence` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, notion |  |
| [notion-research-documentation](skills/openai/notion/notion-research-documentation/SKILL.md) | `skills/openai/notion/notion-research-documentation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, notion |  |
| [notion-spec-to-implementation](skills/openai/notion/notion-spec-to-implementation/SKILL.md) | `skills/openai/notion/notion-spec-to-implementation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, notion |  |
| [aiq-deploy](skills/openai/nvidia/aiq-deploy/SKILL.md) | `skills/openai/nvidia/aiq-deploy` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [aiq-research](skills/openai/nvidia/aiq-research/SKILL.md) | `skills/openai/nvidia/aiq-research` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [cuopt-user-rules](skills/openai/nvidia/cuopt-user-rules/SKILL.md) | `skills/openai/nvidia/cuopt-user-rules` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [dynamo-interconnect-check](skills/openai/nvidia/dynamo-interconnect-check/SKILL.md) | `skills/openai/nvidia/dynamo-interconnect-check` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [dynamo-router-starter](skills/openai/nvidia/dynamo-router-starter/SKILL.md) | `skills/openai/nvidia/dynamo-router-starter` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [nemoclaw-user-get-started](skills/openai/nvidia/nemoclaw-user-get-started/SKILL.md) | `skills/openai/nvidia/nemoclaw-user-get-started` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [nvidia-skill-finder](skills/openai/nvidia/nvidia-skill-finder/SKILL.md) | `skills/openai/nvidia/nvidia-skill-finder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [omniverse-cad-to-simready](skills/openai/nvidia/omniverse-cad-to-simready/SKILL.md) | `skills/openai/nvidia/omniverse-cad-to-simready` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [omniverse-realtime-viewer](skills/openai/nvidia/omniverse-realtime-viewer/SKILL.md) | `skills/openai/nvidia/omniverse-realtime-viewer` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [omniverse-usd-performance-tuning](skills/openai/nvidia/omniverse-usd-performance-tuning/SKILL.md) | `skills/openai/nvidia/omniverse-usd-performance-tuning` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [physical-ai-infrastructure-setup-and-resilient-scaling](skills/openai/nvidia/physical-ai-infrastructure-setup-and-resilient-scaling/SKILL.md) | `skills/openai/nvidia/physical-ai-infrastructure-setup-and-resilient-scaling` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [physical-ai-neural-reconstruction](skills/openai/nvidia/physical-ai-neural-reconstruction/SKILL.md) | `skills/openai/nvidia/physical-ai-neural-reconstruction` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, nvidia |  |
| [openai-ads-conversions-setup](skills/openai/openai-ads-conversions/openai-ads-conversions-setup/SKILL.md) | `skills/openai/openai-ads-conversions/openai-ads-conversions-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, openai-ads-conversions |  |
| [agents-sdk](skills/openai/openai-developers/agents-sdk/SKILL.md) | `skills/openai/openai-developers/agents-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, openai-developers | duplicate of [agents-sdk](skills/cloudflare/agents-sdk/SKILL.md) |
| [build-chatgpt-app](skills/openai/openai-developers/build-chatgpt-app/SKILL.md) | `skills/openai/openai-developers/build-chatgpt-app` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, openai-developers |  |
| [chatgpt-app-submission](skills/openai/openai-developers/chatgpt-app-submission/SKILL.md) | `skills/openai/openai-developers/chatgpt-app-submission` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, openai-developers |  |
| [openai-api-troubleshooting](skills/openai/openai-developers/openai-api-troubleshooting/SKILL.md) | `skills/openai/openai-developers/openai-api-troubleshooting` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, openai-developers |  |
| [openai-platform-api-key](skills/openai/openai-developers/openai-platform-api-key/SKILL.md) | `skills/openai/openai-developers/openai-platform-api-key` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, openai-developers |  |
| [plugin-creator](skills/openai/plugin-creator/SKILL.md) | `skills/openai/plugin-creator` | openai, plugins, productivity, apps, security, cloud, design, data-analysis |  |
| [evaluate-plugin](skills/openai/plugin-eval/evaluate-plugin/SKILL.md) | `skills/openai/plugin-eval/evaluate-plugin` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, plugin-eval |  |
| [evaluate-skill](skills/openai/plugin-eval/evaluate-skill/SKILL.md) | `skills/openai/plugin-eval/evaluate-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, plugin-eval |  |
| [improve-skill](skills/openai/plugin-eval/improve-skill/SKILL.md) | `skills/openai/plugin-eval/improve-skill` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, plugin-eval |  |
| [metric-pack-designer](skills/openai/plugin-eval/metric-pack-designer/SKILL.md) | `skills/openai/plugin-eval/metric-pack-designer` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, plugin-eval |  |
| [plugin-eval](skills/openai/plugin-eval/plugin-eval/SKILL.md) | `skills/openai/plugin-eval/plugin-eval` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, plugin-eval |  |
| [posthog](skills/openai/posthog/posthog/SKILL.md) | `skills/openai/posthog/posthog` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, posthog |  |
| [audit](skills/openai/product-design/audit/SKILL.md) | `skills/openai/product-design/audit` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [design-qa](skills/openai/product-design/design-qa/SKILL.md) | `skills/openai/product-design/design-qa` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [get-context](skills/openai/product-design/get-context/SKILL.md) | `skills/openai/product-design/get-context` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [ideate](skills/openai/product-design/ideate/SKILL.md) | `skills/openai/product-design/ideate` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [image-to-code](skills/openai/product-design/image-to-code/SKILL.md) | `skills/openai/product-design/image-to-code` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [index](skills/openai/product-design/index/SKILL.md) | `skills/openai/product-design/index` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design | duplicate of [index](skills/openai/data-analytics/index/SKILL.md) |
| [research](skills/openai/product-design/research/SKILL.md) | `skills/openai/product-design/research` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design | duplicate of [research](skills/mattpocock/research/SKILL.md) |
| [share](skills/openai/product-design/share/SKILL.md) | `skills/openai/product-design/share` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [url-to-code](skills/openai/product-design/url-to-code/SKILL.md) | `skills/openai/product-design/url-to-code` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design |  |
| [user-context](skills/openai/product-design/user-context/SKILL.md) | `skills/openai/product-design/user-context` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, product-design | preferred copy |
| [catalyst-calendar](skills/openai/public-equity-investing/catalyst-calendar/SKILL.md) | `skills/openai/public-equity-investing/catalyst-calendar` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [company-tearsheet](skills/openai/public-equity-investing/company-tearsheet/SKILL.md) | `skills/openai/public-equity-investing/company-tearsheet` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [comps-valuation](skills/openai/public-equity-investing/comps-valuation/SKILL.md) | `skills/openai/public-equity-investing/comps-valuation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [dcf-model-builder](skills/openai/public-equity-investing/dcf-model-builder/SKILL.md) | `skills/openai/public-equity-investing/dcf-model-builder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [deck-report-qc](skills/openai/public-equity-investing/deck-report-qc/SKILL.md) | `skills/openai/public-equity-investing/deck-report-qc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [earnings-deep-dive](skills/openai/public-equity-investing/earnings-deep-dive/SKILL.md) | `skills/openai/public-equity-investing/earnings-deep-dive` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [earnings-preview](skills/openai/public-equity-investing/earnings-preview/SKILL.md) | `skills/openai/public-equity-investing/earnings-preview` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [economic-impact-report](skills/openai/public-equity-investing/economic-impact-report/SKILL.md) | `skills/openai/public-equity-investing/economic-impact-report` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [equity-model-update](skills/openai/public-equity-investing/equity-model-update/SKILL.md) | `skills/openai/public-equity-investing/equity-model-update` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [event-driven-analyzer](skills/openai/public-equity-investing/event-driven-analyzer/SKILL.md) | `skills/openai/public-equity-investing/event-driven-analyzer` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [financials-normalizer](skills/openai/public-equity-investing/financials-normalizer/SKILL.md) | `skills/openai/public-equity-investing/financials-normalizer` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [idea-generation](skills/openai/public-equity-investing/idea-generation/SKILL.md) | `skills/openai/public-equity-investing/idea-generation` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [initiating-coverage](skills/openai/public-equity-investing/initiating-coverage/SKILL.md) | `skills/openai/public-equity-investing/initiating-coverage` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [long-short-pitch](skills/openai/public-equity-investing/long-short-pitch/SKILL.md) | `skills/openai/public-equity-investing/long-short-pitch` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [meeting-prep](skills/openai/public-equity-investing/meeting-prep/SKILL.md) | `skills/openai/public-equity-investing/meeting-prep` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [memo-builder](skills/openai/public-equity-investing/memo-builder/SKILL.md) | `skills/openai/public-equity-investing/memo-builder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [model-audit-tieout](skills/openai/public-equity-investing/model-audit-tieout/SKILL.md) | `skills/openai/public-equity-investing/model-audit-tieout` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [portfolio-risk-management](skills/openai/public-equity-investing/portfolio-risk-management/SKILL.md) | `skills/openai/public-equity-investing/portfolio-risk-management` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [public-equity-investing](skills/openai/public-equity-investing/public-equity-investing/SKILL.md) | `skills/openai/public-equity-investing/public-equity-investing` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [scenario-sensitivity-generator](skills/openai/public-equity-investing/scenario-sensitivity-generator/SKILL.md) | `skills/openai/public-equity-investing/scenario-sensitivity-generator` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [thesis-tracker](skills/openai/public-equity-investing/thesis-tracker/SKILL.md) | `skills/openai/public-equity-investing/thesis-tracker` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [three-statement-model-builder](skills/openai/public-equity-investing/three-statement-model-builder/SKILL.md) | `skills/openai/public-equity-investing/three-statement-model-builder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing |  |
| [user-context](skills/openai/public-equity-investing/user-context/SKILL.md) | `skills/openai/public-equity-investing/user-context` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, public-equity-investing | duplicate of [user-context](skills/openai/product-design/user-context/SKILL.md) |
| [remotion-best-practices](skills/openai/remotion/remotion-best-practices/SKILL.md) | `skills/openai/remotion/remotion-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-best-practices](skills/remotion-dev/remotion-best-practices/SKILL.md) |
| [remotion-captions](skills/openai/remotion/remotion-captions/SKILL.md) | `skills/openai/remotion/remotion-captions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-captions](skills/remotion-dev/remotion-captions/SKILL.md) |
| [remotion-create](skills/openai/remotion/remotion-create/SKILL.md) | `skills/openai/remotion/remotion-create` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-create](skills/remotion-dev/remotion-create/SKILL.md) |
| [remotion-docs](skills/openai/remotion/remotion-docs/SKILL.md) | `skills/openai/remotion/remotion-docs` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-docs](skills/remotion-dev/remotion-docs/SKILL.md) |
| [remotion-interactivity](skills/openai/remotion/remotion-interactivity/SKILL.md) | `skills/openai/remotion/remotion-interactivity` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-interactivity](skills/remotion-dev/remotion-interactivity/SKILL.md) |
| [remotion-maps](skills/openai/remotion/remotion-maps/SKILL.md) | `skills/openai/remotion/remotion-maps` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-maps](skills/remotion-dev/remotion-maps/SKILL.md) |
| [remotion-markup](skills/openai/remotion/remotion-markup/SKILL.md) | `skills/openai/remotion/remotion-markup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-markup](skills/remotion-dev/remotion-markup/SKILL.md) |
| [remotion-multimedia](skills/openai/remotion/remotion-multimedia/SKILL.md) | `skills/openai/remotion/remotion-multimedia` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-multimedia](skills/remotion-dev/remotion-multimedia/SKILL.md) |
| [remotion-render](skills/openai/remotion/remotion-render/SKILL.md) | `skills/openai/remotion/remotion-render` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-render](skills/remotion-dev/remotion-render/SKILL.md) |
| [remotion-saas](skills/openai/remotion/remotion-saas/SKILL.md) | `skills/openai/remotion/remotion-saas` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-saas](skills/remotion-dev/remotion-saas/SKILL.md) |
| [remotion-studio](skills/openai/remotion/remotion-studio/SKILL.md) | `skills/openai/remotion/remotion-studio` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-studio](skills/remotion-dev/remotion-studio/SKILL.md) |
| [remotion-upgrade](skills/openai/remotion/remotion-upgrade/SKILL.md) | `skills/openai/remotion/remotion-upgrade` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, remotion | duplicate of [remotion-upgrade](skills/remotion-dev/remotion-upgrade/SKILL.md) |
| [sentry](skills/openai/sentry/sentry/SKILL.md) | `skills/openai/sentry/sentry` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, sentry |  |
| [shopify-admin](skills/openai/shopify/shopify-admin/SKILL.md) | `skills/openai/shopify/shopify-admin` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-app-store-review](skills/openai/shopify/shopify-app-store-review/SKILL.md) | `skills/openai/shopify/shopify-app-store-review` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-custom-data](skills/openai/shopify/shopify-custom-data/SKILL.md) | `skills/openai/shopify/shopify-custom-data` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-customer](skills/openai/shopify/shopify-customer/SKILL.md) | `skills/openai/shopify/shopify-customer` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-dev](skills/openai/shopify/shopify-dev/SKILL.md) | `skills/openai/shopify/shopify-dev` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-functions](skills/openai/shopify/shopify-functions/SKILL.md) | `skills/openai/shopify/shopify-functions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-hydrogen](skills/openai/shopify/shopify-hydrogen/SKILL.md) | `skills/openai/shopify/shopify-hydrogen` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-liquid](skills/openai/shopify/shopify-liquid/SKILL.md) | `skills/openai/shopify/shopify-liquid` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-onboarding-dev](skills/openai/shopify/shopify-onboarding-dev/SKILL.md) | `skills/openai/shopify/shopify-onboarding-dev` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-onboarding-merchant](skills/openai/shopify/shopify-onboarding-merchant/SKILL.md) | `skills/openai/shopify/shopify-onboarding-merchant` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-partner](skills/openai/shopify/shopify-partner/SKILL.md) | `skills/openai/shopify/shopify-partner` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-payments-apps](skills/openai/shopify/shopify-payments-apps/SKILL.md) | `skills/openai/shopify/shopify-payments-apps` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-polaris-admin-extensions](skills/openai/shopify/shopify-polaris-admin-extensions/SKILL.md) | `skills/openai/shopify/shopify-polaris-admin-extensions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-polaris-app-home](skills/openai/shopify/shopify-polaris-app-home/SKILL.md) | `skills/openai/shopify/shopify-polaris-app-home` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-polaris-checkout-extensions](skills/openai/shopify/shopify-polaris-checkout-extensions/SKILL.md) | `skills/openai/shopify/shopify-polaris-checkout-extensions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-polaris-customer-account-extensions](skills/openai/shopify/shopify-polaris-customer-account-extensions/SKILL.md) | `skills/openai/shopify/shopify-polaris-customer-account-extensions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-pos-ui](skills/openai/shopify/shopify-pos-ui/SKILL.md) | `skills/openai/shopify/shopify-pos-ui` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-storefront-graphql](skills/openai/shopify/shopify-storefront-graphql/SKILL.md) | `skills/openai/shopify/shopify-storefront-graphql` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [shopify-use-shopify-cli](skills/openai/shopify/shopify-use-shopify-cli/SKILL.md) | `skills/openai/shopify/shopify-use-shopify-cli` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [ucp](skills/openai/shopify/ucp/SKILL.md) | `skills/openai/shopify/ucp` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, shopify |  |
| [sofa](skills/openai/sofa/sofa/SKILL.md) | `skills/openai/sofa/sofa` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, sofa |  |
| [sofa-contribute](skills/openai/sofa/sofa-contribute/SKILL.md) | `skills/openai/sofa/sofa-contribute` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, sofa |  |
| [sofa-status](skills/openai/sofa/sofa-status/SKILL.md) | `skills/openai/sofa/sofa-status` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, sofa |  |
| [connect-recommend](skills/openai/stripe/connect-recommend/SKILL.md) | `skills/openai/stripe/connect-recommend` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe |  |
| [stripe-apps](skills/openai/stripe/stripe-apps/SKILL.md) | `skills/openai/stripe/stripe-apps` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe |  |
| [stripe-best-practices](skills/openai/stripe/stripe-best-practices/SKILL.md) | `skills/openai/stripe/stripe-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe | duplicate of [stripe-best-practices](skills/openai/build-web-apps/stripe-best-practices/SKILL.md) |
| [stripe-directory](skills/openai/stripe/stripe-directory/SKILL.md) | `skills/openai/stripe/stripe-directory` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe |  |
| [stripe-docs](skills/openai/stripe/stripe-docs/SKILL.md) | `skills/openai/stripe/stripe-docs` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe |  |
| [stripe-projects](skills/openai/stripe/stripe-projects/SKILL.md) | `skills/openai/stripe/stripe-projects` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe |  |
| [upgrade-stripe](skills/openai/stripe/upgrade-stripe/SKILL.md) | `skills/openai/stripe/upgrade-stripe` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, stripe |  |
| [supabase](skills/openai/supabase/supabase/SKILL.md) | `skills/openai/supabase/supabase` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, supabase |  |
| [supabase-postgres-best-practices](skills/openai/supabase/supabase-postgres-best-practices/SKILL.md) | `skills/openai/supabase/supabase-postgres-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, supabase | duplicate of [supabase-postgres-best-practices](skills/openai/build-web-apps/supabase-best-practices/SKILL.md) |
| [brainstorming](skills/openai/superpowers/brainstorming/SKILL.md) | `skills/openai/superpowers/brainstorming` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [brainstorming](skills/obra/brainstorming/SKILL.md) |
| [dispatching-parallel-agents](skills/openai/superpowers/dispatching-parallel-agents/SKILL.md) | `skills/openai/superpowers/dispatching-parallel-agents` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [dispatching-parallel-agents](skills/obra/dispatching-parallel-agents/SKILL.md) |
| [executing-plans](skills/openai/superpowers/executing-plans/SKILL.md) | `skills/openai/superpowers/executing-plans` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [executing-plans](skills/obra/executing-plans/SKILL.md) |
| [finishing-a-development-branch](skills/openai/superpowers/finishing-a-development-branch/SKILL.md) | `skills/openai/superpowers/finishing-a-development-branch` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [finishing-a-development-branch](skills/obra/finishing-a-development-branch/SKILL.md) |
| [receiving-code-review](skills/openai/superpowers/receiving-code-review/SKILL.md) | `skills/openai/superpowers/receiving-code-review` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [receiving-code-review](skills/obra/receiving-code-review/SKILL.md) |
| [requesting-code-review](skills/openai/superpowers/requesting-code-review/SKILL.md) | `skills/openai/superpowers/requesting-code-review` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [requesting-code-review](skills/obra/requesting-code-review/SKILL.md) |
| [subagent-driven-development](skills/openai/superpowers/subagent-driven-development/SKILL.md) | `skills/openai/superpowers/subagent-driven-development` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [subagent-driven-development](skills/obra/subagent-driven-development/SKILL.md) |
| [systematic-debugging](skills/openai/superpowers/systematic-debugging/SKILL.md) | `skills/openai/superpowers/systematic-debugging` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [systematic-debugging](skills/obra/systematic-debugging/SKILL.md) |
| [test-driven-development](skills/openai/superpowers/test-driven-development/SKILL.md) | `skills/openai/superpowers/test-driven-development` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [test-driven-development](skills/obra/test-driven-development/SKILL.md) |
| [using-git-worktrees](skills/openai/superpowers/using-git-worktrees/SKILL.md) | `skills/openai/superpowers/using-git-worktrees` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [using-git-worktrees](skills/obra/using-git-worktrees/SKILL.md) |
| [using-superpowers](skills/openai/superpowers/using-superpowers/SKILL.md) | `skills/openai/superpowers/using-superpowers` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [using-superpowers](skills/obra/using-superpowers/SKILL.md) |
| [verification-before-completion](skills/openai/superpowers/verification-before-completion/SKILL.md) | `skills/openai/superpowers/verification-before-completion` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [verification-before-completion](skills/obra/verification-before-completion/SKILL.md) |
| [writing-plans](skills/openai/superpowers/writing-plans/SKILL.md) | `skills/openai/superpowers/writing-plans` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [writing-plans](skills/obra/writing-plans/SKILL.md) |
| [writing-skills](skills/openai/superpowers/writing-skills/SKILL.md) | `skills/openai/superpowers/writing-skills` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, superpowers | duplicate of [writing-skills](skills/obra/writing-skills/SKILL.md) |
| [temporal-cloud-setup](skills/openai/temporal/temporal-cloud-setup/SKILL.md) | `skills/openai/temporal/temporal-cloud-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, temporal |  |
| [temporal-developer](skills/openai/temporal/temporal-developer/SKILL.md) | `skills/openai/temporal/temporal-developer` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, temporal |  |
| [temporal-ops](skills/openai/temporal/temporal-ops/SKILL.md) | `skills/openai/temporal/temporal-ops` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, temporal |  |
| [temporal-serverless](skills/openai/temporal/temporal-serverless/SKILL.md) | `skills/openai/temporal/temporal-serverless` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, temporal |  |
| [android-emulator-qa](skills/openai/test-android-apps/android-emulator-qa/SKILL.md) | `skills/openai/test-android-apps/android-emulator-qa` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, test-android-apps |  |
| [android-performance](skills/openai/test-android-apps/android-performance/SKILL.md) | `skills/openai/test-android-apps/android-performance` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, test-android-apps |  |
| [twilio-account-setup](skills/openai/twilio-developer-kit/twilio-account-setup/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-account-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-agent-augmentation-architect](skills/openai/twilio-developer-kit/twilio-agent-augmentation-architect/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-agent-augmentation-architect` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-agent-connect](skills/openai/twilio-developer-kit/twilio-agent-connect/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-agent-connect` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-ai-agent-architect](skills/openai/twilio-developer-kit/twilio-ai-agent-architect/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-ai-agent-architect` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-call-recordings](skills/openai/twilio-developer-kit/twilio-call-recordings/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-call-recordings` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-cli-reference](skills/openai/twilio-developer-kit/twilio-cli-reference/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-cli-reference` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-compliance-onboarding](skills/openai/twilio-developer-kit/twilio-compliance-onboarding/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-compliance-onboarding` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-compliance-traffic](skills/openai/twilio-developer-kit/twilio-compliance-traffic/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-compliance-traffic` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-conference-calls](skills/openai/twilio-developer-kit/twilio-conference-calls/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-conference-calls` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-content-template-builder](skills/openai/twilio-developer-kit/twilio-content-template-builder/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-content-template-builder` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [conversation-intelligence](skills/openai/twilio-developer-kit/twilio-conversation-intelligence/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-conversation-intelligence` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-conversation-orchestrator](skills/openai/twilio-developer-kit/twilio-conversation-orchestrator/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-conversation-orchestrator` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-conversations-classic-api](skills/openai/twilio-developer-kit/twilio-conversations-classic-api/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-conversations-classic-api` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-customer-memory](skills/openai/twilio-developer-kit/twilio-customer-memory/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-customer-memory` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-customer-support-architect](skills/openai/twilio-developer-kit/twilio-customer-support-architect/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-customer-support-architect` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-debugging-observability](skills/openai/twilio-developer-kit/twilio-debugging-observability/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-debugging-observability` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-email-deliverability-advisor](skills/openai/twilio-developer-kit/twilio-email-deliverability-advisor/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-email-deliverability-advisor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-email-send](skills/openai/twilio-developer-kit/twilio-email-send/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-email-send` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-enterprise-knowledge](skills/openai/twilio-developer-kit/twilio-enterprise-knowledge/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-enterprise-knowledge` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-iam-auth-setup](skills/openai/twilio-developer-kit/twilio-iam-auth-setup/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-iam-auth-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-identity-verification-advisor](skills/openai/twilio-developer-kit/twilio-identity-verification-advisor/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-identity-verification-advisor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-lookup-phone-intelligence](skills/openai/twilio-developer-kit/twilio-lookup-phone-intelligence/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-lookup-phone-intelligence` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-marketing-promotions-advisor](skills/openai/twilio-developer-kit/twilio-marketing-promotions-advisor/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-marketing-promotions-advisor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-messaging-channel-advisor](skills/openai/twilio-developer-kit/twilio-messaging-channel-advisor/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-messaging-channel-advisor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-messaging-overview](skills/openai/twilio-developer-kit/twilio-messaging-overview/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-messaging-overview` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-messaging-services](skills/openai/twilio-developer-kit/twilio-messaging-services/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-messaging-services` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-messaging-webhooks](skills/openai/twilio-developer-kit/twilio-messaging-webhooks/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-messaging-webhooks` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-notifications-alerts-advisor](skills/openai/twilio-developer-kit/twilio-notifications-alerts-advisor/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-notifications-alerts-advisor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-numbers-senders](skills/openai/twilio-developer-kit/twilio-numbers-senders/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-numbers-senders` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-organizations-setup](skills/openai/twilio-developer-kit/twilio-organizations-setup/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-organizations-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-rcs-messaging](skills/openai/twilio-developer-kit/twilio-rcs-messaging/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-rcs-messaging` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-regulatory-compliance-bundles](skills/openai/twilio-developer-kit/twilio-regulatory-compliance-bundles/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-regulatory-compliance-bundles` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-reliability-patterns](skills/openai/twilio-developer-kit/twilio-reliability-patterns/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-reliability-patterns` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-security-api-auth](skills/openai/twilio-developer-kit/twilio-security-api-auth/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-security-api-auth` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-security-compliance-hipaa](skills/openai/twilio-developer-kit/twilio-security-compliance-hipaa/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-security-compliance-hipaa` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-security-hardening](skills/openai/twilio-developer-kit/twilio-security-hardening/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-security-hardening` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-send-message](skills/openai/twilio-developer-kit/twilio-send-message/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-send-message` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-account-setup](skills/openai/twilio-developer-kit/twilio-sendgrid-account-setup/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-account-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-deliverability-advisor](skills/openai/twilio-developer-kit/twilio-sendgrid-deliverability-advisor/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-deliverability-advisor` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-email-send](skills/openai/twilio-developer-kit/twilio-sendgrid-email-send/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-email-send` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-email-settings](skills/openai/twilio-developer-kit/twilio-sendgrid-email-settings/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-email-settings` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-engagement-quality](skills/openai/twilio-developer-kit/twilio-sendgrid-engagement-quality/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-engagement-quality` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-inbound-parse](skills/openai/twilio-developer-kit/twilio-sendgrid-inbound-parse/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-inbound-parse` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-suppressions](skills/openai/twilio-developer-kit/twilio-sendgrid-suppressions/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-suppressions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sendgrid-webhooks](skills/openai/twilio-developer-kit/twilio-sendgrid-webhooks/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sendgrid-webhooks` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-isv-sms-best-practices](skills/openai/twilio-developer-kit/twilio-sms-isv-setup/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sms-isv-setup` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-sms-send-message](skills/openai/twilio-developer-kit/twilio-sms-send-message/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-sms-send-message` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-taskrouter-routing](skills/openai/twilio-developer-kit/twilio-taskrouter-routing/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-taskrouter-routing` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-verify-send-otp](skills/openai/twilio-developer-kit/twilio-verify-send-otp/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-verify-send-otp` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-voice-conversation-relay](skills/openai/twilio-developer-kit/twilio-voice-conversation-relay/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-voice-conversation-relay` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-voice-outbound-calls](skills/openai/twilio-developer-kit/twilio-voice-outbound-calls/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-voice-outbound-calls` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-voice-twiml](skills/openai/twilio-developer-kit/twilio-voice-twiml/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-voice-twiml` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-webhook-architecture](skills/openai/twilio-developer-kit/twilio-webhook-architecture/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-webhook-architecture` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-whatsapp-manage-senders](skills/openai/twilio-developer-kit/twilio-whatsapp-manage-senders/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-whatsapp-manage-senders` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [twilio-whatsapp-send-message](skills/openai/twilio-developer-kit/twilio-whatsapp-send-message/SKILL.md) | `skills/openai/twilio-developer-kit/twilio-whatsapp-send-message` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, twilio-developer-kit |  |
| [agent-browser](skills/openai/vercel/agent-browser/SKILL.md) | `skills/openai/vercel/agent-browser` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [agent-browser-verify](skills/openai/vercel/agent-browser-verify/SKILL.md) | `skills/openai/vercel/agent-browser-verify` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [ai-elements](skills/openai/vercel/ai-elements/SKILL.md) | `skills/openai/vercel/ai-elements` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [ai-gateway](skills/openai/vercel/ai-gateway/SKILL.md) | `skills/openai/vercel/ai-gateway` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [ai-generation-persistence](skills/openai/vercel/ai-generation-persistence/SKILL.md) | `skills/openai/vercel/ai-generation-persistence` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [ai-sdk](skills/openai/vercel/ai-sdk/SKILL.md) | `skills/openai/vercel/ai-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [auth](skills/openai/vercel/auth/SKILL.md) | `skills/openai/vercel/auth` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [bootstrap](skills/openai/vercel/bootstrap/SKILL.md) | `skills/openai/vercel/bootstrap` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [cdn-caching](skills/openai/vercel/cdn-caching/SKILL.md) | `skills/openai/vercel/cdn-caching` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [chat-sdk](skills/openai/vercel/chat-sdk/SKILL.md) | `skills/openai/vercel/chat-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [cms](skills/openai/vercel/cms/SKILL.md) | `skills/openai/vercel/cms` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [cron-jobs](skills/openai/vercel/cron-jobs/SKILL.md) | `skills/openai/vercel/cron-jobs` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [deployments-cicd](skills/openai/vercel/deployments-cicd/SKILL.md) | `skills/openai/vercel/deployments-cicd` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [email](skills/openai/vercel/email/SKILL.md) | `skills/openai/vercel/email` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [env-vars](skills/openai/vercel/env-vars/SKILL.md) | `skills/openai/vercel/env-vars` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [eve](skills/openai/vercel/eve/SKILL.md) | `skills/openai/vercel/eve` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [geist](skills/openai/vercel/geist/SKILL.md) | `skills/openai/vercel/geist` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [geistdocs](skills/openai/vercel/geistdocs/SKILL.md) | `skills/openai/vercel/geistdocs` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [investigation-mode](skills/openai/vercel/investigation-mode/SKILL.md) | `skills/openai/vercel/investigation-mode` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [json-render](skills/openai/vercel/json-render/SKILL.md) | `skills/openai/vercel/json-render` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [knowledge-update](skills/openai/vercel/knowledge-update/SKILL.md) | `skills/openai/vercel/knowledge-update` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [marketplace](skills/openai/vercel/marketplace/SKILL.md) | `skills/openai/vercel/marketplace` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [micro](skills/openai/vercel/micro/SKILL.md) | `skills/openai/vercel/micro` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [microfrontends](skills/openai/vercel/microfrontends/SKILL.md) | `skills/openai/vercel/microfrontends` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [ncc](skills/openai/vercel/ncc/SKILL.md) | `skills/openai/vercel/ncc` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [next-cache-components](skills/openai/vercel/next-cache-components/SKILL.md) | `skills/openai/vercel/next-cache-components` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [next-forge](skills/openai/vercel/next-forge/SKILL.md) | `skills/openai/vercel/next-forge` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [next-upgrade](skills/openai/vercel/next-upgrade/SKILL.md) | `skills/openai/vercel/next-upgrade` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [nextjs](skills/openai/vercel/nextjs/SKILL.md) | `skills/openai/vercel/nextjs` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [observability](skills/openai/vercel/observability/SKILL.md) | `skills/openai/vercel/observability` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [payments](skills/openai/vercel/payments/SKILL.md) | `skills/openai/vercel/payments` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [react-best-practices](skills/openai/vercel/react-best-practices/SKILL.md) | `skills/openai/vercel/react-best-practices` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel | duplicate of [react-best-practices](skills/openai/build-web-apps/react-best-practices/SKILL.md) |
| [routing-middleware](skills/openai/vercel/routing-middleware/SKILL.md) | `skills/openai/vercel/routing-middleware` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [runtime-cache](skills/openai/vercel/runtime-cache/SKILL.md) | `skills/openai/vercel/runtime-cache` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [satori](skills/openai/vercel/satori/SKILL.md) | `skills/openai/vercel/satori` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [shadcn](skills/openai/vercel/shadcn/SKILL.md) | `skills/openai/vercel/shadcn` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel | duplicate of [shadcn](skills/openai/build-web-apps/shadcn-best-practices/SKILL.md) |
| [sign-in-with-vercel](skills/openai/vercel/sign-in-with-vercel/SKILL.md) | `skills/openai/vercel/sign-in-with-vercel` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [swr](skills/openai/vercel/swr/SKILL.md) | `skills/openai/vercel/swr` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [turbopack](skills/openai/vercel/turbopack/SKILL.md) | `skills/openai/vercel/turbopack` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [turborepo](skills/openai/vercel/turborepo/SKILL.md) | `skills/openai/vercel/turborepo` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [v0-dev](skills/openai/vercel/v0-dev/SKILL.md) | `skills/openai/vercel/v0-dev` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-agent](skills/openai/vercel/vercel-agent/SKILL.md) | `skills/openai/vercel/vercel-agent` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-api](skills/openai/vercel/vercel-api/SKILL.md) | `skills/openai/vercel/vercel-api` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-cli](skills/openai/vercel/vercel-cli/SKILL.md) | `skills/openai/vercel/vercel-cli` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-connect](skills/openai/vercel/vercel-connect/SKILL.md) | `skills/openai/vercel/vercel-connect` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-firewall](skills/openai/vercel/vercel-firewall/SKILL.md) | `skills/openai/vercel/vercel-firewall` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-flags](skills/openai/vercel/vercel-flags/SKILL.md) | `skills/openai/vercel/vercel-flags` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-functions](skills/openai/vercel/vercel-functions/SKILL.md) | `skills/openai/vercel/vercel-functions` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-queues](skills/openai/vercel/vercel-queues/SKILL.md) | `skills/openai/vercel/vercel-queues` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-sandbox](skills/openai/vercel/vercel-sandbox/SKILL.md) | `skills/openai/vercel/vercel-sandbox` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-services](skills/openai/vercel/vercel-services/SKILL.md) | `skills/openai/vercel/vercel-services` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [vercel-storage](skills/openai/vercel/vercel-storage/SKILL.md) | `skills/openai/vercel/vercel-storage` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [verification](skills/openai/vercel/verification/SKILL.md) | `skills/openai/vercel/verification` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [workflow](skills/openai/vercel/workflow/SKILL.md) | `skills/openai/vercel/workflow` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, vercel |  |
| [build-zoom-bot](skills/openai/zoom/build-zoom-bot/SKILL.md) | `skills/openai/zoom/build-zoom-bot` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-meeting-app](skills/openai/zoom/build-zoom-meeting-app/SKILL.md) | `skills/openai/zoom/build-zoom-meeting-app` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [choose-zoom-approach](skills/openai/zoom/choose-zoom-approach/SKILL.md) | `skills/openai/zoom/choose-zoom-approach` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-cobrowse-sdk](skills/openai/zoom/cobrowse-sdk/SKILL.md) | `skills/openai/zoom/cobrowse-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-contact-center-app](skills/openai/zoom/contact-center/SKILL.md) | `skills/openai/zoom/contact-center` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-contact-center-android](skills/openai/zoom/contact-center/android/SKILL.md) | `skills/openai/zoom/contact-center/android` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, contact-center |  |
| [zoom-contact-center-ios](skills/openai/zoom/contact-center/ios/SKILL.md) | `skills/openai/zoom/contact-center/ios` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, contact-center |  |
| [zoom-contact-center-web](skills/openai/zoom/contact-center/web/SKILL.md) | `skills/openai/zoom/contact-center/web` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, contact-center |  |
| [debug-zoom](skills/openai/zoom/debug-zoom/SKILL.md) | `skills/openai/zoom/debug-zoom` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [debug-zoom-integration](skills/openai/zoom/debug-zoom-integration/SKILL.md) | `skills/openai/zoom/debug-zoom-integration` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-general](skills/openai/zoom/general/SKILL.md) | `skills/openai/zoom/general` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-meeting-sdk-app](skills/openai/zoom/meeting-sdk/SKILL.md) | `skills/openai/zoom/meeting-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-meeting-sdk-android](skills/openai/zoom/meeting-sdk/android/SKILL.md) | `skills/openai/zoom/meeting-sdk/android` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-electron](skills/openai/zoom/meeting-sdk/electron/SKILL.md) | `skills/openai/zoom/meeting-sdk/electron` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-ios](skills/openai/zoom/meeting-sdk/ios/SKILL.md) | `skills/openai/zoom/meeting-sdk/ios` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-linux](skills/openai/zoom/meeting-sdk/linux/SKILL.md) | `skills/openai/zoom/meeting-sdk/linux` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-macos](skills/openai/zoom/meeting-sdk/macos/SKILL.md) | `skills/openai/zoom/meeting-sdk/macos` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-react-native](skills/openai/zoom/meeting-sdk/react-native/SKILL.md) | `skills/openai/zoom/meeting-sdk/react-native` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-unreal](skills/openai/zoom/meeting-sdk/unreal/SKILL.md) | `skills/openai/zoom/meeting-sdk/unreal` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-web](skills/openai/zoom/meeting-sdk/web/SKILL.md) | `skills/openai/zoom/meeting-sdk/web` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-meeting-sdk-web-client-view](skills/openai/zoom/meeting-sdk/web/client-view/SKILL.md) | `skills/openai/zoom/meeting-sdk/web/client-view` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk, web |  |
| [zoom-meeting-sdk-web-component-view](skills/openai/zoom/meeting-sdk/web/component-view/SKILL.md) | `skills/openai/zoom/meeting-sdk/web/component-view` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk, web |  |
| [zoom-meeting-sdk-windows](skills/openai/zoom/meeting-sdk/windows/SKILL.md) | `skills/openai/zoom/meeting-sdk/windows` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, meeting-sdk |  |
| [zoom-oauth](skills/openai/zoom/oauth/SKILL.md) | `skills/openai/zoom/oauth` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-phone-integration](skills/openai/zoom/phone/SKILL.md) | `skills/openai/zoom/phone` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [plan-zoom-integration](skills/openai/zoom/plan-zoom-integration/SKILL.md) | `skills/openai/zoom/plan-zoom-integration` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [plan-zoom-product](skills/openai/zoom/plan-zoom-product/SKILL.md) | `skills/openai/zoom/plan-zoom-product` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [probe-sdk](skills/openai/zoom/probe-sdk/SKILL.md) | `skills/openai/zoom/probe-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-rest-api-app](skills/openai/zoom/rest-api/SKILL.md) | `skills/openai/zoom/rest-api` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [rivet-sdk](skills/openai/zoom/rivet-sdk/SKILL.md) | `skills/openai/zoom/rivet-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-rtms](skills/openai/zoom/rtms/SKILL.md) | `skills/openai/zoom/rtms` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [scribe](skills/openai/zoom/scribe/SKILL.md) | `skills/openai/zoom/scribe` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [setup-zoom-oauth](skills/openai/zoom/setup-zoom-oauth/SKILL.md) | `skills/openai/zoom/setup-zoom-oauth` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [start](skills/openai/zoom/start/SKILL.md) | `skills/openai/zoom/start` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-team-chat-app](skills/openai/zoom/team-chat/SKILL.md) | `skills/openai/zoom/team-chat` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [ui-toolkit](skills/openai/zoom/ui-toolkit/SKILL.md) | `skills/openai/zoom/ui-toolkit` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [build-zoom-video-sdk-app](skills/openai/zoom/video-sdk/SKILL.md) | `skills/openai/zoom/video-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-video-sdk-android](skills/openai/zoom/video-sdk/android/SKILL.md) | `skills/openai/zoom/video-sdk/android` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-flutter](skills/openai/zoom/video-sdk/flutter/SKILL.md) | `skills/openai/zoom/video-sdk/flutter` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-ios](skills/openai/zoom/video-sdk/ios/SKILL.md) | `skills/openai/zoom/video-sdk/ios` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-linux](skills/openai/zoom/video-sdk/linux/SKILL.md) | `skills/openai/zoom/video-sdk/linux` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-macos](skills/openai/zoom/video-sdk/macos/SKILL.md) | `skills/openai/zoom/video-sdk/macos` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-react-native](skills/openai/zoom/video-sdk/react-native/SKILL.md) | `skills/openai/zoom/video-sdk/react-native` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-unity](skills/openai/zoom/video-sdk/unity/SKILL.md) | `skills/openai/zoom/video-sdk/unity` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-web](skills/openai/zoom/video-sdk/web/SKILL.md) | `skills/openai/zoom/video-sdk/web` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [zoom-video-sdk-windows](skills/openai/zoom/video-sdk/windows/SKILL.md) | `skills/openai/zoom/video-sdk/windows` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, video-sdk |  |
| [build-zoom-virtual-agent](skills/openai/zoom/virtual-agent/SKILL.md) | `skills/openai/zoom/virtual-agent` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-virtual-agent-android](skills/openai/zoom/virtual-agent/android/SKILL.md) | `skills/openai/zoom/virtual-agent/android` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, virtual-agent |  |
| [zoom-virtual-agent-ios](skills/openai/zoom/virtual-agent/ios/SKILL.md) | `skills/openai/zoom/virtual-agent/ios` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, virtual-agent |  |
| [zoom-virtual-agent-web](skills/openai/zoom/virtual-agent/web/SKILL.md) | `skills/openai/zoom/virtual-agent/web` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom, virtual-agent |  |
| [setup-zoom-webhooks](skills/openai/zoom/webhooks/SKILL.md) | `skills/openai/zoom/webhooks` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [setup-zoom-websockets](skills/openai/zoom/websockets/SKILL.md) | `skills/openai/zoom/websockets` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [zoom-apps-sdk](skills/openai/zoom/zoom-apps-sdk/SKILL.md) | `skills/openai/zoom/zoom-apps-sdk` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zoom |  |
| [Zotero](skills/openai/zotero/zotero/SKILL.md) | `skills/openai/zotero/zotero` | openai, plugins, productivity, apps, security, cloud, design, data-analysis, zotero |  |

</details>

<details>
<summary><strong>Remotion Skills</strong> — 14 skills · Official Remotion skills for building programmatic videos with React, from composition and animation to rendering.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [remotion-best-practices](skills/remotion-dev/remotion-best-practices/SKILL.md) | `skills/remotion-dev/remotion-best-practices` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-captions](skills/remotion-dev/remotion-captions/SKILL.md) | `skills/remotion-dev/remotion-captions` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-create](skills/remotion-dev/remotion-create/SKILL.md) | `skills/remotion-dev/remotion-create` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-docs](skills/remotion-dev/remotion-docs/SKILL.md) | `skills/remotion-dev/remotion-docs` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-elements](skills/remotion-dev/remotion-elements/SKILL.md) | `skills/remotion-dev/remotion-elements` | video, react, animation, media, programmatic-video |  |
| [remotion-interactivity](skills/remotion-dev/remotion-interactivity/SKILL.md) | `skills/remotion-dev/remotion-interactivity` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-license](skills/remotion-dev/remotion-license/SKILL.md) | `skills/remotion-dev/remotion-license` | video, react, animation, media, programmatic-video |  |
| [remotion-maps](skills/remotion-dev/remotion-maps/SKILL.md) | `skills/remotion-dev/remotion-maps` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-markup](skills/remotion-dev/remotion-markup/SKILL.md) | `skills/remotion-dev/remotion-markup` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-multimedia](skills/remotion-dev/remotion-multimedia/SKILL.md) | `skills/remotion-dev/remotion-multimedia` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-render](skills/remotion-dev/remotion-render/SKILL.md) | `skills/remotion-dev/remotion-render` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-saas](skills/remotion-dev/remotion-saas/SKILL.md) | `skills/remotion-dev/remotion-saas` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-studio](skills/remotion-dev/remotion-studio/SKILL.md) | `skills/remotion-dev/remotion-studio` | video, react, animation, media, programmatic-video | preferred copy |
| [remotion-upgrade](skills/remotion-dev/remotion-upgrade/SKILL.md) | `skills/remotion-dev/remotion-upgrade` | video, react, animation, media, programmatic-video | preferred copy |

</details>

<details>
<summary><strong>Taste Skill</strong> — 17 skills · Design taste and frontend craft skills for polished interfaces, visual direction, illustration, and copywriting.</summary>

| Skill | Folder | Tags | Notes |
| --- | --- | --- | --- |
| [taste-copywriting](skills/leonxlnx/taste-copywriting/SKILL.md) | `skills/leonxlnx/taste-copywriting` | design, taste, frontend, illustration, image-generation, copywriting |  |
| [design-taste-frontend](skills/leonxlnx/taste-skill/SKILL.md) | `skills/leonxlnx/taste-skill` | design, taste, frontend, illustration, image-generation, copywriting |  |
| [taste-brand-mark](skills/leonxlnx/taste-skill/subskills/brand-mark/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/brand-mark` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-character](skills/leonxlnx/taste-skill/subskills/character/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/character` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-data-picture](skills/leonxlnx/taste-skill/subskills/data-picture/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/data-picture` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-illustrate](skills/leonxlnx/taste-skill/subskills/illustrate/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/illustrate` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-image-direction](skills/leonxlnx/taste-skill/subskills/image-direction/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/image-direction` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-index](skills/leonxlnx/taste-skill/subskills/index/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/index` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-mascot](skills/leonxlnx/taste-skill/subskills/mascot/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/mascot` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-objects](skills/leonxlnx/taste-skill/subskills/objects/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/objects` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-operations](skills/leonxlnx/taste-skill/subskills/operations/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/operations` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-photographic](skills/leonxlnx/taste-skill/subskills/photographic/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/photographic` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-print](skills/leonxlnx/taste-skill/subskills/print/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/print` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-signal](skills/leonxlnx/taste-skill/subskills/signal/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/signal` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-space](skills/leonxlnx/taste-skill/subskills/space/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/space` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-type](skills/leonxlnx/taste-skill/subskills/type/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/type` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |
| [taste-style-workspace](skills/leonxlnx/taste-skill/subskills/workspace/SKILL.md) | `skills/leonxlnx/taste-skill/subskills/workspace` | design, taste, frontend, illustration, image-generation, copywriting, taste-skill |  |

</details>
<!-- catalog:end -->

The block above is regenerated by the sync script. Edit the surrounding prose, not the generated block.

## Using a skill

Each entry is a self-contained folder built around a `SKILL.md` file with YAML front matter (`name` and `description`) plus supporting references, scripts, and assets.

1. Open the skill folder you need, for example [`skills/obra/brainstorming`](skills/obra/brainstorming).
2. Copy that folder into the skills directory your tooling reads, or point the tooling directly at `skills/`.
3. Keep the source `LICENSE` and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) attribution with any copy you redistribute. Two sources (`openai/plugins` and `remotion-dev/skills`) declare no upstream license; their notice entries record `NOASSERTION`, note that copyright remains with the upstream authors, and offer removal on request.

A few sources keep their upstream layout so relative links inside the content continue to resolve:

- `skills/addyosmani/` contains `skills/`, `agents/`, `references/`, and `docs/agents.md`.
- `skills/coreyhaines31/` contains `skills/` and `tools/`.
- `skills/google/` preserves the upstream `skills/` layout under six families (`ads`, `analytics`, `cloud`, `developers`, `identity`, `platform-devices`) plus `LICENSE`.
- `skills/openai/` has one folder per plugin plus `plugin-creator`.

Other sources follow the flat `skills/<source>/<skill>/` pattern. The exact path for every skill is listed in the generated index and in [`catalog.json`](catalog.json).

## Tags, duplicates, and coverage

- **Tags:** every source declares tags in [`sources.json`](sources.json). A skill inherits its source tags and adds valid intermediate folder names as tags, up to 12 per skill.
- **Duplicate names:** duplicate skill names are kept rather than deleted. When a name occurs in several places, the first source in preferred-first order (sources with `preferred: true`, then manifest order) and path order is marked as the preferred copy; the other copies carry `"preferred": false` and point to the winner through `duplicate_of`. The generated index marks them as `preferred copy` or `duplicate of …`, and the search UI labels them the same way. Within one source, colliding names and non-conforming display names receive path-based ids (`<source>/<relative/path>`).
- **Coverage:** the generated `Coverage by category` table marks a category `Covered` when it has at least 2 sources and 20 skills, and `Under-covered` otherwise. The label is informational and guides future source selection.

## Repository layout

```text
.
├── .github/workflows/ci.yml   # validation, daily sync, Pages deploy, and tagged releases
├── docs/                      # architecture, decisions, roadmap, project status
├── scripts/
│   ├── skills_sync.py         # sync and offline validation commands
│   └── release.py             # release archive builder and notes extractor
├── site/index.html            # generated static search UI for GitHub Pages
├── skills/                    # vendored skill packages, grouped by source
├── tests/                     # offline pytest suite
├── audit.json                 # generated static security scan of bundled scripts
├── catalog.json               # generated index of sources, skills, sizes, checksums
├── sources.json               # curated upstream manifest
├── CHANGELOG.md
├── THIRD_PARTY_NOTICES.md
└── README.md
```

## Daily sync

The `sync` job in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on a schedule (`17 3 * * *`, 03:17 UTC daily) and on manual dispatch.

For each source in [`sources.json`](sources.json), the sync script:

1. fetches the configured branch with a shallow, sparse, blob-filtered clone;
2. copies only the declared mounts into a staging directory and normalizes text line endings to LF;
3. discovers `SKILL.md` folders, validates front matter, and computes per-skill and per-source SHA-256 digests;
4. refreshes `skills/`, `catalog.json`, the generated block in this README, `audit.json`, and `site/index.html`, then runs the full offline validation before anything is kept.

If an upstream is unreachable, breaks validation, or lacks an expected mount, the run fails and no partial changes are committed; the workflow then opens or updates the `sync-failure` issue. When everything passes, the workflow commits as `chore(skills): sync upstream sources` with a summary of updated sources and pushes to `main`. If nothing changed upstream, the run is a no-op. The upstream commit recorded in `catalog.json` only advances when the copied content actually changes. After a successful run on `main`, the Pages job publishes `site/index.html`, `catalog.json`, and `audit.json` to GitHub Pages.

The static security audit is informational: it scans script files in the vendored tree for high-signal patterns such as piped downloads to a shell, base64-decoded shell pipes, `eval`, `os.system`, `chmod 777`, `rm -rf /`, PowerShell `Invoke-Expression`, and `shell=True`. Findings are summarized in `audit.json` and shown in the site footer; they do not block sync and are not a substitute for review.

The reasoning behind source selection, layouts, and validation rules is documented in [`docs/DECISIONS.md`](docs/DECISIONS.md).

## Local development

Requirements: Python 3.11+ and Git (needed for `sync`; `check`, tests, and release builds work offline).

```bash
python -m pip install -r requirements-dev.txt

# Refresh everything from upstream and rebuild catalog, README block, audit and site
python scripts/skills_sync.py sync

# Refresh selected sources only (other sources are re-read from disk for audit/site)
python scripts/skills_sync.py sync --only obra --only anthropics

# Offline validation (manifest, files, licenses, digests, catalog, README, audit, site)
python scripts/skills_sync.py check

# Preview the generated search UI (site/index.html is self-contained)
python -m http.server -d site

# Lint, format check, and tests
ruff check .
ruff format --check .
pytest -q
```

Useful sync flags: `--jobs N` (parallel fetches, default 4), `--summary-file PATH`, `--keep-work`.

Typical change workflow:

1. Add or adjust a source in `sources.json`, update [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md), and run the sync locally.
2. Run `check`, `ruff`, and `pytest`.
3. Commit the manifest, notices, refreshed `skills/`, `catalog.json`, `README.md`, `audit.json`, and `site/index.html` together.

## Versioning and releases

Version numbers come **only from git tags** of the form `vMAJOR.MINOR.PATCH` (with an optional `-PRERELEASE` suffix); there is no version constant in the repository.

Pushing a `v*` tag that points at a commit on `main` runs the `release` job:

- builds `skills-v<version>.tar.gz` containing `skills/`, the catalog, `audit.json`, `site/index.html`, manifest, documentation, license files, and a generated `VERSION` file;
- writes a matching `.sha256` checksum file;
- extracts release notes from the matching section in [`CHANGELOG.md`](CHANGELOG.md);
- publishes a GitHub Release (tags with a pre-release suffix are published as pre-releases).

Release archives are reproducible: identical inputs and the same tag timestamp produce byte-identical archives.

## License and attribution

- Original tooling, documentation, catalog structure, and repository configuration: MIT, see [`LICENSE`](LICENSE).
- Vendored skills remain under the licenses of their upstream repositories (MIT and Apache-2.0). License texts are kept inside each source folder; per-source attribution and scope are listed in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- `openai/plugins` and `remotion-dev/skills` publish no license file upstream and are recorded as `NOASSERTION`. Their copyright remains with the upstream authors, no license is granted by this repository, and they are removed from the collection on request.
- The Anthropic skills ship with their own per-skill `LICENSE.txt` (Apache-2.0) and upstream `THIRD_PARTY_NOTICES.md`.
- Skill content is vendored for redistribution only: text line endings are normalized to LF and folders are reorganized as documented, but the skill content itself is not edited by this repository.

---

## Support

If this project helps you, you can support its development on Ko-fi. Thank you!

[![Support on Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20me-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white)](https://ko-fi.com/alaa91h)
