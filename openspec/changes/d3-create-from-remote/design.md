# Design: d3, create a VM from a Git remote

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02. The git commands named here were tried in a scratch folder with git 2.47.3 on that day.

## Context

- Start-up order today: the repository of the current folder (line 119), the global option `-n` (159 to 166), `defaults.env`, `site.env`, the project's `config.env` (215 to 218), the VM's name (248 to 271), `commands.sh` (301 to 304), then the command. The name can come from `config.env`, so today a project file is read before devvm knows which VM is meant.
- `-n`, `DEVVM_VM_NAME` in the environment and `devvm use` need no project file (lines 248 to 253).
- `create` takes only `--no-wait` (line 836).

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The definition comes only from the remote named with `--from`, after the person has said that they trust its content; the work branch is a separate argument, cloned in the VM only. No list of trusted remotes. | the principal (answers file, 51 P and 75 P, a trial; D 27, 31, 34 for "never the bot's fork"); issue 3 and sheet D2 for the split | yes: a trial |
| 1a | What an answer is tied to: the remote as typed (a trailing `/` or `.git` ignored) together with git's id of the tree `.devvm/` at the commit used (`git rev-parse REV:.devvm`). The id changes with any file's content, name or mode. The same content from another remote asks again. A commit without `.devvm/` has nothing to trust and asks nothing. | agent's proposal, tried in a scratch repository | yes |
| 1b | Where the answers live: `~/.config/devvm/trusted-definitions` of the invoking user, beside `site.env`, one line per answer (remote, tree id, commit, date, and "read" or "unread"). A VM cannot write it: an agent machine shares nothing, and for an ordinary VM that folder is shared only if someone mounts it. Each trusted tree is also kept by a ref in the pool's bare repository, so that it can be compared later. | agent's proposal | yes |
| 1c | The question shows: the remote, the commit, the files of `.devvm/` with their sizes, and the command that prints them. For changed content it shows instead the difference to the tree last trusted for this remote (`git diff OLD-TREE NEW-TREE`, with control characters removed, since the text comes from a remote not yet trusted). Then: `Trust this definition and run it on this workstation? [y/N]`. | the principal for "shows what changed" (75 P); the rest agent's proposal | yes |
| 1d | `-y` never answers the question. For content already trusted there is no question, with or without `-y`; for content not yet trusted `create -y` stops as it does without a terminal. This is how I read "`-y` skips the question only for content already trusted". | agent's reading of 75 P | yes |
| 1e | `--trust-unread-definition` is the longer option for "trust whatever is there": no question, and the answer is remembered as "unread". The name says what the person did not do. | the principal for the option (75 P); the name is the agent's | yes |
| 1f | Without a terminal and without trust, `create` stops before anything is sourced or made and prints the two ways on: the same command in a terminal, or with `--trust-unread-definition`. | the principal (75 P, as put by the build session) | yes |
| 1g | A "no" leaves nothing behind but the fetched objects in the pool's bare repository. | agent's proposal | yes |
| 2 | A VM keeps its definition for life: a copy of `.devvm/` per VM (`<pool>/<vm>.definition/`, with a file that names remote, commit and date). So no command moves a definition to a newer commit, which issue 3 had left to design. A changed `.devvm/` reaches a VM by making a new VM. | endorsed lean (answers file, 6 E); the copy per VM is the agent's proposal | yes |
| 3 | One bare repository in the pool (`<pool>/definitions.git`) receives the fetches; it never has a working tree and no configured remote. Steps: fetch of REV (by default the head of the remote's default branch, from `git ls-remote --symref REMOTE HEAD`), the tree id of `.devvm/`, the question, and only after a "yes" `git archive REV .devvm` unpacked into the VM's definition folder. | agent's proposal (open item M6-c: "written only by the workstation") | yes |
| 4 | REV may be any commit, branch or tag the remote gives out; the check against the main branch of the first version is gone, since trust is tied to the content and not to where the commit lies. | follows from 75 P | yes |
| 5 | The remote reaches git without a list in front of it now, and git has transports that run commands. So `--from` and `--work` accept only `https://`, `ssh://`, `USER@HOST:PATH` and an absolute path; anything else is refused before git sees it. | agent's proposal (security) | no |
| 6 | Order at start-up: after `site.env`, the name from `-n`, the environment or `use`; if the pool has a definition for that name, it is the project and the current folder's `.devvm/` is not read. The pool is the site's `DEVVM_POOL_DIR`. | agent's proposal | yes |
| 7 | (dropped with the list: a site that reads no `.devvm/` from the current folder, and `--unlock`.) | | |
| 8 | `-n VM` is required with `--from`: without a checkout there is no branch to name the VM after (line 266), and a branch is to carry its VM's name (`design/design.md`, section 2, a sheet's proposal). | agent's proposal | yes |
| 9 | The work repository is cloned by one command over SSH after `wait`, as the VM user, without credentials, before the snapshot `clean`. `--work` and `--branch` are checked against a set of plain characters and quoted. A private work remote fails at this step: `create` says so and prints the command for after the enrolment. | agent's proposal | yes |
| 10 | `test` with a reset is refused for such a VM: after the reset the checkout is the snapshot's, and the push from a host repository that makes it current today does not exist here. A test VM that fetches the branch itself is the rest of issue 6 and is not built (answers file, 9 R). | agent's proposal | yes |
| 11 | `--from` with `--no-wait` is refused; a mount whose source is relative to the checkout is an error for such a VM. | agent's proposal | yes |
| 12 | The definition folder is removed in `destroy` through names that cannot be empty (`"${DEVVM_POOL_DIR:?}/${DEVVM_VM_NAME:?}.definition"`). | devvm's `CLAUDE.md` | no |

