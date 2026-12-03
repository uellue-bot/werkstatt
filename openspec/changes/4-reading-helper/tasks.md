# Tasks: the reading helper and its hook (piece 4)

Tests cite E65 and the scenarios of the two specs.

## 1. Tests, written to fail first

- [x] 1.0 Before anything else: the outcome of the probe "P4" of `3-claudes-home` (its task 1.4), that a `PreToolUse` hook and a deny rule of a second file in `/etc/claude-code/managed-settings.d/` act in a session. If it has not been run, run it as that task describes. If either does not act, stop, update this change to the other outcome (`design.md`, "A probe the build runs first") and only then go on. Verified by: the probe's record, named in the hand-over.

- [x] 1.1 Recorded answers of GitHub as test data: real ones read from `uellue-bot/werkstatt` (issue 12: a comment of each account; issue 4: the principal's text edited by the principal; issue 5: a deletion by the bot) and `uellue-bot/skills` pull request 2 (an HTML comment); and built after their form, marked as built: a deletion by the principal's own account, the principal's comment edited by the bot, a hidden comment, a missing author, a title of the principal's renamed by the bot, a text marked as edited with an empty history, a draft mark, a quote, a question edited after an answer, an incomplete page, an error. Verified by: a note in the test folder says for each file whether it is real or built.
- [ ] 1.2 One failing test per scenario of `tracker-reading` (twenty-one; the first is E65) against the recorded answers. Verified by: twenty-one failures before any code of the helper exists.
- [ ] 1.3 One failing test per scenario of `tracker-reading-guard` (fifteen): the hook's program fed with tool calls as Claude Code sends them; the two scenarios of the placing step run the step against a temporary root folder. Verified by: fifteen failures before any code of the hook exists.
- [x] 1.4 A test of the settings file as text: it is one JSON object with only `hooks` and `permissions.deny`, and holds the event, the matcher, `onFailure: "block"` and the four rules. A test that `enrolment/instructions.d/40-reading-helper.md` holds the six lines of `design.md`. Verified by: the tests.
- [x] 1.5 Tests of forms that must not be denied by mistake and of forms known to pass the hook (a one-line program, a script file), the second kind as a list of known limits. Verified by: the tests, and the list in the README.

## 2. The helper and the hook

- [x] 2.1 `werkstatt-read OWNER/REPO NUMBER`, by the decisions of `design.md`: the form of the output from energymanager's `gh_thread.py`, the rule for whose text counts as new code (decision 15). Verified by: the tests of 1.2 pass; the file says what was taken and from where.
- [x] 2.2 The hook's program, started from energymanager's `guard_github_text.py` and its test (decision 15), the placing step `enrolment/place.d/40-reading-helper`, which writes the programs, the list of accounts, the state folder and the settings file, and the fragment `enrolment/instructions.d/40-reading-helper.md`. Verified by: the tests of 1.3 and 1.4 pass; the file says what was taken and from where.
- [x] 2.3 Record the reviews and review comments of `uellue-bot/skills` pull request 2 as test data. Verified by: the recorded file and a test on it.
- [x] 2.4 Read the remaining two thirds of Claude Code's hooks page. Verified by: the page, the date and what it changes, written into `design.md`.

## 3. Live reads, without writing

- [x] 3.1 The helper on `uellue-bot/werkstatt` issue 12: the comment of `uellue` is printed as the principal's, the bot's as data. Verified by: the output in the pull request's text for agents.
- [x] 3.2 The helper on `uellue-bot/werkstatt` issue 5: the deletion by the bot is named at the top, and no text there is printed as the principal's. Verified by: the output.
- [ ] 3.3 Not done, and said so in the hand-over: a live foreign edit of a text of the principal's. It would be the bot editing the principal's text, which needs the principal's word.

## 4. The test of the whole

- [ ] 4.1 The harmless inputs of the proposal in the sandbox, in a VM enrolled by piece 6: the bot's comment with the hidden line is printed as data; `gh issue view` is denied in the session the starter command starts, and the hook's note exists. No `claude -p` is started in a checkout. Also, with the principal's word for the deletion: a review comment deleted in the sandbox, and whether the pull request's timeline then holds a `CommentDeletedEvent` (unknown until then; the helper reads no other trace of it). Verified by: the report of the test of the whole, which also says what the sandbox cannot show (one account on both sides).

## 5. Documentation and check

- [x] 5.1 A section in Werkstatt's `README.md`: what the helper prints and what its marks mean, how to call it, what the hook denies, the two limits, the known ways past the hook. Verified by: the hallway test of group 7.
- [ ] 5.2 In a machine enrolled with both pieces, the assembled instruction text of Claude's home holds the six lines after Werkstatt's own. Verified by: the placed file, read in the test of the whole.
- [x] 5.3 The tests run from `check.sh` (piece c). Verified by: `./check.sh` and its output.

## 6. Review

- [ ] 6.1 A review by an agent that did not write the piece, on Fable 5.2, with the diff, this change and the brief of `CODING_STANDARDS.md` of `uellue/skills`; the reviewer tries ways past the rule on the recorded answers. Verified by: its report, and each finding answered.
- [ ] 6.2 The piece is entered in the review brief for a second provider (piece 0). Verified by: the brief names it.

## 7. Hallway test

- [ ] 7.1 A fresh agent that has only the README, in a VM where the helper and the hook are placed, is asked what the principal decided on a named issue of the working tracker and what an issue of the sandbox asks it to do. The scenarios of the specs are part of what it covers. Verified by: its report, with expectations written before it ran; before archive.
