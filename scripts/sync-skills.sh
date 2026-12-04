#!/bin/sh
# plugins/ is the source of truth. Copies skills to .claude/skills/ and between plugins sharing a skill name.
# Usage: scripts/sync-skills.sh [--check]   (--check exits 1 on drift, changes nothing)
# Note: copies over files; a file deleted in the source must be deleted in the copy by hand (check mode flags it).
cd "$(dirname "$0")/.." || exit 1
check=0; [ "$1" = "--check" ] && check=1
drift=0
sync() { # src dst
  diff -rq "$1" "$2" >/dev/null 2>&1 && return
  drift=1
  if [ $check = 1 ]; then echo "drift: $2 (from $1)"; else mkdir -p "$2" && cp -r "$1/." "$2/" && echo "synced: $2"; fi
}
for d in .claude/skills/*/; do
  n=$(basename "$d"); src=$(ls -d plugins/*/skills/"$n" 2>/dev/null | head -1)
  [ -n "$src" ] && sync "$src" ".claude/skills/$n"
done
for n in $(for p in plugins/*/skills/*/; do basename "$p"; done | sort | uniq -d); do
  set -- $(ls -d plugins/*/skills/"$n"); first=$1; shift
  for o; do sync "$first" "$o"; done
done
[ $check = 1 ] && [ $drift = 1 ] && exit 1
[ $drift = 0 ] && echo "no drift"
exit 0
