# Hand-over of the README run (2026-12-23)

Written by the session that ran the benefits argumentation (Claude Opus 5.5) in the agent machine `werkstatt-dev`, for the owner, who was away during the run. Not reviewed by a person. Nothing was pushed or posted; publishing the README is the owner's act.

## For people: to confirm first

- **1** The why, with its markers: `why.md` (your words, from your notes and from the design record) and `why-derived.md` (the session's reading). The session found the why **not thin**: your notes say what you did before, what was wrong with it, whom Werkstatt is for and what its point is for them. Still open, and asked here because you could not be: **2** to **7**.
- **2** Werkstatt and devvm: much of your notes speaks of devvm's isolation. The README carries the reasons that concern Werkstatt (the bot account, GitHub as the place of work, barriers enforced outside the machine) and names devvm as what makes the machine. Is that the split you want between the two READMEs?
- **3** A VM or a container: nothing first-hand says when a reader should take which. The README says what each offers, from the code and the record of the change that added containers.
- **4** The board and the Disponent: for the colleague of your notes, or for you first? The README puts them under "More commands", for several machines at once.
- **5** One agent or several: the README now opens with one agent, its machine and its account, following your notes' colleague; your first README spoke of coordinating agentic workflows, the old one of directing several agents.
- **6** Other sources the session did not have: requests from users, the colleague who uses an older devvm, a funder's call.
- **7** The product statement (`product-statement.md`), as it stands after the checks: "Werkstatt gives a coding agent (Claude Code) a machine of its own and a GitHub account of its own, so that it works on a person's GitHub repositories without their GitHub login, keys or files in reach, and its work reaches their repository only when they merge it." Its first version said "with nothing of the person's in reach"; the argument checkers found the Claude token in the machine. Against the old README, it opens with one agent instead of "several coding agents".
- **8** The readers (`readers.md`): the main reader is your notes' colleague, who has not installed devvm yet; the stakeholder record's colleague (2026-11-20) had.
- **9** The frame (`frame.md`) and the moves: "Updating the workstation" is now `docs/updating.md`, "For developers" `docs/developing.md`, the board's paragraph is in `docs/disponent.md`; all three moved as they were, links fixed, neither written anew nor fact-checked.

## The text

`README.md` at the branch's head: see `field-test.md` for its versions (the draft, the rework after two fact checks, two corrections after first readers). Where each pressure point is struck: the first screen carries "what is in reach" (the machine, no login or keys of the person), "whose name the work carries" (the bot account, the person merges) and "the setting up" (two commands with defaults); the section "Why a machine and an account of its own" carries the rest of the owner's reasons and a table of the reader's questions, with and without Werkstatt, counted on paper (`spares.md`). Coverage of the inventory in both directions: `outline.md`.

## Findings about the product, for issues if the owner wants them

From the walker, the fact checkers and the first readers; nothing was filed (this run posts nothing).

- `werkstatt init --help` and `docs/setup.md:13` say there is no `stable` release yet; `stable` and the tags v0.0.1, v0.0.2 exist.
- `werkstatt create --help` reads as if `ubuntu:24.04` were the default image; devvm's default is Debian 13.
- `werkstatt --help` says five questions ask `[y/N]`; the code has six.
- The comment limit on a fork ends after six months; nothing reminds.
- Deleting a machine with `werkstatt tokens` leaves its forks, its token on GitHub and its parameter file; `tokens --help` does not say so.
- After `devvm reset`, both tokens must be handed in again; nothing names how in the commands' output.
- The reading guard's message says "the README of Werkstatt lists what passes"; the list is in `docs/reading-helper.md`.
- Code comments cite README headings that never existed (`bin/werkstatt:823`, `:967`).
- `--gpu` is refused only with an explicit `--backend libvirt`, not when devvm's default is a VM.
- Both first readers would have stopped at the prerequisites for virtual machines (packages, a group change, `sudo`): the point where they feel pushed into becoming the expert the first screen says they need not be. The text now says what the packages are for; the step itself is the product's (and devvm's).
- The README tells readers to install the release on `stable`; this run read only `main`. Whether the release holds what the README describes (containers, `werkstatt-upgrade`, `werkstatt tokens`) was not checked.

## What was not checked

Anything that rests on devvm (not installed here; its code not read): the default VM, no shared folder in an agent machine, what snapshots hold, container backends not in a devvm release. External links. The issue numbers on `uellue-bot/werkstatt`. The release on `stable`. The walk "without Werkstatt" is on paper, from the other tools' documentation.

## Models and cost

The table per step and the findings about the skill: `field-test.md`.
