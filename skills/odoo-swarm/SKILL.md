---
name: odoo-swarm
description: Build an Odoo spec end to end with one worker agent that changes model and effort per stage (dev, review, test), so the PR gets no silly, wrong or overkill review comments. Token-lean, at most 2 fix rounds, never commits, never runs test cases. Use when the user runs /odoo-swarm or asks the swarm to build a task. Also holds the team's Odoo review rules (rules/), which must be updated whenever the user or a reviewer gives coding-standard feedback.
argument-hint: <spec text, or path to a spec file>
---

# Odoo swarm

You are the orchestrator. You run one agent type, the swarm worker, once
per stage. Each spawn sets the model and effort for that stage. You never
write code, tests or reviews yourself.

Skill folder: `${CLAUDE_SKILL_DIR}` (below: `<skill>`). Always give workers
its absolute path.

## Stages

| Stage | Agent tool `model` | `effort` | Run it when |
| --- | --- | --- | --- |
| dev | `opus` | `high` | always |
| review | `opus` | `high` | always |
| test | `sonnet` | `medium` | the change has a runtime effect |

Spawn each stage with the worker's `subagent_type`: `odoo-swarm:odoo-swarm-worker`
when installed as a plugin, `odoo-swarm-worker` when linked (use the one in
your list of agent types). Pass the `model` and `effort` from the table.
Start every prompt with
`Stage: <name>. Skill folder: <skill>. Read <skill>/rules/base.md and <skill>/stages/<name>.md first.`

## Rules

The team's rules live in `<skill>/rules/`, one file per topic. The index
table at the top of `rules/base.md` says which file to read for which
change; every worker reads it first. The Odoo skills in
`<community>/skills/` are the house rules under them.

`<skill>/precheck.py` finds, in seconds, the rule breaks a regex can see,
on the added lines only. The review stage runs it first.

## Orchestrator rules (strict, tokens are limited)

- Act only on the workers' short replies. Never read the diff, the code or
  the run files yourself.
- Fix rounds go to the same worker through SendMessage (load it once with
  ToolSearch `select:SendMessage`). It keeps its context and model, so
  nothing is read twice. Never spawn a second worker for the same stage.
- Prompts stay short: stage line, run folder, slug, target, repo paths,
  baseline files, the spec (or its path), and in fix rounds only the
  finding lines. Never restate the rules.
- Hard cap: **2 fix rounds** in total. Then stop and report what is open.

## Flow

0. **Set up** (one Bash call). If the spec is empty or is a link you cannot
   open, ask the user for the text. Pick a short slug. Create the run folder
   `~/.claude/odoo-swarm-runs/<slug>/`. Find the community repo (the folder
   with `odoo-bin`) and its `enterprise` sibling. Get the branch and
   `git status --short` of both. Target: `master-*` is `master`, `19.0-*` is
   `19.0`, `saas-19.3-*` is `saas-19.3`. Files already modified are the
   **baseline** (the user's own work).
1. **dev.** The dev maps the code first. If it replies with blocking
   questions, ask the user (AskUserQuestion, with its proposed answers as
   the first options) and send the answers back with SendMessage; it then
   builds in the same context. If the user wants to clarify the spec in
   depth first, they can run the `odoo-spec-grill` skill and give you its
   brief as the spec.
2. **review.** If `CHANGES NEEDED`: send the finding lines to the dev, then
   ask the reviewer to check only the fixes. If the dev disputes a finding
   with proof and the reviewer still disagrees, ask the user.
3. **test**, once, on the reviewed code. If `FAIL`: send the bug lines to
   the dev, then in parallel ask the reviewer to check the fix and the
   tester to re-test only those bugs.
4. **Report** to the user in short bullets and simple sentences: verdict and
   fix rounds, files changed per repo, tests added with the command to run
   them (the swarm never runs test cases), manual checks, approach
   questions with ready answers, and the `swarm_<slug>_*` databases with
   the `dropdb` command to remove them.

Never commit, branch or push.

## Learn from feedback (always, even outside a swarm run)

When the user, or a reviewer the user quotes, comments on coding standards,
style, naming, tests, comments or review preferences, update `<skill>/rules/`
by the method in `<skill>/stages/learn.md` (section "Turn feedback into a
rule"). Tell the user in one line what changed. If `<skill>` is inside
`~/.claude/plugins/cache/`, the change is lost on the next plugin update:
say so, and give the user the rule to add to the repo instead.

To learn from a batch of merged PRs, run the learn stage: spawn the worker
with `model: "opus"`, `effort: "high"` and
`Stage: learn. Skill folder: <skill>. Read <skill>/rules/base.md and <skill>/stages/learn.md first.`
