# Design of piece c: `check.sh`

Not reviewed by a person.

## Decisions a builder would otherwise take alone

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | `check.sh` skips `design/record/`, `design/research/` and `design/walkthroughs/` in the check of headings | answer 11 (R: the record session's reading, endorsed) | yes |
| 2 | Marks in parentheses, such as `(D 59: 144)`, are marks and are checked | answer 12 (R) | yes |
| 3 | A round exists when `design/record/debriefs/fmea-collection.md` has a heading `## Round N`. Several rounds in one mark (`D 15, 26`), a range (`D 13 to 15`) and several marks in one bracket (`L 76: 169; D 77: 181`) are each resolved; what follows a colon is not checked | agent's proposal, from the head of `design/design.md` ("rounds without an item are joined by commas") and from the forms found in the file today | yes |
| 4 | Only `D` marks are checked; `[L …]` and `[P …]` are not. They would pass today but for line 38, where an `L` stands without a round on purpose | the agent, from the plan's wording ("every [D] mark") | yes |
| 5 | A heading matches when its text, at any heading level, equals a part heading of `design/design.md` with its number. The set is read from `design/design.md` at each run, not written into the script | agent's proposal. Without the number, `GLOSSARY.md` fails on a group title that is no second design | yes |
| 6 | The check of headings covers the Markdown files git tracks, wherever they lie, except the three skipped folders | agent's proposal; the plan says "no file outside `design.md`" | yes |
| 7 | The form follows `check.sh` of the skills repository: a POSIX shell script at the root that runs `python3 -m unittest discover -s tests` and stops at the first failing part; the two text checks are a Python script with tests in `tests/`, on synthetic trees | agent's proposal, from the standing instruction to follow an established pattern; Python 3.13 and git 2.47 are on the build machine | yes |
| 8 | Lint: `shellcheck` on the shell scripts git tracks. No linter for Python is added | agent's proposal: `shellcheck` is installed on the build machine and was the plan's check of `.devvm/` (plan, section 12); a Python linter would be a new dependency, which needs the principal's word | yes |
| 9 | No git hook and no CI workflow runs `check.sh` in this piece. The skills repository has both; here a walk-through proposed CI with the third pull request (W09-21, an idea), and a workflow file is itself a file that runs code on a branch | the agent; nobody asked for either | yes |
| 10 | `check.sh` does not run `openspec validate`. OpenSpec is installed on the build machine and not on the workstation, and a part that is skipped on one machine was not asked for | the agent | yes |

## Questions

None. Decisions 4, 9 and 10 were put to the principal as questions and are the agent's: "No idea, sounds rather detailed. No unnecessary noise, please." (answer 69, P). The leans stand, and a question at this level of detail is decided by the agent and listed here.

## Models

Built on Sonnet 5.5 (code without a guard, `design/plan.md`, section 5). Reviewed by an agent that did not write it, on Sonnet 5.5 or Fable 5.2.

## Risks

- A check that is too strict blocks every later piece. The tests therefore include today's tree as a case that passes.
- The collection is frozen record; a new round is added to it with its decision (`design/README.md`). A mark committed before its round's heading fails the check, which is the intended order.
