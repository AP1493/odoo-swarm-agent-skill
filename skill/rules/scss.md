# SCSS and CSS

Read for any `.scss` or `.css` file you touch.

- Read `<community>/skills/odoo-web-guidelines/guidelines/scss.md`. It
  covers formatting and the naming of SCSS variables, mixins and CSS
  variables. Never define CSS variables on `:root`.
- **Style in this order of preference:** existing Odoo and Bootstrap
  classes with no new SCSS; then a style another app already has, moved to
  a shared place if needed; new SCSS only when neither works. Bootstrap
  utilities beat hand-written rules (`form-control-sm` instead of height,
  padding and font size). Copy what sibling elements use.
- **Class names:** underscores with the `o_` prefix, or `s_` for a
  snippet's own classes. Grep the addon and copy the prefix it already
  uses; never invent one, and never use the obsolete `o_we_`. Hyphens are only
  for Bootstrap classes, SCSS mixins and CSS custom properties. No
  grandchild chains: `o_sliding_panel_content`, not
  `o_popover_sliding_panel_card_content`.
- **Theme through the custom property the component already reads**
  (`var(--o-hb-row-bg-color, ...)`), not with a longer selector. Set it on
  the same element the component sets it on, not on an ancestor.
- One shared class, not a mixin that two classes include. A mixin that
  only works inside one selector context is a fake abstraction.
- Keep selectors flat: `.o_a .o_b .o_c { ... }`, not three nested blocks.
  Commas inside nested selectors multiply the contexts a rule applies to.
- Do not style by tag name; put a class on the element. Never use `col-*`
  without a `.row` parent; use a named class with `flex: 0 0 33%`.
- Use `display: flex` only where the layout needs it.
- **No `!important`, and keep specificity low,** so themes and user
  customizations can still override your rule.
- Do not restyle library classes globally (`fa`, Bootstrap `.row`). Add
  your own class to the element, or fix the element that really causes
  the problem.
- No hardcoded colors. Use a variable, or inherit the text color. Use only
  variables from modules your module depends on.
- **RTL:** for RTL languages, rtlcss mirrors the compiled CSS (`left`,
  `margin-left`, `text-align`). Write the LTR values only and add no RTL
  overrides. Use `/*rtl:ignore*/` only for a value that must not mirror.
- **Mobile:** use the Bootstrap breakpoint mixins
  (`media-breakpoint-down(md)`) and responsive classes (`d-none d-md-block`),
  not media queries with hardcoded pixels. Check the result at a small
  width.
- A shorthand (`transition`, `background`, `margin`) resets all its
  longhands. Use it when you set every part; do not add longhands it
  already resets.
- A new SCSS variable goes in the right bundle:
  `web._assets_primary_variables` for values every bundle needs,
  `web._assets_secondary_variables` for values derived from them.
- **Declaration order** for the lines you add: scoped variables and custom
  properties first, then an empty line, then positioning, display, sizing,
  flex, grid, margin and box-shadow, border and box-sizing, padding,
  background, typography, effects, transform and transition, interaction,
  list, other.
