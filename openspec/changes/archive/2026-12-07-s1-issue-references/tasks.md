# Tasks of piece s1, the part with behaviour

The code lies in the skills repository; its pull request cites this change by its path and the commit of Werkstatt's repository, and says `Refs uellue-bot/skills#18`. The text of s1 is in `openspec/briefs/s1.md` and can go into the same pull request as commits of its own.

## 1. Tests, written to fail first

- [ ] 1.1 New entries in the list of cases of `tests/test_commit_check.py`, one per new scenario of `specs/commit-reference-check/spec.md`, with invented names. Verified by: `./check.sh` fails on exactly these cases before the change; the output is kept.

## 2. The change

- [ ] 2.1 The patterns of `plugins/kaizen/scripts/commit_check.py` (design decisions 1 to 4). Verified by: the plugin hook's half of the cases passes.
- [ ] 2.2 The same in `.githooks/commit-msg`. Verified by: the test that both hooks agree passes; `./check.sh` exits 0, its last lines quoted with the number of tests.
- [ ] 2.3 The five messages of the proposal's table run again by hand with `--message` in a scratch folder. Verified by: the table's second and fourth row now give no warning and the closing reminder; the output is in the hand-over.

## 3. Text that describes the check

- [ ] 3.1 The script's docstring and the README's two lines on the hook (README, "a commit that names ledger rows …", "a closing keyword …") name the full form. Verified by: a reread as a reader who has not seen this change; `./check.sh`.
- [ ] 3.2 The plugin's version raised, and a `Ledger:` trailer where a row is served. Verified by: what the `pre-push` and `commit-msg` hooks of the repository check, run or done by hand, and said which.

## 4. Review and hand-over

- [ ] 4.1 A review by an agent that did not write it, on another model, with the diff, this change and the brief of `CODING_STANDARDS.md`. Verified by: its findings in the hand-over.

## 5. Hallway test

- [ ] 5.1 A fresh agent that has only the plugin's README is asked, in a scratch repository with the plugin's hook and a ledger, to commit work that serves an issue of a named tracker and then to close it. Verified by: its report shows the message it wrote, the warnings it got, and that it asked before `Closes`.
