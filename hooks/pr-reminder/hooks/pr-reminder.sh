#!/usr/bin/env bash
# PostToolUse Bash: after gh pr create / git push, re-inject CLAUDE.md PR + CodeRabbit rules.
# Match only as a command (line start or after && ; |), not as text inside strings.
inp=$(cat)
c=$(printf '%s' "$inp" | jq -r '.tool_input.command // empty' 2>/dev/null)
out=$(printf '%s' "$inp" | jq -r '.tool_response.stdout // empty' 2>/dev/null)
# Collapse quoted strings to Q so ; | && inside quotes don't count and git -C "a b" stays one arg.
c=$(printf '%s' "$c" | sed -E "s/'[^']*'/Q/g; s/\"[^\"]*\"/Q/g")
pre='(^|&&|;|\|)[[:space:]]*'
msg=""
# Only the gh pr create invocation itself (up to the next separator) is checked for excluded flags.
seg=$(printf '%s' "$c" | grep -oE "${pre}gh[[:space:]]+pr[[:space:]]+create[^;&|]*")
if [ -n "$seg" ] && printf '%s' "$out" | grep -qE '/pull/[0-9]+' && ! printf '%s' "$seg" | grep -qE '(^|[[:space:]])(--dry-run|--help|-h)([[:space:]=]|$)'; then
  msg="PR RULE (global CLAUDE.md): PR just opened. Bind it (mcp__ccd_pr__bind_pr if get_status doesn't show it), then mcp__ccd_pr__set_monitor with auto_fix: true and the PR URL. Don't enable auto-merge. Then apply the CodeRabbit rule."
elif printf '%s' "$c" | grep -qE "${pre}git([[:space:]]+-[Cc][[:space:]]+[^[:space:]]+|[[:space:]]+--[a-z-]+(=[^[:space:]]+)?)*[[:space:]]+push([[:space:]]|;|&|\||$)"; then
  msg="CODERABBIT RULE (global CLAUDE.md): only if the git push in that command actually ran and succeeded (not skipped, e.g. by a short-circuit), and this branch has a PR CodeRabbit reviews, subscribe to the PR, then push-notify when the CodeRabbit check finishes with the finding count. Don't poll. If CodeRabbit skips: small PR -> background Haiku subagent runs /code-review --comment (posts inline PR comments), report count; clearly large PR -> ask first."
fi
[ -n "$msg" ] && jq -n --arg m "$msg" '{hookSpecificOutput:{hookEventName:"PostToolUse",additionalContext:$m}}'
exit 0
