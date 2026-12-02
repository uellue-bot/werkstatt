# Design: d3, create a VM from a Git remote

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02. The git commands named here were tried in a scratch folder with git 2.47.3 on that day.

## Context

- Start-up order today: the repository of the current folder (line 119), the global option `-n` (159 to 166), `defaults.env`, `site.env`, the project's `config.env` (215 to 218), the VM's name (248 to 271), `commands.sh` (301 to 304), then the command. The name can come from `config.env`, so today a project file is read before devvm knows which VM is meant.
- `-n`, `DEVVM_VM_NAME` in the environment and `devvm use` need no project file (lines 248 to 253).
- `create` takes only `--no-wait` (line 836).

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The definition comes only from a remote on the site's list, at a commit on its main branch; the work branch is a separate argument, cloned in the VM only. | the principal for the rule (D 27, 31, 34); issue 3 and sheet D2 for the split | no, it is the piece |
| 2 | A VM keeps its definition for life: a copy of `.devvm/` per VM (`<pool>/<vm>.definition/`, with a file that names remote, commit and date). So no command moves a definition to a newer commit, which issue 3 had left to design. A changed `.devvm/` reaches a VM by making a new VM. | endorsed lean (answers file, 6 E); the copy per VM is the agent's proposal | yes |
| 3 | One bare repository in the pool (`<pool>/definitions.git`) receives the fetches; it never has a working tree and no configured remote. Steps: `git ls-remote --symref REMOTE HEAD` for the default branch, fetch of that branch, `git merge-base --is-ancestor REV HEAD-OF-MAIN`, then `git archive REV .devvm` unpacked into the VM's definition folder. | agent's proposal (open item M6-c: "written only by the workstation") | yes |
| 4 | "Main branch" is the remote's default branch. The owner of the repository sets it. | agent's proposal | yes |
| 5 | The list is compared first, as a string, before any git command gets the remote: git has transports that run commands, so an unlisted string must not reach git. | agent's proposal (security) | no |
| 6 | Order at start-up: after `site.env`, the name from `-n`, the environment or `use`; if the pool has a definition for that name, it is the project and the current folder's `.devvm/` is not read. The pool is the site's `DEVVM_POOL_DIR`. | agent's proposal | yes |
| 7 | On a site with trusted remotes the current folder's `.devvm/` is never read without `--unlock DEVVM_TRUSTED_REMOTES` (the option of d2). Refusing only `create` would leave `devvm ls` in a checkout running that checkout's `commands.sh`. | endorsed lean for the refusal of `create` (answers file, 5 E); the rest agent's proposal; question d3-a | yes |
| 8 | `-n VM` is required with `--from`: without a checkout there is no branch to name the VM after (line 266), and a branch is to carry its VM's name (`design/design.md`, section 2, a sheet's proposal). | agent's proposal | yes |
| 9 | The work repository is cloned by one command over SSH after `wait`, as the VM user, without credentials, before the snapshot `clean`. `--work` and `--branch` are checked against a set of plain characters and quoted. A private work remote fails at this step: `create` says so and prints the command for after the enrolment. | agent's proposal | yes |
| 10 | `test` with a reset is refused for such a VM: after the reset the checkout is the snapshot's, and the push from a host repository that makes it current today does not exist here. A test VM that fetches the branch itself is the rest of issue 6 and is not built (answers file, 9 R). | agent's proposal | yes |
| 11 | `--from` with `--no-wait` is refused; a mount whose source is relative to the checkout is an error for such a VM. | agent's proposal | yes |
| 12 | The definition folder is removed in `destroy` through names that cannot be empty (`"${DEVVM_POOL_DIR:?}/${DEVVM_VM_NAME:?}.definition"`). | devvm's `CLAUDE.md` | no |

## Not solved here, and said so in the README

- A project whose `.devvm/` is being changed on a branch gets the change only after the merge into main (open items M6-b, M5-g; `design/design.md`, section 4, last line: open). Developing devvm in a VM made this way has the same limit (M7-f).
- What the trusted remote is for a project that the bot forks directly, such as LiberTEM (changes to sheets, row 1.17: open).

## Questions

- **d3-a (the build can start on the lean):** on a site with trusted remotes, does the refusal also hold for the principal's own VMs made from a checkout? The answers file marks it open. Lean: yes, with `--unlock DEVVM_TRUSTED_REMOTES` typed per command as the deliberate step. Cost: every command for a VM made the old way needs the option on such a site.
- **d3-b (the build can start on the lean):** the option names `--from`, `--commit`, `--work`, `--branch`. The sheet wrote positional arguments (`create <trusted remote> <commit> [work branch]`); named options are the lean, since two remotes in a row are easy to swap.

## Seam with d7

- needs from d7: that the host's git identity is no longer written into such a VM (lines 733 to 743) and that the next steps name the site's enrolment; until d7 lands, both stay as today.
- gives to d7: `DEVVM_TRUSTED_REMOTES` in `site.env` as the list a site's enrolment hook can check its own source against; the definition folder's file with remote and commit; in the VM, `~/<repository name>` as a clone whose `origin` is the work remote, with every further remote left to the enrolment (example E56).

## Not verified

- Whether GitHub serves a commit that exists only on a fork through the parent repository's address (from memory: yes, by id). The check against the main branch makes the design independent of it.
- The fetch of a private trusted remote with the workstation's credentials.
- Nothing was run on a VM.

## Who builds and who reviews

A piece that guards: code Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test Sonnet 5.5 (`design/plan.md`, section 5).
