#!/usr/bin/env bash
# Links the skill and the worker agent into ~/.claude, so edits in this
# folder (new coding rules) are live at once and can be pushed to GitHub.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
mkdir -p ~/.claude/skills ~/.claude/agents
ln -sfn "$here/skill" ~/.claude/skills/odoo-swarm
ln -sfn "$here/agents/odoo-swarm-worker.md" ~/.claude/agents/odoo-swarm-worker.md
chmod +x "$here/skill/hooks/no-git-writes.py"
echo "Installed. Start a new Claude Code session, then run: /odoo-swarm <spec>"
