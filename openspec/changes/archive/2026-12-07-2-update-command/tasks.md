# Tasks: the update command for the workstation (piece 2)

No example of `design/examples.md` covers this piece; the tests cite the scenarios of `specs/workstation-update/spec.md`.

## 1. Tests, written to fail first

- [x] 1.1 A test helper that builds, under the test's own temporary folder, two upstream repositories with the branches `main` and `stable`, a fork of each with one commit more, and a data home with clones named `werkstatt` and `devvm`, each with a remote `candidate` that points at its fork. Verified by: the tests below use it and leave no file behind.
- [x] 1.2 One failing test per scenario of the spec; the tests of the candidate way drive the question through a pseudo-terminal, and the tests of the plain way run without a terminal, to show that it asks nothing. Verified by: the test run shows one failure per scenario before any code of the command exists.
- [x] 1.3 A test that a `post-checkout` hook in a hooks path of the user's git configuration does not run. Verified by: the test, with a hook that writes a marker file.
- [x] 1.4 A test that the command, started as a copy inside the clone `werkstatt`, completes when the release replaces that file, and that `devvm` is moved first. Verified by: the test.
- [ ] 1.5 The harmless input in the test of the whole: on the build machine a clone of `werkstatt-sandbox/sandbox` under a temporary data home, with a remote `candidate` at `uellue-bot/sandbox`; `--candidate` with the full id of a commit of another repository, which is on no branch of either remote; and, as the second case, the id of a commit pushed to a branch of `uellue-bot/sandbox` only, given to the plain command. Verified by: both refusals and the unchanged clone, noted in the test's report. Run behind the lock of the tests of the whole. A branch `stable` in the sandbox, for a plain update there, is made with the token that plays the principal.
- [x] 1.7 A test that after a move a clone is detached, and that `git pull --ff-only` in it moves nothing, whatever its exit status: the one thing this piece needs of `devvm update`. Verified by: the test.
- [x] 1.6 With the fork's commit: `git fetch origin <id>` in that clone, to see whether GitHub hands out a fork's commit by id. Verified by: the output, written into `design.md`, decision 3, in place of "by memory".

## 2. The command

- [x] 2.1 `bin/werkstatt-update`, with `--candidate NAME COMMIT` and `--status`, by the decisions of `design.md`. Verified by: the tests of group 1 pass.

## 3. Documentation and check

- [ ] 3.1 A section in Werkstatt's `README.md`: the first install by hand in both forms, as in the proposal; that a release is the tip of `stable` and who moves it; the plain update, what it does without a word and what stops it; how to see whether a clone is at a release or a candidate, with git's own test; that a plain update leaves a candidate; the candidate option, that the command is told and does not see that the checks ran, that a VM is the preferred place, and the way back; that devvm is updated with `werkstatt-update` and not with `devvm update`, without a statement of what `devvm update` does on a moved clone; that a merge alone changes nothing. Verified by: the hallway test of group 5.
- [ ] 3.2 The first install in its candidate form as a block for the "try this" page of the first try-out, with the commit and where its checks are recorded. Verified by: the page's own review.
- [x] 3.3 The tests run from `check.sh` (piece c). Verified by: `./check.sh` and its output.

## 4. Review

- [ ] 4.1 A review by an agent that did not write the piece, on Fable 5.2, with the diff, this change and the brief of `CODING_STANDARDS.md` of `uellue/skills`. Verified by: its report, and each finding answered.

## 5. Hallway test

- [ ] 5.1 A fresh agent that has only the README installs Werkstatt and devvm by hand in a nested VM of the build machine, with scratch repositories as the remotes, updates both after a new release, tries a commit of the fork by the plain way and by the candidate way, says whether each clone is at a release or a candidate, and goes back. The scenarios of the spec are part of what it covers. Verified by: its report, with expectations written before it ran; before archive.
