# Werkstatt from its code alone: parts, entry points, variants

Derived by an agent (a sub-agent, Claude Opus 5.5, from the code alone) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. A later run checks it against the code before reusing it, and never quotes it as the owner's words or as a record.


Source: worktree `/home/dev/werkstatt/.worktrees/readme-why`, branch `readme-why`. Read: `bin/`, `enrolment/`,
`check.sh`, `tools/`, `tests/` (headers only), `.devvm/`, `.github/`, `.githooks/`; the `--help` of the
commands (not of `werkstatt-upgrade`, which the rules forbid running: its docstring was read instead).
Not read: README.md, docs/, design/, openspec/, GLOSSARY.md. `devvm` is not installed in this machine, so
its own help (the guest list, the default backend) was not seen; what is said of devvm comes from
Werkstatt's code that calls it.

## 1. What it is made of (top level)

| Part | Where | Runs on |
|---|---|---|
| `werkstatt` (init, create, add, tokens, disponent, --version) | `bin/werkstatt` | workstation |
| `werkstatt-update` (moves the workstation's clones of Werkstatt and devvm to `stable`) | `bin/werkstatt-update` | workstation |
| `werkstatt-code-files` (lists changed files that count as code; standalone, only the tests call it) | `bin/werkstatt-code-files` | anywhere with git |
| Enrolment, machine half: `enrol` running `place.d/10..50` as root | `enrolment/enrol`, `enrolment/place.d/` | agent machine (devvm `setup-dev` runs it) |
| What is installed in a machine (packages, gh, Claude Code, plugins, Node, OpenSpec, pre-commit, gitleaks) | `enrolment/installs`, `enrolment/kaizen.pin` | agent machine |
| Commands placed in a machine | `enrolment/commands/`, `enrolment/claudes-home/`, `enrolment/reading-helper/` | agent machine |
| Instruction text and managed settings | `enrolment/instructions.d/`, `*/managed-settings.json` | agent machine, Disponent |
| Disponent: one Claude session that keeps the bot's board, in a Podman container | `enrolment/disponent/` (Containerfile, `disponent-start`, `instructions.md`) | workstation (container) |
| Repository check | `check.sh`, `tools/`, `.githooks/`, `.pre-commit-config.yaml`, `.github/workflows/check.yml` | developer, CI |
| Tests | `tests/test_*.py` (unit), `tests/vm/*.sh` (trials in nested VMs / containers) | developer |
| Build machine definition for Werkstatt itself | `.devvm/config.env`, `.devvm/provision.sh` | devvm host |

## 2. Entry points, one line each

Workstation:
- `werkstatt init` — checks prerequisites (git, gh >= 2.97, curl, devvm), takes the bot's classic `repo` token, writes `~/.config/werkstatt/{bot-token,site.env,enrol-params}`.
- `werkstatt create -n NAME --from URL [...]` — forks each repository as the bot, invites the principal, takes the machine's GitHub token, `devvm create --agent`, enrols (`devvm setup-dev`), puts the token in, runs `werkstatt-done`.
- `werkstatt add -n NAME --add-repo URL ...` — brings more repositories into an existing machine and re-enrols it.
- `werkstatt tokens [-n NAME]` — checks every token (admin, Disponent, each machine's); offers replace / delete machine on a terminal.
- `werkstatt disponent token claude|github|project` / `start|stop|attach|status` — the Disponent's tokens and container.
- `werkstatt --version` — commit, date, release or candidate (local refs only).
- `werkstatt-update [--status | --candidate NAME COMMIT | --replace-clone NAME]` — moves the clones `~/.local/share/{werkstatt,devvm}`.
- `werkstatt-code-files REPOSITORY BASE HEAD` — which changed files count as code (for review of incoming changes).

Agent machine (placed in `/usr/local/bin` unless noted):
- `werkstatt-claude` — starts a Claude Code session in the empty Claude's home with each checkout as `--add-dir`, the placed instructions only.
- `werkstatt-loaded [SESSION-ID | --memory]` — which instruction files a session loaded; flags UNEXPECTED ones; lists `~/.claude` and auto memory.
- `werkstatt-done` — checks the enrolment is complete (record, identity, signed commit, Claude token, commands, push to upstream refused, push to fork allowed).
- `werkstatt-incoming REF` / `--accept FULL-ID --because TEXT` — sorts incoming commits into upstream / own (signed) / accepted / foreign.
- `werkstatt-upgrade [--check | --to ID]` — moves the machine to a newer `stable` of Werkstatt, showing the diff of instructions and settings first.
- `werkstatt-read OWNER/REPO NUMBER` / `--board OWNER NUMBER` — prints an issue/PR (or board) with each text marked `[principal]` / `[data]` / hidden / DOUBTFUL.
- `werkstatt-board add|status|field|fields ...` — writes cards and fields of a GitHub Project board (project token).
- Hooks (in `/opt/werkstatt/bin`): `werkstatt-session-start` (SessionStart), `werkstatt-instructions-loaded` (InstructionsLoaded), `werkstatt-reading-guard` (PreToolUse on Bash|Monitor|WebFetch).
- `enrolment/enrol` — the machine half, called by devvm `setup-dev` (`DEVVM_ENROL_SCRIPT=enrolment/enrol`).

Disponent container:
- `disponent-start [--status | --screen]` — entry point: puts the project token in place, starts `claude` (or `claude --continue`) in tmux with the kaizen plugin.

Repository development:
- `./check.sh [--fast]`, `.githooks/pre-commit`, `.githooks/pre-push`, `tools/run_tests.py`, `tools/check_private_data.py [--files ... | --push REMOTE]`, `tools/check_text.py`, `tools/check_compile.py`, `tools/install_check_tools.sh DIR`.

## 3. Variant axes

| Axis | Values | Default | Where the code chooses |
|---|---|---|---|
| Agent-machine backend | `libvirt` (VM), `podman`, `docker` (containers) | none given: devvm's default, shown as "DEVVM_BACKEND, else libvirt" | `bin/werkstatt:2177` (BACKENDS), `:2290-2295` (validation), `:1257` (passed to devvm), `:1365` (default text), `:2182-2235` (`check_backend`: podman/docker installed and answering; docker group hint `:2203`) |
| GPU | off, `--gpu` (NVIDIA, containers only; refused with libvirt) | off | `bin/werkstatt:2299-2303`, `:1259` |
| Guest image (distribution) | any SPEC devvm takes (`devvm images SPEC` validates) | devvm's (help names `ubuntu:24.04`) | `bin/werkstatt:74`, `:2247-2262` (`image_why`), `:2316`, `:1266` |
| Guest package family | `apt` (ID/ID_LIKE debian, ubuntu), `dnf` (rhel, fedora: Rocky, with EPEL + CRB); any other: refused | from `/etc/os-release` | `enrolment/place.d/20-installs:241-252`, `:648-652`; package lists `enrolment/installs:15-16` |
| Python for pre-commit in the machine | `python3`, else `python3.12`, else `python3.11`; installs `python3.11(-venv)` (apt, Ubuntu 22.04) or `python3.12` (dnf, Rocky 9) | the machine's `python3` if >= 3.11 | `enrolment/place.d/20-installs:74-75` |
| CPU architecture | x86-64 only (Node `linux-x64`, gitleaks `linux_x64`, gh apt `arch=amd64`) | — (no branch) | `enrolment/place.d/20-installs:449`, `:547`, `:333`; `enrolment/disponent/Containerfile:15` |
| Claude Code release channel | `stable` (fixed in the list; `autoUpdatesChannel` stable) | stable | `enrolment/installs:24`, `enrolment/claudes-home/managed-settings.json` |
| Werkstatt version enrolled (`--werkstatt` / `WERKSTATT_ENROL_SOURCE`) | `https://github.com/OWNER/REPO@REF`: a release (`stable`) or a candidate | `https://github.com/uellue/werkstatt@stable` | `bin/werkstatt:141`, `:1062-1065` (init asks), `:2327-2328` (create) |
| Release vs candidate (workstation clones) | release (tip of `stable` or ancestor), candidate | update moves to release | `bin/werkstatt-update` (`--candidate`, `:73` NAMES devvm, werkstatt); `bin/werkstatt:3367` (`--version`) |
| Repositories per machine | one primary (`--from`, its `.devvm/` defines the machine) + 0..n added (`--add-repo`, `werkstatt add`); max 32 pairs | primary only | `bin/werkstatt:2276-2284`; `enrolment/enrol:54` `MAX_PAIRS=32`; `enrolment/place.d/10-machine:300-316` (same name refused) |
| Upstream ownership | someone else's repo (bot forks it) / the bot's own repo (upstream = work repo, no fork; `upstream_is_bot_fork=yes`, push-to-upstream check skipped) | forked | `bin/werkstatt:1485-1489`; `enrolment/place.d/10-machine:346`; `enrolment/commands/werkstatt-done:301` |
| Repository CLAUDE.md placed as rules | yes / no per repository (`rules_<n>=<upstream> yes|no`) | yes if the principal owns the repo, else no; without any `rules_` line only the first repository's | `bin/werkstatt:1523-1535`; `enrolment/place.d/30-claudes-home:607-620` |
| Plugin under development | none / `plugin_dir=FOLDER` in enrol-params (hand-added) → `--plugin-dir CHECKOUT/FOLDER` | none | `enrolment/place.d/30-claudes-home:737-741`, `:847`; `enrolment/claudes-home/werkstatt-claude:258-263` |
| Principal's gh login on the workstation | logged in (login confirmed from gh) / not logged in (typed login looked up, weaker; invitation accepted in browser) | from gh if logged in | `bin/werkstatt:1007`, `:778-781`, `:1297-1318`, `:1620-1624` |
| Principal account known in machine | `principal_id` present → `[principal]` marks; absent → list empty, nothing marked as the principal's | from enrol-params | `enrolment/place.d/40-reading-helper:105-109` |
| Terminal or not | terminal: asks, secret without echo, offers; no terminal: reads stdin / only lists | — | `bin/werkstatt:295`, `:2921` (attach needs one), `:3327` (tokens lists only); `enrolment/commands/werkstatt-upgrade:142` |
| Token kinds | bot admin (classic `repo`), machine (fine-grained, all bot repos), Disponent `claude` / `github` (fine-grained) / `project` (classic `project`) | — | `bin/werkstatt` HELP_INIT/HELP_DISPONENT; `:2565` (`TOKEN_VARIABLES`) |
| Role of a Claude session | agent machine (`werkstatt-claude`) / Disponent (container, Debian trixie-slim, `--plugin-dir /opt/kaizen/kaizen`, own instructions) | — | `enrolment/claudes-home/`, `enrolment/disponent/Containerfile:5`, `disponent-start:331` |
| Disponent session start | `claude --continue` if a session exists on the volume, else `claude` | — | `enrolment/disponent/disponent-start:331` |
| Plugins installed in a machine | kaizen (at `kaizen.pin`), mattpocock-skills (pinned commit) | both | `enrolment/installs:30-31`, `enrolment/kaizen.pin` |
| Config locations | `$XDG_CONFIG_HOME/werkstatt` else `~/.config/werkstatt`; `$XDG_DATA_HOME` else `~/.local/share` for clones | `~/.config`, `~/.local/share` | `bin/werkstatt:221-224`; `bin/werkstatt-update:256` |
| Check depth | `./check.sh` (all), `./check.sh --fast` (leaves out test_werkstatt, test_update, test_run_tests) | all | `check.sh:34-38` |
| CI | job `check` on ubuntu-24.04; job `families`, matrix `debian:13`, `ubuntu:22.04`, `ubuntu:26.04`, `rockylinux/rockylinux:9`, `rockylinux/rockylinux:10`, `python:3.15-slim-trixie` (apt vs dnf branch inside) | on pull_request and workflow_dispatch only | `.github/workflows/check.yml:39-46` (matrix), `:54-68` (apt/dnf branch) |
| VM trials | libvirt VM, container (`enrolment-container.sh`, BACKEND), other guest (`enrolment-image.sh`, IMAGE e.g. `rocky:9`) | — | `tests/vm/enrolment-container.sh:2-16`, `tests/vm/enrolment-image.sh:2-16` |

Settings files and environment:
- Workstation: `~/.config/werkstatt/site.env` (`WERKSTATT_BOT_LOGIN/ID/NAME/EMAIL`, `WERKSTATT_PRINCIPAL_LOGIN/ID`, `WERKSTATT_ENROL_SOURCE`; `bin/werkstatt:114-120`), `enrol-params` (plus hand-added lines such as `plugin_dir`, kept: `:370`), `bot-token`, `token-ends`, `disponent/*-token`. gh variables `GH_TOKEN`, `GH_HOST`, `GH_CONFIG_DIR`, enterprise tokens are dropped for child processes (`:133-139`, `:485-490`). devvm is called with `DEVVM_NEXT_HINTS=0` (`:606`).
- Machine: `/etc/werkstatt/enrolment` (record incl. `werkstatt_remote`, `werkstatt_ref`, `upstream_is_bot_fork`, `plugin_dir`), `/etc/claude-code/{managed-settings.json,managed-settings.d/,CLAUDE.md}`, `~/.config/werkstatt/{claude-oauth-token,project-token}`. `werkstatt-claude` removes `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`, `CLAUDE_CODE_SHELL_PREFIX`, `CLAUDE_CODE_PLUGIN_DIRS`, `CLAUDE_CONFIG_DIR` and other-account variables.
- Werkstatt's own build machine: `.devvm/config.env` (16 vCPU, 32 GB, 160 GB, no shared workspace) and `provision.sh` (makes it a nested devvm host with libvirt).

## 4. Not variants (single fixed choice found)

- Git host: github.com only (enterprise host variables removed; `github_address` in 10-machine).
- Disponent container engine: rootless Podman only (`bin/werkstatt:2765-2773`), image based on `debian:trixie-slim`.
- Host OS of the workstation: no platform branch found (`sys.platform` / `uname` not used); install hints name apt (Debian/Ubuntu) only.
- Licensing/editions/plans: none in the code.
