# odoo-swarm

A Claude Code skill that builds an Odoo task from spec to review-ready
code. One worker agent runs four stages. Each stage uses the model and
effort it needs, so the result is good and the token use stays low.

| Stage | Model | Effort | Job |
| --- | --- | --- | --- |
| spec | sonnet | medium | Finds the existing code, reuse and consumers, and writes a short brief. Skipped for small tasks. |
| dev | opus | high | Writes small, clean code and only the tests the new behaviour needs. |
| review | opus | high | Reviews with the Odoo skills, the Reviewdoo team checklists and `coding-style.md`. Reports only verified findings. |
| test | sonnet | medium | Tests the change as a user on Community and Enterprise. Skipped when nothing changes at runtime. |

The flow is dev, then review, then test, with at most 2 fix rounds. The
swarm never commits, branches or pushes; a hook blocks those git commands.

## Install

```bash
git clone https://github.com/AP1493/odoo-swarm-agent-skill.git ~/odoo-swarm
~/odoo-swarm/install.sh
```

The script links `skill/` to `~/.claude/skills/odoo-swarm` and the worker
to `~/.claude/agents/`. Start a new Claude Code session after installing.

Requirements:

- An Odoo community checkout, and optionally an `enterprise` checkout next
  to it. The Odoo skills (`skills/`) exist only on master; on a stable
  branch the swarm reads them from `origin/master`, so fetch master once.
- Python 3 for the git hook.

### Block git writes for every agent (recommended)

The worker agent always runs the git hook. To block commits, pushes and
branches for every Claude session and every agent too, add this to
`~/.claude/settings.json`:

```json
{
  "permissions": { "deny": ["Bash(git commit:*)", "Bash(git push:*)"] },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "$HOME/.claude/skills/odoo-swarm/hooks/no-git-writes.py" }]
      }
    ]
  }
}
```

This only blocks Claude. You still run git yourself in your own terminal.

## Use

```text
/odoo-swarm <spec text, or path to a spec file>
```

Run folders go to `~/.claude/odoo-swarm-runs/<slug>/`. They hold only
`brief.md`, `decisions.md` (answers to "why this approach?") and the last
Odoo log.

## Files

| Path | What it holds |
| --- | --- |
| `skill/SKILL.md` | The orchestrator: stages, models, flow, learning |
| `skill/rules/base.md` | Token rules, git rules, how to run Odoo |
| `skill/rules/coding-style.md` | The team's coding rules, learned from reviews |
| `skill/stages/*.md` | What each stage does and replies |
| `skill/hooks/no-git-writes.py` | Blocks commits, branches and other git writes |
| `agents/odoo-swarm-worker.md` | The single worker agent |

## It learns

When you or a reviewer comment on coding standards, Claude adds the rule
to `skill/rules/coding-style.md`. Because the install uses links, the new
rule works at once. Review the change with `git diff` and push it.

## Change a stage's model

Edit the Stages table in `skill/SKILL.md`. The orchestrator passes the
`model` and `effort` from that table each time it starts a stage.
