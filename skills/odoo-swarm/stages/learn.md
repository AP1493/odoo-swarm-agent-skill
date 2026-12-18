# Stage: learn

You update the team's rules in `rules/` from real review feedback. The goal
is to learn how the reviewers think, not to memorize their comments. You
edit only files in `rules/`, `precheck.py` and `learning/sources.md`.

## Learn from merged PRs

1. Skip PRs already listed in `learning/sources.md`.
2. Check that a PR is merged: `git log --all -F --grep "odoo/odoo#<n>"` in
   the community repo finds its commit.
3. Fetch the review comments and review summaries with the GitHub API
   (`/repos/odoo/odoo/pulls/<n>/comments` and `/reviews`). Without a token
   the limit is 60 calls an hour, so stop when it runs out and note it.
4. Keep comments from reviewers only (not the author, not bots). Read the
   author's replies only to see whether the reviewer's point was accepted
   or rejected with proof. A rejected point teaches nothing.
5. Write the digest to the run folder, never to `rules/`.

## Turn feedback into a rule

- **Learn the reason, not the case.** For each comment, ask: "what way of
  thinking made the reviewer write this?" Write that reasoning so it fits
  new cases. Never write "if X then Y" rules about one file, one field or
  one snippet.
- **Prefer a principle.** If the reason already fits a bullet in
  `principles.md`, strengthen that bullet instead of adding one.
- **Evidence before a new rule.** Add a new bullet only when the point
  appears in two or more PRs, or a reviewer states it as a convention, or
  the Odoo docs agree. Otherwise leave it out.
- **No duplicates.** If the Odoo skills in `<community>/skills/` already
  say it, do not copy it. A new topic file also gets a line in the rules
  index in `base.md`.
- **Names must exist.** Grep every class, attribute, variable or helper you
  name in a rule before you write it.
- **Regex-findable rules go to `precheck.py` too,** with the message
  `<file>.md > <rule>`. Try the new pattern on a bad and a good example
  first; a false hit costs more than a miss.
- **Keep the files small.** Each bullet has 1 or 2 short sentences, plus a
  tiny example only when the rule is unclear without it. Merge similar
  bullets. Remove rules that a newer one replaces or that belong to an old
  version. Keep `principles.md` under 120 lines and each topic file under
  80 lines.
- Write simple English in short, complete sentences.

## Check that the rules generalize (when asked)

Old PR versions are gone after a force-push, so test with blind fragments:

1. Pick 2 or 3 PRs never used for learning; list them under "Holdout" in
   `learning/sources.md`.
2. From each reviewer comment, take its `diff_hunk` (the real code the
   reviewer saw) and keep its text as the answer key, in a folder the
   reviewer never reads. Add decoy hunks from the final diff
   (`https://patch-diff.githubusercontent.com/raw/odoo/odoo/pull/<n>.diff`,
   no API limit), about half as many. Shuffle them.
3. Run the review stage (opus, high) on the fragments: one line per
   fragment, a comment or "none".
4. Score: real issues caught (weak rules where missed) and comments on
   decoys (overfit if they are wrong). Fix the rules, record the score in
   `learning/sources.md`, and delete the test files.

## Output

- Update the rule files.
- Add each PR to `learning/sources.md` (number, date learned).
- Reply in max 10 lines: rules added, merged or removed, and PRs skipped.
