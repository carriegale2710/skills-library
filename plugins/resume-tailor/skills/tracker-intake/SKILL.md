---
name: tracker-intake
description: Extract company, role, location, source URL, opening and closing dates and eligibility from a job ad and add or fill that application's row in applications/tracker.md. Use right after the job ad is pasted, before drafting.
argument-hint: "[application folder]"
---

# Tracker intake

Input: the job ad (`applications/<folder>/job-description.md`, or pasted) and `applications/tracker.md`. Row format is in the `job-hunter` agent.

1. Find the row whose Folder equals `<folder>`. None: add one at the top with Status `drafting`.
2. Extract only what the ad states:
   - **Company**, **Role**: as posted.
   - **Closing**: `YYYY-MM-DD`.
   - **Notes**: location and work mode, source URL copied exactly, and a short `; `-joined summary of stated eligibility (qualifications, working rights, location, availability). Copy the ad; never judge the user against it.
3. Fill only empty cells. Never change Folder, Status, Applied or Method. Set Follow up to about 2 weeks after Closing.
4. Unknown: leave empty and list it. Never guess a date or infer a location.
5. Report the final row and every empty cell.

Next step: `job-fit`, then `resume-orchestrator`.
