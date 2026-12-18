# Python, ORM, XML data and security

Read for any `.py` file, XML data file or manifest you touch.

## ORM

- **One recordset contract.** Do not mix `if self:` branches with `self.id`
  on a recordset that may be empty. Use `ensure_one()` and let the caller
  loop.
- **The caller picks the user and context** (`with_user`, `with_context`).
  The helper checks access for `self.env.user`.
- **No query inside a loop** over records. Know the hidden queries of the
  helpers you call: `env.ref` and `exists()` each query the database.
- Use the module's helpers and the `Domain` class instead of hand-built
  lists (`website_domain()`, `_get_website_pages`, `image_url`).
- When you match a user value with `like`, `ilike` or `=ilike`, escape `%`
  and `_`, or a search for `page_1` also matches `pageX1`.
- In multi-website code, check records and access with the right website
  in context, not only the current one.
- **Models never read `request`** (`request.env`, `request.website`) and
  never import a controller: it does not exist in crons, the shell or
  tests. Resolve request values in the controller or `ir.http` and pass
  them down.
- The current website is `self.env.website`, not `get_current_website()`.
  Outside a website route, fall back explicitly at the call site, never to
  the first website found.
- User-facing strings are translatable. Only static literals go inside
  `_()` or `self.env._()`. Do not build a sentence from pieces that are
  translated separately.

## XML data and views

- Every field you set in a data record has a purpose you can explain. Do
  not copy fields from a similar record without knowing what they do.

## Security

- Read `<community>/skills/odoo-security/SKILL.md` before you touch a
  controller, `sudo()`, raw SQL, `eval`, `Markup`, a public or RPC method,
  or access rules.
- Give the smallest access that works, in the narrowest scope. Every
  `sudo()` needs a reason the reader can see.
- Never trust data from the browser. Check on the server what the client
  form already checks.
- For each new route, decide who may call it and check what a logged-out
  user gets.
