# Website builder and editor plugins

Read for JS in `html_builder`, `html_editor`, or the editor code of
`website` and `website_*` (plugins, options, builder actions). These rules
target master; 18.0 still runs the older `web_editor`.

## Plugins

- The class is PascalCase and ends with `Plugin`. Its `id` is the same name
  in lowerCamelCase without `Plugin` (`DummyOptionPlugin` gives
  `static id = "dummyOption"`).
- The plugin class comes first in its file and `setup()` is its first
  method. `BuilderAction` classes go at the end of the file.
- Resources follow the suffix of their kind: `_handlers`, `_predicates`,
  `_providers`, `_processors`.
- Share only the functions other plugins need. Every declared dependency
  must be used.
- A normalizer (`normalize_processors`, `on_normalized_handlers`) runs at
  every history step. Scope it: first check that the element it cares
  about is in the normalized tree. Check whether a narrower resource
  would do instead.

## Extend generic plugins through resources

- A generic plugin reads a resource (`getResource(...)`,
  `dispatchTo("..._handlers")`), and the plugin of the module that owns
  each entry registers it. The generic plugin hardcodes no module's
  selector and keeps no inline exception next to `getResource(...)`.
- Lower modules (`html_editor`, `html_builder`, `website`) never name a
  module, snippet or selector above them, not even in a comment.
  `html_builder` must work without `website`.
- Before you add a resource, custom event or editor-wide handler, check
  that an existing one cannot do the job.
- Join a list of selectors with `", "` (comma and space).

## Changing the page

- **The edited page changes only from a user action** (a drop handler, an
  action) or from a migration at editor start. Nothing writes to the DOM
  when an option component starts (`setup`, `onWillStart`). Such a change
  is not tied to a history step, so undo breaks and the block changes the
  moment the user selects it.
- Migrations of old content run in a plugin's `setup` at editor start, not
  in `cleanForSave`. `cleanForSave` only removes what must not be saved.
- **Every DOM change runs in the operation mutex**
  (`this.dependencies.operation.next(...)`, or a builder action applied
  with `applyAction`), or records no history mutation at all. Anything
  else makes the history inconsistent.
- Reach the edited content through `this.editable`, and use the iframe's
  globals (`this.window`, `el.ownerDocument.defaultView`). The editor's own
  `window` and `document` give wrong styles and create a second Bootstrap
  instance on the same element.

## Options

- State that an option derives from the DOM (visibility, disabled reason,
  current color preset) is computed in `useDomState` and read as
  `state.x`. Do not compute it once in `setup` or pass it from upstream:
  only `useDomState` refreshes after every DOM change.
- Cover every form an element can take. A container can be `.container`,
  `.container-fluid` or `.o_container_small`, so code for "the container"
  handles all three.
- A plugin or option that must work while translating is also registered
  in the `translation-plugins` registry or the
  `website.TranslationBuilderOptions` options.
