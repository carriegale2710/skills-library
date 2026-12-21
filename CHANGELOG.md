# Changelog

## 2026-12-11
- [x] `.claude/skills` copies have drifted from plugins: help-me-decide is missing the shrink-decision line, tech-doc is missing the to-spec line. Re-sync from plugins
- [x] 25 `.claude/skills` copies plus cross-plugin copies (storyboard-writer, summarize, mom-test) drift by hand. Keep one source of truth (install own plugins locally or add a sync hook) Fixed with `scripts/sync-skills.sh`
- [x] test-skill uses way too many tokens (700,000 for 12 agents)
- [x] Delete stale `plugins/product-manager/_archive/` (old to-prd and to-spec; git keeps history)
- [x] Fix MD040 warnings in plugins/resume-tailor/README.md (code fences at lines 11 and 68 need a language)
- [x] Add install line to plugins/ux-research/README.md (validator advice)

## [Unreleased]

### Added

- `dev-core`: `repo-board-setup` skill and `setup-board.sh` copy GitHub board template #21 for a repo, link it, and check the Status, Priority and Size fields.
- `resume` plugin 1.5.0: new skills `tracker-intake`, `job-fit`, `resume-import`, `star-stories`, `resume-drafter`, `verify-claims` and `resume-orchestrator`, plus a common interview questions reference for `interview-prep` ([#34](https://github.com/carriegale2710/skills-library/pull/34)).

### Changed

- `resume` plugin folder moved to `plugins/resume-tailor/`; `fit-check` replaced by `job-fit`. Stories are used only once marked `Status: ready` ([#34](https://github.com/carriegale2710/skills-library/pull/34)).
- Deleted resume-tailor plugin from this repo. Why? -> Migrating to gh repo [`carriegale2710/resume-tailor`](https://github.com/carriegale2710/resume-tailor) as single source of truth to prevent version drift. Migrate: `/plugin install resume@skills-library` no longer works. Clone `resume-tailor` and open it in Claude Code; its skills load from `.claude/skills/` and are invoked by bare name (`cover-letter`), with no plugin install and no namespace. Setup steps: see that repo's `AGENTS.md`. Move your data by hand; old files are not deleted. `resume/master-resume.md` goes to `master/master-resume.md`; `resume/stories.md` goes to `master/stories.md` (created on first write-back); `applications/tracker.md` (or an old CSV) becomes `applications/tracker.csv` with the new header (copy `applications-example/tracker.csv`): `Company`/`Role`/`Applied`/`Closing` go to `company`/`role`/`date_applied`/`closing_date`; `Folder` goes to `id` and `version_folder` (`id` must equal the folder name, or `scripts/set-status.sh` finds no row); `Method`, `Follow up` and `Notes` go to `notes`. Status: `drafting` to `pending`; `applied` to `exported` with `date_applied` set; `interview`, `offer` and `rejected` also go to `outcome` with status `exported`; `withdrawn` to `exported` with a note. Copy each existing `applications/<company>-<role>/` folder into the clone's `applications/` under the same name. Before copying `master-resume.md`, replace the real Contact values with the `${RESUME_*}` and `${*_URL}` placeholders listed in the `resume-tailor` `AGENTS.md`; put the real values in its gitignored `.env`.

## [0.3.0] - 2026-12-06

### Added

- Hooks: `move-done` moves completed TODO.md tasks into CHANGELOG.md with a date, plus copies of the global hooks ([#25](https://github.com/carriegale2710/skills-library/pull/25)).
- `saas-research`: competitor community sources and a tool check ([#27](https://github.com/carriegale2710/skills-library/pull/27)).
- Marketplace: `writer` plugin registered ([#24](https://github.com/carriegale2710/skills-library/pull/24)).
- New skills, an improved `find-wedge` skill packaged as a proper skill folder, and a new `system-builder` skill ([#17](https://github.com/carriegale2710/skills-library/pull/17), [#18](https://github.com/carriegale2710/skills-library/pull/18), [#20](https://github.com/carriegale2710/skills-library/pull/20)).

### Changed

- Plugin `dev` split into `dev-core`, `dev-frontend` and `dev-backend` so each loads per folder ([#21](https://github.com/carriegale2710/skills-library/pull/21)). Migrate: `dev:<skill>` becomes `dev-core:<skill>`, except `devops`, `migration`, `deploy-checklist` and `incident-response` (now `dev-backend:`) and `frontend-design` (moved from `ux-design` to `dev-frontend:`). `dev:token-efficiency-audit` is now `productivity:token-efficiency-audit`. Removed with no replacement: `caveman-commit`, `caveman-compress`, `caveman-explore`, `caveman-review`, `code-review`, `debug`, `documentation`, `system-design`, `update-docs` and `write-tests`. Reinstall the new plugins, install `productivity` if you use `token-efficiency-audit`, and drop `dev`.
- Skills structure and documentation reorganised ([#19](https://github.com/carriegale2710/skills-library/pull/19), [#20](https://github.com/carriegale2710/skills-library/pull/20)).
- Resume plugin: 11 duplicate skills removed, `fit-check` made self-contained ([#26](https://github.com/carriegale2710/skills-library/pull/26)). Replacements: `job-description-analyzer` -> `job-ad-decoder`; `resume-ats-optimizer` -> `application-lint`; `resume-section-builder`, `resume-formatter`, `tech-resume-optimizer` -> `section-architect`; `resume-bullet-writer`, `resume-quantifier` -> `achievement-statements`; `linkedin-profile-optimizer` -> `linkedin-profile`; `portfolio-case-study` -> `portfolio-curator`; `resume-tailor` -> `section-architect` and `job-ad-decoder`. `resume-version-manager` has no equivalent.
- Oversized SKILL.md files slimmed, detail moved into `references/` ([#32](https://github.com/carriegale2710/skills-library/pull/32)).
- 11 long skill descriptions trimmed ([#23](https://github.com/carriegale2710/skills-library/pull/23)).
- `test-skill`: cheap default run, full matrix opt-in ([#31](https://github.com/carriegale2710/skills-library/pull/31)).
- `.claude/skills` copies synced from plugins ([#33](https://github.com/carriegale2710/skills-library/pull/33)).
- Outdated skills deleted ([#22](https://github.com/carriegale2710/skills-library/pull/22)).

### Fixed

- Broken relative links in docs repaired ([#30](https://github.com/carriegale2710/skills-library/pull/30)).
- Plugin READMEs corrected, stale product-manager archive dropped ([#29](https://github.com/carriegale2710/skills-library/pull/29)).
- `resume`: removed handoff to nonexistent `verify-claims` ([#28](https://github.com/carriegale2710/skills-library/pull/28)).

## 2026-12-04

- [x] 7 skills link to `../../CONNECTORS.md`, which does not exist (deploy-checklist, incident-response, architecture x2, standup, accessibility-review, design-critique). Add the file or drop the line
- [x] README links to nonexistent `global/`, workflows/README glossary link has one `../` too many, AGENTS.md links `README` without `.md`
- [x] handoff's writing-for-agents.md links to nonexistent `write-a-skill`. Point it at system-builder
- [x] Oversized SKILL.md files (four-steps 568 lines, playwright-cli 493, crossing-the-chasm 463, traction 436, lean-startup 374, autofix 337, saas-launcher 327, saas-deployment 303). Moved detail into `references/`; autofix skipped (safety-critical linear procedure, deliberately self-contained)
- [x] Fix missing link targets: frontend-copywriting.md (frontend-design), template.sh (wizard), example files in claude-automation-recommender's skills-reference.md

## 2026-12-03

- [x] Add a hook for automatically moving a completed task in TODO.md to CHANGELOG.md with date
- [x] Delete duplicated skills from resume plugin
