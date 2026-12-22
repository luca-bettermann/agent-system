#!/bin/sh
# PreToolUse hook for Claude Code and Codex: refuses killing by pattern and a stash without a pathspec
# (command-guard.py). Without python3 it can't read the command and refuses every one.
# `sh command-guard.sh --check` runs the tests.
command -v python3 >/dev/null && exec python3 -I "$(dirname "$0")/command-guard.py" "$@"
case $(cat) in *PreToolUse*'"command"'*)
  echo '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"The command guard needs python3 to read commands, and it is not installed. Ask the person to install it."}}';;
esac
