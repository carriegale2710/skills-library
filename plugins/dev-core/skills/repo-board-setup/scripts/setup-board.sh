#!/bin/sh
# Copy the board template project for a repo and link the two. Safe to re-run.
# Usage: setup-board.sh <owner/repo> [board title]
# Env: TEMPLATE_OWNER (default carriegale2710), TEMPLATE_NUMBER (default 21)
# Needs: gh with the project scope (gh auth refresh -s project)
set -eu

repo=${1:?usage: setup-board.sh <owner/repo> [board title]}
case $repo in */*) ;; *) echo "repo must be owner/repo" >&2; exit 1 ;; esac
owner=${repo%%/*}
name=${repo#*/}
title=${2:-$name}
t_owner=${TEMPLATE_OWNER:-carriegale2710}
t_num=${TEMPLATE_NUMBER:-21}

hint() { echo "gh failed. If it says the token lacks scopes, run: gh auth refresh -s project" >&2; exit 1; }

list=$(gh project list --owner "$owner" --limit 200 --format json --jq '.projects[] | "\(.number)\t\(.title)"') || hint
num=$(printf '%s\n' "$list" | awk -F '\t' -v t="$title" '$2 == t { print $1; exit }')
if [ -n "$num" ]; then
  echo "Board \"$title\" already exists (#$num). Skipping copy."
else
  num=$(gh project copy "$t_num" --source-owner "$t_owner" --target-owner "$owner" --title "$title" --format json --jq .number) || hint
  echo "Copied template #$t_num to \"$title\" (#$num)."
fi

url=$(gh project view "$num" --owner "$owner" --format json --jq .url) || hint

if gh project link "$num" --owner "$owner" --repo "$name"; then
  echo "Linked #$num to $repo."
else
  echo "Link failed (it may already be linked). Check $url/settings/linked-repositories" >&2
fi

fields=$(gh project field-list "$num" --owner "$owner" --format json --jq '.fields[].name') || hint
for f in Status Priority Size; do
  printf '%s\n' "$fields" | grep -qx "$f" || echo "Warning: field \"$f\" missing. Check template #$t_num." >&2
done

echo "Board: $url"
echo "Manual step (no API): open $url/workflows, turn on Auto-add to project for $repo."
