# My Skills — مهاراتي الخاصة

This folder holds skills authored by the repository owner (Alaa91H), as opposed to the
third-party skills vendored from upstream repositories. It is the original source of the
`alaa91h` entry in [`sources.json`](../sources.json): the sync tool treats this repository
itself as that source's upstream and copies every skill folder here into
`skills/alaa91h/`, where it is catalogued, audited, and published like every other source.
Edit skills here, never in `skills/alaa91h/` — that copy is generated and overwritten on
every sync.

## Adding a new skill

1. Create one folder per skill: `my-skills/<skill-name>/`, where `<skill-name>` is
   lowercase letters, digits, and hyphens.
2. Put a `SKILL.md` in it with standard front matter. The `name` must match the folder
   name exactly, and `description` should say what the skill does and when to use it
   (keep it under 1024 characters):

   ```markdown
   ---
   name: my-new-skill
   description: What this skill does and when to use it.
   license: MIT
   metadata:
     version: "1.0"
     author: Alaa91H
   ---

   # My New Skill

   Instructions for the agent...
   ```

3. Add any supporting files (references, templates, scripts) beside `SKILL.md`; they are
   copied with the skill. Keep references relative to the skill folder.
4. Commit and push this folder first — the sync fetches the `alaa91h` source from this
   repository's `main` branch on GitHub, so unpushed skills are not picked up.
5. Run the sync to regenerate `skills/alaa91h/`, `catalog.json`, `README.md`,
   `audit.json`, and `site/index.html` (or wait for the daily sync workflow):

   ```bash
   python scripts/skills_sync.py sync --only alaa91h
   python scripts/skills_sync.py check
   ```

6. Commit the regenerated files together with the new skill.

## Current skills

- [`global-engineering-intelligence-system/`](global-engineering-intelligence-system/SKILL.md)
  — GEIS v4: an engineering, research, and project-delivery operating system with
  T0–T3 task classification, an accountable delivery manager, independent review, and an
  anti-hallucination claim-tagging protocol. The core is in `SKILL.md`; the reference
  library beside it (`reference.md`) is read section by section, never all at once.
