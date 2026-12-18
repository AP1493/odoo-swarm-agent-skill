# Principles

Read this file first, always. It describes how the team's reviewers think.
Apply the reasoning to new cases; do not look for an exact rule. The topic
files in the rules index (`base.md`) add details for the files you touch.

## How reviewers read a diff

- **Every line needs a reason you can say.** Reviewers ask "why?" about
  each field, attribute, class, option and condition. "Other code does it"
  is not a reason: know what the line does in your case. If you cannot
  explain a line, remove it. If the reason is not obvious, write it in
  `decisions.md` before anyone asks.
- **The smallest, plainest result wins.** Drop wrappers, classes,
  constants, state, options and branches the result does not need. Do not
  change a default (spacing, line height, order) without a reason.
- **Use what already exists.** Before you write anything, find how sibling
  modules already solve it, ideally two references. A helper, an existing
  option, prop or component, a lifecycle API (preview, commit, revert) or
  a library option beats a hand-made workaround. Three lines that call
  existing code beat twenty new ones. Never hand-copy data that a library
  already knows (MIME types, file signatures, extension lists). Such
  tables are hard to maintain and go stale.
- **Put logic where it belongs.** Code goes in the module that owns the
  feature (product logic in `website_sale`, not `website`) and in the
  right layer (editor behaviour in the plugin, not the template; how to
  render in the interaction, not the option). Shared code must not know
  about one module.
- **Scope each change exactly.** Hook into the most specific function or
  event, not one that runs for everything. Check a condition once, where
  the event starts, not in every handler. A change in shared code must not
  change the behaviour of its other callers.
- **Existing content keeps working.** Pages, snippets, records and
  customizations (such as a color the user picked) that users already
  saved must still render and behave the same after your change, including
  the themes in `design-themes` that use the same structure.
- **Simple beats unmeasured speed.** Avoid real repeated work, such as
  updating every element when only a few changed. Do not add complexity
  for a speed gain nobody measured.
- **Fix the cause, not the symptom.** Know why the bug happens, and why it
  did not happen in older versions. A change that only hides the symptom
  (a delay, a disabled transition, an extra wait) will be questioned.
- **Think beyond the happy path.** Check other users (public, portal,
  internal without rights), other websites and companies, and other
  platforms (macOS keys). Check edge
  values: 0, empty, `undefined`, a division by zero, one item or none.
  Check stale state: data left behind when the user switches to another
  type or mode. Leave room for the next similar case when it costs
  nothing, but do not build for it.
- **Check translation, right-to-left and mobile when the change shows text
  or layout.** Every text a user sees must be translatable, and a longer
  translation must not break the layout. In an RTL language (Arabic), the
  layout mirrors and nothing points the wrong way. On a small screen,
  nothing overflows, overlaps or hides a needed action. Skip these checks
  for pure backend logic. `web.md` and `scss.md` have the details.
- **Keep the change about its purpose.** A fix stays a fix. Do not change
  behaviour the spec did not ask for, even when it looks like an
  improvement; suggest it as a separate task. Add your code where it fits
  in the existing structure instead of reordering that structure.
- **Be consistent.** Use the same attribute order, naming and patterns in
  your whole change and with the code around it. Match the file's
  indentation, spacing and import groups. Inside one method, reach the
  same record one way. Names that users see are accurate and capitalized.
- **Apply a review comment everywhere it fits,** not only on the line where
  it was written.
- **Answer disagreement with proof,** such as a screenshot, a test or a
  `file:line`, not with opinion. Reviewers accept a clear, proven reason.

## General code rules

- **Every changed line traces back to the task.** Do not restyle or
  refactor nearby code. Remove the imports and variables your change made
  unused. Mention other dead code, but do not delete it.
- If 200 lines could be 50, rewrite it. If a simpler approach exists, say
  so instead of building the bigger one.
- **A new function must earn its place.** It either has two or more real
  callers, or it names a real idea that makes the caller easier to read. A
  private method that only wraps one search is inlined.
- **Core components that several addons mount** get an extension point,
  not one module's feature hardcoded. Extend the resource or registry the
  component already reads; never add a second, parallel one. Propose this
  design yourself.
- **No redundant guards.** Check what a helper really returns before you
  guard it (`match() || []` needs no ternary). No checks for impossible
  states. No `try/except` that hides errors.
- **No dead code:** no unused variables, imports, params, fields, state or
  CSS; no commented-out code; no debug output.
- A literal used twice becomes one named constant. A constant used once is
  inlined.
- **Names say what they do:** `_is_url_served(url)`, not
  `_is_page_served(page)`. A flag that filters says so: `only_published`.

## Code comments

- Comment only where the reason is not clear from the code: a business
  rule, a framework trap, a workaround, or an order that matters.
  Reviewers ask for exactly these, so write them before they ask. Never
  restate what the code does.
- Keep comments and docstrings small: the reason in one line, two at most,
  always under 80 columns. No lists of cases or usage details.
- Write simple English in short, complete sentences. Example:
  `# The editor removes this input before saving, so it is safe to add.`
  Not: `# editor strips, safe`.
- Do not mention the task, the fix, the review or the history.
- No TODO and no commented-out code. Match the comment habits of the file.
- A comment must stay true. Fix or delete it when the code changes.
- ASCII punctuation only, everywhere: no em dash, en dash, curly quotes or
  ellipsis character.

## Commit messages (only when the user asks)

- Describe the functional change: what was wrong, what the user can do now,
  and how the fix solves it, in plain English. No implementation details.
- A fix gives steps to reproduce and names the merged commit that caused
  the bug (`Since [1], ...`, with `[1]: <url>` before the task id). The
  last line is the task id (`task-`, `opw-`, `runbot-`).
- List every user-visible behaviour change, even a small one (for example,
  matching becomes case-insensitive). "Before" means the base commit, never
  an earlier version of the same PR.
