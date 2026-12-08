# Design: d6, `reset` and `test` say what is unpushed and ask

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02.

## Context

`cmd_reset` (lines 1089 to 1104) reverts at once; `cmd_test` calls it at line 1427 unless `--no-reset`. `confirm` (lines 49 to 57) already fails without a terminal and prints a hint; `destroy` uses it with `-y`. `devvm test` passes the first word that is not one of its options to the test command (line 1415).

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | Only "`reset` and `test` say what is unpushed and ask". No test VM, no list of files that run code. | the record (answers file, 9 R) | yes |
| 2 | Where devvm looks: each `~/*/.git` of the VM user, and every worktree `git worktree list` names for it. Reason: today's unshared VM has its checkout at `~/<DEVVM_VM_REPO>` (`~/devvm/design/spec.md`, "push and fetch"), and the build machine has three checkouts in the home folder and worktrees under `~/wt/`. A shared checkout lies on the host and is not looked at. | agent's proposal | yes |
| 3 | "On no remote": `git rev-list --count BRANCH --not --remotes` per branch, and `git status --porcelain` per worktree. Tried in a scratch repository with git 2.47.3 on 2026-12-02: a branch one commit ahead of its remote gives 1, a new branch with two commits gives 2. The remote-tracking refs are as the VM last saw the remote; devvm does not fetch. | agent's proposal | yes |
| 4 | A repository without any remote (the VM filled by `devvm push`): devvm reads the branch heads from the VM and asks the host repository whether it has each commit (`git cat-file -e`). What the VM reports as a branch head is a string from the VM: devvm takes it only if it is 40 hexadecimal digits, before git sees it; anything else is listed as "could not be read" (review of 2026-12-02, V15). This is the case measured on issue 6. Outside a host repository the branches are listed as "cannot be compared". | agent's proposal | yes |
| 5 | When devvm cannot look, it asks. The other choice, reverting in silence, is today's defect for a VM that was stopped with work in it. | agent's proposal, confirmed with answer 48 | yes |
| 6 | The question appears only when something is found or could not be looked at. Reason: a question at every reset trains `-y` (open items M7-e, V3-b). | agent's proposal | yes |
| 7 | `-y` is the word for `reset` and for `test`, as for `destroy`. For `test` this takes `-y` away from the test command when it is the first word; `--` passes it on as before. | agent's proposal | yes |
| 8 | The look is one script sent with `vm_ssh` (one connection). Its output is treated as data: control characters removed, 20 lines at most. Reason: what a VM prints reaches the principal's terminal (`design/design.md`, section 1, "The terminal as a crossing"; D 93: 230). | agent's proposal | yes |
| 9 | Not counted: stashes, commits on a detached HEAD, files outside repositories. One fixed line says that everything else in the VM is lost as well (the issue names "the tools installed since, and the Claude Code setup"). | agent's proposal | yes |
| 10 | The look runs before the saved state is discarded (line 1097), so that "no" leaves the VM as it was. | agent's proposal | yes |

## Questions

None open. d6-a is answered: the question holds for every user of devvm, also upstream, and a `reset` of a VM that is shut off asks where it did not before: "yes your lean makes sense!" (the principal; answers file, 48 P). `-y` restores the old behaviour for scripts. For devvm's other maintainers it stays a point of the pull request upstream, which is the principal's to open.

## Assumptions the build may start on

- Decisions 2 to 10 as leans.
- The VM user's login shell has git. Where it has not (a project without git in `DEVVM_PACKAGES`), there is no repository to lose and the look reports nothing.

## Seam with d7

- needs from d7: nothing.
- gives to d7: nothing. Once the enrolment takes its own snapshot (wt-10, step 24), which snapshot a plain `reset` returns to is the enrolment's question, not this change's.

## Not verified

- The script was not run in a VM; the git commands were tried in a scratch repository only.
- How long the look takes on a VM with many repositories.

## Who builds and who reviews

By the table in `design/plan.md`, section 5: the piece reports, so it counts as a guard. Code: Opus 5.5. Review: Fable 5.2, an agent that did not write it. Hallway test: Sonnet 5.5.
