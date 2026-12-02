# Proposal: the update command for the workstation (piece 2)

## For people

**Built:** a command for your workstation that moves the clone of Werkstatt or devvm to the commit you name and refuses one not on `main` of your repository. A second, named way takes a candidate from the bot's fork: full commit id, and your yes that the planned checks ran. The command cannot see those checks. It says whether a clone is at a merged state or a candidate, and the way back.

**For you:** it replaces `devvm update`; a first install by hand comes first.

**Harmless test:** a fork-only commit given to the ordinary command is refused.

**To decide:** 2-a to 2-c.

## For agents

Not reviewed by a person. Piece 2 of `design/plan.md`, section 3; lane Werkstatt; no issue exists for it on a working tracker. "[S]" is a design sheet's proposal, "E" an endorsed lean of `openspec/stage-3-answers.md`, "agent's proposal" this text's own.

## Why

- **Decided:** code that runs on the workstation reaches it only from the principal's repositories, at a commit the principal merged (rounds 27 and 34, as the sheet `part-4.md`, section 7, records them; `design.md`, section 1 [D 27, 31, 34]).
- **Proposed by the sheet and endorsed:** "a merge is not yet a change on the workstation"; the workstation moves by one update command to a commit the principal names (`part-4.md`, section 7 [S]; answer 19, E).
- **Today:** `devvm update` is `git pull --ff-only` and takes everything merged since (`~/devvm/devvm`, line 175, at `2649ab5`; `wt-08`, W08-6). Werkstatt has no install at all (`wt-09`, W09-8).
- **A candidate is tried before the merge upstream** [D 79: 189], "preferred VM, but in the end my call" [D 94: 235]. The principal in the build session's chat on 2026-12-02, as the directing session passed it on (not yet recorded as a round): "a local try-out before merging upstream is good, but the checks we are planning should have run first."
- **Persona:** the manager (`design/stakeholders.md`), at their workstation.
- **What the request named:** "the update command for the workstation, to a named commit". I read that as the whole ask. The signed tag the sheet names for later ("once they settle") is not part of it.

## What Changes

- A command in Werkstatt's repository: `werkstatt-update NAME COMMIT`, with NAME `werkstatt` or `devvm`. It fetches `main` of the clone's remote, refuses a commit that is not on it, and checks the commit out.
- A second, named way of the same command for a candidate: `werkstatt-update NAME --candidate COMMIT` takes a commit of the bot's fork, by its full id, after the principal's typed yes to the list of planned checks.
- `werkstatt-update NAME` without a commit moves nothing and says which of the two ways the clone is in.
- The first install by hand, written down (below, and in the README).
- **Behaviour towards the user:** new command. `devvm update` is not changed; on a clone this command moved it fails with git's message (question 2-b).

## The first install by hand

The plan gives "a first install by hand" as what this piece needs first. It is, on the workstation, once (`wt-09`, step 10, with the place from answer 21, E):

1. `git clone https://github.com/uellue/werkstatt ~/.local/share/werkstatt`
2. `git -C ~/.local/share/werkstatt checkout --detach <commit>`, the commit the principal names.
3. A link to the command in `~/.local/bin` (agent's proposal, after devvm's `install.sh`).
4. devvm, where it is not yet a clone under `~/.local/share/devvm`: `git clone https://github.com/modama-rdm/devvm ~/.local/share/devvm` and its `install.sh` (the head of that file gives these two commands).

Never `~/werkstatt/`: that name is the private records the host pulls (answer 21; D 34: 97). No installer is built in this piece.

**While nothing is merged upstream, the first install is itself a candidate.** Then steps 1 and 2 read: clone as in step 1; `git -C ~/.local/share/werkstatt remote add candidate https://github.com/uellue-bot/werkstatt`; `git -C ~/.local/share/werkstatt fetch candidate`; `git -C ~/.local/share/werkstatt checkout --detach <full commit id>`, after the planned checks have run on that commit; the same for devvm with `https://github.com/uellue-bot/devvm`. From then on `werkstatt-update werkstatt` says "candidate" for this clone until an ordinary update moves it to a commit on `main`. The "try this" page of the first try-out gives this form, with the commit and where its checks are recorded.