## Not solved here, and said so in the README

- "A VM is created from the principal's repository, never the bot's fork" (D 27, 31, 34) is no longer enforced by devvm: `--from` takes any remote the person says "yes" to, a fork included. The question shows the remote; nothing stops the answer.
- A definition on a branch can now be used (`--commit` takes it, and the question shows it), which the first version could not (open items M6-b, M5-g). A VM still keeps the definition it was made with.

## Questions

- **d3-a is gone** with the list (answers file, 75 P).
- **d3-b (the build can start on the lean):** the option names `--from`, `--commit`, `--work`, `--branch`, `--trust-unread-definition`.
- **d3-c (the build can start on the lean):** the principal's words were "this folder / remote". Is the question also asked for the `.devvm/` of a checkout, where every command of devvm sources it today? Lean: not in this change; it would alter devvm for every user and deserves its own issue. Until then a checkout's `.devvm/` runs unasked, as N9 of devvm's requirements says.

## Seam with d7

- needs from d7: the agent mark (`create --agent NAME`, `--no-agent`, `DEVVM_AGENT_DEFAULT=1`), which is defined in `d7-devvm-agent-machine` and not here; whether `create --agent` without `--from` is refused (the endorsed lean of answers file, 5 E, was that an agent machine is not made from a checkout); that the host's git identity is no longer written into an agent machine (lines 733 to 743). **d7's spec still names "the site's list of trusted remotes" for the enrolment's own remote; that list no longer exists.**
- gives to d7: the definition folder's file with remote and commit; the answers file and its form, if the enrolment wants to ask the same question for its own source; in the VM, `~/<repository name>` as a clone whose `origin` is the work remote, with every further remote left to the enrolment (example E56).

## Not verified

- Tried in a scratch repository with git 2.47.3: the tree id of `.devvm/`, a ref that points to a tree, `git diff` between two tree ids, and that `git rev-parse REV:.devvm` fails for a commit without the folder. Not tried: the fetch of a commit by id from GitHub when no branch holds it.
- The fetch of a private remote with the workstation's credentials.
- Nothing was run on a VM.

## Who builds and who reviews

A piece that guards: code Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test Sonnet 5.5 (`design/plan.md`, section 5).
