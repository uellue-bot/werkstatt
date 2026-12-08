# Tasks of piece c

No example of `design/examples.md` concerns this piece; the tests cite the scenarios of `specs/repository-check/spec.md`.

## 1. Tests, written to fail first

- [ ] 1.1 A test per scenario of the check of marks, on a synthetic `design.md` and a synthetic collection in a temporary folder. Verified by: the tests fail before the check exists (output kept for the hand-over).
- [ ] 1.2 A test per scenario of the check of headings, on a temporary git repository with a `design/record/` folder that holds the headings. Verified by: the same.
- [ ] 1.3 A test that runs both checks on the repository's own tree and expects no finding. Verified by: it fails before the check exists.

## 2. The checks

- [ ] 2.1 The check of marks (design decisions 2 to 4). Verified by: tests 1.1 and 1.3 pass.
- [ ] 2.2 The check of headings (design decisions 1, 5 and 6). Verified by: tests 1.2 and 1.3 pass.
- [ ] 2.3 `check.sh` at the root: the tests, then `shellcheck` on the tracked shell scripts, `check.sh` among them. Verified by: `./check.sh; echo $?` prints 0, and with a test broken on purpose in a scratch copy it prints a non-zero status.

## 3. Text

- [ ] 3.1 `README.md` at the root names `./check.sh` and what it checks, in two sentences. Verified by: a reread as a reader who has not seen this change.

## 4. Review and hand-over

- [ ] 4.1 A review by an agent that did not write the piece, with the diff, this change and the brief of `CODING_STANDARDS.md` of `uellue/skills`. Verified by: its list of findings in the hand-over.
- [ ] 4.2 The hand-over quotes the output of `./check.sh` and says that no hook and no CI runs it.

## 5. Hallway test

- [ ] 5.1 A fresh agent that has only `README.md` at the root is asked whether the design text is consistent, and then to add a decision of an invented round 999 to `design/design.md` in a scratch copy. Verified by: it finds and runs `./check.sh`, and reports that the mark is refused and why; its report is kept with the piece.
