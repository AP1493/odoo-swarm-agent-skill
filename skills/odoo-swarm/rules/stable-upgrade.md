# Stable branches and upgrades

Read when the target is a stable branch (numbered or saas), or when the
change touches fields, models, XML ids, views or stored data.

## Stable

- Read `<community>/skills/odoo-guidelines/guidelines/stable.md`.
- A stable patch must fix a real bug. Keep the diff minimal and match the
  surrounding style.
- Do not change signatures, add fields or models, rename XML ids, reword
  translatable strings, add an SQL constraint, change a model's `_order`,
  add a hook method for customization, or make cosmetic changes. Never edit
  `.po` files.
- **XML in stable:** never modify a view (stored in the database):
  existing databases get it only after a module update. Static templates
  may change, but never remove an element, class, id or attribute:
  customizations may xpath into it.
- When a fix stops using a function, keep it with a
  `TODO remove me in master` comment; customizations may call it.
- SCSS changes reach websites users already styled. Weigh the value
  against the risk of changing their look.
- Never remove a JS widget that a view uses. Make it a no-op, so databases
  that did not update the module keep working.
- When a fix also needs a view or data change, the Python code must still
  work on a database that was not updated.

## Content users already saved

- Snippet HTML and CSS changes also hit snippets already dropped on
  pages. Keep the old rendering working: version the change
  (`data-vcss`, `data-vxml` on the snippet) or migrate the old content
  with an upgrade script. Versioning attributes belong on snippets, not on
  plain templates.
- Check the themes in `design-themes` that use the same snippet or
  attribute, and change them too.

## Upgrade scripts

- When a change renames or removes a field, model, XML id or view, or
  changes the format of stored data, existing databases need a script in
  the `upgrade` repo (next to community, if present).
- Path: `migrations/<module>/<version>/{pre,post,end}-<topic>.py`, with
  `from odoo.upgrade import util` and `def migrate(cr, version):`.
- Use the `util` helpers: `rename_field`, `remove_field`, `rename_xmlid`,
  `remove_view`, `rename_model`. Copy the version folder name from the
  newest folder of that module.
- If you are unsure whether a script is needed, say so in your reply.
