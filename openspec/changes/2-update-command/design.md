# Design: the update command for the workstation (piece 2)

Not reviewed by a person. Marks as in `design/design.md`; "[S]" is the sheet `design/record/debriefs/synthesis/part-4.md`, section 7; "E" is an endorsed lean of `openspec/stage-3-answers.md`.

## Context

- The officer's scripts, the enrolment's host half, the merge command and devvm with each project's `.devvm/` run on the workstation with the principal's keys in reach, and agents in VMs write them [S]. The merge is the only step by a person in between.
- devvm today: `install.sh` links `~/.local/bin/devvm` to a clone and runs `git pull --ff-only`; `devvm update` runs the same pull in the clone the command lies in (`~/devvm/install.sh`, line 25, the link at line 33; `~/devvm/devvm`, lines 12 and 175, at `2649ab5`). `install.sh` runs under `set -eu`, so on a detached clone the failing pull ends it before the link is made. Brief `openspec/briefs/d10.md` proposes that both skip the pull on a detached clone.
- Checked on the build machine on 2026-12-02 with git 2.47.3, in scratch clones: after `git checkout --detach <commit>`, `git pull --ff-only` fails with "You are not currently on a branch."; `git merge-base --is-ancestor <commit> origin/main` ends with 0 for a commit on `main` and 1 for one that is not; `git rev-parse --verify 'main^{commit}'` resolves a branch name, so the command has to test the form of its argument itself.
- devvm's upstream is `modama-rdm/devvm`, Werkstatt's `uellue/werkstatt` (the remotes of the forks, seen with `gh repo list uellue-bot --fork`).

## Goals / Non-Goals

**Goals:** the behaviour of `specs/workstation-update/spec.md`, with the two ways (a release; a candidate); the first install written down in both forms.

