# odoo-swarm

A Claude Code plugin that builds an Odoo task from spec to review-ready
code. One worker agent runs three stages, each on the model and effort it
needs, so the result is good and the token use stays low:

| Stage | Model | Effort | Job |
| --- | --- | --- | --- |
| dev | opus | high | Maps the code, asks blocking questions, then writes small, clean code and only the tests the new behaviour needs. Never runs tests. |
| review | opus | high | Bugs first, then a pre-check of the diff, the Odoo skills, the Reviewdoo team checklists and the team rules. Reports only verified findings. |
| test | sonnet | medium | Tests the change as a user on Community and Enterprise. Skipped when nothing changes at runtime. |

The flow is dev, then review, then test, with at most 2 fix rounds. The
swarm never commits, branches or pushes: a hook blocks those git commands
inside its agents.

The plugin holds:

- the team's review rules, one file per topic (Python, JS, SCSS,
  translations, accessibility, website builder, snippets and themes,
  tests, stable and upgrades), that the skill keeps learning from review
  feedback;
- a pre-check script that finds, in seconds, the rule breaks a regex can
  see, on the lines a diff adds only;
- the hook that blocks git writes.

## Install

Once per person, in Claude Code:

```text
/plugin install odoo-swarm --marketplace AP1493/odoo-swarm-agent-skill
```

Or from a terminal:

```bash
claude plugin marketplace add AP1493/odoo-swarm-agent-skill
claude plugin install odoo-swarm@odoo-swarm
```

The plugin is installed for your user, so it works in every repository.

Requirements:

- An Odoo community checkout, and optionally an `enterprise` checkout next
  to it. The Odoo skills (`skills/`) exist only on master; on a stable
  branch the swarm reads them from `origin/master`, so fetch master once.
- Python 3, for the hook and the pre-check.

## Use

```text
/odoo-swarm:odoo-swarm <spec text, or path to a spec file>
```

Claude also starts it by itself when you ask the swarm to build a task.
Run folders go to `~/.claude/odoo-swarm-runs/<slug>/`. They hold only
`decisions.md` (answers to "why this approach?") and the last Odoo log.

## Update

Every commit pushed to `main` is a new version.

- Automatic: in Claude Code, `/plugin` > Marketplaces > `odoo-swarm` >
  enable auto-update.
- Manual: `claude plugin update odoo-swarm@odoo-swarm`.

After an update, run `/reload-plugins` or start a new session.

## Uninstall

```bash
claude plugin uninstall odoo-swarm@odoo-swarm
claude plugin marketplace remove odoo-swarm
```

## It learns

When you or a reviewer comment on coding standards, Claude turns the
comment into a rule in `skills/odoo-swarm/rules/`. It learns the reason
behind the comment, not the single case, and it can also learn from a
batch of merged PRs (`stages/learn.md`).

An installed plugin is a copy that the next update replaces. To keep what
it learns, the maintainer uses the linked install instead of the plugin:

```bash
git clone https://github.com/AP1493/odoo-swarm-agent-skill.git ~/odoo-swarm
~/odoo-swarm/install.sh
```

It links the skill and the worker into `~/.claude`, so new rules are
written to the checkout. Review them with `git diff` and push. Do not use
both installs at once. The skill is then `/odoo-swarm`.

To block git writes in your own sessions too, not only in the swarm's
agents, add the hook with `--all` to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "<path to checkout>/hooks/no-git-writes.py --all" }]
      }
    ]
  }
}
```

## Files

| Path | What it holds |
| --- | --- |
| `skills/odoo-swarm/SKILL.md` | The orchestrator: stages, models, flow, learning |
| `skills/odoo-swarm/stages/*.md` | What each stage (dev, review, test, learn) does and replies |
| `skills/odoo-swarm/rules/*.md` | The team's rules, one file per topic; the index is at the top of `rules/base.md` |
| `skills/odoo-swarm/precheck.py` | Regex pre-check of the lines a diff adds |
| `skills/odoo-swarm/learning/sources.md` | PRs already learned from, and the holdout score |
| `agents/odoo-swarm-worker.md` | The single worker agent |
| `hooks/` | The hook that blocks git writes in the swarm's agents |

## Contribute

- Rules live in `skills/odoo-swarm/rules/`, one file per topic; the index
  table in `rules/base.md` says when to read each. A rule states the reason, so
  it fits new cases; never a case-wise "if X then Y" rule.
- Do not copy what the Odoo skills already say. A new topic file gets a
  line in the rules index at the top of `rules/base.md`.
- Names in a rule (classes, attributes, helpers) must exist in the code:
  grep for them before writing one.
- A pre-check rule starts its message with `<file>.md > <rule>` and is
  tested on a bad and a good example, then on a real diff, before it is
  pushed. A false hit costs more than a miss.
- To change a stage's model, edit the Stages table in `SKILL.md`.
- Test locally before pushing:

  ```bash
  claude plugin validate .
  claude --plugin-dir .
  ```
