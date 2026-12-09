#!/usr/bin/env python3
"""PreToolUse hook for swarm agents: block git commands that change history,
branches or the user's working tree. Exit code 2 blocks the call."""
import json
import re
import sys

BLOCKED = re.compile(
    r"(?:^|[;&|(\n]|\$\()\s*(?:\w+=\S*\s+)*git(?:\s+(?:-C|-c)\s+\S+|\s+--?[\w-]+(?:=\S+)?)*\s+"
    r"(?:commit|push|worktree|checkout|switch|restore|reset|clean|rebase|merge"
    r"|cherry-pick|am|revert|tag\s+\S|stash\s+(?:drop|clear)"
    r"|branch\s+(?:-[dDmMcCf]\b|--(?:delete|move|copy|force)\b|[^-\s]))"
)

command = json.load(sys.stdin).get("tool_input", {}).get("command", "")
if BLOCKED.search(command):
    print(
        "Blocked by swarm rule: no commits, branches, worktrees, checkouts, "
        "resets or other git writes. Only edit files; the user handles git.",
        file=sys.stderr,
    )
    sys.exit(2)
