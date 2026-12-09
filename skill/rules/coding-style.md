# Coding style

These rules come from real review comments on the user's Odoo PRs. Each
broken rule costs a review round trip. The Odoo skills in
`<community>/skills/` are the base rules; this file adds the team's
preferences on top. Keep each bullet short. Update it when new feedback
arrives (see "Learn from feedback" in SKILL.md).

## General

- **Reuse first.** Search for an existing helper, mixin, component, util or
  SCSS knob before you write one. Use the module's helper even when a
  hand-written query looks faster (`_get_website_pages`, `website_domain()`,
  `Domain`).
- **Simplest change that solves the task.** No feature, option or
  abstraction that nobody asked for.
- **Shared code only for real reuse.** Extract a helper when two or more
  callers need it now. Do not add a private method that has one caller and
  only wraps one search; inline it.
- **Exception: core components that several addons mount** (for example
  `LinkPopover`). Do not hardcode one module's feature there. Extend the
  resource the component already reads, with an entry like
  `{ id, Component, getProps }`, and let the host render what the resource
  gives. Never add a second, parallel resource. Propose this design yourself.
- **No redundant guards.** Check what a helper really returns before you
  guard it. Do not check states that cannot happen. Do not hide errors with
  `try/except`.
- **No dead code.** No unused variables, imports, params, fields or CSS
  rules. No commented-out code and no debug output.
- A literal used twice becomes one named constant.
- **Names say what they do.** `_is_url_served(url)`, not
  `_is_page_served(page)`. A flag that filters says so: `only_published`.
- Stay consistent inside one method. Do not mix `self` and
  `self.env.website` for the same website.
- **Every changed line must trace back to the task.** Do not restyle or
  refactor nearby code. Remove the imports and variables that your change
  made unused. Mention other dead code in your reply, but do not delete it.
- If 200 lines could be 50, rewrite it. If a simpler approach exists, say
  so instead of building the bigger one.

## Python and ORM

- **One recordset contract.** Do not mix `if self:` branches with `self.id`
  on a recordset that may be empty. Use `ensure_one()` and let the caller
  loop.
- **The caller picks the user and context** (`with_user`, `with_context`).
  The helper checks access for `self.env.user`.
- **No query inside a loop** over records (`env.ref`, `search`, `browse` of
  one id). Move it out of the loop. Know the hidden queries of helpers you
  call in a loop.
- User-facing strings are translatable. Only static literals go inside
  `_()` or `self.env._()`.

## Security

- Read `<community>/skills/odoo-security/SKILL.md` before you touch a
  controller, `sudo()`, raw SQL, `eval`, `Markup`, a public or RPC method,
  or access rules.
- Give the smallest access that works, in the narrowest scope. Every
  `sudo()` needs a reason the reader can see.
- Never trust data from the browser. Check on the server what the client
  form already checks.

## Web (JS, Owl, XML templates)

- Read `odoo-web-guidelines/guidelines/javascript.md` for any JS change. It
  covers Owl 3 hooks, batched RPCs, no getters, no `patch` inside Odoo,
  `window` instead of `browser`, and the concurrency helpers.
- Use named exports, not default exports. Do not build a method name at
  runtime to call it.
- Always call `super` in an override, except in a component that extends
  `Component` directly.
- Never pass a component instance around. Expose what is needed through
  props or callbacks.
- An assignment is its own statement. Never use its value inside `if`,
  `return` or a call.
- Put Owl templates in an XML file next to the JS file, never inline.
- **Derive state at the boundary,** not on every keystroke. Two handlers on
  one input (`t-model` plus `t-on-input`) is a warning sign.
- **Props down, callback up.** Pass a child only what it needs (`url` and
  `onUrlChange`), not the whole host state.
- In deletable lists, key rows by a stable id (a module-level `nextId++`),
  never by index.
- Moving a file into a lazy bundle (like `html_builder.assets`) breaks
  imports from `web.assets_backend`. Add the file to that bundle too.
- Icon-only controls get `aria-label` or `title`. Do not add redundant roles.
- Never edit files under `static/lib/`.

## SCSS and CSS

- Read `odoo-web-guidelines/guidelines/scss.md` for any SCSS change. It
  covers formatting and the naming of SCSS variables, mixins and CSS
  variables. Never define CSS variables on `:root`.
- **Style in this order of preference:** first use existing Odoo and
  Bootstrap classes, with no new SCSS. Next, reuse a style that another app
  already has, moved to a shared place if needed. Write new SCSS only when
  neither works.
