# Tasks: d6

Work in a worktree of `~/devvm`, on a `*-draft` branch. Read `~/devvm/CLAUDE.md` first and follow it (the checkout has no Claude Code hooks at `2649ab5`; the checks are the commands of group 4).

## 1. Tests, written to fail first

- [ ] 1.1 A new file `tests/unit/unpushed.sh` (ending with `run_tests`), with `virsh` and `ssh` stubbed as in `tests/unit/save.sh`: one test per scenario of `specs/devvm-reset/spec.md`; for "A branch head that is no commit id", `git` on the test's `PATH` is a wrapper that logs its arguments, and the log does not hold the string. Verified by: `tests/run.sh tests/unit/unpushed.sh` fails on every test before the code changes.
- [ ] 1.2 In `tests/unit/test_command.sh`: `test` asks before its reset; `test --no-reset` does not; `test -y` reverts. Verified by: the three tests fail first.
- [ ] 1.3 In `tests/e2e/lifecycle.sh` (its one VM shares the checkout, so the input is a repository of its own): `git init ~/scratch` in the VM with one empty commit, `devvm reset </dev/null` exits with a status other than 0 and the commit is still there; then `devvm reset -y` removes it. This is the harmless input of the proposal. Verified by: `DEVVM_E2E_REQUIRED=1 tests/run.sh e2e` fails at this step before the code changes.

## 2. Code

- [ ] 2.1 The look: one script run through `vm_ssh`, and the comparison with the host repository for a repository without a remote (design, decisions 2 to 4, 8, 9). Verified by: 1.1.
- [ ] 2.2 `cmd_reset`: option `-y`, the look before line 1097, the list, the fixed line, `confirm` with the hint `use reset -y`; the case "cannot look". Verified by: 1.1.
- [ ] 2.3 `cmd_test`: `-y` among its options, passed to the reset. Verified by: 1.2.
- [ ] 2.4 `usage` and `README.md` ("Usage", "Test runs"): the question, `-y`, and that `test -y` no longer reaches the test command without `--`. Verified by: `tests/unit/cli.sh` (the usage lists every command) and a read as a first user.

## 3. devvm's own documents, in the same commit as the code

- [ ] 3.1 `design/requirements.md`: alter F7 (reset asks before it deletes work) and F8 (test asks before its reset); add the source "uellue-bot/devvm#6, measured 2026-12-01". N5 already covers a confirmation without a terminal: add `reset` and `test` to its examples.
- [ ] 3.2 `design/spec.md`: alter "Snapshots and reset" (the `reset` item) and "test" (the first paragraph); add `reset` and `test` to the confirmations in "CLI conventions"; record under "Open questions" what decision 9 leaves out. Verified by: a read of both files against the code by the reviewer.

## 4. Check and review

- [ ] 4.1 `tests/run.sh lint unit` and `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e`; report the output and the number of skipped tests, and where the machine differs from CI (the user is in the `libvirt` group).
- [ ] 4.2 Review by an agent that did not write it (design, last section), with the diff, this change and `CODING_STANDARDS.md` of `uellue/skills`.

## 5. Hallway test

- [ ] 5.1 A fresh agent with devvm's README only: make a VM with `DEVVM_SHARE_WORKSPACE=0`, commit in it, run `devvm reset` and `devvm test`, and say what it expected before each. The scenarios of the spec are part of what it covers. Verified by: its report, recorded with the change before archive.
