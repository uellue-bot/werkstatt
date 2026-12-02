# Part 1: Layers and boundaries (sheet, private)

> **Record, not the current design (note of 2026-12-02).** This sheet is kept as it was written, to show how the part was worked out. The design as it stands is `stepback/whole.md`; `stepback/changes-to-sheets.md` lists what no longer holds here.

Second version, 2026-12-01, by the agent. The first version was checked the same day by an agent that did not write it (`part-1-check.md`); this version takes in that check and the principal's answers of round 31. Sources: `01-index.md` (Part 1), `../fmea-collection.md` (rounds 15 to 31), devvm's README and script at `2649ab5`. A proposal: only what is marked "decided" is agreed. Not reviewed by a person; the second version was not checked again. Setting names of Claude Code are as the practice lists give them and are not checked against the installed version.

## For people: the proposal in short

**What the part answers:** what runs where, and what may never cross from one place to another.

- **Four layers.** Your workstation holds your keys and runs devvm. A machine per piece of work is the box in which an agent has root: a VM, or a dev container where hardware is needed (thinner wall). Inside it, Claude gets its own home folder with its settings. The checkout is what Claude works on.
- **Nothing is shared between an agent's machine and the workstation,** except data you name, read-only, and files you copy out on demand. Work goes from the VM straight to the bot's fork and comes back to the workstation only through what you merged.
- **This part does not stop one turned VM from reaching the others, and a rebuild alone does not get you back.** All VMs share one token, the bot's forks, the trackers and the portfolio's text. That needs Part 2 (a token per VM) and Part 4 (a look before work continues from a branch). The check was clear on this, and the first version read as if it were settled.
- **The safe way is not yet the smooth one.** Today devvm shares the checkout by default, `devvm ssh` lands in the checkout and suggests plain `claude`, mounts are writable unless you type `readonly`, there is no command to copy a file out, and `devvm reset` and `devvm test` wipe a VM without asking. Ten changes to devvm turn that round (section 3); without them the shared folder comes back.
- **Inside the machine everything is a safeguard while the agent has root.** Two ideas of yours soften that: a sandbox around commands that stays on and is left on request, and root that you grant and take away from the workstation. With root off, Claude's settings are a real barrier inside the machine; after a grant, the machine counts as the agent's until it is re-created.

**Decided by you in round 31:** settings that run or allow come from Werkstatt, the portfolio is information only (94); a VM that develops a plugin loads it from its checkout, as a named exception (95); private notes leave the repository tree (96); the sandbox may be left when root is needed, with a check on its state (93).

**Needed from you:**

- **97** How do private notes get out of a VM once they are outside the checkout: the host pulls them from the VM (as since today), or a private repository of the bot that every VM can write to? Each has a weak side (section 6).
- **98** May the list of devvm changes (section 3) go to devvm's working tracker as issues, after you have looked at it?

## For agents

### 1. The layers

| Layer | What it is | Who has root | Holds |
|---|---|---|---|
| L0 | The principal's workstation or server: runs devvm, libvirt, Docker | the principal | the principal's keys, mail, password manager; devvm's pool and site settings |
| L1 | A machine per piece of work: a devvm VM; or a dev container on L0 where a device is needed | the agent (decided, round 26) | a clone of the repository, a token and key (Part 2), tools, build output |
| L2 | Claude's home in the machine: a folder owned by root with settings, instruction text, allowed plugins | root places it; the agent could change it, having root | what Claude loads as configuration |
| L3 | The checkout, added with `--add-dir` | the machine's user | code and text. Not loaded as Claude's configuration, but the agent runs what is in it: tests, check scripts, git hooks (rows 2, 17, 51) |

A dev container as L1 shares L0's kernel; with a device passed in and root inside, its wall is thinner than a VM's, and membership in L0's `docker` group is root on L0 (devvm README). It is for work that needs the hardware.

Decided: the Matryoshka (round 15); Claude's home apart from the checkout (round 16); no shared `.claude`, socket folder, repository or worktree (round 15); root in the VM (round 26); no host folder, as a trial (round 26); devvm general, Werkstatt specific (round 27); terminal and GitHub as the ways in (round 18); no `ssh -A` (round 15); rounds 31's four points above.

