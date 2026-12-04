---
name: resume-orchestrator
description: Run the whole resume tailoring step for one application in one session - decode the ad, draft, lint, review edits with the user, then verify. Use when asked to tailor a resume end to end. For the full application (cover letter, forms, export), use the job-hunter agent.
argument-hint: "[application folder]"
---

# Resume orchestrator

Input: `applications/<folder>/` and a job ad in it or pasted. Master facts only; never edit `resume/` except by master write-back.

1. `job-ad-decoder` writes `criteria.md`. Keep must-haves and role family. No match percentage. Never add gaps as claims.
2. `resume-drafter` writes `resume.md`.
3. `application-lint` is run by the drafter. Fix every ERROR.
4. Use `achievement-statements` or `section-architect` only where lint or the user's feedback calls for it. No new numbers.
5. Show all proposed edits as location, old, new, master source. Apply only approved ones. Repeat on feedback until the user says done.
6. `verify-claims` on `resume.md`. On FAIL, show issues as proposed edits, apply approved ones, verify again.

Report: what was cut, reworded, claims still needing evidence, and which skills ran. End on PASS.
