# Design of the fast check

Not reviewed by a person.

## Decisions a builder would otherwise take alone

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | `--fast` leaves out `test_werkstatt`, `test_update` and `test_run_tests`; CI runs the whole check after the push | the principal kept `--fast` ("6 vs 12 is significant, and more tests will come") and agreed to choose its parts by what they check (private data, smoke tests, style before a push); the three modules proposed by the agent: code of the workstation and the runner itself, and the slowest | yes |
| 2 | The tests run in forked worker processes of `concurrent.futures.ProcessPoolExecutor`, one test per task, from the last test to the first; standard library only, pytest-xdist not added | agent's proposal: no new dependency without the principal's word | yes |
| 3 | Each test runs alone with its class and module fixtures, so a failing `setUpClass` is reported once per test of its class | agent's proposal: the simplest way to spread single tests | yes |
| 4 | The runner states a pass by writing `passed` to a file descriptor that `check.sh` passes as `--done-fd 3` and captures with `$( )`; the runner's other output goes to standard error | the review's proposal (finding 6), taken by the agent; POSIX sh, no temporary file | yes |
| 5 | The deadline is `signal.alarm` in the parent for the whole run, finding the tests and stopping the workers included; default 600 s; on it the workers are killed. The first alarm raises an exception, so that the run reports the tests that had not finished; a second, five seconds later, kills the workers and ends the process, since discovery and `except Exception` can catch the first | agent's proposal: covers a module that hangs at import, which a timeout of the wait for results would miss | yes |
| 6 | A test's forked child that comes back to the runner's code ends with `os._exit(1)` before it can act as a worker | agent's proposal: three lines, and with it the deadline is a fallback, not the cure | yes |
| 7 | The default number of workers is `len(os.sched_getaffinity(0))`, else `os.cpu_count()` | the review (finding 10) | yes |
| 8 | `check.sh` runs the runner with `python3 -I`; the tests do not rely on `tools/` or `tests/` on `sys.path` beyond what discovery adds | the review (finding 12), checked: the tests pass with it | yes |
| 9 | The check of compilation reads `git ls-files`, takes `.py` files and files whose `#!` line names `python3`, and takes `--root` for its tests | agent's proposal | yes |
| 10 | The workflow pins `actions/checkout` to a commit and does not keep the token in the checkout (`persist-credentials: false`) | the review; the bot's token cannot push workflow files, so the principal pastes the file | yes |
| 11 | The private-data check is a quick form in this repository now: standard library, token shapes at their real lengths (so the tests' short fakes pass), private IPv4 addresses without libvirt's and QEMU's default networks, and the local denylist `.git/info/denylist` as in the skills repository's `pre-push` hook, but read as Python regular expressions. No `/home/<name>` pattern: the tree names five harmless ones (`dev`, `egg`, `node`, `vscode`, `x`); a person's name belongs on the denylist | the principal chose the quick form now and the general tool of `uellue-bot/skills#11` later, both in Werkstatt; the patterns are the agent's | yes |
| 12 | In a push, each new commit is checked (author, committer, message, names of added or changed files, added lines diffed with `--text`), not only the tree at the tip, so that a secret removed again in a later commit is still refused; an annotated tag with its header and message, a ref to a blob with the blob. New commits are those the remote's old tip does not reach, or, for a new ref or an unknown tip, those no branch of the remote pushed to reaches (not any remote's: a commit only an internal remote has is new to a public one). A merge is compared with its first parent. Any other object refuses the push (status 2) | agent's proposal, as in the skills repository's hook; widened after the review | yes |
| 13 | `.githooks/pre-push` runs the private-data check, then `./check.sh --fast`; activated per checkout with `git config core.hooksPath .githooks`. No `pre-commit` hook: the push is the moment data becomes public | the principal's yes to the hook; its form the agent's | yes |

## Questions

None blocking.

## Models

Built on Opus 5.5 (code without a guard; the table of `design/plan.md`, section 5, names Sonnet 5.5, and Opus 5.5 stands in where the plan had Fable). Reviewed by an agent that did not write it.

## Risks

- A test that relies on running in the same process as another test fails only in the parallel run. None does today.
- The deadline kills a worker, not the processes a hung test started; those are left to the system.
- The end marker guards against an accident, not against a test module written to cheat: while it is imported, a module runs in the runner itself, where descriptor 3 is open, and can write `passed` to it.
- A module that calls `os.fork()` while it is imported, and whose child keeps running, leaves that child holding descriptor 3; `check.sh` then waits until the child ends. The workers close the descriptor, so a fork inside a test does not do this.
- The deadline is an exception the first time, which discovery reports as a module that does not import and which code with `except Exception` swallows; five seconds later the runner kills its workers and ends with status 1 without the end marker (decision 5).
- The tests of the deadline wait for it: 10 s, and 15 s where the second alarm is needed. Since the second review they run with `-t 10` instead of `-t 3`, so that a slow runner does not fail them, and the fast check takes about 17 s on 16 processors instead of 6 s, the whole check about 24 s instead of 13 s (the waiting tests hold five workers).
- Two tests of other changes depend on the version of git (CI's runner had git 2.56.1, the build machine 2.47.3): `git remote add` refuses a remote below an existing one since git 2.51, so `test_incoming` makes it by `git config`; and git 2.56 serves the good copy of an object beside a forged one in a pack, so the second half of `test_update.PlainUpdate.test_a_forged_pack_at_an_older_release` asserts the stop where git serves the forgery and the move to the release where it serves the good copy.
