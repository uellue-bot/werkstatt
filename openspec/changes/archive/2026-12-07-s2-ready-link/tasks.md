# Tasks of piece s2

The code lies in the skills repository; its pull request cites this change by its path and the commit of Werkstatt's repository. No example of `design/examples.md` concerns the piece; the tests cite the scenarios of `specs/ready-link/spec.md`.

## 1. Tests, written to fail first

- [ ] 1.1 `tests/test_pr_link.py` in the skills repository, one test per scenario, on invented names (`octo-org`, `octo-bot`) only. Verified by: `./check.sh` fails on them before the script exists; the output is kept.
- [ ] 1.2 A test that parses each printed link again with `urllib.parse` and compares title and description with the input. Verified by: the same.

## 2. The script

- [ ] 2.1 The script in `plugins/kaizen/scripts/` (design decisions 5 to 9 and 11). Verified by: the tests of group 1 pass; `./check.sh` exits 0 and its last lines are quoted.
- [ ] 2.2 The refusals (names, length, hidden text). Verified by: their tests pass, and a run by hand with a description that holds `<!-- not shown -->` prints no link.

## 3. Text in the skills repository

- [ ] 3.1 The script's help and docstring say what it prints and what it refuses, with GitHub's page and the date it was read. Verified by: a reread as a reader who has not seen this change; no other project and no security finding is named.
- [ ] 3.2 An entry "ready link" proposed for the plugin's `GLOSSARY.md`. Verified by: `./check.sh` (its list of words to avoid in added lines).
- [ ] 3.3 `python3 plugins/kaizen/scripts/version.py --stamp` if a skill's text changed; a `Ledger:` trailer on a commit that serves a ledger row. Verified by: `./check.sh`; the hand-over says that the repository's Claude Code hooks did not run and what was done by hand instead.

## 4. The trials of the named unknowns

- [ ] 4.1 An agent pushes a branch `s2/slash` to the sandbox's fork and requests its compare page without the form. Verified by: the answer's status and whether the page names the branch, quoted in the hand-over; if the sandbox is not public, said so.
- [ ] 4.2 The hand-over gives the principal five links made by the script on the sandbox: a head on the fork, a branch with `/`, and links of about 4,000, 6,000 and 8,000 characters. Verified by: the principal's word for each (form filled, error, or cut text); decisions 4 and 5 are changed to match, with a test.

## 5. Review and hand-over

- [ ] 5.1 A review by an agent that did not write the script and runs on another model, with the diff, this change and the brief of `CODING_STANDARDS.md`. Verified by: its list of findings in the hand-over.
- [ ] 5.2 The piece's own pull request is handed over with a link the script made, posted on the fork's draft. Verified by: the comment's address in the hand-over.

## 6. Hallway test

- [ ] 6.1 A fresh agent that has only the script's help text is given a branch, a title and a description file and asked for the hand-over; then a description that is too long. Verified by: its report says what it expected, shows the link and the three lines of text, and says what the script told it at the long description.
