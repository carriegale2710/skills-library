#!/usr/bin/env bash
# UserPromptSubmit: re-inject default response style each turn; user CLAUDE.md or prompt overrides.
cat <<'JSON'
{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"STYLE CHECK (default rules from this hook; if the user's CLAUDE.md or prompt sets a different style, follow that): caveman to user. Drop articles, filler, hedging. Fragments: [thing] [action] [reason]. Verdict line first, deal-breakers/risks next. One recommendation, no unasked alternatives. State quality bar before deliverable. Question from user ('can we...?') = answer + ask, don't act. Questions to user via AskUserQuestion. Non-trivial work ends 'Next action: ...'. Australian English. Self-check before sending."}}
JSON
