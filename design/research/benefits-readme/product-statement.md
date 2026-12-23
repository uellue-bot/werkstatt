# Product statement

Derived by an agent (the session, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. Not confirmed by the owner (away): on top of the hand-over.

## What it is, for a stranger

**Werkstatt gives a coding agent (Claude Code) a machine of its own and a GitHub account of its own, so that it works on a person's GitHub repositories without their GitHub login, keys or files in reach, and its work reaches their repository only when they merge it.**

(Corrected after the argument checks, step 8: the first version said "with nothing of the person's in reach"; the machine does get a Claude token for the person's subscription. "Only when they merge it" holds for an upstream of another owner than the bot, the usual case.)

Sources: `bin/werkstatt --help` ("Sets up agent machines for Werkstatt from the workstation"); `bin/werkstatt` `create` (fork per repository under the bot, machine with devvm, enrolment, the machine's fine-grained token of the bot); README "Security" (no shared folder, no forwarded SSH agent, no git identity of the person, the token cannot write the upstream), to be checked by the argument checkers. The purpose ("so that …") rests on the owner's notes in `why.md` (Pull: "let you work freely without having to constantly worry about maintaining barriers"; "socially inappropriate to have an agent act under my name and identity"; "having anything out of reach that could cause more damage than what one is willing to absorbe").

Second sentence, for whom: for someone who works with an agent on their own computer today and wants it out of reach of their login and files without learning containers and virtual machines (`why.md`, For whom: the owner's notes).

## Parts

- On the workstation: `werkstatt` (`init` once, `create` per machine, `add`, `tokens`, `disponent`), `werkstatt-update`, `werkstatt-code-files` (`variants.md`).
- In each agent machine: `werkstatt-claude` (starts the session with placed instructions), `werkstatt-done` (checks the set-up), `werkstatt-read` (prints an issue or pull request with each text marked as the person's or as data), `werkstatt-incoming` (sorts incoming commits), `werkstatt-upgrade`, `werkstatt-board`, `werkstatt-loaded`; the reading guard hook (`variants.md`).
- The Disponent: one Claude Code session in a rootless Podman container on the workstation that keeps a GitHub Project board (`variants.md`; `bin/werkstatt` `disponent`).
- It builds on devvm (a separate tool, `modama-rdm/devvm`), which makes the machine; Werkstatt calls `devvm create --agent` and enrols the machine (`variants.md`).

## Variants

| Axis | Values | Default | What each offers that the others do not | Source |
|---|---|---|---|---|
| The machine (main axis) | a virtual machine (libvirt); a container (Podman or Docker) | devvm's default, `DEVVM_BACKEND`, else libvirt (a VM) | VM: its own kernel, snapshots (`devvm reset`). Container: starts in seconds, needs no KVM, can get the NVIDIA GPUs (`--gpu`); shares the workstation's kernel, and under Docker the daemon runs as root | `bin/werkstatt:2177`, `:2290`, `:2299`; README "Limits" (to verify) |
| GPU | off; `--gpu` (containers only) | off | the workstation's NVIDIA GPUs in the machine | `bin/werkstatt:2299` |
| The system in the machine | Debian, Ubuntu (apt), Rocky and other RHEL-likes (dnf); others refused | devvm's default (the README says Debian 13; not verifiable here, devvm not installed) | — | `enrolment/place.d/20-installs:241`; `bin/werkstatt:74` |
| The workstation | Linux; Debian, Ubuntu, Rocky named | — | — | README; CI matrix `.github/workflows/check.yml:39-46` |
| Whose upstream | another owner's (the bot forks it); the bot's own | another owner's | — | `variants.md` |
| A repository's `CLAUDE.md` as the session's rules | yes / no per repository | yes for the person's own, no for others' | — | `variants.md` |

## What it is not

- Not a guard against a session that has been turned: inside the machine the agent is root, so everything there is a safeguard, not a barrier (README "Security"; to verify).
- Not a limit to one fork: the machine's token reaches every repository of the bot (README "Limits", uellue-bot/werkstatt#67, #75).
- Not observed from the workstation; no key list, watcher or merge command yet (README "Not done yet").
- Not for private upstreams, not for macOS (not tried), not for GitHub outside github.com, x86-64 only (`variants.md`).
- Not released as a package: a first try-out, installed by git from the branch `stable` (README).

## Differences to the current text, the repository's description and the records

- The current README opens with "Tools to direct several coding agents from one workstation". The statement opens with one agent and its own machine and account; several agents follow (several machines, the board). Reason: the owner's notes (2026-12-18) name the reader as a colleague who starts with one agent. The first README, written by the owner (cd56138): "Tools and infrastructure to coordinate agentic workflows".
- The current README says the default guest is Debian 13; Werkstatt's code leaves it to devvm (`variants.md`). Not checkable here.
- The repository's GitHub description could not be read (no reading of GitHub other than `werkstatt-read`).