### 2. What may cross, and what makes it so

"Barrier" is used only where the machine's agent cannot change the limit. "Today" says what devvm at `2649ab5` does.

| From → to | Allowed | What makes it so | Today |
|---|---|---|---|
| L0 → L1 | SSH with the verified host key; enrolment; named data folders, read-only | barrier: L0 decides | host key verified (yes); mounts are writable unless `readonly` is written (change D5) |
| L1 → L0, files | nothing by itself; L0 copies single files out, or mounts an output folder read-only and `noexec` | barrier, if no checkout is ever mounted or fetched onto L0 | checkout shared read-write by default (D1); `devvm fetch` puts VM branches into a host repository (D3) |
| L1 → L0, terminal | text on the principal's screen | safeguard at best: escape sequences, clipboard, a faked prompt (row 52) | nothing set |
| L1 → L0, SSH | no forwarded agent, X11 or local command | barrier once devvm sets the options itself (D4) | a habit: devvm sets three options and inherits `~/.ssh/config`; `devvm ssh -A` passes through |
| L0 reads a VM's definition | `.devvm/` only from a remote on a list in the site settings, at a commit on its main branch | barrier once devvm enforces it (D2) | `config.env` and `commands.sh` are sourced from whatever checkout `devvm` is called in |
| L1 → GitHub | push to the bot's forks | the token's scope (Part 2) | one token for all VMs |
| GitHub → L0 | pull from upstream after the principal's merge | the merge (Part 4) | as proposed, where the principal does not check out bot branches |
| L1 ↔ L1 | nothing direct | **none**: shared token, forks, trackers, portfolio text | VMs sit on one NAT network; reachability between them not checked |
| session ↔ session in one machine | nothing; messaging refused, its tools denied | safeguards; all sessions of a machine have the same rights, so there is little to gain | not set in this VM |
| L3 → L2 | text read as material; instruction text the home folder names | safeguards (root). Tried on 2026-11-30, one `claude -p` run each: a project hook and a project MCP server did not load from an added checkout; a project skill did, and did not with `strictPluginOnlyCustomization` as a managed setting | not tried: commands, agents, permissions, helper commands. An added checkout still supplies `enabledPlugins` and `extraKnownMarketplaces` (documentation), so it can name plugins |

### 3. Changes to devvm (working tracker `uellue-bot/devvm`)

Each makes the safe way the default or the unsafe way a deliberate step. Line numbers are of the script at `2649ab5`.

- **D1 No shared checkout for agent machines by default.** `DEVVM_SHARE_WORKSPACE=1` is the default (`defaults.env` line 44), and a project's `config.env` can override the site's settings. Wanted: a site can set and lock it, as it can lock the size limits today.
- **D2 The definition comes from a trusted remote.** `devvm create` takes a remote and a commit; devvm keeps its own clone in the pool and sources `.devvm/` only from a remote listed in the site settings and a commit on its main branch (lines 215 to 218 and 301 to 304 source whatever is there today). The branch the VM works on is a second, separate argument and is only ever cloned inside the VM. Without this split, the rebuild command after an incident names the bot's fork, where the unfinished work lies, and the fork's `.devvm/` runs on the workstation (check, A1).
- **D3 No VM branches on the workstation for agent machines.** With D2 there is no host checkout; `devvm push` and `devvm fetch` (line 1395) stay for other uses. Open for devvm's design: how commands find the project and VM without a current directory in a checkout (`-n` exists).
- **D4 SSH options set by devvm:** no agent forwarding, no X11, no local command, regardless of `~/.ssh/config` (line 296 sets three other options; lines 475 to 482 pass the user's options through). Forwarding then needs a named override.
- **D5 Mounts read-only unless written otherwise,** at least where a site says so.
- **D6 A command to copy a file in or out** (a wrapper around `scp` with the verified host key). Today there is none, and mounts are fixed at creation; this is the step where the shared folder would come back first.
- **D7 `reset` and `test` do not destroy work unasked.** `reset` has no confirmation and `test` resets by default (lines 1089 to 1104, 1427). Without a shared folder that deletes everything not pushed, the Claude installation and the enrolment. Wanted: `test` runs in a separate throwaway VM that fetches the branch itself; `reset` says what is unpushed and asks.
- **D8 What devvm puts into an agent machine.** It copies the principal's git name and e-mail at create (lines 733 to 743) and, on request, one Claude token of the principal's account for every VM. Wanted: neither by default for agent machines; identity and tokens come from enrolment (Part 2). A new SSH host key on re-creation (line 1165 keeps the old one).
- **D9 Enrolment and words.** `setup-dev` pulls in what the site names (a repository and a tag) and runs its enrolment step in the machine; the messages devvm prints name the starter command, not plain `claude` in the checkout (lines 731, 824, 1460); the README says what a shared checkout does not protect (issue 1).

- **D10 Root on request** (the principal, round 33: "make it easy for a user to give Claude sudo and take it away again"). Today the VM user has `sudo` without a password from the start (`cloud-init/user-data.tmpl`, lines 17 to 19, by the check). Wanted: an agent machine starts without it, and one command on L0 grants it and takes it away, with a time limit. It fits the requirement that all access flows from what the principal unlocks, for a window of time (requirements 2.11). What it changes: while root is off, the root-owned settings of L2 are a barrier inside the machine, not only a safeguard. What it cannot do: take root back with certainty. An agent that had root once can have kept a way to it, so after a grant the machine counts as the agent's until it is re-created, as far as a turned agent goes; against slips and against foreign code run in tests it keeps its full value. devvm then needs a way to administer the machine that does not go through the VM user.

### 4. What Werkstatt provides (`uellue/werkstatt`; the bot cannot push there, not re-checked today)

- **One enrolment step** that sets up Claude's home in a VM or a dev container alike: the folder owned by root, the settings, the instruction text, the allowed plugins, a starter command that runs `claude` from there with the checkout added. Container definitions stay with each project and, like `.devvm/`, are code that runs when the machine is built: taken from a merged commit.
- **The settings** (all safeguards): `crossSessionInbound: refuse`; deny rules for `SendMessage` and `ListAgents` after checking that subagents still work (A3A6); `disableClaudeAiConnectors`; no stored allow rules; `strictPluginOnlyCustomization`, `disableSkillShellExecution` and a list of known marketplaces where no plugin is developed; the permission mode stated (the principal uses auto mode).
- **The sandbox around commands,** on by default: ordinary commands, where foreign code runs (tests, builds, package installs), cannot read the token or reach the messaging socket; a command that needs root or Docker is run outside it on request, and a hook logs each such command (principal's idea, round 31). To try before relying on it: whether `sudo` works inside at all, and how often a normal day leaves the sandbox; if leaving becomes the habit, it covers little.
- **A check at session start** that the settings are as the template says (the "wrong state" check of round 31; ties to Part 6).
- **Terminal habits:** clipboard writes from programs in a session off on the workstation's side (tmux `set-clipboard external`); no remote editor for now.

### 5. The risks of this part

| Risk | With sections 3 and 4 in place | What remains |
|---|---|---|
| F22, F23, COL:r27-devvm-source: something written in the VM runs or is read on L0 (RPN 160) | no shared checkout (D1), no VM branches on L0 (D3), `.devvm/` only from a trusted remote (D2): barriers once built | the principal checking out a bot branch on L0 by hand; a data folder passed writable; a Claude session on L0 reading notes pulled from a VM |
| F7: the agent switches off its own safeguards (196) | unchanged, accepted with root | bounded by what the machine holds (Part 2) and what is seen from outside (Part 5) |
| F10, F11: data leaves through an allowed host or a public fork (224, 144) | not addressed: the machine's network stays open | bounded by what the machine can read |
| F52: a turned VM answers through the terminal (160) | no remote editor; clipboard writes off | escape sequences beyond the clipboard, a faked local prompt, pasting VM output into a host shell: not researched |
| F27: an unattended run executes what a push added (144) | runs start from Claude's home: project hooks and MCP servers did not load in the probe | skills, commands, agents, plugin names from the checkout unless the settings above hold; the published settings for unattended runs (CA8) |
| F6: one VM changes what reaches all VMs through the bot-owned portfolio (96) | what runs or allows comes from Werkstatt at a tag (decided, round 31) | half the risk stays: the portfolio's text still reaches every VM, as do the trackers |
| F25: a forwarded SSH agent (81) | D4 | a habit until D4 exists |
| F28: the messaging socket (80) | refused and denied (safeguards); the sandbox keeps commands from the socket | messages from a session's own children; detecting an inbound message (A3A5) |
| F24: private files in a Git tree are pushed (72) | notes outside the checkout (decided, round 31) | their way out (question 97); the list of private words (Part 6) |
| Rows 2, 17, 51: code from the checkout that the agent runs | the command sandbox, while a command stays inside it | everything run outside it; Part 4 for how such code arrives |
| **Not met by this part: "nothing cascades"** | | one turned VM writes to every branch of the bot's forks, to the trackers and the portfolio; a rebuilt VM fetches its work from there (check, A8 to A10). Parts 2 and 4 |

### 6. The principal's steps, with their real cost

| Step | Today (shared checkout) | With the proposal | Cost against today |
|---|---|---|---|
| Start work | worktree, `devvm create`, `setup-dev`, `devvm ssh`, `claude`, log in | `devvm create <trusted remote> <commit> [work branch]`, `setup-dev` (runs enrolment), `devvm ssh`, starter command | one command fewer on L0; enrolment is new (Part 2 sizes it) |
| Daily work | `devvm ssh`, `claude` | `devvm ssh`, starter command | same, once devvm's messages name it |
| See what the agent did | the shared folder, or GitHub | GitHub | same for review on GitHub; gone: a glance into the folder |
| Try a branch quickly | from the shared folder | `devvm test` in a throwaway VM (D7), after a list of sensitive changes | slower by a VM start; the list is for attention, not a clearance: the test runs every file |
| Try a branch on host hardware | on the host | a dev container without agent or token, on a branch after a look (option, round 31) | open; the hardest step to keep smooth |
| Data into a machine | a mount | a mount, read-only (D5) | same; fixed at creation as today |
| A file out of a machine | it is in the shared folder | `devvm cp` (D6), or a read-only `noexec` mount of an output folder | one command more |
| Rebuild | `reset` or re-create; the folder keeps the work | re-create from the trusted remote, enrol again | minutes plus enrolment; loses shell history, tools installed by hand and anything not pushed. Needs "push before you stop", and D7 so that an old habit does not wipe a VM |
| Move today's VMs over | | most agent VMs share a checkout today (round 30); mounts cannot be changed after creation, so each is re-created after its work is pushed | once per VM |

Private notes (question 97): pulled by L0 from the VM, they are data on L0 and must not be read by an agent there unreviewed (row 23); pushed to a private repository of the bot, every VM can write them. Neither is a barrier; the first keeps them off GitHub.

### 7. Not covered in this sheet

Remote Control, Channels and cloud sessions as ways into a machine (rows 8, 21; architecture, section 4); limits on a machine's network; `srt` around the whole of Claude Code (FO3) and Claude without root in an outer layer (FO5); separating sessions by OS user inside one machine (A3Q2: not proposed); practices B:I1, B2:W6 (in D4), B:A5, A3A2, and convention 5 (timers) beyond row 27.

To check before a template is written: every Claude Code setting name, with the `claude-code-guide` agent (project rule); FT1 (what devvm, dev containers and remote editors mount by default); FT2 (the `refuse` test, run by the principal); the bot's rights on `uellue/werkstatt`; read-only enforcement of mounts and reachability between VMs on a real host.

### 8. Independent check

`part-1-check.md` (2026-12-01), on the first version. Its verdict: the direction holds, and devvm supports most of it; as written, three limits called barriers were a habit (F25), a plan of another part (F22, through the unbound remote) or half the risk (F6), and the steps table left out the costs that decide whether the shared folder returns. Six of its citations of devvm's script were looked up by the writing session and match (lines 296, 475 to 482, 733 to 743, 1089 to 1104, 1165; `defaults.env` 44). This version takes in its findings A1 to A3, A8 to A14, B3 to B8, B13, C1, C2, C5, C7 to C9, D1, E2 to E5; A5, A17 and A19 are named as remaining in sections 5 and 6. Not taken up here: its other findings, which are in the report.
