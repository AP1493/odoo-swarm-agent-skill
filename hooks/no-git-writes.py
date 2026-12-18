#!/usr/bin/env python3
"""PreToolUse hook: block git commands that change history, branches or the
user's working tree. Exit code 2 blocks the call.

The plugin runs it without arguments: it then blocks only inside the swarm's
own agents, so the user's main session keeps its normal git rights. With
--all (for a user's own settings.json), it blocks every session."""
import json
import re
import sys

BLOCKED = re.compile(
    r"(?:^|[;&|(\n]|\$\()\s*(?:\w+=\S*\s+)*git(?:\s+(?:-C|-c)\s+\S+|\s+--?[\w-]+(?:=\S+)?)*\s+"
    r"(?:commit|push|worktree|checkout|switch|restore|reset|clean|rebase|merge"
    r"|cherry-pick|am|revert|tag\s+\S|stash\s+(?:drop|clear)"
    r"|branch\s+(?:-[dDmMcCf]\b|--(?:delete|move|copy|force)\b|[^-\s]))"
)

event = json.load(sys.stdin)
in_swarm = "odoo-swarm" in (event.get("agent_type") or "")
command = event.get("tool_input", {}).get("command", "")
if ("--all" in sys.argv or in_swarm) and BLOCKED.search(command):
    print(
        "Blocked by swarm rule: no commits, branches, worktrees, checkouts, "
        "resets or other git writes. Only edit files; the user handles git.",
        file=sys.stderr,
    )
    sys.exit(2)