- Keep selectors flat: `.o_a .o_b .o_c { ... }`, not three nested blocks.
  Be careful with commas inside nested selectors; they multiply the
  contexts a rule applies to.
- Use the shorthand (`margin`) when you set every side, not four longhands.
- Do not put `display: flex` on every element. Use it where the layout
  needs it.
- A new SCSS variable goes in the right bundle:
  `web._assets_primary_variables` for values every bundle needs, and
  `web._assets_secondary_variables` for values derived from them.
- Scoped variables (`$-x`) and custom properties go at the top of the
  block, followed by an empty line.
- **Class names:** underscores with the `o_` prefix, or `s_` for a
  snippet's own classes. Copy the prefix the addon already uses
  (`html_builder` uses `o_hb_`, `html_editor` uses plain `o_`). Never invent
  an infix, and never use `o_we_` for new classes. Hyphens are only for
  Bootstrap classes, SCSS mixins and CSS custom properties.
- No grandchild chains in names: `o_sliding_panel_content`, not
  `o_popover_sliding_panel_card_content`.
- **Theme through the custom property the component already reads**
  (`var(--o-hb-row-bg-color, ...)`), not with a longer selector. Set the
  property on the same element the component sets it on, not on an
  ancestor.
- Use Bootstrap utilities before custom rules (`form-control-sm` instead of
  hand-written height, padding and font size). Copy what sibling elements
  use.
- Never use `col-*` without a `.row` parent. Use a named class with
  `flex: 0 0 33%` instead.
- Do not style by tag name. Put a class on the element.
- One shared class, not a mixin that two classes include.
- When you delete an element, remove the offsets that made room for it
  (for example a `padding-right` that left space for a removed button).
- **Declaration order** for the lines you add: custom properties,
  positioning, display, sizing, flex, grid, margin and box-shadow, border
  and box-sizing, padding, background, typography, effects, transform and
  transition, interaction, list, other.

## Tests

- **Test only the new or changed behaviour.** Do not test existing code,
  the framework, or every edge case. Add an edge-case test only when that
  edge case is the bug.
- **No test is fine when none is needed:** pure refactors covered by
  existing tests, CSS-only changes, and simple wiring with no logic.
- **Prefer Python unit tests and hoot tests.** Write a tour only when the
  behaviour needs a real browser flow across pages. Tours are slow.
- Extend an existing test class or tour that already covers the flow before
  you add a new one.
- Create records with only the fields the test needs. Use a saved record,
  and change each `@api.depends` field to prove the recompute.
- A new test must fail without the fix.

## Code comments

- Comment only where the reason is not clear from the code: a business rule
  or a framework trap. Never restate what the code does.
- Write simple English in one or two short, complete sentences. Example:
  `# The editor removes this input before saving, so it is safe to add.`
  Not: `# editor strips, safe`.
- Do not mention the task, the fix, the review or the history ("fixed",
  "new", "added for").
- No TODO and no commented-out code. Match the comment habits of the file.
- A comment must stay true. Fix or delete it when the code changes.
- Use ASCII punctuation only, in code, comments, strings and commit
  messages: no em dash, en dash, curly quotes or ellipsis character.

## Stable branches and upgrades

- **Stable** (numbered or saas branch): keep the diff minimal and match the
  surrounding style. Do not change signatures, add fields or models, rename
  XML ids, or reword translatable strings. Read
  `<community>/skills/odoo-guidelines/guidelines/stable.md`.
- A stable patch must fix a real bug. Also do not add an SQL constraint,
  change a model's `_order`, add a hook method for customization, or make
  cosmetic changes. Never edit `.po` files.
- In stable, never remove a JS widget that a view uses. Make it a no-op, so
  databases that did not update the module keep working.
- **Upgrade scripts:** when a change renames or removes a field, model,
  XML id or view, or changes the format of stored data, existing databases
  need a script in the `upgrade` repo (next to community, if present). The
  path is `migrations/<module>/<version>/{pre,post,end}-<topic>.py`, with
  `from odoo.upgrade import util` and `def migrate(cr, version):`. Use the
  `util` helpers (`rename_field`, `remove_field`, `rename_xmlid`,
  `remove_view`, `rename_model`). Copy the version folder name from the
  newest folder of that module. If you are unsure a script is needed, say so
  in your reply.

## Commit messages (only when the user asks for one)

- Describe only the functional change: what the user could not do before
  and can do now. No technical details; the diff carries those.
- List every user-visible behaviour change. "Before" means the base commit,
  never an earlier version of the same PR.
