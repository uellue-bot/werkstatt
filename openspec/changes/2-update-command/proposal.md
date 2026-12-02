# Proposal: the update command for the workstation (piece 2)

## For people

**Built:** a command for your workstation that moves the clone of Werkstatt or of devvm to the commit you name, and refuses a commit that is not on `main` of your repository. A merge alone changes nothing on the workstation.

**For you:** this command with a commit id takes the place of `devvm update`. Before it, a first install by hand: the code is merged into your repositories, both are cloned under `~/.local/share/`, you check out a commit.

**Harmless test:** a commit that exists only on the bot's fork must be refused.

**To decide:** questions 2-a to 2-c.

## For agents

Not reviewed by a person. Piece 2 of `design/plan.md`, section 3; lane Werkstatt; no issue exists for it on a working tracker. "[S]" is a design sheet's proposal, "E" an endorsed lean of `openspec/stage-3-answers.md`, "agent's proposal" this text's own.

## Why

- **Decided:** code that runs on the workstation reaches it only from the principal's repositories, at a commit the principal merged (rounds 27 and 34, as the sheet `part-4.md`, section 7, records them; `design.md`, section 1 [D 27, 31, 34]).
- **Proposed by the sheet and endorsed:** "a merge is not yet a change on the workstation"; the workstation moves by one update command to a commit the principal names (`part-4.md`, section 7 [S]; answer 19, E).
- **Today:** `devvm update` is `git pull --ff-only` and takes everything merged since (`~/devvm/devvm`, line 175, at `2649ab5`; `wt-08`, W08-6). Werkstatt has no install at all (`wt-09`, W09-8).
- **Persona:** the manager (`design/stakeholders.md`), at their workstation.
- **What the request named:** "the update command for the workstation, to a named commit". I read that as the whole ask. The signed tag the sheet names for later ("once they settle") is not part of it.

## What Changes

- A command in Werkstatt's repository: `werkstatt-update NAME COMMIT`, with NAME `werkstatt` or `devvm`. It fetches `main` of the clone's remote, refuses a commit that is not on it, and checks the commit out.
- The first install by hand, written down (below, and in the README).
- **Behaviour towards the user:** new command. `devvm update` is not changed; on a clone this command moved it fails with git's message (question 2-b).

## The first install by hand

The plan gives "a first install by hand" as what this piece needs first. It is, on the workstation, once (`wt-09`, step 10, with the place from answer 21, E):

1. `git clone https://github.com/uellue/werkstatt ~/.local/share/werkstatt`
2. `git -C ~/.local/share/werkstatt checkout --detach <commit>`, the commit the principal names.
3. A link to the command in `~/.local/bin` (agent's proposal, after devvm's `install.sh`).
4. devvm, where it is not yet a clone under `~/.local/share/devvm`: `git clone https://github.com/modama-rdm/devvm ~/.local/share/devvm` and its `install.sh` (the head of that file gives these two commands).

Never `~/werkstatt/`: that name is the private records the host pulls (answer 21; D 34: 97). No installer is built in this piece. **The step needs the pieces to be on `main` of the principal's repositories first** (question 2-a); the first try-out's "try this" page has to say so.

## Premises nobody confirmed

- The sheet's section 7 as a whole [S]; answers 19, 20 and 21 are endorsed leans.
- That the command serves devvm as well as Werkstatt: `design/README.md` and `GLOSSARY.md` say so (written by agents); the walk-through found it "not said" (W08-6).
- "A commit the principal merged" is tested as "on `main` of the clone's remote". For `modama-rdm/devvm` that includes colleagues' merges; the repository counts as the principal's own for now [D 88: 214].

## Examples

No example of `design/examples.md` (E52 to E66) is about this piece; every scenario is marked "(assumed)". The walk-through proposed one without an ID (`wt-09`, "For the project"): a commit that is not on upstream's `main` is refused, and the command names the commit on `main` with the same tree. The first half is a scenario here. The second half is left out: whether the commit is the one that was read is left to the merge command (answer 20, E).

## The guard

**Harmless input the real flow must refuse:** the id of a commit that is on the bot's fork and not on `main` of the principal's repository; on the build machine a commit on `uellue-bot/sandbox` that `werkstatt-sandbox/sandbox` lacks. **Where the outcome is noted:** the command's message and exit status; in tests, the report of the test of the whole (the same open point as question 1-d of piece 1). **What holds when a read misses:** GitHub: no VM's token can write to the principal's repository, so a commit on its `main` was put there by a merge of a person with write access. The command adds that nothing but a named commit on that `main` reaches the clone.

## Questions for the principal

- **2-a** The first try-out on your workstation needs the built pieces on `main` of `uellue/werkstatt` and `modama-rdm/devvm`; nothing is merged there yet. Do you merge first, from ready links, or try once from the fork's branch by hand, which this command refuses? Lean: merge first; for devvm that reaches colleagues who follow `main`. The build can start on the lean; the "try this" page waits for the answer.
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
