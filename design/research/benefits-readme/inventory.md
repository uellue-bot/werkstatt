# Inventory: what Werkstatt offers (input to the README's benefits argumentation)

Derived by an agent (a sub-agent, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. A later run checks it against the code before reusing it, and never quotes it as the owner's words or as a record.


Made in the agent machine `werkstatt-dev` on 2026-12-23 from the worktree `/home/dev/werkstatt/.worktrees/readme-why` (branch `readme-why`, one commit ahead of `upstream/main` at f63fbce; that commit only adds `design/research/benefits-readme/owner-notes.md`, which was not read). Not reviewed by a person. Paths below are relative to the worktree.

## Sources read

**Code read in full (every line):**
- `bin/werkstatt` (3453 lines; lines 43-110 and 2513-2553 are the help texts, read through `--help` output instead).
- `enrolment/installs`, `enrolment/kaizen.pin`, `enrolment/placed`, `enrolment/instructions.d/10-werkstatt.md`, `enrolment/instructions.d/40-reading-helper.md`, the three `managed-settings.json` (claudes-home, reading-helper, disponent), `enrolment/claudes-home/werkstatt-session-start`, `enrolment/claudes-home/werkstatt-instructions-loaded`, `enrolment/disponent/Containerfile`, `enrolment/disponent/instructions.md`.
- `check.sh`, `.githooks/pre-commit`, `.githooks/pre-push`, `.github/workflows/check.yml`, `.pre-commit-config.yaml`, `.devvm/config.env`, `.devvm/provision.sh` (first 60 lines; the rest not read).

**Code read in part (docstring/header, constants, function list, and the places named below; the rest not read):**
- `bin/werkstatt-update` (header via `--help`; the `.gitattributes` refusal at 425-441), `bin/werkstatt-code-files` (via `--help` only).
- `enrolment/enrol` (1-140 of 275), `enrolment/place.d/10-machine` (1-80 and function list), `20-installs` (1-90, function list, `install()` 645-676, architecture strings), `30-claudes-home` (1-110, 476-560, 640-680), `40-reading-helper` (1-60), `50-submodules` (1-70).
- `enrolment/commands/werkstatt-upgrade` (1-120: docstring and constants; `stable` and bot-repository refusals by grep at 192-207).
- `enrolment/commands/werkstatt-done`, `werkstatt-incoming`, `enrolment/claudes-home/werkstatt-claude`, `werkstatt-loaded`, `enrolment/reading-helper/werkstatt-read`, `werkstatt-board`: docstrings via `--help`; the `--help` branch checked to come first in `main` before running.
- `enrolment/reading-helper/werkstatt-reading-guard` (1-120), `enrolment/disponent/disponent-start` (1-80).
- `tools/*.py`, `tools/install_check_tools.sh`: headers (first 30 lines each).
- A search of all of `bin/ enrolment/ tools/ check.sh .githooks` for environment variables (`os.environ`, `$VAR`) and for CPU-architecture strings (`x64`, `amd64`), to catch variants in the unread parts.

**Help run** (all exit 0, no side effect seen): `bin/werkstatt --help`, `init|create|add|tokens|disponent --help`, `bin/werkstatt-update --help`, `bin/werkstatt-code-files --help`, and with `python3 -I` from the worktree: `werkstatt-done`, `werkstatt-incoming`, `werkstatt-claude`, `werkstatt-read`, `werkstatt-board`, `werkstatt-loaded` `--help`. **Not run:** `werkstatt-upgrade --help` (the brief forbids running werkstatt-upgrade; its help read from its docstring), `werkstatt --version` (runs git in the clone; read from code 3367-3407), any command without `--help`.

**devvm:** not installed on this machine's PATH. Its help was read by running `/home/dev/devvm/devvm --help` (checkout at f9c3479, devvm's `main` of 2026-12-18; may differ from devvm's release). No devvm code read.

**Tests:** test names and class names of every `tests/test_*.py` (counts below), the body of `tests/test_werkstatt.py` only by its test names; `tests/vm/*.sh` by name and size only. Tests were not run.
Counts of `def test_` per module: werkstatt 226, reading_helper 179, claudes_home 98, update 91, code_files 89, reading_guard 44, incoming 44, check_private_data 36, upgrade 35, board 32, enrol 29, run_tests 29, disponent 28, done 28, check_text 22, installs 20, submodules 17, pre_commit 6, check_compile 3, enrolment_whole 3, install_check_tools 2 (1081 in all; subtests not counted). Skips in code: 2 tests skip when run as root, 1 when gitleaks lies in git's folder.

**Specifications and design:** `openspec/specs/*/spec.md` (purpose and requirement count of all 19), open tasks of the five unarchived changes (`containers`, `distros`, `guard-naming`, `machine-upgrade`, `pre-commit`), statement lines of `openspec/changes/distros/specs/werkstatt-distributions` and `containers/specs/werkstatt-commands`; `design/README.md` (1-60), `design/design.md` (all), `design/requirements.md` (sections 1.1-1.4, 3.1.1-3.2.1, headings of the rest), `design/plan.md` and `design/stakeholders.md` (headings only).

**Current text, read as a list to verify:** `README.md` (all), `docs/setup.md` (105-109), `docs/machine.md` (21-34), `docs/security.md` (151-183, headings), `docs/disponent.md` (lines found by grep), headings of all `docs/*.md` and `GLOSSARY.md`.

**History:** `git log --shortstat upstream/main` (66 commits), message bodies of 15 feature commits; the tracker: `werkstatt-read uellue/werkstatt 2` (first 60 lines only).

States used below: **built** = on `upstream/main` with code and tests; **built, trial open** = code and tests on `upstream/main`, but the OpenSpec change has an unchecked task (named); **specified, not built** = in `design/design.md` or a spec, no code; **proposal** = an agent's line or an open issue only; **documented, not verified** = only a text says it, the code read does not show it (or it lies in devvm).

---

## A. Workstation setup: `werkstatt init`

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| Prerequisite check before any question | Lists in one go everything missing on the workstation (git, curl, gh, devvm, devvm's own prerequisites, an SSH key) with the command that installs it, and writes nothing until it is there. | built | Install command per host family: apt (Debian, Ubuntu), dnf (RHEL, Fedora, Rocky), "on Debian:" wording for any other family | `bin/werkstatt` 876-964; tests `InitChecksDependencies` |
| Minimum versions | Refuses a git older than 2.34 and a gh older than 2.97 (older gh printed part of the token), names where to get newer ones. | built | all hosts | `bin/werkstatt` 835-873 |
| Missing Claude Code is only named | Does not block setup when Claude Code is not on the workstation; says it is needed somewhere to make the Claude token. | built | all | `bin/werkstatt` 955-959 |
| No bot account yet | Prints the steps to make the bot's GitHub account (own browser profile, 2FA) and stops. | built | all | `bin/werkstatt` 968-973, 1017 |
| Administrative token taken at a pre-filled link | Prints a link to GitHub's form for a classic token with exactly the scope `repo`; reads it without echo; refuses fine-grained tokens, tokens with more scopes (named, e.g. `delete_repo`, `admin:*`), and tokens of the principal's own account. | built | all | `bin/werkstatt` 629-722; tests `Init` |
| Token kept in Werkstatt's own file | Keeps the bot's token in `~/.config/werkstatt/bot-token` (mode 600, never through a link, written atomically); hands it to gh as `GH_TOKEN` with an empty gh configuration, so the principal's own gh login and `~/.gitconfig` are never touched. | built | all | `bin/werkstatt` 419-481, 503-532; tests `AdministrativeToken` |
| Logins confirmed, not typed | Reads the bot's login from the token and the principal's from their own gh, asks to confirm each; account numbers are looked up and kept, never asked. | built | with the principal's gh logged in | `bin/werkstatt` 1022-1056 |
| Without the principal's gh login | Asks the principal's login, looks it up on GitHub without a token (curl), refuses the bot's account, and asks a `[y/N]` confirmation; says this check is weaker. | built | principal's gh not logged in | `bin/werkstatt` 777-820; tests `InitWithoutTheirGh` |
| Werkstatt version to enrol | Asks which Werkstatt to put into machines (`https://github.com/OWNER/REPO@REF`), default the release `uellue/werkstatt@stable`, and checks that the branch, tag or commit exists. | built | release (default) or candidate (branch, tag, full id) | `bin/werkstatt` 141, 976-993 |
| Settings as text, never run | `site.env` is read as plain `NAME='value'` lines; any other line stops; `WERKSTATT_*` variables in the environment are ignored and said. | built | all | `bin/werkstatt` 317-338 |
| Re-run offers the last values | A second `init` offers the file's values (Enter keeps the token) and names the lines that changed; lines added by hand to `enrol-params` (e.g. `plugin_dir`) are kept. | built | all | `bin/werkstatt` 369-400, 1090-1092 |
| Undo named | Help says how to undo (`rm` the token file, delete the token on GitHub). | built | all | `werkstatt init --help` |
| Settings location | `~/.config/werkstatt/` or `$XDG_CONFIG_HOME/werkstatt/`. | built | all | `bin/werkstatt` 221-225 |

## B. Making an agent machine: `werkstatt create`, `werkstatt add`

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| One command from a GitHub URL to a ready machine | Forks each repository as the bot, prepares the fork, makes the machine with devvm, enrols it, puts its GitHub token in and runs the completion check. | built | public upstreams on github.com | `bin/werkstatt` 2083-2103; tests `Steps` |
| Every step asked, every parameter shown | Each parameter has a default (Enter keeps it; an option replaces the question); each step says what it does and as which account and asks `[Y/n]`. | built | all | `bin/werkstatt` 248-289, 21d6eb4 |
| Destructive or trust questions default to no | `[y/N]` (only `y` goes on) for: deleting the Claude token's file, the account that counts as the principal's, going on with a token after a warning, a new comment limit over an existing one, deleting a machine, replacing a kept Disponent token. | built | all | `bin/werkstatt` 813-819, 1450, 1653, 1810-1815, 2748-2754, 3253 |
| Resumable after any stop | A stop says what exists and the exact command to go on; a second run finds done steps and says them instead of asking; nothing but the named files is deleted. | built | all | `bin/werkstatt` 1272-1283; tests `a_second_start_goes_on` |
| Fork, Issues on | Forks the upstream as the bot (waits up to 5 minutes for GitHub) and switches Issues on in the fork. | built | per repository | `bin/werkstatt` 1537-1577 |
| Principal invited and accepted | Invites the principal to the fork with write access and accepts as the principal; without the principal's gh, prints the link and checks as the bot until accepted. | built | per repository; both gh cases | `bin/werkstatt` 1579-1637; tests `Prepare`, `AcceptWithoutTheirGh` |
| Comments limited to collaborators | Limits who may comment on the fork to collaborators for six months, after the invitation is accepted; keeps an existing limit on `n`; takes an account-wide limit (409). | built | per repository | `bin/werkstatt` 1639-1675 |
| Label `idea` | Makes the label `idea` for parking ideas as issues; says no issue is opened. | built | per repository | `bin/werkstatt` 1677-1700 |
| Rules per repository | Asks per repository whether its `CLAUDE.md` becomes rules of every session; default yes when the principal owns it, no otherwise. | built | per repository | `bin/werkstatt` 1523-1535 |
| Fork name clash refused | Refuses a `BOT/REPO` that exists and is not the bot's fork of that upstream, with what GitHub reports; refuses two repositories of one name in a machine. | built | all | `bin/werkstatt` 1495-1521, 1117-1134; tests `Fork` |
| Upstream owned by the bot | Allowed and said: upstream and fork are one repository; the push-to-upstream check is then "not checked". | built | bot-owned upstream | `bin/werkstatt` 1485-1494 |
| Private upstream refused | Stops before anything is made when the upstream is private. | built (as a limit) | all | `bin/werkstatt` 1474-1478 |
| Machine GitHub token at a pre-filled link | Prints a link to GitHub's form for a fine-grained token, 30 days, with the permissions filled in; the user must choose "All repositories" by hand; reads it without echo; refuses tokens not of the bot or without push on each fork. | built | all | `bin/werkstatt` 1748-1815, 1886-1904; tests `Token` |
| Token permission warning | Probes, without changing anything, whether the token has dangerous permissions (Administration, Secrets, Webhooks, SSH keys, GPG keys) or lacks Issues/Pull requests write, and asks `[y/N]` before going on. | built | all | `bin/werkstatt` 159-190, 1817-1863; a703d91 |
| Token end date shown | Says when the token ends and warns when it is more than 30 days ahead. | built | all | `bin/werkstatt` 1873-1884 |
| Claude token file handled carefully | Takes a file with the Claude token; refuses links; offers `chmod 600` when others can read it; after the enrolment offers to delete it (`[y/N]`), only the very file chosen. | built | with or without a Claude token (Enter skips) | `bin/werkstatt` 1372-1467; tests `Mutants` |
| Token sent on standard input | Sends the GitHub token into the machine on stdin for `gh auth login`, never as an argument. | built | all | `bin/werkstatt` 2019-2044 |
| Completion check at the end | Runs `werkstatt-done` in the machine and prints a summary: machine, each upstream with checkout and fork, Werkstatt commit, limits, token end, how to start a session, and what is not checked. | built | all | `bin/werkstatt` 2046-2076; tests `Done` |
| Several repositories per machine | `--add-repo` adds further public repositories (cloned only; only the primary's `.devvm/` runs); up to 32 per machine. | built | 1-32 repositories | `bin/werkstatt` 2106, 2133-2141; tests `SeveralRepositories` |
| `werkstatt add` | Brings more repositories into an existing machine: GitHub steps per new repository, a new token only if the old one does not reach the new fork, enrolment again, completion check. | built | machines made by `werkstatt create` only | `bin/werkstatt` 2335-2510; tests `AddCommand` |
| Backend choice | `--backend libvirt|podman|docker` makes the machine a VM or a container; checked (tool installed and answering, devvm with container support) before the first GitHub step. | built | libvirt (devvm's default), Podman, Docker | `bin/werkstatt` 2177-2234, 2290-2296; tests `Backend`; a04d695 |
| GPU in a container machine | `--gpu` gives a Podman or Docker machine all host NVIDIA GPUs; refused with libvirt. | built, trial open (containers task 3.1: real GPU runbook not yet followed) | Podman or Docker only | `bin/werkstatt` 2297-2304; `openspec/changes/containers/tasks.md` 27 |
| Guest image choice | `--image SPEC` passes a guest image to devvm, checked by `devvm images` before anything is made. | built | devvm short names (debian:13 default, ubuntu:22.04/24.04/26.04, rocky:9/10) or an image URL with sha256 | `bin/werkstatt` 2247-2264, 2316-2320; devvm `--help` |
| Werkstatt version per machine | `--werkstatt OWNER/REPO@REF` overrides the version from `init`; resolved to a full commit before anything runs; warns when it is the bot's own repository. | built | release or candidate | `bin/werkstatt` 1159-1223 |
| Trailing slash tolerated | A URL copied from the browser with a trailing `/` is accepted. | built | all | `bin/werkstatt` 2109-2130; 6de9464 |
| devvm run in `/` without `GIT_*` | devvm and `git ls-remote` run outside any checkout and without git variables, so no project's `.devvm/` runs by accident. | built | all | `bin/werkstatt` 601-606; tests `CurrentFolder` |
| No core dump of a pasted token | Core files are switched off for werkstatt and its children. | built | all | `bin/werkstatt` 3411-3412 |
| Text from GitHub or machines shown as printable ASCII | Every string from GitHub, a machine or a file is cut to printable characters before printing. | built | all | `bin/werkstatt` 211-214 |
| Per-machine parameter file | Writes `~/.config/werkstatt/machines/NAME.params` (rules per repository, where Werkstatt came from); `add` reads it back. | built | all | `bin/werkstatt` 1934-1981 |

## C. Token care: `werkstatt tokens`

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| One overview of every token | One line per token: the administrative token, the Disponent's GitHub and board tokens, each agent machine's GitHub token (checked by the machine's own gh, so it never leaves the machine). | built | all machines Werkstatt enrolled that devvm lists; `-n NAME` for one | `bin/werkstatt` 3279-3331; tests `Tokens`; 1595103 |
| Expired told apart from revoked | Records each token's end date (`token-ends`, no secret), so a refused token is said EXPIRED or WARNING revoked. | built | GitHub tokens | `bin/werkstatt` 3032-3147 |
| Warning a week ahead | Says when a token ends within 7 days. | built | GitHub tokens | `bin/werkstatt` 3036, 3130-3131 |
| Replace or delete from the same screen | In a terminal offers to replace a host token, or per machine `r` new token / `d` delete machine (`[y/N]`) / Enter leave. | built | terminal only; lists only without one | `bin/werkstatt` 3327-3364 |
| Claude tokens not checked | Says that a check would use them, and how to replace each. | built (as a limit) | all | `bin/werkstatt` 3313-3325 |
| Exit status for scripts | 1 while a GitHub token is expired, refused, missing or not the bot's. | built | all | `bin/werkstatt` 3332, 3364 |

## D. The Disponent and the board

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| One session that keeps the board | A Claude Code session in its own rootless Podman container that turns agents' labels and assignees into card moves and flags what waits for the principal; decides nothing, pushes nowhere. | built | rootless Podman on the workstation; instructions name the bot `uellue-bot` and its board 1 | `enrolment/disponent/instructions.md`; `bin/werkstatt` 2554-3004; tests `test_disponent.py`, `Disponent`; 4e9f5ba |
| Three tokens, each checked | `werkstatt disponent token claude|github|project`: Claude token by form; GitHub token must be a fine-grained token of the bot (link fills Issues/PR write, Contents/Metadata read, no push); board token must be a classic token with exactly `project`. | built | all | `bin/werkstatt` 2572-2762 |
| Tokens never in arguments | Tokens reach the container only as environment variables taken from podman's environment, never as arguments or on screen. | built | all | `bin/werkstatt` 2829-2834 |
| Hardened container | No capabilities, `no-new-privileges`; home on a volume so memory and sessions survive a stop. | built | all | `bin/werkstatt` 2835-2845 |
| start / attach / status / stop | Builds the image from the checkout, starts, shows the session's screen state (auth error, dialog), attaches via tmux (no config read), stops keeping the volume. | built | attach needs a terminal | `bin/werkstatt` 2794-2982 |
| Remote Control warning | `status` warns while a full Claude login is in the container and says how to log out. | built | all | `bin/werkstatt` 2977-2982; `disponent-start` |
| Start log on failure | A container that stops at once shows the end of its start log. | built | all | `bin/werkstatt` 2873-2902 |
| Kaizen plugin in the Disponent | Debriefs and playbook available; ledger notes go as comments on a fixed issue. | built | all | `enrolment/disponent/Containerfile`; `instructions.md` |
| `werkstatt-board` | Puts issues/PRs on the board, sets the Status column or another single-select field; checks every item before writing any; `--dry-run` shows current -> new. | built | GitHub Projects of a user | `werkstatt-board --help`; tests `test_board.py`; 587677e |
| `werkstatt-read --board` | Lists cards with status, fields, labels, assignees, update time, titles marked as data; then open items with no card. | built | all | `werkstatt-read --help` |
| No board token in agent machines | Only the Disponent holds the board token. | built | all | `openspec/specs/board/spec.md`; `bin/werkstatt` 3432-3438 |
| Board columns | Backlog, Next, for the principal, agent working, waiting on someone else, done. | documented, not verified (made by hand in the browser; no code creates them) | all | README 107; `instructions.md` |

## E. Keeping the workstation's code at a release: `werkstatt-update`, `werkstatt --version`

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| Release = tip of `stable` | Moves the workstation's clones of Werkstatt and devvm to the tip of `stable` with one command that asks nothing; prints from-to per clone. | built | both clones; `~/.local/share/` or `$XDG_DATA_HOME` | `werkstatt-update --help`; tests `PlainUpdate` |
| Never moves on its own | No timer or hook; a merge changes nothing on the workstation until the user runs it. | built | all | `werkstatt-update --help` |
| Refuses suspicious states | Stops for a clone with changed tracked files, an untracked `.gitattributes`, no `stable`, a failed fetch, objects that fail `git fsck`, or `stable` moved backwards/sideways; the other clone still moves. | built | all | `werkstatt-update --help`; `bin/werkstatt-update` 425-441; tests `Protections`, `TheRecordIsNotTheRelease` |
| Git hardened | Every git call without hooks, fsmonitor, filters, submodules, replace refs, grafts, `GIT_*`; only https/ssh/file; no tags; repository text printed as printable ASCII. | built | all | `werkstatt-update --help`; tests `Protections` |
| Candidate by explicit id | `--candidate NAME COMMIT` takes only a full commit id on `origin` or a `candidate` remote, after a typed "yes" that the planned checks ran. | built | werkstatt or devvm | `werkstatt-update --help`; tests `Candidate` |
| Nothing lost | A clone at a candidate is replaced by a fresh release clone; the old one is kept beside it with its changes. | built | all | `werkstatt-update --help`; tests `BackToTheRelease` |
| `--status` | Says per clone whether it is a release (and whether a newer exists) or a candidate; moves nothing. | built | all | `werkstatt-update --help`; tests `Status` |
| `--replace-clone` | Way out of an unexplained state: fresh clone swapped in, no git runs in the old one. | built | all | `werkstatt-update --help`; tests `ReplaceClone` |
| Manual check printed | Help prints the two git commands that check "release" without Werkstatt's code. | built | all | `werkstatt-update --help` |
| `werkstatt --version` | Commit, date, release or candidate from local refs, no network. | built | all | `bin/werkstatt` 3367-3407; tests `Version` |

## F. Review aid: `werkstatt-code-files`

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| Which changed files to read line by line | Lists the files of a change that count as code (scripts, executables, mode changes, links, submodules, binaries, files loaded at a session start, tool-run names, Markdown lines that run commands, long encoded runs) and counts the rest as quiet. | built | any git repository, bare or checkout | `werkstatt-code-files --help`; tests `test_code_files.py` (89) |
| Quiet only by the project's own declaration at BASE | A file is quiet only if `.gitattributes` of the base declares it `werkstatt-quiet`, read from BASE only. | built | all | same |
| Reads objects only | Checks out nothing and runs no hook, filter or diff program. | built | all | same; tests `ObjectsOnlyRunsNothing` |
| Points and clears nothing | Exit 0 either way; it is an aid, not a verdict. | built | all | same; tests `PointsAndClearsNothing` |

## G. The enrolment (what a machine gets)

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| Enrolment at a full commit | devvm runs Werkstatt's enrolment from a named commit of Werkstatt in the machine; steps run in order, each said as it starts. | built | all agent machines | `enrolment/enrol` 1-50; `openspec/specs/enrolment-interface` |
| Record of the enrolment | `/etc/werkstatt/enrolment` (root-owned) names machine, commit, date, each upstream, fork, checkout, and where Werkstatt came from. | built | all | `enrolment/place.d/10-machine` 11-17 |
| Bot identity and own signing key | Sets git's name and address to the bot's, makes an ed25519 key and signs every commit and tag. | built | all | `10-machine` 18-23 |
| Remotes set per checkout | `origin` = bot's fork (gh's default), `upstream` = the original, fetched. | built | per repository | `10-machine` 25-29 |
| Repository hooks switched on | `core.hooksPath .githooks` when the checkout has such a folder and nothing is set. | built | checkouts with `.githooks/` | `10-machine` 30-33 |
| Pinned and listed installs | Installs only what `enrolment/installs` lists: packages, gh from GitHub's repository with shipped keys, Claude Code (stable channel), kaizen and Matt Pocock's skills at full commits (checked), Node.js 22 LTS (checksum), OpenSpec (latest, telemetry off), pre-commit 4.7.0, gitleaks 8.30.1 (SHA256), jq. | built; distribution packages, Claude Code and OpenSpec not pinned | Debian/Ubuntu (apt) and RHEL/Fedora/Rocky (dnf, with EPEL and CRB); other families refused; x86-64 binaries only | `enrolment/installs`; `20-installs` 1-90, 645-676; tests `test_installs.py` |
| Newer Python where needed | Installs Python 3.11/3.12 for pre-commit where the machine's is older. | built | Ubuntu 22.04 (3.11), Rocky 9 (3.12) | `20-installs` 74-75; tests |
| Claude token stored, never an argument | Reads the Claude token from stdin into `~/.config/werkstatt/claude-oauth-token` (600). | built | when a token is given | `enrolment/enrol` 11-14, 56-82 |
| Private checkout missing: rest still placed | A step that needs a missing checkout ends with status 3, the rest runs, and the last lines say what to do. | built | missing checkouts | `enrolment/enrol` 15-18; `10-machine` 37-38 |
| Submodules over HTTPS only | Initialises submodules as recorded, relative URLs against upstream, HTTPS only. | built | checkouts with submodules | `50-submodules` 1-30; tests `test_submodules.py` |
| Submodule points at another checkout | When another repository of the machine is the submodule's project, the submodule follows that checkout; undo named; uncommitted work left alone. | built | machines with several repositories | `50-submodules` 18-29 |
| Completion check `werkstatt-done` | One line each: record, identity, signed test commit, Claude token, each placed command, per repository a dry-run push to upstream (must fail) and fork (must pass). | built | per repository; push-to-upstream "not checked" when upstream is the bot's | `werkstatt-done --help`; tests `test_done.py` |
| Enrolment trials in nested VMs | Scripts that enrol real machines (VM, container, image families, upgrade). | built (run by hand, not in `check.sh`) | per script | `tests/vm/*.sh` (15 scripts) |

## H. Claude's home: how a session starts and what it obeys

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| `werkstatt-claude` | Starts a session in an empty folder with each checkout added, with the Claude token, so a checkout's `CLAUDE.md`, skills, agents, commands, hooks, MCP servers and settings do not load. | built | all | `werkstatt-claude --help`; tests `Starter` |
| Fixed instruction text | `/etc/claude-code/CLAUDE.md` (root-owned): Werkstatt's lines, a part on repositories and trackers, the kaizen standing instructions at the pin, and each repository's rules as on upstream's default branch at enrolment. | built | per machine | `30-claudes-home` 9-25 |
| Repository rules defused | A repository's text is demoted so it cannot open a part or fragment of the instruction file; invisible characters removed; `@` imports reported; duplicates of earlier lines left out and said. | built | rules placed as yes | `30-claudes-home` 476-560, 646-677 |
| Rules drift notice | At start, one line per repository whose upstream `CLAUDE.md` changed since enrolment. | built | repositories with placed rules | `werkstatt-claude --help` |
| Environment cleaned | Removes variables that would widen what loads or switch account, endpoint or provider (Bedrock, Vertex, API key, base URL...), and names those that were set. | built | all | `werkstatt-claude --help` |
| Resume line | Prints `werkstatt-claude --resume ID` at the end, since plain `claude` would start without the token. | built | interactive sessions | `werkstatt-claude --help` |
| Managed settings | Cross-session messages refused, claude.ai connectors off, Remote Control off, plugin-only customisation, deny `gh auth token|status`, stable update channel; two hooks. | built | all agent machines | `enrolment/claudes-home/managed-settings.json` |
| Loaded-files list in the first reply | A hook records every instruction file a session loads; the first reply shows it with `UNEXPECTED` for anything not placed; also what `~/.claude` holds and the auto memory. | built | all | `werkstatt-loaded --help`; hooks; tests `LoadedList` |
| `plugin_dir` exception | For a machine that develops a Claude Code plugin in its checkout, loads that plugin from the work branch. | built | only when the parameter is set | `werkstatt-claude --help` |
| Standing rules in the text | Asks before acts that need the principal's word (release, deploy, publishing, merge upstream, spending, running others' branches, closing issues...); never asks for a secret; keeps sub-agent findings in files; hands PRs over as an issue with copy-able blocks; may rebuild own branches and merge within the bot's forks. | built (a safeguard: text the session is told to follow) | all | `enrolment/instructions.d/10-werkstatt.md` |

## I. Reading tracker text safely

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| `werkstatt-read` | Prints an issue or PR with every text marked: `[principal]` (only the principal's unedited-by-others words), `[data]`, quotes, hidden HTML comments, DOUBTFUL (withheld). | built | GitHub, via GraphQL | `werkstatt-read --help`; tests `test_reading_helper.py` (179) |
| Agent drafts are data | A principal's text marked as an agent's draft or posted by e-mail reply counts as data. | built | all | `werkstatt-read --help` |
| Edits and history tracked | Versions named; first-seen hash kept; says when a text changed since, or was edited after a later principal text. | built | all | same |
| Invisible characters shown | Control, bidi and invisible characters printed as escapes. | built | all | same |
| Fails closed | Any failed or incomplete answer prints no tracker text. | built | all | same; tests `FailsClosed` |
| Attachments saved and marked | Fetches GitHub-hosted attachments (limits on count, time, size, kinds), marks each as the principal's or data. | built | GitHub upload hosts only | same; a047a01 |
| Reading guard | A hook that denies the ordinary other ways to read tracker text (gh view, gh api reads, GraphQL queries, curl/wget, WebFetch on GitHub pages); naming a link is not reading it. | built, trial open (guard-naming task 4.3: live trial) | Bash, Monitor, WebFetch tool calls | `werkstatt-reading-guard` 1-25; managed settings; tests `test_reading_guard.py` |
| Deny rules | Settings deny `gh issue/pr view`, `gh status`, WebFetch on api.github.com, reading the first-seen store. | built | all | `enrolment/reading-helper/managed-settings.json` |
| Principal's account list | `/etc/werkstatt/principal-accounts` from the parameters; the helper refuses if the machine's own account is on it. | built | all | `40-reading-helper` 13-19 |

## J. Incoming commits

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| `werkstatt-incoming REF` | Sorts every commit a merge would bring into from upstream / own (signed by this machine) / accepted / foreign; foreign ones printed, status 1, last line is the accept command. | built | per checkout of the record | `werkstatt-incoming --help`; tests `test_incoming.py` |
| One-time accept by full id | `--accept FULL-ID --because TEXT` accepts a branch tip once, only by full id, with the principal's sentence. | built | per checkout | same |
| Honest about its strength | Says it is a safeguard and how it can be fooled. | built | all | same |

## K. Machine self-upgrade: `werkstatt-upgrade`

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| Show before move | Shows in full what moving to the newer release would change (commits, instruction text diff, managed settings, installs and pins, SessionStart hook, other files, removals); no new code runs before the move. | built, trial open (machine-upgrade task 2.9: hallway test) | machines enrolled from `stable` | `werkstatt-upgrade` 1-46; tests `test_upgrade.py`; 6ea8bea |
| Fast-forward only, from the record | Follows only `stable` of the enrolled repository; refuses another branch and a repository of the bot. | built | all | `werkstatt-upgrade` 192-207 |
| `--check` / `--to ID` | One-line check; moves only to the id shown, if still the tip; sessions are told to offer it and act on the principal's yes. | built | all | `werkstatt-upgrade` 1-6; `instructions.d/10-werkstatt.md` |
| Removes what the old release placed | Removes files and plugins the new commit no longer lists; keeps checkouts, worktrees, memory. | built | all | `werkstatt-upgrade` 21-28; `enrolment/placed` |
| Resumes a half-done move; locks | A failed move resumes on the next run; a second run meanwhile is refused. | built | all | `werkstatt-upgrade` 30-34 |

## L. Working on Werkstatt itself (habits the repository enforces)

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| `./check.sh` | One command: pre-commit checks, private-data check, design-text check, tests in parallel; prints what to do on failure. | built | all | `check.sh` |
| `--fast` | Leaves out the three slowest test modules for use before each commit/push. | built | all | `check.sh` 33-35 |
| Commit hook | pre-commit on staged files: conflict markers, whitespace, ruff lint and format, compile as Python 3.9, shellcheck, gitleaks. | built, trial open (pre-commit tasks 1.3, 2.6, 2.7, 2.9) | checkouts with hooks on | `.githooks/pre-commit`; `.pre-commit-config.yaml` |
| Push hook | Private-data check of what the push publishes (denylist, private IPs, gitleaks on messages and other branches), then the fast check. | built | all | `.githooks/pre-push`; `tools/check_private_data.py` |
| Posting check | `check_private_data.py --files` before posting an issue or comment. | built | all | `tools/check_private_data.py` header |
| CI on pull requests | Whole check on PRs and by hand; a matrix of six distribution images run as a non-root user. | built | debian:13, ubuntu:22.04, ubuntu:26.04, rockylinux 9 and 10, python:3.15-slim-trixie; plus GitHub's ubuntu-24.04 runner | `.github/workflows/check.yml` |
| Test runner | Parallel unittest runner, standard library only, deadline 600 s, says which tests had not finished. | built | all | `tools/run_tests.py` header; default `-t` 600 |
| Design-text consistency | Every decision mark names a recorded round; no second design file. | built | Werkstatt's design text | `tools/check_text.py` |
| Werkstatt's own build machine | `.devvm/` makes a 16 CPU / 32 GB / 160 GB machine with nested VMs for Werkstatt's tests. | built | Werkstatt itself | `.devvm/config.env`, `provision.sh`; 3bfb125 |

## M. Documents a reader gets

| Item | What it does for its user | State | Scope | Source |
|---|---|---|---|---|
| README | Install, enrolling, in-machine commands, Disponent, updating, limits. | built | all | `README.md` |
| docs/ | setup, machine, security (each guard: where, not covered, tested), reading helper, Disponent, code files. | built | all | `docs/*.md` |
| GLOSSARY.md | Terms (principal, bot, barrier, safeguard ...). | built | all | `GLOSSARY.md` |
| Specifications | 19 specs of built pieces (some for devvm and the kaizen plugin). | built | all | `openspec/specs/` |
| Design, requirements, record | Design with decision marks, requirements, plan, public record of decisions. | built | all | `design/` |
| Every command's `--help` | Each command describes what it does, what it does not prove, exit statuses and undo. | built | all | `--help` outputs |

## N. Specified or proposed, not built

| Item | What it would do | State | Source |
|---|---|---|---|
| Key list of signing keys | Workstation-signed list, so GitHub shows machine commits verified and one can tell which machine signed. | specified, not built | `design/design.md` §2 (D 37: 100); README 5, 155 |
| Watcher | Checks commits and branch moves on the bot's forks against the key list, on a timer. | specified, not built | `design/design.md` §2, §5 |
| Merge command | A local merge that names the commit read. | specified (trial), not built | `design/design.md` §4 |
| Polier, officer, reader VM | Consistency checks; identity scripts; a VM that holds nothing for reading recordings. | specified, not built | `design/design.md` §0, §5; `design/README.md` |
| Session recording | Recording of the principal's terminal for review. | specified, not built | `design/design.md` §5 |
| Keyrings for secrets | Tokens in the OS keyring instead of files. | proposal (issue uellue-bot/werkstatt#30) | `design/design.md` §2 |
| Private upstreams | — | proposal (#29) | `bin/werkstatt` 1476 |
| Two tokens per machine | Narrower reach than "all repositories of the bot". | proposal (#75) | README 149 |
| Package / install without git | — | proposal (#41) | README 161 |
| Claude Code's command sandbox | — | proposal (#4) | README 158 |
| Terminal recommendations (tmux layer) | — | proposal (issues 8, 10) | `design/design.md` §1 |
| GPU in a VM | — | not built; refused | `bin/werkstatt` 2297-2304 |

---

## Variants found, per axis

- **Machine backend:** libvirt VM (devvm's default, `DEVVM_BACKEND`), Podman container, Docker container. Differences: containers have no snapshots/reset; GPU only for containers.
- **GPU:** none, or all host NVIDIA GPUs (containers only; not yet tried on real hardware).
- **Guest system:** devvm short names (Debian 13 default; Ubuntu 22.04, 24.04, 26.04; Rocky 9, 10) or a cloud-image URL with checksum.
- **Machine package family (enrolment):** apt (Debian, Ubuntu) or dnf with EPEL/CRB (RHEL, Fedora, Rocky); others refused. Older Python supplemented on Ubuntu 22.04 and Rocky 9.
- **Workstation family:** apt or dnf install lines; other families get Debian wording. Minimum git 2.34, gh 2.97, Python 3.9.
- **CPU architecture:** x86-64 only, implicitly (Node.js linux-x64, gitleaks linux_x64, gh apt `arch=amd64` in machines and in the Disponent image).
- **Principal's own gh:** logged in (confirmed, invitation accepted by command) or not (login typed and looked up, `[y/N]`; invitation accepted in the browser).
- **Repository ownership:** principal's (rules default yes), someone else's (default no), the bot's (upstream = fork; push check not done).
- **Repositories per machine:** 1 to 32; primary plus added; submodules pointed at sibling checkouts.
- **Werkstatt version to enrol:** release `stable` (default) or candidate (branch, tag, full commit), per site (`init`) or per machine (`--werkstatt`).
- **Claude token:** given at create, or later via `devvm setup-dev --claude-token-file`.
- **Plugin development:** `plugin_dir` parameter, else none.
- **Terminal or not:** `tokens` lists only without one; `disponent attach` refuses; secrets read from stdin without one.
- **Config locations:** `XDG_CONFIG_HOME`, `XDG_DATA_HOME`, `XDG_STATE_HOME` honoured.
- **Update modes:** plain, `--status`, `--candidate`, `--replace-clone`; clones `werkstatt` and `devvm`.
- **Check modes:** `./check.sh` or `--fast`; CI matrix of six images plus the ubuntu-24.04 runner.
- **Token kinds:** administrative (classic, `repo`), machine (fine-grained, all bot repositories, 30 days), Disponent GitHub (fine-grained, no push), Disponent board (classic, `project`), Claude tokens (machine, Disponent).

## What Werkstatt asks of devvm, from Werkstatt's code

- `devvm ls -a` (prerequisite check at `init`; the column BACKEND to detect container support; the list of machines for `tokens`).
- `devvm images SPEC` (check `--image` before any step).
- `devvm -n NAME create --agent --from UPSTREAM [--image SPEC] [--backend B] [--gpu]`.
- `devvm -n NAME add-work UPSTREAM`.
- `devvm -n NAME setup-dev --enrol-remote R --enrol-commit ID --enrol-script enrolment/enrol --enrol-params FILE [--claude-token-file FILE]`.
- `devvm -n NAME ssh CMD` (token in via stdin; `werkstatt-done`; `gh api` checks for `add` and `tokens`).
- `devvm -n NAME status` (parses "Definition:", "Added:", "Enrolment:" lines).
- `devvm -n NAME destroy -y` (from `tokens`, after `[y/N]`).
- Environment: `DEVVM_NEXT_HINTS=0`, cwd `/`, no `GIT_*`.
(`bin/werkstatt` 601-613, 1709-1728, 1906-1932, 1983-2076, 2182-2264, 3163-3217, 3252-3276.)

---

## Differences between text and code

1. **Number of `[y/N]` questions.** README 71 says "Four questions ask `[y/N]`" (and names `[destroy NAME]` separately); `werkstatt --help` says "Five". The code has six places: delete-claude-token, principal, token-permissions, a new limit over an existing one, destroy NAME, and `werkstatt disponent token`'s `[write]` when it replaces a kept token (`bin/werkstatt` 2748-2754, `enter=not there`).
2. **`werkstatt create --help`** says "`--image` the guest (ubuntu:24.04)", which reads as a default; without `--image` nothing is passed and devvm's default is Debian 13 (`bin/werkstatt` 2331; devvm `--help`; `docs/machine.md` 26).
3. **`openspec/specs/werkstatt-commands/spec.md` line 5** says `werkstatt init` "logs in once as the bot" and speaks of "Two commands"; the code keeps the token in a file and runs no `gh auth` for the bot (`bin/werkstatt` 419-423), and has five subcommands.
4. **`design/design.md` line 12** says `openspec/specs/` "is empty until a change is archived"; it holds 19 specifications.
5. **`design/design.md` §2** ("a GitHub token for selected repositories") against the code, whose link asks for "All repositories" of the bot (`bin/werkstatt` 1764-1776); the README's Limits say so.
6. **`docs/setup.md` 107, "Private work repository"**: `werkstatt create` refuses a private upstream before anything is made (`bin/werkstatt` 1474-1478); the enrolment's status-3 path exists, but only a machine made with devvm by hand reaches it.
7. **`create --backend` install hint** says `sudo apt install` on every host family (`bin/werkstatt` 2190), while `init` and `disponent` name dnf on Rocky.
8. **CPU architecture** is not named in README "What you need"; the code installs x86-64 binaries only.
9. **`werkstatt-update`'s refusal of an untracked `.gitattributes`** is in README 123 and the code (`bin/werkstatt-update` 431-441), not in its `--help`.
10. **The Disponent's instructions name `uellue-bot` and board 1**: `docs/disponent.md` 70 says so; the README does not.
11. **README claims resting on devvm, not verified here:** output from a machine cut to printable characters; container support "not in a devvm release yet"; the NVIDIA toolkit check.
12. **README timings** (fast check about 5 s, whole check about 25 s on 16 processors): documented, not verified.
13. **No session without a terminal** (README 157): documented, not verified; `werkstatt-claude` passes `-p` through unchanged.

---

## History per area (from `git log --shortstat upstream/main`, 66 commits)

Most areas arrived in one squashed commit, 00905f4 (2026-12-08, PR #2: 337 files, +59,255). For those, the size given is that commit restricted to the area's files. "Tests" means lines in `tests/`.

| Area | Introduced | Size of the introducing change | Last changed | Commits touching it | Reason given |
|---|---|---|---|---|---|
| A, B `bin/werkstatt` (init, create, add) | 00905f4, 2026-12-08 | `bin/werkstatt` 1 file +1823; tests in `test_werkstatt.py` | 6ea8bea, 2026-12-16 | 15 | PR #2's text (an agent's draft, printed by `werkstatt-read` as data; id PR_kwDOV8hW688AAAABVFnBhQ, created 2026-12-08, not edited): "To collaborate on projects and also to tackle non-trivial, larger projects we will need to integrate agents into the GitHub flow. At the same time, our role is shifting from writing code to managing and reviewing. Werkstatt aims to support such workflows. In particular, it allows agents to work in VMs that don't interact with the host, but with GitHub." |
| B: token permission warning | a703d91, 2026-12-08 | 4 files +173 -2; tests 2 files +93 | (in `bin/werkstatt`) | — | Commit: probes "with requests that change nothing ... A finding is named per fork and [token-permissions] asks once more" |
| B: distributions, `--image` | 00ad8a6, 2026-12-14 (PR #19) | 52 files +2219 -65; tests 9 files +394 | — | — | Commit: "Werkstatt runs on Debian 13, Ubuntu 22.04, 24.04 and 26.04, and Rocky 9 and 10, and its agent machines can run any of them." Design §7: "support both as a host and as a guest all supported stable versions of Debian, Ubuntu and Rocky" [D 136: 361] |
| B: container backends, GPU | a04d695, 2026-12-15 (PR #21) | 33 files +1439 -46; tests 4 files +294 | — | — | Commit: "Podman and Docker as backends of devvm beside libvirt, and a host GPU in a container machine"; GPU: "the principal, 2026-12-14, items 111, 115, 116" (`bin/werkstatt` 2297) |
| B: `[Y/n]` defaults | 21d6eb4, 2026-12-15 | 6 files +91 -28; tests +55 | — | — | Commit: questions "that confirm a step the person started ... now ask [Y/n]" [D 141: 395, 398] |
| C `werkstatt tokens` | 1595103, 2026-12-15 | 7 files +681 -23; tests 2 files +239 | 1595103 | 1 | Commit: "GitHub answers 401 to an expired and a revoked token alike, so werkstatt now records the end date" (uellue-bot/werkstatt#76) |
| D Disponent | 4e9f5ba, 2026-12-10 (PR #15) | 43 files +3634 -25; tests 6 files +1359 | 1595103, 2026-12-15 | 9 | Commit: "A GitHub Project board shows what waits for the principal, and one Claude Code session, the Disponent, keeps it." Design §3: so that agent machines do not "manage my schedule" [D 124] |
| D board tools | 4e9f5ba (+ 587677e, PR #17: 25 files +1262 -119; tests +480) | `werkstatt-board` + tests: 2 files +383 | 8a387cd, 2026-12-15 | 4 | Commit 587677e: "The Disponent's first round on the board showed what it lacked" |
| E `werkstatt-update` | 00905f4 | 2 files +2501 (code and tests) | 8a387cd, 2026-12-15 | 7 | Spec `workstation-update`: "so that a merge is not yet a change of the code that runs beside the principal's keys" |
| E `werkstatt --version` | 00905f4 | in `bin/werkstatt` | — | — | Code: uellue-bot/werkstatt#34 |
| F `werkstatt-code-files` | 00905f4 | 2 files +1643 | 8a387cd, 2026-12-15 | 4 | Spec `code-running-files`: "so that a reader knows which files to read line by line" (sheet part-4, check A11 [S]) |
| G enrolment, installs | 00905f4 | 6 files +1580 | f63fbce, 2026-12-18 | 9 | Spec `enrolment-machine-half`; `enrolment/installs`: "What the enrolment installs ... and nothing else (change 6-enrolment-machine-half, decision 6)"; jq 486ba7d: "Sessions and skills reach for jq by habit" (the principal: "that sounds like a useful tool") |
| G submodules | 00905f4 | 2 files +649 | 8a387cd | 3 | change w2-several-repositories, decision 11 |
| H Claude's home | 00905f4 | 10 files +3225 | f63fbce, 2026-12-18 | 9 | Design §1: a session started in an empty home "does not load the checkout's CLAUDE.md ... So the instructions a session needs are placed in Claude's home" (round 99) |
| I reading helper and guard | 00905f4 | 6 files +3054 | 703c57a, 2026-12-16 | 15 | Design §3: "The principal's text on a tracker counts only if they wrote it and every edit is theirs" [D 42, 44]; attachments a047a01: "An image the principal attached to an issue could not be seen"; guard-naming 3537499: naming is not reading |
| J `werkstatt-incoming` | 00905f4 | 2 files +1089 | 8a387cd | 4 | Design §0: "A VM takes 'Code from upstream, own signature, or on my command e.g. via chat.'" [D 95, 97: 250] |
| J `werkstatt-done` | 00905f4 | 2 files +740 | 6ea8bea, 2026-12-16 | 6 | none recorded beyond spec `enrolment-machine-half` |
| K `werkstatt-upgrade` | 6ea8bea, 2026-12-16 (PR #34) | 22 files +2364 -10; tests 5 files +1133 | 6ea8bea | 1 | Instruction source: "the principal's decision of 2026-12-16 (item 226 ... 'yes sounds perfect, like kaizen:update')" |
| L check, hooks, CI | 00905f4 (3 files +443); fast check and CI 15f649c (21 files +1756; tests +707); pre-commit f6e1ea0 (PR #26, 49 files +1183 -168; tests +468) | see left | 9a6ce89, 2026-12-15 | 9 | 15f649c: "./check.sh took over two minutes, and agents queued for it before every push"; pre-commit: "the principal's answers Q1 and Q2 on uellue-bot/werkstatt#87" (`enrolment/installs`) |
| L `.devvm/` | 3bfb125, 2026-12-09 | 4 files +70 -4 | 3bfb125 | 1 | Commit: "`werkstatt create --from https://github.com/uellue/werkstatt` makes a machine like it, for working on Werkstatt in a machine Werkstatt made" |
| L VM trials | 00905f4 | 11 files +711 | f63fbce | 6 | none recorded |
| M README, docs, glossary | cd56138, 2026-11-26 (README, +2) | — | 6ea8bea, 2026-12-16 | 35 | 4c3dbca: "README and docs/security.md: what protects against what"; 112b18c: "the security section cut to a summary" |
| M design text | 00905f4 | 4 files +880 | f6e1ea0, 2026-12-15 | 13 | `design/README.md`: the authoritative design, requirements and plan |
| M specifications | 00905f4 | 18 files +2226 | 1595103, 2026-12-15 | 16 | `openspec/config.yaml` not read |

Not read for reasons: the tracker items #15, #17, #19, #21, #26, #34, #83 (commit messages were enough for this table); PR #2 read only to its first 60 lines.
