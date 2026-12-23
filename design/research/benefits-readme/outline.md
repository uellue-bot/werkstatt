# Outline of the new README

Derived by an agent (the session, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source.

Section names that the product's messages and other documents cite, and which therefore stay as headings: "Enrolling an agent machine" (`enrolment/enrol:168`, `enrolment/commands/werkstatt-done:6`, `:297`, asserted in `tests/test_enrol.py:365`, `tests/test_done.py:314`), "Limits" (`docs/security.md:183`), "Security" (`docs/security.md:3`), "The board" (`docs/disponent.md:13`; kept as a bold lead-in). "the README's first install" (`bin/werkstatt-update`) and "First install, once, by hand" (a comment, `bin/werkstatt:823`) point to "Install". The reading guard's text says "the README of Werkstatt lists what passes" (`enrolment/reading-helper/werkstatt-reading-guard:24`): the list is in `docs/reading-helper.md`, already today: for the hand-over.

## Sections, in the order of a reader's questions

0. **`# Werkstatt` and the first screen** (before the first `##`, at most about 300 words). What it is (product statement, first sentence; F2 with F1); for whom (R1: works with an agent on their own computer; does not want to become an expert in VMs and containers); what they do today and what Werkstatt takes off them (C1, C2, F4), each with its mechanism; the main axis named once: a VM by default, or a container; that it is a first try-out; where the first steps start. No command of another tool; terms explained in the sentence.
1. **`## Why a machine and an account of its own`**: the statement of need. What one does without it (the agent on one's own computer under one's own login and the agent tool's prompts; a development container that forwards one's credentials by default; a VM and a second GitHub account made by hand) and what each leaves to the person, as the reader's questions (from `spares.md`'s question table: as whom does it push, what of mine can it reach, can it push to my repository, how does it get onto GitHub, how do I take its work). F3 (barriers enforced outside, not instructions), F5 (let it work without watching), F6 (GitHub, not a chat), C3, C5, C6. Short.
2. **`## What it looks like`**: the smallest real use: `werkstatt create -n NAME --from https://github.com/OWNER/REPO`, what it asks and makes, then `devvm -n NAME ssh` and `werkstatt-claude`, and where the agent's work shows up (a branch on the bot's fork, a pull request the person merges). Output only as a sketch marked as such or from `create`'s code.
3. **`## What you need`**: Linux workstation (Debian, Ubuntu, Rocky; x86-64), KVM and libvirt for a VM (or Podman or Docker for a container), git, gh, curl, Python; a GitHub account for the bot; a Claude subscription. `werkstatt init` checks and names what is missing. Kept short; the package lines stay (a reader needs them).
4. **`## Install`**: the two blocks (devvm, Werkstatt) from the current text, checked; the "older devvm" block kept; `devvm setup`.
5. **`## Enrolling an agent machine`** (name kept): `werkstatt init` once, `werkstatt create` per machine, in a few lines each: what each asks and makes; how questions work (Enter, `[Y/n]`, `[y/N]`, run again to go on); the token step `token-in` (the messages point here); `werkstatt add`. Detail: `docs/setup.md`.
6. **`## Working in the machine`**: `devvm -n NAME ssh`, `werkstatt-claude`, `werkstatt-done`; one line each for `werkstatt-read`, `werkstatt-incoming`, `werkstatt-upgrade`, `werkstatt-loaded`. Detail: `docs/machine.md`, `docs/reading-helper.md`.
7. **`## A VM or a container`**: V1, V2, V3; `--backend`, `--gpu`, `--image`. Detail: `docs/machine.md`, "An agent machine in a container".
8. **`## Security`** (name kept): barrier and safeguard in two sentences; the four groups of barriers in short (F2, F3, F7); link to `docs/security.md`.
9. **`## Limits`** (name kept): what it does not protect or do yet, one line each with its issue: turned machine reaches every fork of the bot; container wall thinner; tokens' end and the warning; incoming and the reading guard are safeguards; administrative token in a file; commits unverified (no key list), nothing observed from the workstation, no watcher, no merge command; no session without a terminal; Claude Code's sandbox not set up; upstreams public; settings served by claude.ai; x86-64; release by git, `stable` not protected.
10. **`## More commands`**: `werkstatt tokens` (D4), the board and the Disponent (F8; "The board" as a bold lead-in), `werkstatt-code-files` (D5). Detail: `docs/setup.md`, `docs/disponent.md`, `docs/code-files.md`.
11. **`## Updating`**: in short: `werkstatt-update` moves the workstation's clones to the release, only when run (D1); `werkstatt-upgrade` in the machine (D2). Detail moved to **`docs/updating.md`** (new).
12. **`## Documentation`**: links to every page of `docs/`, `GLOSSARY.md`, `design/`.
13. **`## Developing Werkstatt`**: `./check.sh --fast` and `./check.sh`, the hooks switch, CI on pull requests, in a few lines. Detail moved to **`docs/developing.md`** (new).
14. **`## Help and licence`**: issues on `uellue/werkstatt`; MIT (`LICENSE`).

## Moves (done by the session before the draft; neither written anew nor fact-checked)

- "Updating the workstation" of the current README, with "Trying a candidate", "The way back", "Agent machines" and the `--status` test → `docs/updating.md`, corrected where the inventory found the old text wrong (`werkstatt-update --help` and the code: the refusals list). Links in it fixed to `../README.md`.
- "For developers" with "Check." → `docs/developing.md`.
- "Enrolling an agent machine": the full text of each question and of `werkstatt tokens` is already in `docs/setup.md`; nothing moves, the README keeps the short form.
- "In the machine": already in `docs/machine.md` and `docs/reading-helper.md`; the board's commands in `docs/disponent.md` (to be checked by the session that the `werkstatt-board` lines are there; if not, they move with "More commands").
- The current text's block of terms ("Words.") goes; terms are explained where they first appear, and `GLOSSARY.md` is linked.

## Coverage, inventory to text

| Area | Where |
|---|---|
| A init | §5 short; `docs/setup.md` |
| B create, add | §2, §5, §7; `docs/setup.md` |
| C tokens | §10; `docs/setup.md` |
| D Disponent, board | §10; `docs/disponent.md` |
| E update, version | §11; `docs/updating.md` |
| F code-files | §10; `docs/code-files.md` |
| G enrolment | §5 one line on what the machine gets; `docs/machine.md` |
| H Claude's home | §6; `docs/machine.md` |
| I reading | §6, §8; `docs/reading-helper.md` |
| J incoming | §6; `docs/machine.md` |
| K upgrade | §6, §11; `docs/updating.md`, `docs/machine.md` |
| L developing | §13; `docs/developing.md` |
| M documents | §12 |
| N not built | §9, and the first screen's "first try-out" |
| Variants: backend, GPU, image | first screen (VM by default, or a container), §7 |
| Variants: host systems, x86-64 | §3 |
| Variants: whose upstream, rules per repository | `docs/setup.md` (left out of the README, because a first reader meets them only as a question with a default in `create`) |
| Variants: release or candidate | §11; `docs/updating.md` |

## Coverage, text to inventory

Every section above names its rows; nothing is planned without one. "What is hidden stays hidden": the hardening of git calls in `werkstatt-update`, the defusing of repository rules, printable-ASCII output, core dumps off: "handled, not the user's concern", in `docs/security.md` and the commands' help.
