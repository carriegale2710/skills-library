# TODO

## In progress

- [ ] Rename to resume-tailor after

---

## Issues to fix

### Quick wins (high impact, easy):

- [x] `.claude/skills` copies have drifted from plugins: help-me-decide is missing the shrink-decision line, tech-doc is missing the to-spec line. Re-sync from plugins
- [x] humanize-prose hands off to `verify-claims`, which does not exist (SKILL.md:47 and description). Create the skill or drop the step
- [x] 7 skills link to `../../CONNECTORS.md`, which does not exist (deploy-checklist, incident-response, architecture x2, standup, accessibility-review, design-critique). Add the file or drop the line
- [x] README links to nonexistent `global/`, workflows/README glossary link has one `../` too many, AGENTS.md links `README` without `.md`
- [x] handoff's writing-for-agents.md links to nonexistent `write-a-skill`. Point it at system-builder

### Big bets (high impact, hard):

- [x] 25 `.claude/skills` copies plus cross-plugin copies (storyboard-writer, summarize, mom-test) drift by hand. Keep one source of truth (install own plugins locally or add a sync hook) Fixed with `scripts/sync-skills.sh`
- [x] test-skill uses way too many tokens (700,000 for 12 agents)
- [x] Oversized SKILL.md files (four-steps 568 lines, playwright-cli 493, crossing-the-chasm 463, traction 436, lean-startup 374, autofix 337, saas-launcher 327, saas-deployment 303). Moved detail into `references/`; autofix skipped (safety-critical linear procedure, deliberately self-contained)

### Fill-ins (low impact, easy):

- [x] Delete stale `plugins/product-manager/_archive/` (old to-prd and to-spec; git keeps history)
- [ ] Fix missing link targets: frontend-copywriting.md (frontend-design), template.sh (wizard), example files in claude-automation-recommender's skills-reference.md
- [ ] Skill name does not match folder: review-decision is `review`, diagnose-startup is `diagnose`. Confirm intended or rename
- [x] Fix MD040 warnings in plugins/resume-tailor/README.md (code fences at lines 11 and 68 need a language)
- [x] Add install line to plugins/ux-research/README.md (validator advice)
- [ ] Blind-test `interview-script` with `test-skill` (new skill, never tested)

### Skip (low impact):

- [ ] Validator warnings: no marketplace description, no plugin `version` on 12 plugins. Without a version, Claude Code uses the git SHA

---

## Future Ideas (maybe)

- Add plugins for:
  - portfolio-builder
  - founder-skills (from claude)

- Add skills:
- readme-writer

- Add hooks:
