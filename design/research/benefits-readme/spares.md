# What Werkstatt spares, counted (on paper)

Derived by an agent (a sub-agent, Claude Opus 5.5, on paper; checked by the session at its end) on 2026-12-23 from commit 8fb97b9 of branch `readme-why`; valid for that commit; not a source. A later run checks it against the code before reusing it, and never quotes it as the owner's words or as a record.


Written in the agent machine `werkstatt-dev` on 2026-12-23. Not reviewed by a person. **Everything here is on paper**: no machine, account, token or container was made; only `--help`, `man` and documentation pages were read. Counts follow `load-indicators.md` (kaizen plugin, run-v6 worktree); they are a lower bound (an agent takes the short path and knows the field), and single counts are soft: the level and the kinds of event carry, a single number does not.

## The task, the goal, the profile

- **Task and its end:** a colleague's public research repository on GitHub; a Claude Code session works on it in a machine of its own and can push and open pull requests. End they would recognise: "I am logged in to the agent's machine, the session is running in my repository, what it pushes shows up on GitHub under an account that is not mine, and I merge it."
- **Goal:** what could do more damage than they will absorb (their own GitHub login, their other files, other people's work, the upstream repository itself) stays out of the agent's reach. A step that reaches the end by putting their login or files in reach undoes the goal.
- **Profile** (from the owner's description, brief; not from a stakeholder record): scientist or research software engineer; uses Claude Code on their own Linux workstation (Debian or Ubuntu) as themselves in their own checkout; knows research code, git, GitHub as a user (account, clone, push, pull requests, issues, web pages), a shell, `sudo`, Claude Code and its permission prompts. Has a GitHub account and a Claude subscription. Has never made a VM or a dev container, used libvirt, Docker or Podman, installed devvm, made a second GitHub account or a fine-grained token, set up branch protection or collaborators. Everything else counts as unknown.
- **What was prepared:** nothing is assumed installed beyond Debian/Ubuntu, git, Claude Code and a browser. Not counted: the workstation's OS install.

## Sources read

- Claude Code: https://code.claude.com/docs/en/security, `/sandboxing`, `/sandbox-setup`, `/sandbox-reference`, `/sandbox-environments`, `/devcontainer`; `claude --help` (options only).
- Dev containers: https://code.visualstudio.com/docs/devcontainers/containers, https://code.visualstudio.com/remote/advancedcontainers/sharing-git-credentials; Docker: https://docs.docker.com/engine/install/debian/, https://docs.docker.com/engine/install/linux-postinstall/. (https://containers.dev/ itself not fetched; the Claude Code page and VS Code pages carried the steps.)
- libvirt: https://libvirt.org/docs.html (index only); `man virt-install` (installed here); https://cloud.debian.org/images/cloud/.
- devvm: its README on GitHub (https://github.com/modama-rdm/devvm), read through a page summary. **`devvm --help` was not run**: devvm is not on this machine's PATH, and running it from a checkout was excluded by the caller. devvm statements below rest on the README only.
- GitHub: docs on managing personal access tokens (fine-grained), limiting interactions, the Terms of Service (machine accounts). Forks and collaborator pages not fetched: the runbook carried those steps.
- Werkstatt: `bin/werkstatt --help`, `init --help`, `create --help`, `add --help`, `tokens --help`, `werkstatt-update --help`, `werkstatt-claude --help`; `bin/werkstatt` 824-1020 (prerequisite check, bot-account steps), 1642-1653, 1700-1730 and grep hits; `docs/setup.md` (all); `design/runbooks/agent-account.md` (all); README section "Limits" only; the inventory (`scratchpad/benefits/inventory.md`), cited as "Inv. <section>: <row>".
- Not read (brief): README outside "Limits", hence Werkstatt's own install section; any issue.

---

## Way A: unprotected (Claude Code on the workstation, as themselves) — on paper

**Before the first step** they must find out what Claude Code can reach and what protects them: Security page, then Sandboxing overview, Set up, Reference (4 pages of the product's documentation; the needed facts sit in the reference page's "Credentials hidden by default", far down).

| # | Step (source) | Knows what to do? | Knows it worked? |
|---|---|---|---|
| A1 | Read the Security page and the Sandboxing overview (code.claude.com/docs/en/security, /sandboxing) | Yes, linked | n/a |
| A2 | `sudo apt-get install bubblewrap socat`, restart Claude Code (/sandbox-setup "Prerequisites"); on Ubuntu possibly an AppArmor profile (/sandbox-troubleshooting, not fetched) | Yes on Debian; on Ubuntu the fix is on another page | `/sandbox` shows a Dependencies tab if missing: yes |
| A3 | `/sandbox`, pick a mode (/sandbox-setup) | Yes: "regular permissions" is the default | Yes: "Sandbox enabled ..." line |
| A4 | Probe: `touch ~/sandbox-probe`, `curl ... example.com` (/sandbox-setup "Check") | Yes | Yes |
| A5 | Keep the GitHub login out: the reference says "Credentials for npm, the GitHub CLI, Git over HTTPS ... stay readable"; add `sandbox.credentials.files` deny entries for gh's and git's credential files, and `Read(...)` deny rules for the Read tool (/sandbox-setup "Deny access", /sandbox-reference) | No: where gh and git keep their tokens is not on these pages (lookup outside: gh's documentation) | No: nothing shows that the Read tool and unsandboxed retries are covered |
| A6 | Allow `github.com` so pushes work; the page warns "avoid broad hosts such as github.com" (/sandbox-setup "Allow a website") | No: a push needs the host the page warns against | Partly |
| A7 | Turn off unsandboxed retries (`sandbox.allowUnsandboxedCommands: false`), consider `blockReadsOutsideWorkingDirectories` (/sandbox-setup, /sandbox-reference) | Only if they read that far | No |
| A8 | Run `claude` in the checkout; the session pushes with git | Yes | Yes |
| A9 | Pushes and pull requests appear **under their own account** | — | — |

**End reached?** No. The session pushes as the colleague: "under an account that is not mine" is not met. To meet it they would need the bot account and its token (D6-D11) on their own workstation, where the sandbox reads "most files you can read" and hooks, MCP servers and the Read tool run outside it. **Goal:** the docs warn plainly ("Bash sandboxing isn't a security boundary"; "To limit what Claude Code itself can reach, run it in a container or virtual machine"), so the goal is not undone in silence; the warning leaves the colleague with a decision (accept the risk, or go to B/C/D).

**Count, way A** (extraneous in brackets): decisions without a default 2 (2) [A5 which files to deny; A6 allow github.com against the warning, or accept the warning's decision: leave for a VM]; concepts 1 (1) [A5 credential locations of gh/git]; lookups 5 (4) [A1-A2, A5 product docs; A5 outside: gh's credential location]; values to carry 0; hidden dependencies 2 (2) [A5 sandbox credential list covers only sandboxed commands, the Read tool needs separate deny rules; A6 push needs the host the network rule should keep closed]; feedback missing 2 (2) [A5, A7]; recovery 0-1 (Ubuntu AppArmor, fix on a linked page); irreversible 0; something of others in reach: the colleague's gh/git login reaches every repository they can write, others' included, noted; goal undone: warned (counted as the decision at A6); left behind 0.
Plain numbers: commands typed about 4, admin rights 1, documents opened 5-6. **Soft scale: heavy** (lookup outside the product's docs; end not reachable without D's GitHub part).

## Way B: a development container (VS Code Dev Containers with Docker) — on paper

**Before the first step:** what a dev container, an image, a bind mount and a volume are (none in the profile); that Docker must come first (VS Code page sends to Docker's docs); that the Claude Code page offers a "feature" and a reference container.

| # | Step (source) | Knows what to do? | Knows it worked? |
|---|---|---|---|
| B1 | Install Docker Engine: remove conflicting packages, set up Docker's apt repository (7 commands), install, `sudo docker run hello-world` (docs.docker.com/engine/install/debian) | Yes once on that page; it is another product's manual | Yes: hello-world |
| B2 | `sudo groupadd docker`, `sudo usermod -aG docker $USER`, log out and in (VS Code "Linux installation"; Docker post-install) | Yes | Yes: `docker run hello-world` without sudo. The VS Code page does not say; Docker's page does: "The `docker` group grants root-level privileges to the user." |
| B3 | Install VS Code and the Dev Containers extension (VS Code page); or the Dev Container CLI (named, not documented on pages read) | Decision without default: VS Code or CLI; profile does not use VS Code | Yes |
| B4 | Write `.devcontainer/devcontainer.json` with the Claude Code feature and a base image (code.claude.com/docs/en/devcontainer step 1), or copy the reference container with its firewall | Concepts: image, feature; decision: feature or reference container, base image, firewall or not | No until the build |
| B5 | Open it: "Open Folder in Container" (bind-mounts the checkout; "edits ... appear in your local repository") or "Clone Repository in Container Volume" (VS Code page) | Decision without default between the two; nothing says the bind mount puts the colleague's checkout, `.git/` included, in the agent's write reach | Yes: VS Code connects |
| B6 | Git credentials: "The Dev Containers extension provides out of the box support for using local Git credentials from inside a container"; it copies `.gitconfig`, reuses the credential helper, "will automatically forward your local SSH agent if one is running" (sharing-git-credentials page) | No: the pages read name no switch to turn it off (source not found) | **No**: nothing on the Claude Code page says the colleague's own login is now in the container; its warning speaks of *mounting* `~/.ssh`, not of this forwarding |
| B7 | `claude` in the container terminal, sign in in the browser (devcontainer step 3; localhost-error note) | Yes | Yes |
| B8 | GitHub part: the bot account, fork, token as in D6-D11, then put the bot's token into the container (the Claude Code page: "prefer repository-scoped or short-lived tokens"; how: not on the pages read) | No: source not found for the "how" | No |
| B9 | Session pushes to the fork; colleague opens the pull request from the fork and merges (GitHub, as in D17) | Yes | Yes |
| B10 | Remove: container, volume (`claude-code-config...`), image; `.devcontainer/` folder that "VS Code will add ... to your project" | Lookup in Docker docs | Partly |

**Goal:** with the default (open the folder, a credential helper or SSH agent on the host), the colleague's own GitHub login reaches the container and the agent can push as them; with the bind mount, the agent writes the colleague's checkout and its `.git/` on the host. Neither is said where the colleague is reading (Claude Code's devcontainer page); the sharing page presents it as a feature. Counted **goal undone** twice (B5, B6). The Docker group (B2) widens what every process of the colleague can do, also outside this task; warned only on Docker's page.

**Count, way B:** decisions without a default 4 (3) [B3, B4, B5; B1 conflicting packages: intrinsic to installing Docker]; concepts 4 (4) [image, feature, bind mount vs volume, the docker group's root-equivalence]; lookups 7 (5) [Docker install and post-install pages: outside the Claude Code/VS Code docs; how to stop credential forwarding: not found, outside; how to give the container the bot's token: not found, outside; plus product pages]; values to carry 1 (1) [the bot's token into the container]; hidden dependencies 2 (2) [B5 bind mount ↔ agent writes host `.git/`; B6 host credential helper/agent ↔ container gets the login]; feedback missing 2 (2) [B5, B6]; recovery 0 on paper (B7 localhost error has its fix named); irreversible 0; something of others in reach: through the forwarded login, every repository the colleague can write, noted; goal undone 2 (2) [B5, B6, not warned on the way]; left behind 1 (1) [`.devcontainer/` written into their repository by VS Code; docker objects are listed by docker]. Plus all of D's GitHub part (D6-D11, D17).
Plain numbers: commands about 15 (Docker 10, group 2, CLI/VS Code), admin rights 5+, documents opened 6+. **Soft scale: heavy.**

## Way C: a VM made by hand with libvirt — on paper

**Before the first step:** what KVM, libvirt, a connection URI (`qemu:///system` vs `qemu:///session`), a cloud image, cloud-init and libvirt's default network are. libvirt's docs index offers no guide for "a VM from a cloud image" (docs.html: "No step-by-step guide"); the knowledge base and URI pages are separate.

| # | Step (source) | Knows what to do? | Knows it worked? |
|---|---|---|---|
| C1 | Install KVM/libvirt/virt-install packages | No: libvirt's docs give downloads/compiling, not Debian package names (source not found in the tool's docs; devvm's README names them, but this way is without devvm) | Partly |
| C2 | Access without sudo (`libvirt` group) or use `sudo`; choose `qemu:///system` or `qemu:///session` (libvirt uri.html, auth.html, acl.html: index lines only) | Decision without default; concept | No |
| C3 | Download a Debian cloud image: choose `generic`, `genericcloud` or `nocloud` (cloud.debian.org/images/cloud) | Decision without default; `nocloud` "boots directly to a root prompt" and "does not run cloud-init", so no SSH login is prepared | Checksum file on the page |
| C4 | Copy and grow the disk (qemu-img; not in `man virt-install`) | No: source not found among the allowed ones | No |
| C5 | `virt-install --import --osinfo debian13 --memory ... --vcpus ... --disk PATH --network network=default --cloud-init clouduser-ssh-key=~/.ssh/id_ed25519.pub` (`man virt-install`: `--import`, `--cloud-init`; `--osinfo list` for names) | Decisions without default: memory, CPUs, disk size, osinfo name; concept cloud-init; the login name: "The account name is different per distro cloud image" (lookup outside: OpenStack's image guide); an SSH key, if none (`ssh-keygen`, outside) | Console output; the default network must be active (source not found; not verified) |
| C6 | Find the VM's address (`virsh domifaddr`, man virsh, not read) | Lookup outside | Value to carry: address and user |
| C7 | `ssh USER@ADDRESS`; install git, Claude Code (Claude Code's setup page), gh (GitHub's packages, see D12); sign in to Claude in the VM (URL pasted into the host browser) | Lookups: two products' install pages | Yes |
| C8 | GitHub part as D6-D16 | — | — |
| C9 | Pull requests and merge as D17 | — | — |
| C10 | Remove: `virsh destroy`, `virsh undefine --remove-all-storage` (man virsh, not read); the downloaded image | Lookup | Partly |

**Goal:** a hand-made VM shares nothing with the host by default (no `--filesystem` given), so the goal holds if the colleague does not add a share and keeps their login out of the VM; nothing undoes it silently on this path, but nothing checks it either.

**Count, way C:** decisions without a default 7 (6) [C2 URI/group, C3 variant, C5 memory, CPUs, disk size, osinfo; C5 VM name: intrinsic]; concepts 4 (4) [connection URI, cloud image variants, cloud-init, default network]; lookups 8 (7) [package names, qemu-img, cloud user name, virsh domifaddr, network start, Claude Code install, gh install, undefine; most outside libvirt's own docs]; values to carry 3 (2) [image path, VM address, cloud user name]; hidden dependencies 2 (2) [C3 nocloud ↔ no SSH login; C5 `--network network=default` ↔ network active]; feedback missing 1 (1) [C5 nothing confirms SSH will work until it does]; recovery: likely at C3/C5 (wrong variant, no login), fix to be found, 1 (1) counted on paper; irreversible 1 (0) [undefine with storage: the removal the task asks]; something of others in reach: no; goal undone 0; left behind 0. Plus D's GitHub part.
Plain numbers: commands about 12 before GitHub, admin rights 2+, documents opened 6+. **Soft scale: heavy.**

## Way D: devvm alone, the GitHub part by hand — on paper

**Before the first step:** that devvm exists and where (its README on GitHub); what an agent machine is (README explains); for the GitHub part, what a machine account, a fork, a fine-grained token, its permissions, collaborators and interaction limits are, and how a bot's work reaches the colleague's repository (GitHub docs; the runbook `design/runbooks/agent-account.md` is the only text that strings it together, and it is a working record of one run, not a guide).

| # | Step (source) | Knows what to do? | Knows it worked? |
|---|---|---|---|
| D1 | `sudo apt install qemu-system-x86 qemu-utils libvirt-daemon-system virtinst virtiofsd acl`; `sudo usermod -aG libvirt $USER`; log in again (devvm README "Prerequisites") | Yes | "devvm setup and libvirt-using commands check this and print what is missing" (README) |
| D2 | `git clone ... ~/.local/share/devvm`, `install.sh`, log in again (PATH), `ssh-keygen -t ed25519` if no key, `devvm setup` (asks pool directory, public key, whether VMs are agent machines by default) (README) | Defaults of `devvm setup` not verified (help not run) | Not verified |
| D3 | `devvm -n NAME create --agent --from https://github.com/OWNER/REPO` (README); trust question if the repository has `.devvm/` | Yes | "holds nothing of yours: no folder of this workstation, no forwarded SSH agent, no git identity and no Claude token but the one you name" (README) |
| D4 | `devvm -n NAME ssh`, `devvm setup-dev` (installs Claude Code, the kaizen plugin, Matt Pocock's skills, OpenSpec; "copies your git name and email from the host") (README) | Yes | Yes; **but** the colleague's name and email become the author of the agent's commits (runbook step 3: "carries the principal's name and email from `devvm setup-dev`; this replaces them") |
| D5 | Claude login in the VM, or a Claude token via `DEVVM_CLAUDE_TOKEN_FILE` (README; `claude setup-token` from `claude --help`) | Decision: log in or token; how to make the token: `claude --help` | Yes |
| D6 | Make the bot account: signup in a separate browser session, an e-mail address of its own, two-factor (runbook does not spell this out; GitHub ToS: "You may maintain no more than one free machine account in addition to your free Personal Account") | Concepts: machine account, why a separate browser profile; decision without default: the bot's address and login | Yes |
| D7 | As the bot, fork the repository; "Sync fork" (runbook step 0) | Yes | Yes |
| D8 | As the bot, add the colleague as collaborator with write access, **before** the interaction limit (runbook: "otherwise shuts the principal out too", found by a failed run); accept as the colleague | No ordering hint outside the runbook | Partly |
| D9 | As the bot, interaction limits: "Limit to repository collaborators", 6 months (GitHub docs; runbook); lapses, renew by hand | Concept; decision of duration | Yes at the time; nothing reminds later |
| D10 | Turn Issues on; notifications off for the bot (runbook) | Only from the runbook | Yes |
| D11 | Fine-grained token as the bot: resource owner, 30 days, repository access ("Only select repositories" or "All repositories"), permissions: Contents, Issues, Pull requests, Workflows write; a list read; Administration, Secrets, Webhooks, ... off (runbook step 0; GitHub token docs) | Decisions without default: about 25 permission settings and the repository scope; concept: which permission is dangerous (the runbook's reasons) | No: GitHub shows the form; nothing checks the result until a push |
| D12 | In the VM: gh from GitHub's own apt repository (one long command; Debian's gh failed in the runbook's run) (runbook step 2) | Lookup outside (cli/cli install docs); recovery in run 0, fix found | `gh --version` |
| D13 | Bot identity: `git config --global user.name/.email` (runbook step 3) | Only from the runbook; value to carry: the bot's address | Yes |
| D14 | `gh auth login` (choose paste a token), answer "No" to "Authenticate Git with your GitHub credentials?", then `gh auth setup-git`; gh warns "credentials saved in plain text" (runbook step 4) | No without the runbook: the prompt's obvious answer is the wrong one | Alarming message that means little in the VM |
| D15 | `gh repo clone FORK`, `gh repo set-default FORK` (runbook: the clone made upstream gh's default, so issues and PRs would aim at the public tracker), hooks (runbook step 5) | No without the runbook | No: nothing shows the default points at upstream |
| D16 | Blast-radius check: dry-run push to upstream must fail, to the fork must pass (runbook step 6) | Only from the runbook | Yes |
| D17 | Session pushes to the fork; the colleague opens the pull request on their repository from the fork's branch and merges. A bot with a fine-grained token cannot do this itself: GitHub lists "contribute to public repos where the user is not a member" as a gap; "Only personal access tokens (classic) have write access for public repositories that are not owned by you" | Decision without default: who opens the pull request (the colleague; or a classic token; or the bot as collaborator on upstream, which puts the upstream in reach) | Yes |
| D18 | Remove: `devvm destroy` (asks); delete the token as the bot; the fork if wanted; the bot account stays (README; runbook) | Partly | devvm asks; GitHub deletions irreversible (intrinsic) |

**Goal:** holds if the colleague follows the runbook's choices; undone if, at D17, they make the bot a collaborator on their own repository (push to upstream in reach) or, at D11, give Administration (the bot could lift the limit or delete the fork; runbook reasons) or a classic token. Nothing on GitHub's form says which choice undoes what; the runbook does. Counted as decisions, not goal undone.

**Count, way D:** decisions without a default 6 (4) [D6 bot address/login: intrinsic; D11 scope, D11 permissions (one decision of ~25 settings), D17 who opens the pull request, D5 login or token]; concepts 5 (5) [machine account, fork as the bot's workplace, fine-grained permissions and which are dangerous, interaction limits, pull request from a fork by another account]; lookups 9 (8) [devvm README, ToS, token docs, interaction-limit docs, gh install docs, the runbook for D8, D10, D13-D16]; values to carry 3 (3) [the token from the browser into the VM, the bot's login, the bot's address]; hidden dependencies 3 (3) [D4 setup-dev ↔ commits under the colleague's name; D8 collaborator before limit; D15 clone ↔ gh default repository at upstream]; feedback missing 3 (3) [D4 identity, D11 token's real grant, D15 default repository]; misleading 1 (1) [D14 gh prompt and plain-text warning]; recovery 2 (2) [D12 old gh; D8 shut-out comments: both found by the runbook's run, fixes had to be found]; irreversible 0 extraneous; something of others in reach: none if the token is the bot's; goal undone 0 silent (risky choices counted as decisions); left behind 1 (1) [the interaction limit lapses after 6 months with no reminder; the plugins `setup-dev` installs are documented].
Plain numbers: commands about 25, admin rights 2+, documents opened 6+ (README, runbook, 4 GitHub pages), browser forms 4 (signup, fork, collaborator, limit, token). **Soft scale: heavy** (outside lookups, concepts, recoveries whose fix had to be found).

---

## With Werkstatt — on paper

**Before the first step:** where Werkstatt is and how to install it. Not in `werkstatt --help` or `docs/setup.md`; the README's install section (not read here, by brief) is the product's documentation. `werkstatt-update --help` shows the clone lives in `~/.local/share/werkstatt`.

| # | Step (source) | Knows what to do? | Knows it worked? |
|---|---|---|---|
| W0 | Install Werkstatt (README "Install", not read) | Lookup in the product's docs | Not verified |
| W1 | `werkstatt init` → lists in one go what is missing with the install command per item: git/curl (`sudo apt install`), gh ≥ 2.97 (a link to GitHub's install page), devvm (three printed commands), devvm's own prerequisites "as devvm ls -a reports them", an SSH key (`ssh-keygen -t ed25519`); "Nothing was written. Install what is missing, then run werkstatt init again." (`bin/werkstatt` 824-964; Inv. A: prerequisite check) | Yes, except gh: a link to another product's page | Yes: re-run lists what is left |
| W2 | Install those; `devvm setup` (pool directory, public key, agent default; devvm README); log in again for the `libvirt` group | Defaults of `devvm setup` not verified | devvm reports |
| W3 | `werkstatt init`: `[bot-account]` n → the three steps printed (new browser profile, signup with an address of its own and a login that says bot, two-factor) and stop (`bin/werkstatt` BOT_ACCOUNT_STEPS) | Yes | Yes |
| W4 | `[bot-token]`: a pre-filled link to a classic token with scope `repo`, made in the bot's browser profile, pasted; refused if not the bot's or more scopes (`init --help`; Inv. A) | Yes; the term "classic token" is used, the help says what is accepted | Yes: refusals name the extra scopes |
| W5 | Confirm `[bot-login]`, `[principal-login]`, bot name and address (defaults), `[enrol-source]` (default `uellue/werkstatt@stable`), `[init]` writes (`init --help`) | Yes, defaults throughout | Yes: "Next: werkstatt create ..." |
| W6 | Make a Claude token: `claude setup-token`, into a file (setup.md "The Claude token"; init only says so when Claude Code is missing) | Lookup in the product's docs; this profile has Claude Code, so init says nothing | Yes |
| W7 | `werkstatt create -n NAME --from https://github.com/OWNER/REPO`: `[claude-token]` (the file), `[rules OWNER/REPO]` (default yes for own repository), then each step `[Y/n]`: `[fork]`, `[issues]`, `[invite]`, `[accept]` (by own gh, or a printed link), `[limit]`, `[label]` (`create --help`; Inv. B) | Yes: every step said and defaulted | Yes |
| W8 | `[token]`: pre-filled link to the fine-grained form (30 days, permissions filled in); choose "All repositories" by hand; paste. Refused if not the bot's or without push to each fork; warns with `[y/N]` on Administration, Secrets, Webhooks, SSH/GPG keys (`create --help`; Inv. B: machine token, permission warning) | Yes: the one manual choice is named in the help | Yes: refusals name the forks |
| W9 | `[machine]` (devvm create --agent), `[enrol]`, `[delete-claude-token]` `[y/N]`, `[token-in]`, then `werkstatt-done`: one line per check, including a dry-run push to upstream that must fail and to the fork that must pass; summary with token end date and "Start a session: devvm -n NAME ssh, then werkstatt-claude" (Inv. B, G) | Yes | Yes |
| W10 | `devvm -n NAME ssh`, `werkstatt-claude` (printed) | Yes | The first reply lists loaded instruction files (Inv. H) |
| W11 | The session pushes to the bot's fork, signed; it hands a pull request over as an issue on the fork assigned to the colleague, with the compare link and copyable title and text; the colleague opens it on their repository and merges (`enrolment/instructions.d/10-werkstatt.md`; Inv. H: standing rules) | Yes: the issue says what to do | Yes |
| W12 | Remove: `werkstatt tokens` → `d` at `[machine NAME]`, `[destroy NAME]` `[y/N]` (`tokens --help`); then by hand: the machine's token on GitHub (link in setup.md), the forks, `~/.config/werkstatt/machines/NAME.params` ("The machine's forks, its parameter file and its token on GitHub stay", setup.md; not in `tokens --help`) | Partly: the rest is in setup.md only | Partly |

**Count, with Werkstatt** (extraneous in brackets): decisions without a default 1 (0) [W3 the bot's address and login: intrinsic to "an account not mine"]; concepts 1 (1) [W4 classic vs fine-grained token, named but not explained beyond what is accepted]; lookups 4 (2) [W0 install: product docs; W1 gh install page: outside, linked by the product; W6 Claude token: product docs (setup.md); W12 deleting a fork: GitHub docs, intrinsic]; values to carry 1 (1) [W6 the Claude token's file path]; hidden dependencies 0; feedback missing 0; recovery 0 on paper (a wrong token is refused with the reason); irreversible 0 extraneous (W12 removal asked, `[y/N]`); something of others in reach: no (the machine's token reaches every repository of the bot: stated in Limits); goal undone 0; left behind 1 (1) [W12 parameter file and token-ends line on the workstation: documented in setup.md, no command removes them]. Re-runs after stops: 2 (W1, W3), each said.
Plain numbers: commands typed about 8-10 (install lines from W1 included), admin rights 2+, documents opened 1-2 (setup.md, README install) plus gh's install page, browser forms 3 (signup, classic token, fine-grained token) plus 2FA.
**Soft scale by rule: heavy**, solely through W1's gh install page (a lookup outside the product's docs, though the product links it); without that one event it would be **moderate** (the left-behind file). The rule rests on little; replace with the colleague's own rating when there is one.

### Events Werkstatt itself adds (listed apart, with source)

- **Two GitHub tokens to make in a browser** as the bot: the administrative classic `repo` token (`init --help`) and the machine's fine-grained token, where "All repositories" must be chosen by hand because "the form takes no parameter for it" (setup.md; `create --help`). Each pre-filled and checked; still a browser round trip each.
- **A Claude token in a file** (`[claude-token]`): how to make it (`claude setup-token`) is in setup.md, and in init's output only when Claude Code is missing (`bin/werkstatt` 955-959) — this profile has Claude Code, so it is a lookup in the docs and a path to carry.
- **gh ≥ 2.97 from GitHub's packages**: init links an outside page (`GH_INSTALL`, `bin/werkstatt` 833).
- **Werkstatt's own install** is in neither `--help` nor setup.md (README only).
- **The token ends after 30 days**; pushes then fail, nothing warns before (README Limits states this; `werkstatt tokens` checks). Not hidden.
- **The comment limit on the fork lapses after six months**; the end date is printed at `create` and by `werkstatt-done`, nothing reminds later; not in README Limits (`bin/werkstatt` 1642-1653; setup.md "limit").
- **After `destroy`, the forks, the parameter file and the token on GitHub stay**: said in setup.md, not in `tokens --help`, and no command removes them.
- **Instructions and plugins the colleague did not ask for** are placed in every session (Werkstatt's lines, the kaizen standing instructions with their numbering and debrief rules) and bring terms the profile does not know ("principal", "bot's fork", "working tracker", "foreign commit"); removed with the machine (Inv. H).
- **Misleading texts** (findings against the text, not load): `create --help` "`--image` the guest (ubuntu:24.04)" reads as a default, devvm's default is Debian 13 (Inv. "Differences" 2); setup.md and `init --help` say there is no `stable` release yet, while `upstream/stable` and tags v0.0.1, v0.0.2 exist; `werkstatt --help` says "Five questions ask [y/N]", the code has six (Inv. "Differences" 1).
- **x86-64 only**, implicit (Inv. "Variants"); not in README Limits. Not an event for this profile's workstation, a trap for an ARM one.

---

## Indicator table per way (on paper; extraneous in brackets; never summed)

| Indicator | A unprotected | B dev container | C libvirt by hand | D devvm + GitHub by hand | With Werkstatt |
|---|---|---|---|---|---|
| Decision without a default | 2 (2) | 4 (3) + D | 7 (6) + D | 6 (4) | 1 (0) |
| Concept the step needs | 1 (1) | 4 (4) + D | 4 (4) + D | 5 (5) | 1 (1) |
| Lookup | 5 (4), 1 outside | 7 (5), 3 outside + D | 8 (7), 6 outside + D | 9 (8), 3 outside | 4 (2), 1 outside (linked) |
| Value to carry | 0 | 1 (1) + D | 3 (2) + D | 3 (3) | 1 (1) |
| Hidden dependency | 2 (2) | 2 (2) + D | 2 (2) + D | 3 (3) | 0 |
| Feedback missing or misleading | 2 (2) | 2 (2) + D | 1 (1) + D | 4 (4) | 0 |
| Recovery | 0-1 | 0 + D | 1 (1) + D | 2 (2), fix found | 0 |
| Irreversible step | 0 | 0 | 1 (0) | 0 extraneous | 0 extraneous |
| Something of others in reach | own login reaches all their repos (noted) | via forwarded login (noted) | no | no | no |
| Goal undone | warned → decision | 2 (2), unwarned | 0 | 0 silent | 0 |
| Left behind | 0 | 1 (1) | 0 | 1 (1) | 1 (1) |
| End reached? | **no** (pushes as themselves) | yes, with D | yes, with D | yes | yes |
| Soft scale | heavy | heavy | heavy | heavy | heavy by one linked page; else moderate |

"+ D": B and C also need all of D's GitHub part (D6-D17), counted once in D.

## The questions the task poses, and who settles them

| The colleague's question | A unprotected | B dev container | C VM by hand | D VM tool + GitHub by hand | With Werkstatt (source; variants) | Indicator |
|---|---|---|---|---|---|---|
| Where does the agent run, apart from my own computer? | Nowhere: on my workstation as me | A container I build (Docker, VS Code) | A VM I build (packages, URI, network, image) | A VM the tool builds (one command) | A VM made for me: `[machine]` runs devvm create `--agent` (`create --help`; libvirt default, Podman/Docker by option, Inv. B: backend) | decisions, concepts, lookups |
| Which system runs in it, and with which tools? | — | I pick a base image and a "feature" | I pick an image variant, size, memory, CPUs; install git, Claude Code, gh myself | Tool's default image; Claude Code by `setup-dev`; gh by hand (Debian's too old) | Debian 13 by default (devvm), the enrolment installs a listed set incl. gh, Claude Code (Inv. G: pinned installs; Debian/Ubuntu/Rocky, x86-64 only) | decisions, lookups, recovery |
| How do I get into it? | — | VS Code reconnects | Find the address and user, ssh | `devvm ssh` | Printed at the end: `devvm -n NAME ssh`, then `werkstatt-claude` (Inv. B: completion check) | values to carry |
| How does the agent get my repository? | It is my checkout | Bind mount of my checkout (writes reach my files and `.git/`), or a volume clone | I clone it in the VM | Tool clones it (`--from`) | Clones the bot's fork with `origin` = fork, `upstream` = mine (Inv. G: remotes) | hidden dependency, goal undone (B) |
| How does the agent get onto GitHub? | With my own login | My login is forwarded by default; the bot's token by hand | By hand (as D) | Bot account, fork, collaborator, limit, fine-grained token with ~25 settings, gh login in the VM, all by hand | Asked step by step, each pre-filled and checked: fork, invite, accept, limit, token link with permissions filled in, permission warning, token sent on stdin (Inv. B; one manual choice: "All repositories") | decisions, concepts, lookups, values, recoveries |
| As whom does it push, and under whose name are its commits? | As me | As me (forwarded) unless I stop it | As the bot, if I set it up | As the bot, but commits carry my name after `setup-dev` unless I change git's identity | As the bot, its own name and signing key (Inv. G: bot identity) | hidden dependency, feedback |
| What of mine can it reach? | Most of my files; my login (sandbox: "not a security boundary") | My checkout (bind mount), my login (forwarding), the container's contents | Nothing, unless I share | Nothing of the workstation (devvm README) | Nothing of the workstation; tokens never in arguments; a checkout's own settings, hooks and MCP servers do not load (Inv. B, H); every repository of the **bot** (Limits) | goal undone, something of others in reach |
| Can it push to my repository itself, or to others'? | Yes, to all I can write | Yes, via my forwarded login | Depends on the token I make | Depends on my token choices; the runbook's check shows it | Checked: `werkstatt-done` dry-run push to upstream must fail, to the fork must pass (Inv. G: completion check; "not checked" when the bot owns upstream) | feedback, goal undone |
| Can strangers steer it through comments on its repository? | — | — | — | Only if I set the interaction limit, and renew it | `[limit]` collaborators only, 6 months, end date printed; nothing reminds when it lapses (Inv. B) | concept, left behind |
| How do I see and take its work? | My own branches | As A or D | As D | I open a pull request from the bot's fork and merge (the bot's fine-grained token cannot open one on my repository) | The session hands over in an issue assigned to me on the fork, with the compare link and copyable title and text; I open and merge (`instructions.d/10-werkstatt.md`) | decision, concept |
| How do I know the setup is right? | Probe commands in the docs | — | — | Runbook's blast-radius check | `werkstatt-done` lines and summary (Inv. G); every line is the machine's own word (Limits) | feedback |
| What happens when a token runs out? | — | — | — | Pushes fail; nothing tells | `werkstatt tokens` lists and replaces; pushes fail after 30 days, nothing warns before (Limits) | feedback |
| What do I remove afterwards? | Settings I added | Container, volume, image, `.devcontainer/` in my repo | VM and disk (virsh) | `devvm destroy`, token, fork | `werkstatt tokens` → `d` deletes the machine; token on GitHub, forks and the parameter file by hand (setup.md, not `tokens --help`) | left behind, lookup |

## Terms in the texts that the profile does not know and no step needs

Werkstatt's help and setup.md: "principal", "enrol/enrolment", "Disponent", "candidate", "barrier/safeguard", "working tracker", "the record". Claude Code's sandbox pages: "Seatbelt", "domain fronting". devvm README: "pool directory", "site.env".

## Limits of this count

- On paper only; no step was run. devvm's help was not run (README only), so `devvm setup`'s defaults and devvm's prerequisite messages are unverified.
- Werkstatt's install section (README) was not read; W0 is counted as a lookup in the product's docs without its content.
- An agent under-counts lookups and concepts; the profile's pretence is weak. Single counts may differ by a factor of three between testers (load-indicators.md); the levels and kinds of event carry.

## The session's check of the defaults and added events (step 7), 2026-12-23

Checked by the session (Claude Opus 5.5) against the code at 8fb97b9:

- **Claude token:** corrected. `create` itself explains it at the question: "[claude-token] The machine's Claude Code logs in with a Claude token. To make one, run claude setup-token on any machine with Claude Code ..." (`bin/werkstatt:1384-1387`). Not only in setup.md. The event stays (a token to make), the lookup goes.
- **"No stable release yet":** confirmed as a stale text. `init --help` (line 14 of its output) and `docs/setup.md:13` say there is no `stable` until the first release; `upstream/stable` and the tags v0.0.1, v0.0.2 exist. A question about the product's help, for the hand-over.
- **Comment limit six months:** confirmed (`bin/werkstatt:1642`, `:1653`). Nothing reminds when it lapses: a question about the product.
- **Pull request handed over in an issue with the compare link:** confirmed as an instruction line, a safeguard, not code (`enrolment/instructions.d/10-werkstatt.md:18`).
- **werkstatt-done checks a push to upstream fails and to the fork passes:** confirmed in the inventory (G, `werkstatt-done --help`, tests `test_done.py`).
- **devvm alone sets the person's name as the commit author (way D):** not verified; it rests on devvm's README only (devvm is not installed here, and its code was not read). Do not use in the text as a fact about devvm.
- **Deleting a machine leaves the forks, the params file and the token on GitHub:** confirmed as said by `docs/setup.md`; `werkstatt tokens --help` does not say it. Question about the product.
