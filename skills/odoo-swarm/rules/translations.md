# Translations

Read when the change adds or changes text a user sees, in JS, Owl or QWeb
templates, or Python. The Odoo skills cover `_()` in Python.

## JavaScript

- Every visible string goes through `_t` with a string literal as its
  first argument. Values are placeholders inside the call:
  `_t("%(count)s pages in %(name)s", { count, name })`.
- Never `` _t(`Hello ${name}`) ``, `_t(label)`,
  `_t(isNew ? "Create" : "Edit")`, or translated pieces glued with `+`.
  These extract a wrong term, nothing, or a sentence translators cannot
  reorder.
- HTML inside a translated sentence goes in a `markup` argument, so the
  rest stays escaped.

## Owl and QWeb templates

- Text nodes are translated. On HTML elements, only a fixed list of
  attributes is translated (`title`, `placeholder`, `alt`, `aria-label`,
  `data-tooltip`, `label` and a few more; see `TRANSLATED_ATTRS` in
  `odoo/tools/translate.py`), never `data-*` or `href`.
- **Component props are never translated by themselves.** Literal text on
  a component uses the `.translate` suffix:
  `<BuilderRow label.translate="Animation">`. A string inside an
  expression prop is not translated; build it with `_t` in the JS.
- A string shown with `t-out` or `t-att-*` is translated only if the JS
  built it with `_t`. A `title: "Text"` in a JS object is the usual miss.
- `t-translation="off"` marks content that must not be translated.

## Sentences in website views

- Views are translated per term: the text of one element plus its inline
  children (`span`, `strong`, `em`, `br`). Any other tag (`a`, `div`,
  `button`) or a `t-*` attribute splits the sentence. Keep a sentence in
  one element.
- A link or button inside a sentence gets `o_translate_inline`, so it stays
  part of the sentence. Buttons in snippets get it too.
- A hidden input whose `value` is visible text gets
  `o_translatable_input_hidden`. Hide an element in translate mode with
  `o_translate_mode_hidden`. Never write the markers the framework adds
  (`data-oe-translation-state`, `o_translatable_attribute`).
- Changing a term's source text loses its translations; changing how a
  view splits into terms loses them all. Weigh both in stable.

## Python

- In model code, use `self.env._("...")`: it uses the environment's
  language. Do not flag a bare `_()` on lines the change did not touch.
- Values go inside the call, never through an f-string, `%` or `.format()`
  on the string.

## Long translations

A label can be twice as long in German or French. No fixed width or
height and no `white-space: nowrap` on translatable text. Buttons, badges
and tabs grow with their text. Never a horizontal scrollbar.
