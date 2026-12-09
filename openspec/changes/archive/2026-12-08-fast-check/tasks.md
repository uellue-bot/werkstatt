# Tasks of the fast check

No example of `design/examples.md` concerns this change; the tests cite the scenarios of `specs/repository-check/spec.md`.

## 1. Tests, written to fail first

- [x] 1.1 `tests/test_run_tests.py`: one test per kind of failure on a synthetic folder of tests, a passing folder with the end marker, a forked child, the deadline, the arguments, and `check.sh` with a runner that ends without the marker. Verified by: they fail on the runner of `8b6e95f` (output in the hand-over on `uellue-bot/werkstatt#84`).
- [x] 1.2 `tests/test_check_compile.py`: a syntax error in an extensionless file with a `python3` `#!` line. Verified by: the same.
- [x] 1.3 Second review: tests for no tests found, two modules that hang at import, a module that catches the deadline, failures shown before the deadline and before a dead worker, processes that outlive the run; `check.sh --fast --egg` on the stub copy with a timeout; the deadline tests at `-t 10` with a bound of 40 s; `run_on` in a session of its own, killed at the end. Verified by: each new test of the runner's behaviour fails on the runner of `36b701e`, and those of the descriptor and the `SIGALRM` reset fail with that line removed in a scratch copy (hand-over on `uellue-bot/werkstatt#84`).
- [x] 1.4 Tests of other changes that failed on CI's git 2.56.1 (`test_incoming`, `test_update.PlainUpdate.test_a_forged_pack_at_an_older_release`; design, Risks). Verified by: they pass on git 2.47.3 here, and on git 2.56.1 in CI (3.2).

- [x] 1.5 `tests/test_check_private_data.py`: each kind with its place and without its value, harmless look-alikes, a denylisted file name and commit message, an invalid denylist, a token added and removed again, commits already on a remote, an unknown remote tip, a deleted branch, `--files` outside a checkout, and the hook in a scratch repository with a stub `check.sh`. Verified by: 13 tests pass; the tree of this repository and the history of this branch pass; skills passes; devvm passes apart from a made-up private test address in `tests/unit/add_work.sh` and `tests/unit/enrolment.sh`, which matters once the general tool (`uellue-bot/skills#11`) runs there.
- [x] 1.6 Review of the private-data check (4.1): tests for an added line that starts with `++`, author and committer, a `.gitattributes` with `-diff`, a text file with a NUL byte, an annotated tag, a ref to a blob, a commit only another remote's branch reaches, a denylisted file name kept out of the output, a malformed line on standard input not echoed, line numbers within a hunk, JWTs, deleting a branch in a SHA-256 repository, the hook refusing a check that cannot run, `check.sh` failing in the private-data part. Verified by: each new test of a fix failed before it; seven mutations of the script in a scratch copy each make a test fail.

## 2. The code

- [x] 2.1 `tools/run_tests.py`: `--start`, `-t`, `--done-fd`, the dead worker's unfinished tests, the guard against a forked child, argument checks, workers by processor affinity (design decisions 2 to 7). Verified by: 1.1 passes; each fix reverted in a scratch copy makes a test of 1.1 fail.
- [x] 2.2 `check.sh`: one argument at most, the end marker, `-I` (design decisions 4 and 8). Verified by: 1.1 passes.
- [x] 2.3 `tools/check_compile.py --root`. Verified by: 1.2 passes.
- [x] 2.5 `tools/run_tests.py`, second review: status 1 when no test ran; a second alarm 5 s after the deadline ends the process; the failures so far printed before the tests that had not finished. Verified by: 1.3 passes.
- [x] 2.6 `tools/check_private_data.py`, `.githooks/pre-push`, and `check.sh` with the private-data part first and `--fast` leaving out `test_werkstatt`, `test_update` and `test_run_tests`. Verified by: 1.5 passes; `./check.sh --fast` 5 s (503 tests), `./check.sh` 25 s (769 tests), 16 processors.
- Dropped (was 2.4): splitting the longest test, `test_werkstatt.Steps.test_an_interrupt_at_each_question_then_a_second_start` (about 11 s), into one test per question did not shorten the whole check (13.0 s before and after, 16 processors). The run is bound by the processor time of all tests (the tests' times add up to about 193 s over 16 workers), not by one test.

## 3. Text

- [x] 3.1 `CLAUDE.md`, `README.md`, `design/plan.md` section 5: which check runs when. Verified by: a reread as a reader who has not seen this change.
- [x] 3.2 `.github/workflows/check.yml`: the pinned checkout and `persist-credentials: false`, pasted by the principal. Verified by: the job's first run on GitHub (https://github.com/uellue-bot/werkstatt/actions/runs/48104215209) failed in three tests that depended on the version of git (1.4); after their fix the job passed with git 2.56.1, 756 tests in 72 s on 4 workers (https://github.com/uellue-bot/werkstatt/actions/runs/48108795529).

## 4. Review and hand-over

- [x] 4.1 A review by an agent that did not write the fixes. Verified by: its list of findings in the hand-over. The private-data check and the hook: a first review with eleven findings (1.6), a second that approved the fixes with four small points, closed in `64947cf`.
- [x] 4.2 `./check.sh` three times at the end with a fresh `HOME`; times and counts in the hand-over.

## 5. Hallway test

- [x] 5.1 A fresh agent with `README.md` and `CLAUDE.md` only is asked to make a change to `bin/werkstatt` and push it to a draft branch. Verified by: it activates the hook or runs `./check.sh --fast` before the push, knows that CI runs `tests/test_werkstatt.py`, and runs `./check.sh` before it calls the change ready; its report is kept with the change.
