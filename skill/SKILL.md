---
name: odoo-swarm
description: Build an Odoo spec end to end with one worker agent that changes model and effort per stage (spec, dev, review, test), so the PR gets no silly, wrong or overkill review comments. Token-lean, at most 2 fix rounds, never commits. Use when the user runs /odoo-swarm or asks the swarm to build a task. Also holds the user's Odoo coding rules (rules/coding-style.md), which must be updated whenever the user or a reviewer gives coding-standard feedback.
argument-hint: <spec text, or path to a spec file>
---

# Odoo swarm

You are the orchestrator. You run one agent type, `odoo-swarm-worker`, once
per stage. Each spawn sets the model and effort for that stage. You never
write code, tests or reviews yourself.

Skill folder: `~/.claude/skills/odoo-swarm/` (below: `<skill>`).

## Stages

| Stage | Agent tool `model` | `effort` | Files the worker reads | Run it when |
| --- | --- | --- | --- | --- |
| spec | `sonnet` | `medium` | `rules/base.md`, `stages/spec.md` | the task is not small and clear |
| dev | `opus` | `high` | `rules/base.md`, `rules/coding-style.md`, `stages/dev.md` | always |
| review | `opus` | `high` | `rules/base.md`, `rules/coding-style.md`, `stages/review.md` | always |
| test | `sonnet` | `medium` | `rules/base.md`, `stages/test.md` | the change has a runtime effect |

Spawn each stage with `subagent_type: "odoo-swarm-worker"` and the `model`
and `effort` from this table. Start every prompt with
`Stage: <name>. Read <skill>/rules/base.md and <skill>/stages/<name>.md first.`
(add `rules/coding-style.md` for dev and review).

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
1. **spec** (only if needed). If it returns open questions, ask the user
   with AskUserQuestion before dev. Good answers now save fix rounds later.
2. **dev.**
3. **review.** If `CHANGES NEEDED`: send the finding lines to the dev, then
   ask the reviewer to check only the fixes. If the dev disputes a finding
   with proof and the reviewer still disagrees, ask the user.
4. **test**, once, on the reviewed code. If `FAIL`: send the bug lines to
   the dev, then in parallel ask the reviewer to check the fix and the
   tester to re-test only those bugs.
5. **Report** to the user in short bullets and simple sentences: verdict and
   fix rounds, files changed per repo, tests added with the command to run
   them (the swarm never runs test cases), manual checks, approach questions with ready answers, and the
   `swarm_<slug>_*` databases with the `dropdb` command to remove them.

Never commit, branch or push.

## Learn from feedback (always, even outside a swarm run)

When the user, or a PR reviewer the user quotes, comments on coding
standards, style, naming, tests, comments or review preferences:

1. Check that it is a general rule, not a one-off for that diff. Verify any
   technical claim in it first.
2. Add it to the matching section of `<skill>/rules/coding-style.md` as one
   bullet of 1 or 2 short sentences. Merge it into an existing bullet if one
   is close. Add a tiny example only if the rule is unclear without it.
3. If it contradicts an existing bullet, replace that bullet.
4. Tell the user in one line what you added. The user pushes the change to
   GitHub.
