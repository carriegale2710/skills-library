# TODO

## In progress

- [ ] Rename to resume-tailor after

---

## Issues to fix

### Quick wins (high impact, easy):

- [x] humanize-prose hands off to `verify-claims`, which does not exist (SKILL.md:47 and description). Create the skill or drop the step
- [ ] `.claude/skills` copies have drifted from plugins: help-me-decide is missing the shrink-decision line, tech-doc is missing the to-spec line. Re-sync from plugins

### Big bets (high impact, hard):

- [ ] test-skill uses way too many tokens (700,000 for 12 agents)
- [ ] 25 `.claude/skills` copies plus cross-plugin copies (storyboard-writer, summarize, mom-test) drift by hand. Keep one source of truth (install own plugins locally or add a sync hook)

### Fill-ins (low impact, easy):

- [ ] Delete stale `plugins/product-manager/_archive/` (old to-prd and to-spec; git keeps history)
- [ ] Skill name does not match folder: review-decision is `review`, diagnose-startup is `diagnose`. Confirm intended or rename
- [ ] Fix MD040 warnings in plugins/resume/README.md (code fences at lines 11 and 68 need a language)
- [ ] Add install line to plugins/ux-research/README.md (validator advice)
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
