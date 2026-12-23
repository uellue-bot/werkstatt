# Arguments

Derived by an agent (the session, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. Readers: `readers.md` (R1 the colleague who works with an agent on their own computer today; R2 the first visitor; R3 the principal directing several agents). Inventory rows are cited by area letter and item name (`inventory.md`); counted rows by the question of `spares.md`.

Row 0, the product statement's claims (`product-statement.md`), checked as claims only:

| Id | Claim | Source |
|---|---|---|
| 0a | Werkstatt sets up a machine of its own for a coding agent (Claude Code), made by devvm, as a VM or a container. | `bin/werkstatt` create; B "One command", "Backend choice" |
| 0b | The agent acts on GitHub through a GitHub account of its own (the bot), which pushes to the bot's forks of the person's repositories. | B "Fork, Issues on", G "Bot identity", "Remotes set" |
| 0c | Nothing of the person's is in the agent's reach: no shared folder, no forwarded SSH agent, no git identity or GitHub login of the person in the machine. | README "Security" (to verify against `bin/werkstatt`, `devvm create --agent`) |
| 0d | The agent's work reaches the person's repository only when the person merges it: the machine's token cannot write the upstream. | B "Machine GitHub token"; G `werkstatt-done` dry-run push |
| 0e | Default machine: a VM (libvirt) unless `--backend` or devvm's `DEVVM_BACKEND` says otherwise; a container shares the workstation's kernel. | `bin/werkstatt:2177`, `:2290`; README "Limits" |
| 0f | Inside the machine the agent is root, so what runs there is a safeguard, not a barrier; the machine's token reaches every repository of the bot. | README "Security", "Limits" |
| 0g | Upstreams must be public repositories on github.com; x86-64 only. | B "Private upstream refused"; variants |

## Fixed: the owner's reasons that the code bears out

| Id | Argument | Reader | Scope | Mechanism | Source (why / code) |
|---|---|---|---|---|---|
| F1 | The agent works under an account of its own, not the person's: what it writes and pushes carries the bot's name, so nobody, the person included, is made to look as if they wrote it. | R1 | all | bot account; git identity of the bot and a signing key of the machine's own; the machine's GitHub token is the bot's | why: Pull "socially inappropriate to have an agent act under my name", "pretend nothing"; G "Bot identity and own signing key", B "Machine GitHub token" |
| F2 | What could do more damage than the person will absorb is out of the agent's reach: their login, keys and files are not in the machine, and the agent cannot write their repository. | R1 | all; the wall is thinner for containers (shared kernel) | machine made with no shared folder, no forwarded SSH agent, no person's identity; fine-grained token of the bot that GitHub refuses on upstream | why: Pull "having anything out of reach that could cause more damage than what one is willing to absorbe"; B, G `werkstatt-done`; README Security |
| F3 | The barriers that matter are enforced outside the agent's reach (by GitHub and by the workstation), not by instructions or by the agent tool's own prompts, which a session can talk itself past. | R1 | all | barrier vs safeguard: GitHub refuses the token's writes to upstream; the bot's administrative token stays on the workstation | why: Before "mere instructions are a weak safeguard", 2026-12-22 "externally enforced barriers instead"; README Security; GLOSSARY |
| F4 | The person does not have to learn virtual machines, containers, tokens or GitHub's settings: one command takes a GitHub link to a working machine, asks each step with a default, and goes on after a stop. | R1 | all | `werkstatt create`: fork, invitation, comment limit, devvm, enrolment, token at a pre-filled link, completion check | why: For whom "not ready to become a containerization and virtualization expert", Habit "without needing to be an IT systems engineer"; B "One command", "Every step asked", "Resumable" |
| F5 | The agent can be let loose: the person need not watch every command or keep maintaining permissions, because the reach is limited from outside. | R1 | all | as F2, F3 | why: Pull "let you work freely without having to constantly worry about maintaining barriers and enforcing rules", Push "tedious to worry about permissions" |
| F6 | Work happens on GitHub, the tracker and review the person already knows, not in a chat: the agent pushes branches to the bot's fork, takes issues there, parks ideas as issues, and the person comments and merges. | R1, R3 | all | fork with issues on; label `idea`; person invited as collaborator; comments limited to collaborators | why: Push "integration with GitHub that was missing", Pull "a proper, proven issue tracker"; B "Fork, Issues on", "Label idea", "Comments limited" |
| F7 | Text from others on the tracker cannot steer the agent as if it came from the person: the machine prints each text marked as the person's or as data. | R1, R3 | all; a safeguard in the machine | `werkstatt-read`, reading guard | why: [relayed] round 76 "outside influence that turns or tricks an agent"; I |
| F8 | More work per unit of the person's attention: several machines, one board kept by a session that flags what waits for the person. | R3 | Disponent: rootless Podman; the board made by hand | Disponent, `werkstatt-board` | why: [relayed] requirements 1.3; D |

## Counted: what the product removes (from `spares.md`, on paper)

Ordered by what it removes: a goal undone, a lookup outside the documentation, a concept, a recovery.

| Id | Argument | Reader | Scope | Mechanism | Source |
|---|---|---|---|---|---|
| C1 | Without it, the plain way pushes as the person (A) or forwards their git credentials and SSH agent into the container by default (B): the protection is undone without a warning. With Werkstatt the agent pushes as the bot and gets none of the person's credentials. | R1 | all | as F1, F2 | spares: "As whom does it push", "What of mine can it reach"; B (goal undone, 2) |
| C2 | Getting an agent onto GitHub by hand takes a second account, a fork, a collaborator, a comment limit, a fine-grained token with about 25 settings, and a login in the machine, each from GitHub's documentation. Werkstatt asks each step with a default, fills in both token forms and checks each token it is given, warning about dangerous permissions. | R1 | all | `create`, `init` | spares: "How does the agent get onto GitHub"; A "Administrative token", B "Machine GitHub token", "Token permission warning" |
| C3 | Whether the agent can push to the person's own repository is checked, not hoped: a test push to the upstream must be refused and one to the fork must pass. | R1 | all; not checked when the upstream is the bot's own | `werkstatt-done` | spares: "Can it push to my repository itself"; G |
| C4 | Decisions without a default drop from 4 to 7 per way to none: which system, how big, how to log in, where the code goes. | R1 | all | defaults in `create` and devvm | spares: indicator table |
| C5 | The checkout's own settings, hooks and tool servers do not load into the session; its instructions are placed and listed in the first reply. | R1 | all | `werkstatt-claude`, placed instructions, loaded-files list | spares: "What of mine can it reach"; H |
| C6 | How the person takes the agent's work: the session hands a pull request over in an issue with the compare link; the person opens it and merges. | R1 | all; an instruction line (safeguard) | instructions | spares: "How do I see and take its work"; H "Standing rules" |

## Derived: per variant

| Id | Argument | Reader | Scope | Source |
|---|---|---|---|---|
| V1 | By default the machine is a VM with its own kernel and snapshots, the thicker wall. | R1 | VM (default) | 0e; B "Backend choice" |
| V2 | A container starts in seconds and needs no KVM, and can get the NVIDIA GPUs; it shares the workstation's kernel, and under Docker whoever reaches the daemon is root. Take it where a VM cannot run or a GPU is needed. When to take which is not first-hand. | R1, R3 | Podman, Docker | B "Backend choice", "GPU"; README Limits |
| V3 | The system in the machine: Debian 13 by default, or Ubuntu or Rocky. | R1 | all | B "Guest image choice" |

## Derived: per large area

| Id | Argument | Reader | Scope | Source |
|---|---|---|---|---|
| D1 | The workstation's code moves only when the person says so and only to a release; `werkstatt-update` refuses states it cannot explain. | R3 | all | E |
| D2 | A machine moves itself to a newer release only after showing in full what would change and on the person's yes. | R3 | machines enrolled from `stable` | K |
| D3 | Commits that came from somewhere else are reported before the agent merges them. | R3 | per checkout; safeguard | J |
| D4 | Tokens are checked in one overview, a week's warning before they end; a machine is replaced or deleted from there. | R1, R3 | GitHub tokens | C |
| D5 | Which files of an agent's change to read line by line: `werkstatt-code-files`. | R3 | any git repository | F |
| D6 | For developers of Werkstatt: one check command, hooks, CI. | contributors | Werkstatt | L |

Areas without an argument: none; the "Not built" area (N) is a limit, not an argument.

## Pressure points, in order

1. F1 to F8 (fixed; the first screen carries F2 with F1 and F4; the others in the body).
2. C1 to C6 (counted).
3. V1 to V3, D1 to D6.

## After the two blind checks (argcheck-A.md: Opus; argcheck-B.md: Sonnet), applied by the session

No claim was found false by either; both doubted the same rows. Each checked against the code by the session; the corrected wording replaces the row's argument for the outline and the draft.

| Id | Both? | Finding | Correction |
|---|---|---|---|
| 0c, F2 | both | The person's Claude token goes into the machine (`bin/werkstatt:1263-1264`, `:1384`); no shared folder / no forwarded agent rest on devvm's `create --agent` | "none of the person's GitHub login, SSH keys or files; the machine gets a Claude token of its own for the person's subscription, which whoever works in it can use (README Limits)"; "by devvm's agent machine" named as the mechanism's owner |
| 0d, F2 | both | Not when the bot owns the upstream (`bin/werkstatt:1485-1494`) | scope: "the upstream of another owner (the usual case)"; bot-owned upstream left to `docs/setup.md` |
| F4 | both | `init` first; bot account by hand; "All repositories" by hand; prerequisites (KVM, group, SSH key) | "two commands, `init` once and `create` per machine, after the prerequisites and a bot account made by hand"; the hand-made parts named in the first steps |
| F5 | both | No permission mode is set (`managed-settings.json:7-9`); Claude Code's prompts stay; A says F5 duplicates F3 | Reworded to the mechanism: "a permission granted in the session reaches no further than the machine and the bot's forks"; no claim that the person need not watch. Merged into F3 for the text |
| F7 | both | "cannot" too strong: safeguard; reading guard's live trial open | "marks each text as the person's or as data, so that the session can tell them apart; a safeguard in the machine, not a barrier" |
| F8 | both | Disponent's instructions name `uellue-bot` and its board 1 (`enrolment/disponent/instructions.md:8-9`) | scope: "set up for the owner's own bot and board; another person changes its instructions (docs/disponent.md)"; out of the first screen |
| C1 | both | the plain way's claims come from `spares.md` (other tools' docs), not this code | kept, with source `spares.md` (on paper, from the tools' own documentation); worded as the reader's question |
| C2 | both | "about 25 settings" not from the code; the link fills 11 permissions; "All repositories" by hand | "the token's permissions are filled in at a link, except the choice of repositories" ; no count |
| V2 | both | GPU not tried on real hardware (`openspec/changes/containers/tasks.md:27`); containers need a devvm with container backends, not in a devvm release yet (README; not verified here) | both conditions said in the body |
| D1 | both | `--candidate` moves to a non-release | "moves to the release, or on request to a named candidate" |
| D2 | A | `--to ID` moves without a typed yes; the yes is an instruction to the session | "shows what would change; the session runs the move on the person's yes in the chat (an instruction, not a barrier)" |
| D3 | B | an instruction plus a command; a safeguard | said as safeguard |
| D4 | both | warns only when run, only for running machines | "when run, says which token ends within a week" |
| C5 | A | the checkout's git hooks are switched on (`10-machine:30-33`) | "the checkout's Claude Code settings, skills, hooks and tool servers do not load into the session" (Claude Code hooks, not git hooks) |
| 0a | B | containers need an unreleased devvm | as V2 |
| 0e, 0f, V1, V3 | both | true; the defaults (VM, snapshots, Debian 13, root) rest on devvm | "by default" kept; devvm named |
| D6 | B | its reader is a contributor, not R1-R3 | kept for the "Developing" section only |

Duplicates both name: C1 of F2, C2 and C4 of F4; B also C6 of F6. For the text: C1 is F2's counted evidence, C2 and C4 are F4's; they are struck together.
