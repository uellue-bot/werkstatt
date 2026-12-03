# Tasks: d3

Work in a worktree of `~/devvm`, on a `*-draft` branch. Read `~/devvm/CLAUDE.md` first and follow it.

## 1. Tests, written to fail first

- [ ] 1.1 A new file `tests/unit/from_remote.sh` (ending with `run_tests`), with local bare repositories as remotes and `virsh`, `virt-install` and `ssh` stubbed: one test per scenario of the spec that needs no VM (the question with "yes" and "no", the three scenarios of "says whose the remote is" with the fetch stubbed, an address on another host, the remembered answer, the changed definition and its difference, no terminal, `-y`, `--trust-unread-definition`, the stored definition, `push`, `fetch`, `test`). A terminal is played with `script` from util-linux if the test machine has it; otherwise the question's function is called with its answer on a descriptor, and the hand-over says which. Verified by: every test fails before the code changes.
- [ ] 1.2 In the same file, the harmless inputs of the proposal: the remote's `.devvm/` prints `d3-marker`, and with "no", without a terminal and with `-y` no output holds it and `virt-install`'s stub is not called; `git` on the test's `PATH` is a wrapper that logs its arguments, and after `create --from R --work F --branch B` the log holds no argument with F or B. Also: `--from` with `ext::sh -c ...` and with a leading `-` is refused before the wrapper is called. Verified by: fails first (today `create` rejects the options).
- [ ] 1.2a In the same file, the review's case as written in the spec ("A commit message that tries to become code"), built in a local repository with two commits; the link in the definition; a VM whose definition is empty, addressed from a checkout with a marker; `--commit` and a default branch name that begin with `-`. Verified by: fail first; the first of them fails with any implementation that archives the commit.
- [ ] 1.3 In `tests/e2e/lifecycle.sh`, without an address outside the machine: `create --trust-unread-definition --from` with a local bare repository as the remote. The VM cannot reach a path of the host, so this step covers the scenario "The clone fails" on a real VM (status not 0, the VM ready, the snapshot taken, the command printed) and `status` with the definition. Verified by: `DEVVM_E2E_REQUIRED=1 tests/run.sh e2e` fails at this step first.
- [ ] 1.4 The clone that succeeds, and the hostile work branch on a real remote, are part of the test of the whole on the sandbox (`design/plan.md`, section 4, the scenario of `wt-10`): the sandbox's repository as the remote of `--from`, a branch of the bot's fork with `.devvm/commands.sh` printing `d3-marker` as the work branch. Verified by: that test's log, with the marker absent.

## 2. Code

- [ ] 2.1 Start-up: the name before any project file; the stored definition as the project (design, decision 6). Verified by: 1.1; all existing unit tests still pass.
- [ ] 2.2 `create --from`: the accepted forms of a remote, the fetch into the pool's bare repository, the question and the answers file, the stored definition written from blobs and checked by id (decisions 1a to 1i, 3 to 5, 8, 11). Verified by: 1.1, 1.2, 1.2a.
- [ ] 2.3 The clone in the VM and the messages of its failure; `next_steps` with `-n VM` and without `push` (decision 9). Verified by: 1.2, 1.3.
- [ ] 2.4 `status`, `destroy`, `push`, `fetch`, `test` for such a VM (decisions 10, 12). Verified by: 1.1.
- [ ] 2.5 `usage`, and a README section "A VM from a remote" with what is not solved (design). Verified by: `tests/unit/cli.sh`; a read as a first user.

## 3. devvm's own documents, in the same commit as the code

- [ ] 3.1 `design/requirements.md`: a new row in the users table (a VM made from a remote, for an agent that pushes by itself; source uellue-bot/devvm#3); alter F1 (a name given with `-n` where there is no checkout), F5 (a second unshared mode), F9 (where the project configuration is read from) and N9 (the trust model: for `create --from`, a `.devvm/` runs on the host only after the person trusted that content; a checkout's `.devvm/` as before; source the owner's words of 2026-12-02, quoted in this change's proposal). N7 does not change.
- [ ] 3.2 `design/spec.md`: alter "Components" (the last paragraph, "acts on the git repository of the current directory"), "Settings" (the order at start-up; the answers file beside `site.env`), "VM identity and naming" (the files keyed on the name), "create", "test", "push and fetch" and "Project configuration"; record questions d3-b and d3-c, the owner's words of 2026-12-03 on the bot's fork as the source of decision 1j, that the question is a trial, and the two points "Not solved here" under "Open questions".

## 4. Check and review

- [ ] 4.1 `tests/run.sh lint unit` and `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e`, with the output and the number of skipped tests.
- [ ] 4.2 Review on Fable 5.2 by an agent that did not write it. It looks for any path on which a file of the current folder or of the work remote is sourced or given to git on the workstation, and for any way to get a definition sourced without a "yes" for exactly that content (an edited answers file aside), and reports what it tried.

## 5. Hallway test

- [ ] 5.1 A fresh agent with devvm's README only: make a VM from a remote with a work branch and say what it understood the question to ask, look at `status`, make a second VM from the same remote, and one after the remote's `.devvm/` changed. The scenarios are part of what it covers. Verified by: its report, recorded before archive.