**Non-Goals:** an installer for Werkstatt; a signed tag and its verification ([S]: "once they settle"); how a release is made and what is checked before `stable` moves (the principal's act; the kaizen plugin's release procedure is the model the answer names); a check that a commit is the one that was read (answer 20, E: the merge command's); the commit a VM's definition is read at (`security-pass/items-B.md`, M6-c: devvm's piece d3); any change to devvm; a call of the list of files that run code ("in these repositories nearly every file runs code" [S]).

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The clones lie at `${XDG_DATA_HOME:-~/.local/share}/werkstatt` and `…/devvm`; never `~/werkstatt/` | E (answer 21); the variable as devvm's `install.sh` reads it | yes |
| 2 | A plain `werkstatt-update` without an argument moves both clones, each to the tip of `stable` of its remote `origin`, and asks nothing. This replaces the sheet's "named commit" as the ordinary target | the principal: "a plain `update` without ceremony, like `apt upgrade`" (answer 67, P); "yes let's do that!" (answer 77, P) | theirs |
| 3 | The plain way fetches the branch `stable` of the remote `origin`; the candidate way fetches the branches of `origin` and `candidate`. No way fetches a commit by its id. Why: GitHub answers a fetch by id on a repository with commits that exist only in its forks. Tried on 2026-12-03 (task 1.6) in a clone of `werkstatt-sandbox/sandbox`, with `14ae66bbe9b5607060b7d1c0ad0186d46d35d453`, which lies on the branch `s2-head` of `uellue-bot/sandbox` only: `git fetch origin 14ae66bb…` ended with status 0 and printed `* branch 14ae66bb… -> FETCH_HEAD`. So a commit's presence in a clone says nothing; the candidate way tests that it lies on a fetched branch | agent's proposal (security) | no reason to reverse |
| 4 | A release is tested as: the commit is `origin/stable` or its ancestor after the fetch. That only the principal moves `stable` is GitHub's to hold, not the command's to see. The remote's address is the one the first install set; the command prints it and does not compare it with a list | answer 77 (P) for what a release is; the test is the agent's | yes |
| 4a | The plain way stops for a clone, with the reason, when tracked files are changed, the remote has no `stable`, the fetch fails, or the clone is at a release that the new tip of `stable` does not contain. Each clone is handled by itself; one stop makes the status other than 0. `devvm` is moved before `werkstatt`, so that the command changes its own files last | agent's proposal (security; decision 6) | yes |
| 5 | The checkout is detached, with no hooks path in effect (`-c core.hooksPath=/dev/null`); whether a hooks path is set on the principal's machines is open (`part-4.md`, section 6) | agent's proposal (security) | no reason to reverse |
| 6 | The command reads its own code completely before it changes any file of its clone | agent's proposal, for `wt-09`, step 11 | yes |
| 7 | Only changes to tracked files stop a move; untracked files are left and not named | agent's proposal | yes |
| 8 | The name `werkstatt-update`, in `bin/` of Werkstatt's repository, linked into `~/.local/bin` by hand at the first install. The name is free to change with the names of piece 3 (answer 25 is open) | agent's proposal | yes |
| 9 | Python with the standard library, and git; no other package | [S] (`part-4.md`, section 7), an agent's proposal | yes |
| 10 | This piece changes nothing in devvm and rests on neither behaviour of `devvm update` and `install.sh` on a detached clone (a failing pull today; a skipped pull if brief d10 is taken). What it rests on: its clones are detached, so neither behaviour moves them. The first install does not call `install.sh`; it checks out `origin/stable` and makes the link by hand | the agent, listed and not asked (answer 69); review of 2026-12-02, V17 | yes |
| 11 | A candidate may be tried on the workstation before the merge upstream, after the planned checks have run on it; `--candidate` stays beside the plain update | the principal, in the chat on 2026-12-02, with [D 79: 189; D 94: 235], and answer 77 (P); not yet recorded as rounds | theirs |
| 12 | The candidate way is `werkstatt-update --candidate NAME COMMIT`. It needs the full 40-character id and takes only a commit that lies on a branch of `origin` (merged and not released) or of a remote named `candidate` (the bot's fork, added by hand) | agent's proposal | yes |
| 13 | Whether a clone is at a release or at a candidate is worked out from git at each run (is the clone's commit `origin/stable` or an ancestor, after a fetch of `stable`); no marker file is kept. Why: a marker can go stale after a release or a checkout by hand, and the test also covers a first install by hand. `--status` prints it without moving anything. For the test of decision 4a alone ("the clone is at a release"), the build keeps the release the last plain update took as the ref `refs/werkstatt-update/release` in the clone, and falls back to `origin/stable` where it is missing: a `git fetch origin` by hand, as the README's own test runs it, moves `origin/stable`, and a `stable` that moved backwards would then pass (found in the build, with a test) | agent's proposal; the ref the builder's | yes |
| 14 | The command sees nothing of the planned checks, and does not show the fork's CI result. It prints the checks, says so, and asks for a typed "yes" at a terminal; without a terminal it refuses. Why: every record of a check is written in a VM, and CI on the fork runs the commit's own workflow, so reading one would dress a VM's word as the command's finding | the agent, listed and not asked (answer 69) | yes |
| 15 | A plain update takes a clone from a candidate back to the release without asking, and names the candidate's full id in its line. Why: the release is what the principal moved `stable` to, and a candidate should not stay beside the keys by oversight. Against it: a try-out of one clone ends when the principal updates for the other; the id in the line is the way to it again | the agent, listed and not asked (answer 69) | yes |
| 16 | The piece is built as a guard | the principal: "Ok!" (answer 68, P) | theirs |

## Questions that block, and assumptions to start on

Nothing blocks the build and no question is open. "Answer N, P" in this file is the principal's word as `openspec/stage-3-answers.md` gives it; none is recorded as a round yet. One act of the principal's comes before the first plain update on the workstation: a branch `stable` in `uellue/werkstatt` and `modama-rdm/devvm`; neither has one (seen 2026-12-02). Until then the "try this" page gives the first install in its candidate form. On the build machine the tests use scratch repositories and the sandbox pair.

## Who builds and who reviews

The piece is not on the list of guards in `design/plan.md`, section 5. It refuses, and it runs beside the principal's keys, so it is built as a guard (decision 16): code on Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test on Sonnet 5.5.

## Risks / Trade-offs

- **The command arrives through the path it guards** [S]: its first version is installed by hand, and a harmful version, once released, updates itself. What holds is the principal's read of the pull request that changes it and their move of `stable`; the script is short on purpose.
- **Without ceremony means without a look at the moment of the update.** The look is at the release: the principal's move of `stable`. A plain update takes whatever that tip is; the command's own checks only catch a `stable` that went backwards and a changed clone.
- **`stable` is a barrier only as far as GitHub holds it.** The rules on `main` and `stable` are the principal's act and are to be tried before they are relied on (`design/plan.md`, sections 7 and 9). In `modama-rdm/devvm` colleagues can write as well [P 76: 171].
- **Two ways to update devvm exist side by side.** On a clone this command moved, `devvm update` moves nothing. On a clone that is still on a branch it pulls `main`; that clone then reads as a candidate in `--status`, and the next plain update takes it to the release.
- **A candidate is code from the bot's fork beside the principal's keys,** and no barrier stands before it: the checks are the principal's word, and they were run by agents. The preferred place for a try-out stays a VM [D 94: 235].
- **What the command promises after a candidate** (review 2 of the build, from the directing session): a candidate is code the principal said yes to, and it ran on the workstation as them, so it could have done anything there, and the command cannot undo that. What the command does promise is that going back to the release with a plain update really takes the clone back, and that it does not report "release" when the clone is not one; so it does not trust what lies in the clone's `.git` (its own configuration beyond what a first install sets, an alternates file, the index, refs it did not fetch in the same run).
- **A candidate of Werkstatt brings its own update command.** From then on the statement "release" or "candidate" is printed by candidate code. The test that does not depend on it is git's own, which the README gives: `git -C <clone> merge-base --is-ancestor HEAD origin/stable` after `git -C <clone> fetch origin stable`; and the way back by hand is `git -C <clone> checkout --detach origin/stable`.
- **Not verified:** where devvm lies on the principal's workstation; whether a hooks path is set there.
