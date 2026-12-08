# Seven issues for devvm's working tracker (posted 2026-12-01)

Drafted 2026-12-01 for `uellue-bot/devvm`, after the principal's yes to item 98 ("yes sounds good!"), and posted the same day on the principal's word ("Just push the issues, I can comment there!") as issues 2 to 8 there: A is 2, B is 3, C is 4, D is 5, E is 6, F is 7, G is 8. In the posted texts the common line for agents is included and "issue B", "issue C" and "issue 1" read "#3", "#4" and "#1". They carry the ten changes D1 to D10 of the private design sheet for layers and boundaries. Line numbers are of the script `devvm` at `2649ab5`. Each issue below starts at its title; all are written by an agent and not reviewed by a person. Related: issue 1 (what a shared checkout does not protect).

Common first line for every issue's part for agents: "Written by an agent (Claude) for the maintainer, from the README and the script at `2649ab5`; nothing was tried on a VM; not reviewed by a person."

---

## A. Agent machines without a shared checkout: a site setting a project cannot override, and mounts read-only unless stated

**For people.** A VM in which a coding agent works should share no writable folder with the host (issue 1 says why). Today the safe choice is the one that needs typing: `DEVVM_SHARE_WORKSPACE=1` is the default, a project's `config.env` can override whatever the site sets, and a mount is writable unless `readonly` is written. Proposal:

- A site can fix `DEVVM_SHARE_WORKSPACE=0` so that a project's `config.env` cannot change it, in the way `DEVVM_MAX_*` are the site's alone today.
- A site can make `readonly` the default for `DEVVM_MOUNTS`, with `readwrite` as the word to type for an exception.
- `create` prints which folders it shares and whether each is writable, as it prints the VM's size.

**For agents.** `defaults.env` line 44 sets the default. The order of settings is in the README, "Configuration"; the site's limits are re-applied after the project's file (script lines 213 to 219), which is the mechanism to extend. Mounts: README, "Shared folders". Acceptance: with the site setting in place, a project `config.env` that sets `DEVVM_SHARE_WORKSPACE=1` or a writable mount does not get one, and `create` says why.

---

## B. Create a VM from a Git remote: the VM's definition from a trusted remote, the work branch separately

**For people.** Today `devvm` acts on the checkout it is called in and loads that checkout's `.devvm/config.env` and `commands.sh` as shell code on the host. For a VM that shares nothing, no host checkout is needed at all. Proposal: `devvm create` can take a Git remote and a commit or tag. devvm keeps its own clone of it in the pool directory and reads `.devvm/` only from there. Two points decide whether this is safe:

- **The definition comes only from a remote the site lists as trusted** (for example the maintainer's own repository), at a commit on its main branch. devvm refuses to load `.devvm/` from anything else.
- **The branch the VM is to work on is a second, separate argument** and is only ever cloned inside the VM. Otherwise the natural command for continuing unfinished work names the fork where that work lies, and that fork's `.devvm/` files run on the host.

With this, `push` and `fetch` between host and VM are not needed for such a VM: it clones, and pushes to its own remote, by itself.

**For agents.** `config.env` is sourced at script lines 215 to 218 and `commands.sh` at 301 to 304, before the command is dispatched. To design: how commands find their project and VM without a current directory in a checkout (`-n` and `DEVVM_VM_NAME` exist); where the list of trusted remotes lives (`site.env`); what `devvm update`-like command moves the pool's clone to a newer commit, and that it only fast-forwards on the trusted remote's main branch. Acceptance: a `.devvm/commands.sh` that exists only on an untrusted remote or branch is never sourced, whatever arguments `create` gets.

---

## C. SSH options that devvm sets itself: no agent forwarding, no X11, no local commands

**For people.** The README argues against `ssh -A` into a VM. But devvm sets only three SSH options and takes everything else from the user's `~/.ssh/config`; a `ForwardAgent yes` there, set for convenience elsewhere, reaches every VM, also during `devvm push` and `devvm fetch`. Proposal: devvm passes `ForwardAgent=no`, `ForwardX11=no` and `PermitLocalCommand=no` on every connection it makes. Forwarding an agent then takes a named setting or flag of devvm, so that it is a decision.

**For agents.** `SSH_OPTS` is built at script line 296; `cmd_ssh` passes the user's own options through (lines 475 to 482), so `devvm ssh -A` works today. Acceptance: with `ForwardAgent yes` for all hosts in `~/.ssh/config`, `devvm ssh 'echo $SSH_AUTH_SOCK'` prints nothing; a test in `tests/unit/` for the options.

---

## D. A command to copy files into and out of a VM

**For people.** Without a shared folder there is no quick way to get one file out of a VM or into it; mounts are fixed when the VM is created. This is the step at which a shared folder would come back first. Proposal: `devvm cp` in the manner of `scp` (`devvm cp vm:path local` and `devvm cp local vm:path`), using the VM's verified host key and the options of issue C. In the README, next to it: how to mount an output folder of the VM on the host for reading (`sshfs` with `ro,noexec`), and not to mount a checkout that way.

**For agents.** `vm_ssh` and the host key handling exist; `scp` takes the same `-o` options. Acceptance: copy in both directions for a file and a folder; refuses when the VM is off; a unit test for the argument parsing.

---

## E. `reset` and `test` do not destroy work unasked

**For people.** `devvm reset` reverts a VM without asking, and `devvm test` resets to the clean snapshot by default. With a shared checkout that was harmless, since the work lay on the host. In a VM that shares nothing it deletes every commit not pushed, the tools installed since, and the Claude Code setup. Proposal:

- `reset` looks into the VM first and, if a checkout there has uncommitted changes or commits that are on no remote, says so and asks; `-y` for scripts.
- `test` can run in a separate, throwaway VM of the project that fetches the branch to test by itself, so that the VM someone works in is never reset by a test run. Before the run it lists the changed files that are run or loaded on a machine (`.devvm/`, CI, hooks, build files), for the user's attention; the list is no clearance, since a test run executes every file.

**For agents.** `cmd_reset` is at script lines 1089 to 1104; `test` resets at line 1427. To design: the name of the test VM (`<vm>-test`), from which remote it fetches, and how a device or data folder of the host is passed to it for tests that need one. Acceptance: `reset` on a VM with an unpushed commit asks; `test` with the new option leaves the working VM untouched.

---

## F. What devvm puts into an agent machine: git identity, Claude token, host key; and a hook for a site's own enrolment

**For people.** For a VM in which an agent works under its own account, three things devvm does today put the user's identity into it, and one thing is missing:

- At `create`, devvm copies the host user's git name and e-mail into the VM. An agent's commits then carry the user's name unless someone replaces it.
- With `DEVVM_CLAUDE_TOKEN_FILE`, `setup-dev` places the same token of the user's Claude account in every VM and exports it to every process of the VM user.
- A VM re-created under the same name keeps its SSH host key. For a VM that is re-created because it is no longer trusted, the old key should not carry over.
- Missing: a way for a site to run its own enrolment (its settings for Claude Code, its tools, the agent's account) without devvm knowing about any of it.

Proposal: a site setting for "agent machines" that leaves the git identity unset, places no token by default, and makes a new host key on re-creation; and `setup-dev` runs an enrolment step that the site names (a repository on the list of trusted remotes of issue B, at a tag, and a script in it). The lines devvm prints after `create` and `setup-dev` then name what the enrolment installed as the way to start Claude Code, instead of `claude` in the checkout.

**For agents.** Git identity: script lines 731 to 743. Token: README, "Development with Claude Code". Host key kept: line 1165. Messages: lines 731, 824, 1460. `guest/setup-dev.sh` is what would call the site's step. Acceptance: with the site setting, `git config --global user.name` in a new VM is empty before enrolment; the enrolment script's exit status is `setup-dev`'s.

---

## G. Root on request: a VM whose user has no `sudo` until the host grants it

**For people.** The VM user has `sudo` without a password from the first boot. That is what makes a VM useful (debugger, `perf`, Docker, system packages), and it also means nothing inside the VM is out of reach for a process that runs as that user, including settings meant to guide an agent. Proposal: a site setting with which a VM starts without `sudo` for its user, and two commands on the host, `devvm sudo on [--for 2h]` and `devvm sudo off`. While it is off, files owned by root in the VM stay as they were placed. Stated limit, for the README: taking `sudo` away again is certain only for a user that did not use it to keep a way back; a VM that had root in doubtful hands is re-created, not cleaned.

**For agents.** `sudo` for the VM user comes from `cloud-init/user-data.tmpl`, lines 17 to 19. To design: how devvm administers the VM once its user has no `sudo` (a second key for root, used only by devvm, in the pool directory); whether membership in the `docker` group follows the same switch, since it is root in effect; what `provision.sh`, which runs as the VM user with `sudo`, does in such a VM. Acceptance: after `devvm sudo off`, `sudo -n true` fails in the VM and `devvm status` shows the state; after `on --for 1m` it works and stops working a minute later.
