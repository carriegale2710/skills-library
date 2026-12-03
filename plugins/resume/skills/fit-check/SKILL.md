---
name: fit-check
description: Quick check of how well the user fits a job posting - a verdict, strongest evidence and top gaps - before committing to a full application. Use when the user pastes a job ad and asks "do I fit", "should I apply", "how well do I match", or wants to compare postings.
argument-hint: "[paste the job posting]"
---

# Fit check

Input: the posting in $ARGUMENTS, pasted or as a URL to fetch. If none, or the URL cannot be fetched, ask the user to paste it and stop.
Evidence: `resume/master-resume.md` and `resume/stories.md`. If neither exists, ask the user to paste a resume (one question only).

1. Pull the must-haves from the ad. A requirement repeated 3+ times counts as a must-have.
2. Check knockouts first: work rights, location, licence or clearance, minimum years.
3. Mark each must-have `meets`, `unclear` or `doesn't meet`, citing the evidence.

## Output

- Line 1: verdict `strong`, `stretch` or `long shot`. If a knockout fails, it is the reason on this line.
- Must-haves with marks.
- Top 2 gaps.
- One next step: start the full application (`job-hunter`), or "paste the next posting and I'll rank them".
- For `strong` or `stretch`, end with one question: "Do you know anyone at <company>? A referral reaches interview far more often than a cold application, and I can draft a short ask."

## Rules

- Report fit only. Never invent evidence. Unknowns become `unclear`, not a second question.
- Don't write files. `job-ad-decoder` writes `criteria.md` if the user goes ahead.
