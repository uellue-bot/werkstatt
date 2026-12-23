# Why Werkstatt exists: what the session derived

Derived by an agent (the session, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. A later run checks each line against the code before reusing it and never quotes it as the owner's or as a record. The owner's own words are in `why.md`.

Sources read: `owner-notes.md`; `design/requirements.md` sections 1, 3.1, 4, 6, 7 (agent-written, not reviewed as a text); `design/design.md` section 0 and the head of section 1 (agent-written, not reviewed as a text); `design/stakeholders.md`; the history of `upstream/main` (66 commits; 5 authored by the owner without an agent's trailer: cd56138, 761cac7 and three squash merges whose bodies are agents' drafts); the pull requests the history names, read with `werkstatt-read`: uellue/werkstatt #2, #15, #17, #19, #21, #26, #34 (only their titles are the owner's; every body carries an agent's draft mark); #83 could not be read (GitHub found no issue or pull request with that number in uellue/werkstatt; the history's "#83" names another tracker). Not read: the rest of `design/record/` (frozen), devvm's repository, the kaizen plugin's repository.

## Before

- [derived] Without Werkstatt, someone who already runs an agent in a machine made by devvm still has to give it a way onto GitHub. The plain ways are the person's own login in the machine (the agent then acts as them) or copying the agent's work out by hand. Source: the README's "Security", `bin/werkstatt` (what `create` sets up); to be checked by the walker.
- [record] One chat per project with sub-agents; the bot's fork as working tracker; an author-labelling wrapper and guard hook; devvm VMs for isolation. (`design/requirements.md`, 1.2, agent-written, 2026-11-24)
- [record] PR #2's body opens: "To collaborate on projects and also to tackle non-trivial, larger projects we will need to integrate agents into the GitHub flow. At the same time, our role is shifting from writing code to managing and reviewing." Marked by the reading helper as an agent's draft; whether the owner wrote this paragraph is not known.

## Push

- [record] What slipped between workstreams in one chat: an approval given for text never shown, code deployed before its review, a cost ceiling passed, decisions spread with no list of what is open where (`design/requirements.md`, 1.1, from an agent-written debrief).

## Pull

- [derived] Werkstatt's own part, beside devvm's isolation: the bot account, its forks as the place where agents push and talk, and the owner's merge as the one way into the upstream (`bin/werkstatt`, README "Security"); the commands in the machine that mark whose text is whose (`werkstatt-read`) and which commits are foreign (`werkstatt-incoming`). To be checked by the inventory.

## Anxiety

- [derived] What could hold a reader back: the number of accounts and tokens to make (a bot account, its administrative token, a fine-grained token per machine, a Claude token); KVM and libvirt prerequisites; that it is a first try-out (`v0.0.1`, README). Source: the README's "What you need"; to be counted by the walker.

## Habit

- [derived] Running the agent on one's own computer with one's own login works and needs nothing new; the agent tool's own permission prompts are already there. Nothing first-hand beyond the owner's "pretty much everyone will run bare metal agents".

## For whom, and for whom not

- [record] `design/stakeholders.md`: the manager (the owner), a colleague enrolling an agent account in a VM (knows devvm, git, GitHub's web pages; not fine-grained tokens), the LiberTEM maintainer (the owner in another role).
- [derived] For whom not: someone who wants agents on a private upstream (upstreams must be public, README "Limits"), on macOS (not tried), or without a GitHub account to spare for a bot.

## The variants

- [derived] The machine: a VM (libvirt, the default) or a container (Podman or Docker, `--backend`). The pull request that added containers says a container "starts in seconds and needs no KVM, but it shares the workstation's kernel" (#21, an agent's draft). No first-hand reason found why containers were added, or when one should take which.
- [derived] The guest: Debian 13 by default, or Ubuntu or Rocky (`--image`); the host: Debian, Ubuntu, Rocky (#19, an agent's draft). No first-hand reason found.
- [derived] The GPU (`--gpu`, containers only).

## No longer needed

- [derived] To be counted by the walker (step 7): what the reader has to know, decide and do to get an agent working on their repository on GitHub, isolated, without their own identity, with and without Werkstatt.

## Is the why thin?

Not thin. First-hand words say what was done before (the agent on the person's own computer, a devcontainer, a VM made by hand with libvirt) and what was wrong with it (too much in reach, too general tools to learn, confusion over containers, the agent's work posted under one's own name, a chat that loses track), whom it is for (a colleague who works with agents, got uneasy, and does not want to become an expert in containers and virtual machines), and its point for that person (know less, worry less, pretend nothing; barriers enforced from outside instead of instructions and the agent tool's own safeguards).

What the material leaves open, for the hand-over (the owner cannot be asked in this run):

- **1** Much of the notes speaks of devvm (the isolated machine). Which of those reasons does the README of Werkstatt carry, and which does it leave to devvm's README? The session's reading: Werkstatt carries the bot account and GitHub as the place of work, and the barriers it adds; it names devvm's isolation as what it builds on.
- **2** The variants: why containers were added beside VMs, and when a reader should take which. Nothing first-hand.
- **3** The board and the Disponent: the owner's words in `design/requirements.md`, sections 6 and 7, are about the owner's own scale (about 50 open issues on one tracker). Is the colleague of the notes meant to use them, or are they for the owner first?
- **4** "Several agents": the first README and the requirements speak of coordinating agentic workflows and of 15 to 20 workstreams; the notes' colleague starts with one agent. Does the first screen speak of one agent or of several?
