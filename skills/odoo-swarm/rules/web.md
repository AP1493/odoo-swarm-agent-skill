# Web: JavaScript, Owl and templates

Read for any `.js` file or any XML template (QWeb or Owl) you touch. For
`.scss` files, read `scss.md`.

## JavaScript and Owl

- Read `<community>/skills/odoo-web-guidelines/guidelines/javascript.md`.
  It covers Owl 3 hooks, batched RPCs, no getters, no `patch` inside Odoo,
  `window` instead of `browser`, and the concurrency helpers.
- Use named exports. Do not build a method name at runtime to call it.
- Always call `super` in an override, except in a component that extends
  `Component` directly.
- Never pass a component instance around. Expose what is needed through
  props and callbacks: pass a child only what it needs (`url` and
  `onUrlChange`), not the whole host state.
- **Derive state at the boundary,** not on every keystroke. Two handlers on
  one input (`t-model` plus `t-on-input`) is a warning sign.
- An assignment is its own statement. Never use its value inside `if`,
  `return` or a call.
- In deletable lists, key rows by a stable id, never by index.
- Remove state and code that your change made unused, in the JS file too.
- **Names tell the kind of value.** Suffix a DOM element with `El` and a
  collection of elements with `Els`. Start a name with `is`, `has`,
  `should` or `was` only for a boolean, and keep it positive (`isVisible`,
  not `isNotVisible`). An array name is plural and its loop variable is
  the singular. Say what the value is
  (`ratio`, not `value`; `colorVariable`, not `colorValue`). Classes are
  PascalCase; builder actions end with `Action`; event-style resources end
  with `_handlers`. A component and its template share one name.
- Pass optional flags as an options object (`{ preview = false } = {}`),
  not as positional booleans a reader cannot decode.
- **Identify things by keys made for it:** a class or `data-*` attribute,
  never `aria-label` (it is for screen readers). Match against the list of
  known values, not a loose regex or substring. Compare values of the same
  type (`"4" !== 4` is always true).
- A new prop on a shared component must be generic. A flag that only one
  caller needs is rejected; find another way or extend the component's
  existing API.
- **Await async work inside an operation,** so ordering and undo stay
  correct. Do not rely on render timing for a guard: a button disabled by
  a render can still be clicked for one frame, so the handler checks too.
- **Translation, RTL and mobile in JS.** Text a user sees follows
  `translations.md`. SCSS is mirrored for RTL automatically, but JS is not: inline
  styles, positions, arrow keys and swipe directions set in JS must check
  `localization.direction`. For small screens, use the `isSmall` of the ui
  service as the nearby code does, not your own width or user-agent test.
- Owl templates live in an XML file next to the JS file.
- When you move a file to another asset bundle, check that every module
  importing it still loads that bundle.
- Never edit files under `static/lib/`.

## HTML in templates

- **Use the element that matches the content.** A title is a heading
  (`h5`, not `div.h5`), a block of text is `p`, inline text is `span`.
  This helps screen readers and search engines, not only styling.
- **Each class must change the result.** Drop utility classes that change
  nothing (`w-100`, `h-100`, `d-flex` where nothing needs them) and
  wrappers that only hold one child. If the whole card is clickable, make
  the link the card instead of wrapping it.
- A `title` attribute must add information, such as "View {job}", not
  repeat the visible text.
- Keep the same attribute order in all the elements you write. Put
  custom classes before Bootstrap ones (`o_my_class align-items-center`),
  so a reader sees at once that JS or style is attached.
- An XML file starts with `<?xml version="1.0" encoding="utf-8"?>`. QWeb
  template names are snake_case, Owl template names PascalCase.
- Break a long tag only when it is really long (about 200 characters):
  the first attribute stays on the tag's line and the closing `>` stays
  on the last attribute's line. In Owl, plain attributes come first, then
  the props on a new line.
