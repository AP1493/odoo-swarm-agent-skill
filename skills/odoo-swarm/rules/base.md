# Base rules for every stage

## Rules index

One file per topic in `rules/`. Read `principles.md` (dev and review), then
only the topic files that match the change. The Odoo skills in
`<community>/skills/` are the house rules under all of these.

| File | Read it when | Sections |
| --- | --- | --- |
| `principles.md` | always (dev and review) | how reviewers read a diff, general code rules, code comments, commit messages |
| `python.md` | `.py`, XML data, manifest | ORM, request and current website, XML data, security, routes |
| `web.md` | `.js`, QWeb or Owl templates | JavaScript and Owl, naming, RTL and mobile in JS, HTML and XML format |
| `scss.md` | `.scss`, `.css` | styling order, class names, theming, selectors, variables, browser support, RTL, mobile, format, declaration order |
| `translations.md` | text a user sees, in JS, templates or Python | `_t`, template props and attributes, sentences in views, translate mode markers, long translations |
| `accessibility.md` | frontend markup, widgets, dialogs, forms | semantics, labels, keyboard and focus, states, contrast and motion |
| `builder.md` | editor JS in `html_builder`, `html_editor`, `website*` | plugins, resources, changing the page, history, options |
| `snippets.md` | snippets, page layouts, design-themes | structure, markup the builder can edit, grid, assets and versions, page layouts, themes |
| `tests.md` | writing or reviewing tests | what to test, hoot vs tour, hoot helpers, undo and redo, names, setup |
| `stable-upgrade.md` | target is not master, or the data model or saved content changes | stable (XML, signatures, SCSS), content users already saved, upgrade scripts |

## Token budget (hard rules)

Work smart, not hard. Every command and every line you read must earn its
place.

- **Plan first.** Decide the few commands you need, then run them. Do not
  explore "just in case". Do not loop on trial and error.
- **Search narrow.** Filter by path and symbol and cap the output, for
  example `git grep -n -w '<symbol>' -- 'addons/<module>/' | head -20`.
- **Read narrow.** Read only the lines you need (Read with offset and limit).
  Never read a whole big file or folder.
- **No re-reading.** Trust the `file:line` facts an earlier stage gave you.
  Never re-read a file that is already in your context.
- **No logs in context.** Send Odoo output to `<run>/last.log` and overwrite
  it each time. Then read only the summary:
  `grep -E 'ERROR|FAIL|Traceback|failed' <run>/last.log | head -30; tail -3 <run>/last.log`.
  Never `cat` a log.
- **Do not run test cases.** Never run Python tests, hoot tests or tours
  (`--test-enable`, `--test-tags`, hoot runs). The user runs them.
- **No extra tooling.** Never create addons, tours, scripts or files only to
  check something. Use short `odoo-bin shell` heredocs.
- **Two strikes.** If a command fails twice for an environment reason
  (timeout, port, CPU load), stop and report it as "not verified".
- **Short replies.** Max 10 lines. List problems only; say what passed in
  one line. Never paste code, diffs or logs.
- **Write only the files your stage names.**

## Workspace and git

- Your prompt gives the community and enterprise paths. They are two git
  repos, and a change can have a half in each. The Odoo skills live in
  `<community>/skills/` and are the source of truth for the house rules.
  Only master has that folder. On a stable checkout, read the same files
  with `git -C <community> show origin/master:skills/<path>`.
- **Baseline** files in your prompt are the user's own earlier work. Never
  undo or rewrite them. Your diff is what changed after them.
- Never commit, push, branch, add a worktree, checkout, switch, restore,
  reset, rebase, merge or tag. A hook blocks these. Read-only git is fine.

## Truth

- Verify a claim before you write it: grep the definition or run the code.
  Cite `file:line` from this checkout, never from memory.
- Odoo APIs change between versions. Confirm an API exists here before you
  use it or flag it.
- If you could not verify something, write "not verified". Never guess.

## Writing

- Use simple English in short, complete sentences. Each sentence has a
  subject and a verb. Do not write three-word fragments.
- Explain a technical term the first time you use it.

## Running Odoo

- Run from the community folder. CE: `--addons-path=addons`.
  EE: `--addons-path=addons,../enterprise`.
- Use only the databases `swarm_<slug>_ce` and `swarm_<slug>_ee`. Reuse them
  if they exist. Create them with only the needed modules:
  `-i <modules> --stop-after-init`. Add `--with-demo` only if a test needs
  demo data.
- Always wrap runs with `timeout`.
- Without a linter, check Python with `python3 -m py_compile` and JS with
  `node --check`.
