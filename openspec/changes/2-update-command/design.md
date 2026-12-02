# Design: the update command for the workstation (piece 2)

Not reviewed by a person. Marks as in `design/design.md`; "[S]" is the sheet `design/record/debriefs/synthesis/part-4.md`, section 7; "E" is an endorsed lean of `openspec/stage-3-answers.md`.

## Context

- The officer's scripts, the enrolment's host half, the merge command and devvm with each project's `.devvm/` run on the workstation with the principal's keys in reach, and agents in VMs write them [S]. The merge is the only step by a person in between.
- devvm today: `install.sh` links `~/.local/bin/devvm` to a clone and runs `git pull --ff-only`; `devvm update` runs the same pull in the clone the command lies in (`~/devvm/install.sh`; `~/devvm/devvm`, lines 12 and 175, at `2649ab5`).
- Checked on the build machine on 2026-12-02 with git 2.47.3, in scratch clones: after `git checkout --detach <commit>`, `git pull --ff-only` fails with "You are not currently on a branch."; `git merge-base --is-ancestor <commit> origin/main` ends with 0 for a commit on `main` and 1 for one that is not; `git rev-parse --verify 'main^{commit}'` resolves a branch name, so the command has to test the form of its argument itself.
- devvm's upstream is `modama-rdm/devvm`, Werkstatt's `uellue/werkstatt` (the remotes of the forks, seen with `gh repo list uellue-bot --fork`).

## Goals / Non-Goals

**Goals:** the behaviour of `specs/workstation-update/spec.md`; the first install written down.

**Non-Goals:** an installer for Werkstatt; a signed tag and its verification ([S]: "once they settle"); a check that the named commit is the one that was read (answer 20, E: the merge command's); the commit a VM's definition is read at (`security-pass/items-B.md`, M6-c: devvm's piece d3); any change to devvm; a call of the list of files that run code ("in these repositories nearly every file runs code" [S]).

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The clones lie at `${XDG_DATA_HOME:-~/.local/share}/werkstatt` and `…/devvm`; never `~/werkstatt/` | E (answer 21); the variable as devvm's `install.sh` reads it | yes |
| 2 | One call moves one clone to one commit; the two repositories have different commits | agent's proposal, from `part-4.md`, section 11 ("Update Werkstatt or devvm on L0 … one update command with a named commit") | yes |
| 3 | The command fetches the branch `main` of the remote `origin` and never fetches a commit by its id. Why: by memory, GitHub answers a fetch by id on a repository with commits that exist only in its forks; not verified (task 1.6 tries it in the sandbox) | agent's proposal (security) | no reason to reverse |
| 4 | "Merged by the principal" is tested as: the commit is `origin/main` or its ancestor after the fetch. The remote's address is the one the first install set; the command prints it and does not compare it with a list | agent's proposal | yes |
| 5 | The checkout is detached, with no hooks path in effect (`-c core.hooksPath=/dev/null`); whether a hooks path is set on the principal's machines is open (`part-4.md`, section 6) | agent's proposal (security) | no reason to reverse |
| 6 | The command reads its own code completely before it changes any file of its clone | agent's proposal, for `wt-09`, step 11 | yes |
| 7 | Only changes to tracked files stop a move; untracked files are left and not named | agent's proposal | yes |
| 8 | The name `werkstatt-update`, in `bin/` of Werkstatt's repository, linked into `~/.local/bin` by hand at the first install. The name is free to change with the names of piece 3 (answer 25 is open) | agent's proposal | yes |
| 9 | Python with the standard library, and git; no other package | [S] (`part-4.md`, section 7), an agent's proposal | yes |
| 10 | devvm's `update` and `install.sh` are left as they are | agent's proposal; question 2-b | yes |

## Questions that block, and assumptions to start on

Nothing blocks the build. It may start on: the pieces are merged upstream before the workstation's try-out (2-a); devvm's `update` is left alone (2-b); the command says when the `devvm` on the path is another copy (2-c). Question 2-a blocks the "try this" page, not the code: on the build machine the tests use scratch repositories and the sandbox pair.

## Who builds and who reviews

The piece is not on the list of guards in `design/plan.md`, section 5. It refuses, and it runs beside the principal's keys, so by the agent's reading it is built as a guard: code on Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test on Sonnet 5.5.

## Risks / Trade-offs

- **The command arrives through the path it guards** [S]: its first version is installed by hand, and a harmful version, once merged and named, updates itself. What holds is the principal's read of the pull request that changes it; the script is short on purpose.
- **A commit on `main` is not a commit the principal read under that id** after a merge by the button's rebase (`wt-09`, W09-7). Left to the merge command (answer 20).
- **For devvm, `main` also takes colleagues' merges** [P 76: 171]; the named commit is what limits it.
- **Two ways to update devvm exist side by side** until question 2-b is answered; the old one fails on a moved clone and still works on a clone on a branch.
- **Not verified:** decision 3's claim about GitHub; where devvm lies on the principal's workstation; whether a hooks path is set there.
