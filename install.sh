#!/usr/bin/env bash
# Linked install, for whoever maintains the rules: it links the skill and the
# worker agent into ~/.claude, so the rules the skill learns are written to
# this checkout and can be pushed. Teammates install the plugin instead (see
# README). Do not use both at once.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
mkdir -p ~/.claude/skills ~/.claude/agents
ln -sfn "$here/skills/odoo-swarm" ~/.claude/skills/odoo-swarm
ln -sfn "$here/agents/odoo-swarm-worker.md" ~/.claude/agents/odoo-swarm-worker.md
chmod +x "$here/hooks/no-git-writes.py" "$here/skills/odoo-swarm/precheck.py"
echo "Installed. Start a new Claude Code session, then run: /odoo-swarm <spec>"
