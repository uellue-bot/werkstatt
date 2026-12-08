# Proposal: the update command for the workstation (piece 2)

## For people

**Built:** `werkstatt-update`, asking nothing, moves Werkstatt and devvm to their releases, the tips of `stable`, which only you move. It stops only when something is off: files changed in a clone, no `stable`, or a `stable` that moved backwards. `--candidate` takes a commit that is not a release: full id, and your yes that the planned checks ran, which the command cannot see. A plain update leaves a candidate and says so.

**For you:** it replaces `devvm update`; you make a `stable` branch in both repositories.

**Harmless test:** `--candidate` with a commit on no branch of your repository or the fork is refused.

**To decide:** nothing.

## For agents

Not reviewed by a person. Piece 2 of `design/plan.md`, section 3; lane Werkstatt; no issue exists for it on a working tracker. "[S]" is a design sheet's proposal, "E" an endorsed lean of `openspec/stage-3-answers.md`, "agent's proposal" this text's own.

## Why

- **Decided:** code that runs on the workstation reaches it only from the principal's repositories, at a commit the principal merged (rounds 27 and 34, as the sheet `part-4.md`, section 7, records them; `design.md`, section 1 [D 27, 31, 34]).
- **Proposed by the sheet and endorsed:** "a merge is not yet a change on the workstation"; the workstation moves by one update command to a commit the principal names (`part-4.md`, section 7 [S]; answer 19, E).
- **Today:** `devvm update` is `git pull --ff-only` and takes everything merged since (`~/devvm/devvm`, line 175, at `2649ab5`; `wt-08`, W08-6). Werkstatt has no install at all (`wt-09`, W09-8).
- **A candidate is tried before the merge upstream** [D 79: 189], "preferred VM, but in the end my call" [D 94: 235]. The principal in the build session's chat on 2026-12-02, as the directing session passed it on (not yet recorded as a round): "a local try-out before merging upstream is good, but the checks we are planning should have run first."
- **Required by the principal on 2026-12-02** (`openspec/stage-3-answers.md`, answer 67, P): "updating from release to release is a plain `update` without ceremony, like `apt upgrade`". **A release** is the tip of a branch `stable` per repository, moved only by the principal, as the kaizen plugin has it; a plain `update` goes there, and `update --candidate` stays: "yes let's do that!" (answer 77, P, the reply on `uellue-bot/werkstatt` issue 15). Neither is recorded as a round yet.
- **Persona:** the manager (`design/stakeholders.md`), at their workstation.
- **What the request named:** the plan names "the update command for the workstation, to a named commit". Answers 67 and 77 change that: the ordinary target is a release, and a named commit is the candidate way. The signed tag the sheet names for later ("once they settle") is not part of it.

## What Changes

- A command in Werkstatt's repository: `werkstatt-update`, without an argument, moves the clones `werkstatt` and `devvm` to the tip of `stable` of each clone's remote.
- A second, named way for a commit that is not a release: `werkstatt-update --candidate NAME COMMIT`, with NAME `werkstatt` or `devvm`, by the commit's full id, after the principal's typed yes to the list of planned checks.
- `werkstatt-update --status` moves nothing and says for each clone whether it is at a release or at a candidate.
- The first install by hand, written down (below, and in the README).
- **Behaviour towards the user:** new command. `devvm update` is not changed by this piece, and this piece does not rest on what it does: a clone this command moved is detached, and on a detached clone `devvm update` either fails with git's message, as today, or skips its pull, as brief `openspec/briefs/d10.md` proposes. In neither case does it move the clone. The README says to update with `werkstatt-update`.

## What the plain update checks

It asks nothing. **Done without a word:** it fetches only the branch `stable` of the remote `origin`; it switches git's hooks off for the checkout; it tests that the new tip contains the commit the clone is at. **What stops it, per clone, with the reason and a status other than 0:** tracked files changed in the clone; no branch `stable` on the remote; a fetch that fails; a clone at a release whose commit the new tip of `stable` no longer contains. **What it never takes:** a commit, a branch or another name as an argument. A commit that is not a release goes by `--candidate`.

**On a candidate, a plain update goes back to the release** and says so in that clone's line, with the candidate's full id, so that `--candidate` with that id is the way to it again. It does not ask. Why this way round: the release is the state the principal moved `stable` to, and a candidate beside the principal's keys should not stay by oversight. Its cost: a try-out of one clone ends when the principal updates for the other. The agent's decision, listed (answer 69 for questions of this detail).

## The first install by hand

The plan gives "a first install by hand" as what this piece needs first. It is, on the workstation, once (`wt-09`, step 10, with the place from answer 21, E):

1. `git clone https://github.com/uellue/werkstatt ~/.local/share/werkstatt`
2. `git -C ~/.local/share/werkstatt checkout --detach origin/stable`, the release.
3. A link to the command in `~/.local/bin` (agent's proposal, after devvm's `install.sh`).
4. devvm, where it is not yet a clone under `~/.local/share/devvm`: `git clone https://github.com/modama-rdm/devvm ~/.local/share/devvm`, then `git -C ~/.local/share/devvm checkout --detach origin/stable`, then the link by hand: `mkdir -p ~/.local/bin && ln -sfn ~/.local/share/devvm/devvm ~/.local/bin/devvm`. devvm's `install.sh` is left out on purpose: it runs `git pull --ff-only` before it links (its line 25, at `2649ab5`), which puts a fresh clone on `main` and today ends the script on a detached clone; the link is all it would add (its line 33). Where devvm is already installed there on a branch, nothing is done by hand: the clone reads as a candidate, and the first plain `werkstatt-update` takes it to the release.

