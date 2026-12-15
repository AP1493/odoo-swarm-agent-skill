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
- **Names tell the kind of value.** Suffix DOM elements with `El`. Start a
  name with `is` or `has` only for a boolean. Say what the value is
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
- **Translation, RTL and mobile in JS.** Text a user sees goes through
  `_t` with a static literal and placeholders, never pieces glued
  together. SCSS is mirrored for RTL automatically, but JS is not: inline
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
- Icon-only controls get `aria-label` or `title`. Images need an `alt`. Do
  not add redundant roles.
- Text inside template elements is translated. In attributes, only a known
  list is translated (`title`, `placeholder`, `alt`, `aria-label`,
  `data-tooltip`, `label` and a few more; see `TRANSLATED_ATTRS` in
  `odoo/tools/translate.py`). Do not put user text in any other attribute.
- Keep the same attribute order in all the elements you write.