## The two ways, and what the command can see

- **Merged state:** the clone's commit is `main` of its remote `origin` or an ancestor of it. The command tests this with git each time; it keeps no marker of its own, so a marker cannot go stale or be forged apart from the clone.
- **Candidate:** any other commit. A candidate that is later merged by a fast-forward reads as merged from then on; after a merge by the button's rebase the ids differ, and the clone stays a candidate until an ordinary update.
- **The way back:** `werkstatt-update NAME COMMIT` with a commit on `main`. Each candidate run prints that line with the commit the clone was at.
- **What "the checks have run" is to the command: something it is told.** The planned checks are the repository's check, the review by an agent that did not write the piece, the hallway test and the tests of the whole (`design/plan.md`, section 5). Their records are written in VMs, by the agents whose work they judge; a result of CI on the fork comes from a workflow file of the commit itself (sheet `part-4.md`, section 2). So nothing the command could read is more than a VM's word. It prints the four checks, says that it cannot see whether they ran, and takes the principal's typed "yes". What the command does see: that the id is full, and that the commit is on a branch of the remote `candidate`.
- **Preferred place:** a VM [D 94: 235]. The README says so beside the option; the choice is the principal's.

## Premises nobody confirmed

- The sheet's section 7 as a whole [S]; answers 19, 20 and 21 are endorsed leans.
- That the command serves devvm as well as Werkstatt: `design/README.md` and `GLOSSARY.md` say so (written by agents); the walk-through found it "not said" (W08-6).
- That the candidate way is an option of this command and not only steps by hand, and that a typed yes is how the principal's word reaches it (agent's proposal).
- "A commit the principal merged" is tested as "on `main` of the clone's remote". For `modama-rdm/devvm` that includes colleagues' merges; the repository counts as the principal's own for now [D 88: 214].

## Examples

No example of `design/examples.md` (E52 to E66) is about this piece; every scenario is marked "(assumed)". The walk-through proposed one without an ID (`wt-09`, "For the project"): a commit that is not on upstream's `main` is refused, and the command names the commit on `main` with the same tree. The first half is a scenario here. The second half is left out: whether the commit is the one that was read is left to the merge command (answer 20, E).

## The guard

**Harmless input the real flow must refuse:** the id of a commit that is on the bot's fork and not on `main` of the principal's repository; on the build machine a commit on `uellue-bot/sandbox` that `werkstatt-sandbox/sandbox` lacks. **Where the outcome is noted:** the command's message and exit status; in tests, the report of the test of the whole (the same open point as question 1-d of piece 1). **What holds when a read misses:** GitHub: no VM's token can write to the principal's repository, so a commit on its `main` was put there by a merge of a person with write access. The command adds that nothing but a named commit on that `main` reaches the clone by the ordinary way. **For a candidate no barrier holds:** it is code from the bot's fork beside the principal's keys, on the principal's word that the checks ran; what limits it is that the way is named, asks each time, and shows in every later run.

## Questions for the principal

- **2-a** (answered on 2026-12-02: a candidate is tried locally before the merge, after the planned checks. What is left:) the command cannot see whether the checks ran and takes your typed yes. Should it also show the result of CI on the fork for that commit, which is the word of a workflow the commit itself carries? Lean: no; the hand-over names the commit and where the checks are recorded. The build can start on the lean.
- **2-b** `devvm update` stays as it is and fails on a clone this command moved ("You are not currently on a branch"). Leave it, or have devvm point to this command? Lean: leave it; the unsafe way then fails. The build can start on the lean.
- **2-c** Where is devvm on your workstation today: a clone under `~/.local/share/devvm`, or a checkout you also work in? Lean: the command says when the `devvm` on your path is not the clone it moved. The build can start on the lean.

## Capabilities

### New Capabilities

- `workstation-update`: moving the workstation's clones of Werkstatt and devvm to a commit the principal names.

### Modified Capabilities

None.

## Impact

- New code in `uellue-bot/werkstatt`: one command, its tests, a README section with the first install.
- devvm: no change. Its README's line on `devvm update` stays true for a clone on a branch.
- The "try this" page of the first try-out (`design/plan.md`, section 4) takes the first install from here.
