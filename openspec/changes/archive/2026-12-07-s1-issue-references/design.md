# Design of piece s1, the part with behaviour

Not reviewed by a person.

## Decisions a builder would otherwise take alone

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | After a keyword, `#n` and `owner/repo#n` are both a reference. Owner and repository hold the characters GitHub allows in such names | [D 79: 186] for the form; the pattern is the agent's proposal | yes |
| 2 | A ledger row that cites "issue n" is satisfied by a reference to issue n on any tracker, the public one included | the agent: the ledger names no tracker, and would have to before the check could tell them apart | yes |
| 3 | The reminder quotes the reference as written, tracker included | agent's proposal, so that the person asked knows which issue | yes |
| 4 | The warning that a row's issue is not referenced keeps its wording and names `Refs #n`; it does not tell a project to write the full form | agent's proposal: most projects that use the plugin have one tracker | yes |
| 5 | `commit_check.py` and `.githooks/commit-msg` change together, and the new cases go into the list both are tested on | the skills repository's own test ("both hooks agree on the cases") | no: the test enforces it |
| 6 | A full link after a keyword is left as it is today | not asked; not verified what GitHub does with it | yes |
| 7 | A short `Refs #n` is not warned about, also where a project has a working tracker. The script cannot know that a project has two trackers, and a setting for it was not asked for | the agent | yes |

## Questions

None. Decisions 2 and 7 were put to the principal as questions and are the agent's: "No idea -- main thing is that they are closed, no noise. Not important, we fix wrong behavior there in tests." (answer 72, P). So the leans stand, the check adds no warning beyond the two forms, and a wrong behaviour that shows up later is fixed with a test.

## Models

Built on Sonnet 5.5: a change to two patterns and their cases, in a hook that warns and never blocks. Reviewed by an agent that did not write it, on Fable 5.2, since the script runs after every commit in every project that has the plugin.

## What the skills repository asks of the builder

From `~/skills/CLAUDE.md`: the change to the script gets tests in `tests/` that fail without it; "ready" only with the output of `./check.sh` (181 tests pass at `a5cecd4`, run 2026-12-02); the repository is public, so the cases use invented names (`octo-org/octo-repo`); the script's docstring states how Claude Code runs the hook, and a builder who changes those sentences checks them with `claude --help` or the documentation and names the source, otherwise leaves them; the commit carries a `Ledger:` trailer if it serves a ledger row (rows 312 and 314 are the script's, by its docstring; the builder checks whether they are still open). `core.hooksPath` is not set in `~/skills` on the build machine (looked at 2026-12-02), so that repository's `commit-msg` and `pre-push` hooks do not run there: the builder sets it in their worktree or does by hand what they check, the version of the plugin raised with the change among it, and says which.
