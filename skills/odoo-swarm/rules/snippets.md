# Snippets, page layouts and themes

Read for snippet templates and their SCSS, website page layouts (`/blog`,
`/shop`, `/event`), and anything in `design-themes`.

## Structure

- Reuse first: Bootstrap classes and components (carousel, modal) and
  existing inner snippets (`s_card`, `s_rating`). Never redefine an
  existing option.
- Build on the standard structure so the main options work: a `section`,
  one `.container`, one `.row`, then columns or grid items. Avoid nested
  rows; if one is needed, restrict options on the inner columns
  (`s_col_no_bgcolor`, `s_col_no_resize`).
- Decide for each inner element whether the user may remove it
  (`oe_unremovable` if not), clone it, and where it may move.
- A snippet called in a page uses `t-snippet-call` with a `string` (its
  sidebar name), never `t-call`. If it has dynamic parts, wrap it in an
  element with `t-ignore="true"` so it stays editable.
- A variant reuses the original: a parameter on the base template, the
  same root class and `data-vcss`, not a copy of the markup. A snippet
  started from another one drops everything that does not apply, such as
  the copied `data-vxml` and unused classes.

## Markup the builder can edit

The template uses only the markup the builder itself writes, so a user can
recreate and edit every part with the options:

- Alignment is an inline `text-align` on each text element, never
  `text-center` on a column, card body or container.
- Each `<a class="btn">` sits in its own `<p>`. Bare text in a column is
  wrapped in a `<p>`. Spacing is a sibling `<p><br/></p>`, not a `<br/>`
  inside a heading.
- Font-size classes (`display-2-fs`) go on the `h*` or `p` itself.
- Columns use `col-lg-*`; add a smaller class only when the mobile layout
  differs, and never `col-12` next to `col-lg-*`. Layout uses a `row`, not
  `o_text_columns`.
- An image column holds a real `<img>`; a background image collapses on
  mobile. Padding is a `pt*`/`pb*` value the padding option offers.
- Colors use the theme presets (`o_cc1`, ...), not Bootstrap color classes
  (`bg-white`, `text-dark`), unless the snippet is a Bootstrap color
  component such as an alert.
- A grid row has only `row o_grid_mode`, and its `data-row-count` matches
  its items. A grid item has `o_grid_item` (plus `o_grid_item_image` when
  it holds only an image) and the `col-lg-*`, `g-col-lg-*` and
  `g-height-*` classes of its size. Its padding comes from
  `--grid-item-padding-x/y`. When unsure, build it in the builder and
  copy the result.
- Leave out what repeats a default or what the editor adds itself
  (`o_colored_level`, `order-*` matching the DOM order).

## Assets and versions

- A snippet's style file is an `<asset>` named `<Snippet Name> 000 SCSS` at
  the bottom of its template file. Its CSS variables are named
  `--<snippet-name>-<name>`, without `s_`.
- A revamp adds a `001` file and asset and sets the old asset to
  `active="False"`; the old file stays for old pages.
- When old markup, style or JS no longer works with the new code, set
  `data-vxml`, `data-vcss` or `data-vjs` to the next number, and keep the
  old code off the new version. To check, paste an old snippet from an
  older version's DOM into the new page, then test every option.

## Page layouts

Each editable part of a page layout is isolated (a `<p>`, an
`oe_structure`, or an xpath), or saving copies the whole view and the page
stops receiving updates. Check: save a change, then list the views created.

## Themes

- Copy the files and manifest shape of the most recent themes. Images are
  `theme.ir.attachment` records.
- Every customization must be reachable with the builder options and
  written the way the builder writes it.
- A template the theme enables or disables must also be handled in
  `theme.utils`, so switching themes stays consistent.
