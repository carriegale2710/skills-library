---
name: repo-board-setup
description: Set up a GitHub Projects board for a repo by copying board template #21 and linking it. Use when the user says "set up a board", "add a project board", "new repo board", or starts a new repo that needs issue tracking.
---

# Repo Board Setup

Template project #21 (`carriegale2710`) is the source of truth for Status columns, Priority and Size fields, and views. Copy it; don't rebuild fields by hand. Priority and Size are project fields, not labels.

## Steps

1. Confirm the repo (`owner/repo`) and the board title (default: repo name).
2. Run `scripts/setup-board.sh <owner/repo> [title]` from this skill's folder. It skips the copy if a board with that title already exists, links the board to the repo, warns if Status, Priority or Size is missing, and prints the board URL.
3. Tell the user the one manual step the script prints: turn on the Auto-add workflow (GitHub has no API for it, and copies drop it).
4. Existing open issues: auto-add only catches new or updated items. To add the rest, ask first, then run `gh issue list -R <owner/repo> --state open --limit 10000 --json url --jq '.[].url' | while read -r u; do gh project item-add <number> --owner <owner> --url "$u"; done`.

## Rules

- Never edit template #21 from this skill. Changes to the template are their own task.
- `gh` needs the `project` scope. On a scope error, tell the user to run `gh auth refresh -s project`; don't work around it.
- Other template: set `TEMPLATE_OWNER` and `TEMPLATE_NUMBER`.
