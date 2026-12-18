# Tests

Read when you write or review tests. The swarm writes tests but never runs
them; the user runs them.

- **Test only the new or changed behaviour.** Do not test existing code,
  the framework, or every edge case. Add an edge-case test only when that
  edge case is the bug or a real risk.
- **Few tests, but complete for what you added:** each new state, option
  or branch gets at least one assertion, and after an action the test
  checks the resulting state. Prefer adding an assertion to an existing
  test over adding a new test.
- **No test is fine when none is needed:** CSS-only changes, pure
  refactors covered by existing tests, and code that only plugs into an
  existing extension point. A one-line comment with the reason is enough
  there.
- **Prefer Python unit tests and hoot tests.** Write a tour only when the
  behaviour needs a real browser flow across pages. Tours are slow.
  Builder and option behaviour is tested with hoot.
- In hoot, use the `contains(...)` helpers instead of querying and
  clicking by hand. They already wait for the animation frame, so do not
  add `await animationFrame()` after them.
- Undo and redo with the `undo(editor)` and `redo(editor)` helpers, not
  key presses. After each, check the option's state (input value, active
  button) as well as the DOM.
- **Every step must be needed.** Remove a step if the test proves the same
  thing without it. Reuse the existing tour and test helpers.
- The test starts from a state where the bug would show. A check that is
  already true before the action proves nothing.
- Names are short and say what is tested (no `_tour` suffix). Step
  `content` texts are short and start with a capital letter. Put the test
  in the folder where similar tests live.
- **A test checks what its name says.** Extend the test or tour that
  already covers the same flow; never add asserts to an unrelated test
  because it is convenient.
- Check the real outcome (the record changed, the font is gone), not every
  step on the way.
- Create records with only the fields the test needs. Use XML refs
  (`self.ref(...)`), never hardcoded ids. Use a saved record, and change
  each `@api.depends` field to prove the recompute.
- Cover the risks your change can break: a missing, unpublished or
  deleted record, another website, a user without access.
- A new test must fail without the fix.
- **A selector clicks exactly one element.** Pick builder buttons by
  `title` (`button[title='Left']`), not by a `data-action-param*=` part
  that another button can also contain. When a new button overlaps an old
  selector, fix the old selector too.