Never `~/werkstatt/`: that name is the private records the host pulls (answer 21; D 34: 97). No installer is built in this piece.

**Before any of it, the principal's act:** a branch `stable` in `uellue/werkstatt` and in `modama-rdm/devvm`, at the commit they call the first release. Neither repository has one (seen with `git ls-remote --heads` on 2026-12-02). Until then a plain update stops with "no branch `stable`".

**While nothing is released, the first install is itself a candidate.** Then steps 1 and 2 read: clone as in step 1; `git -C ~/.local/share/werkstatt remote add candidate https://github.com/uellue-bot/werkstatt`; `git -C ~/.local/share/werkstatt fetch candidate`; `git -C ~/.local/share/werkstatt checkout --detach <full commit id>`, after the planned checks have run on that commit; the same for devvm with `https://github.com/uellue-bot/devvm`. From then on `werkstatt-update --status` says "candidate" for this clone until a plain update moves it to a release. The "try this" page of the first try-out gives this form, with the commit and where its checks are recorded.

## The two ways, and what the command can see

- **Release:** the clone's commit is the tip of `stable` of its remote `origin` or an ancestor of it. The command tests this with git each time; it keeps no marker of its own, so a marker cannot go stale or be forged apart from the clone.
- **Candidate:** any other commit, also one that is merged into `main` and not yet released. A candidate that `stable` later contains reads as a release from then on.
- **The way back:** a plain `werkstatt-update`. Each candidate run says so.
- **What "the checks have run" is to the command: something it is told.** The planned checks are the repository's check, the review by an agent that did not write the piece, the hallway test and the tests of the whole (`design/plan.md`, section 5). Their records are written in VMs, by the agents whose work they judge; a result of CI on the fork comes from a workflow file of the commit itself (sheet `part-4.md`, section 2). So nothing the command could read is more than a VM's word. It prints the four checks, says that it cannot see whether they ran, and takes the principal's typed "yes". What the command does see: that the id is full, and that the commit is on a branch of the remote `origin` or `candidate`. It does not show the fork's CI result either: that is the word of a workflow the commit itself carries (the agent's decision, listed).
- **Preferred place:** a VM [D 94: 235]. The README says so beside the option; the choice is the principal's.

## Premises nobody confirmed

- The sheet's section 7 as a whole [S]; answers 19, 20 and 21 are endorsed leans.
- That the command serves devvm as well as Werkstatt: `design/README.md` and `GLOSSARY.md` say so (written by agents); the walk-through found it "not said" (W08-6).
- That the candidate way is an option of this command and not only steps by hand, and that a typed yes is how the principal's word reaches it (agent's proposal).
- "Moved only by the principal" is not something the command can see: it takes the tip of `stable` of the clone's remote. What makes it true is GitHub: the bot's token cannot write there, and the rules on `main` and `stable` are the principal's act (`design/plan.md`, section 9), still to be tried. In `modama-rdm/devvm` colleagues can write too; the repository counts as the principal's own for now [D 88: 214].

## Examples

No example of `design/examples.md` (E52 to E66) is about this piece; every scenario is marked "(assumed)". The walk-through proposed one without an ID (`wt-09`, "For the project"): a commit that is not on upstream's `main` is refused, and the command names the commit on `main` with the same tree. The first half is a scenario here, in the form that the plain command takes no commit at all. The second half is left out: whether the commit is the one that was read is left to the merge command (answer 20, E).

## The guard

**Harmless input the real flow must refuse:** `--candidate` with the full id of a commit that is on no branch of the remotes `origin` and `candidate`; on the build machine, for a clone of the sandbox, the id of a commit of another repository on GitHub (review of 2026-12-02, V17: this tests the check and not the reading of arguments). The commit of the bot's fork given to the plain command stays a scenario. **Where the outcome is noted:** the command's message and exit status; in tests, the report of the test of the whole (the agent's decision, as in piece 1). **What holds when a read misses:** GitHub: no VM's token can write to the principal's repository, so the tip of its `stable` was put there by a person with write access. The command adds that by the plain way nothing but that tip reaches a clone, and that a `stable` which moved backwards is not taken. **For a candidate no barrier holds:** it is code from the bot's fork beside the principal's keys, on the principal's word that the checks ran; what limits it is that the way is named, asks each time, and shows in every later run.

## Questions, as answered

Source: `openspec/stage-3-answers.md`, the principal's words of 2026-12-02 (P), not recorded as rounds. No question is open.

- **2-a** A candidate is tried locally before the merge upstream, after the planned checks (the chat, as the answers file's section on the build session's chat has it). From release to release a plain `update` (answer 67); a release is the tip of `stable`, and `--candidate` stays (answer 77). The piece is built as a guard: "Ok!" (answer 68).
- **Decided by the agent and listed,** as the answers file has it for a question of detail (answer 69): the command does not show the fork's CI result; this piece changes nothing in devvm, and holds whether `devvm update` fails on a detached clone or skips its pull there (was 2-b; brief d10 decides which); the command says when the `devvm` on the path is not the clone it moved (was 2-c); a plain update leaves a candidate without asking.

## Capabilities

### New Capabilities

- `workstation-update`: moving the workstation's clones of Werkstatt and devvm from release to release, and to a named candidate.

### Modified Capabilities

None.

## Impact

- New code in `uellue-bot/werkstatt`: one command, its tests, a README section with the first install.
- devvm: no change by this piece. Brief d10 may change `install.sh` and `devvm update` on a detached clone; this piece holds either way.
- The "try this" page of the first try-out (`design/plan.md`, section 4) takes the first install from here.
