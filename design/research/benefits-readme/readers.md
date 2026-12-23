# Readers of Werkstatt's README

Derived by an agent (the session, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. Markers as in `why.md` and `why-derived.md`. Not confirmed by the owner (away); the first reader's profile rests on their notes.

## R1 The reader who lives in the before (the main reader)

[answered] "A colleague who works with agents, in principle, got uncomfortable after realizing what could happen [...], but also not ready to become a containerization and virtualization expert. I hand them the link to devvm and werkstatt" (owner's notes, 2026-12-18).

Profile, for the load indicators (the session's reading of the notes, [derived] where it goes beyond them):
- **Does today:** runs a coding agent (Claude Code) on their own Linux workstation or laptop, logged in as themselves, in their own checkout ("bare metal"); posts what the agent made under their own GitHub account. [answered: "pretty much everyone will run bare metal agents"]
- **Knows:** their research code, git, GitHub as a user (account, clone, push, pull requests, issues), a shell, `sudo` on their own workstation, Claude Code and its permission prompts. [derived]
- **Has:** a Linux workstation they administer, a GitHub account, a Claude subscription, the code on GitHub. [derived]
- **Has never done:** made a VM with libvirt or a container for development; made a second GitHub account or a fine-grained token; installed devvm. [answered: "not ready to become a containerization and virtualization expert"; derived for tokens]
- **Wants ten minutes after the link:** to be working with the agent in a machine of its own, with "an appropriate level of protection", surprised how easy it was. [answered]
- Where the stakeholder record differs: its colleague (2026-11-20) already used devvm; the notes (2026-12-18) are later and first-hand, and decide.

## R2 The first visitor

Someone who reaches the repository's page without a link from the owner, and has not decided to read on. Needs, in the first screen: what it is, whether it concerns them, what it asks of them (Linux, KVM, a GitHub account for a bot, a Claude subscription), and that it is a first try-out. [derived]

## R3 The principal directing several agents

[record] The manager (`design/stakeholders.md`; interviewed); [relayed] "15-20 across maybe 10 projects" (`design/requirements.md`, 1.3). Reads the README for the commands beyond the first machine: `add`, `tokens`, the board, the Disponent, updating. [derived]

## Per variant and large area

| Variant or area | Reader its records name | Marker |
|---|---|---|
| VM (libvirt, default) | R1, R3 | [derived] from the default |
| Container (Podman, Docker) | none recorded; the pull request names someone without KVM (#21, agent's draft) | [record] |
| `--gpu` | none recorded | — |
| Guests and hosts: Debian, Ubuntu, Rocky | none recorded | — |
| Enrolment and commands in the machine | R1 (uses them through the session), R3 | [derived] |
| The board and the Disponent | R3 ([relayed] requirements 6 and 7) | [relayed] |
| Updating (`werkstatt-update`, `werkstatt-upgrade`, candidates) | R3; R1 after the first weeks | [derived] |
| The developers' check | contributors to Werkstatt; agents working on it | [derived] |
