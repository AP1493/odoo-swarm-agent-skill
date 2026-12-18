# Accessibility

Read for frontend markup, widgets, dialogs and forms.

Target: WCAG 2.1 AA on website pages.

- Icon-only controls get `aria-label` or `title`. Images need an `alt`.
  Do not add redundant roles.
- `<button>` for an action, `<a href>` for navigation, never a clickable
  `div` or `span`. Headings form a correct hierarchy.
- A form field has a visible label, not only a placeholder. Decorative
  elements get `aria-hidden="true"`. Color is never the only way to tell
  states apart.
- Everything works with the keyboard, with a visible focus (never
  `outline: none`; adjust it with an offset). Avoid `autofocus`. A modal
  traps focus, closes on Escape and returns focus when closed.
- A control whose action does not apply is hidden; one that is only
  unavailable for now is disabled and announced as disabled.
- Contrast meets AA in light and dark palettes, and the layout holds at
  200% zoom.
- Respect `prefers-reduced-motion` for animations. Touch targets are
  larger than the icon itself.
