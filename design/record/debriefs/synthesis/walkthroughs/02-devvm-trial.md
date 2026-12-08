# Trial of devvm at 2649ab5 inside a devvm VM (2026-12-01)

Status: complete. Written by an agent (Claude) on the principal's machine while the principal was asleep; not reviewed by a person.

## For people

**What ran for real:** install, `setup`, A to D in full on nested VMs (create, ssh, setup-dev up to the Claude login, snapshots, save/start, stop/start, reset, push/fetch, test, two rebuilds, devvm's lint, unit and e2e tests). **On paper:** the Claude login and after, D4 with `ForwardAgent yes`, a devvm VM of devvm. Two fixes on this machine were needed first: libvirt's network moved off [network range], and an ssh-agent for the trial key.

**One full rebuild: about 2 minutes unattended (122 s measured)** as rotation with overlap (fetch 0.2, create 66, push 0.7, setup-dev 48, snapshot 7, destroy 0.4); the plain variant (destroy, create, setup-dev, snapshot under the same name) took 144 s. Plus the Claude login, which needs a person (not measured). Creates varied 66 to 121 s with the Debian mirror.

| Step | Seconds | |
|---|---|---|
| image download, once per release | ~5 | unattended |
| create, image cached | 66 to 121 | unattended |
| setup-dev, no token | 48 to 53 | unattended |
| snapshot | 7 to 13 | unattended |
| save / start after save | 5 / 5 | |
| stop / start after stop | 6 / 16 | |
| reset / test (with reset) | 6 / 6.5 | asks nothing |
| push / fetch | 0.6 / 0.2 | |
| lint+unit / e2e | 15 / 268 | unattended |

**Five things a user would trip over:**
- **1** On a host that is itself a devvm VM, `create` fails with `network 'default' is not active`; devvm hides the real cause (subnet already in use) (T-2).
- **2** A key named in `DEVVM_SSH_PUBKEY_FILE` but not in `~/.ssh` or an agent fails after the VM is made, with a wrong hint about a passphrase (T-3).
- **3** A failed `create` leaves a disk that blocks the next `create`, while `destroy` says there is no VM (T-5); a pool under the home folder is unreachable for QEMU (T-4).
- **4** `reset` and `test` drop unfetched commits in a VM without a shared checkout, without a word (T-6, D7).
- **5** The host's git identity goes into every VM at `create`, the global one when the repository has none (T-7, D8).

D1 to D10: none met; D8 partly (no token by default). Details in E.

## For agents

### Environment and versions

- Host of the trial ("L1"): itself a devvm VM, Debian 13, kernel 6.12.116+deb13-cloud-amd64, 8 vCPUs, 15 GB RAM, 72 GB free on `/`, `/dev/kvm` with nested virtualisation on (`kvm_intel nested=1`). `/tmp` is a tmpfs of 7.9 GB (`df /tmp`), so the pool is on `/home`.
- L1's own network: `enp1s0` [address], the same subnet as libvirt's `default` network.
- devvm: `git clone https://github.com/modama-rdm/devvm ~/.local/share/devvm`, branch `main` at `2649ab5` (`devvm version`: `devvm 2649ab5`; `git describe --always`: `2649ab5`). HEAD of `origin/main` was `2649ab5` at clone time, so `install.sh`'s `git pull --ff-only` left it there.
- Installed for the trial: libvirt 11.3.0 (`libvirt-daemon-system 11.3.0-3+deb13u3`), QEMU 10.0.13, virt-install 5.0.0, virtiofsd 1.13.2, shellcheck 0.10.0; already present: qemu-utils, python3-yaml 6.0.2, git 2.47.3, OpenSSH 10.0p2.
- Nested VMs ("L2"): Debian 13 genericcloud image `20261026-2643` (pinned in `defaults.env`), 4 vCPUs, 4096 MB, 20 GB, set in `~/.config/devvm/site.env` with matching `DEVVM_MAX_*`.
- Trial folder: `/home/dev/devvm-trial` (pool `/home/dev/devvm-trial/pool`, project `/home/dev/devvm-trial/proj`, logs `*.log` there).
- How devvm was called: through `/home/dev/devvm-trial/dv`, which runs `sg libvirt -c 'devvm …'` with `GIT_CONFIG_GLOBAL=/home/dev/devvm-trial/gitconfig-trial` (name `Trial`, e-mail `trial@example.invalid`), with `CLAUDE_CODE_OAUTH_TOKEN`, `GH_TOKEN`, `GITHUB_TOKEN`, `DEVVM_CLAUDE_TOKEN_FILE` unset and `SSH_AUTH_SOCK` pointing at a trial ssh-agent that holds only the trial key `/home/dev/devvm-trial/id_trial` (reason: T-3). `sg` worked; `sudo` was not needed.

### What was changed on this machine

| Change | Command | Undo |
|---|---|---|
| Packages (87 incl. dependencies, `--no-install-recommends`; 316 with recommends) | `sudo apt-get install -y --no-install-recommends qemu-system-x86 libvirt-daemon-system virtinst virtiofsd shellcheck` (20:45:30 to 20:45:41, 11 s) | `sudo apt-get purge qemu-system-x86 libvirt-daemon-system virtinst virtiofsd shellcheck && sudo apt-get autoremove --purge`; the list is in `/var/log/apt/history.log` |
| Services | libvirt's daemons and sockets came with the packages (enabled by the package) | removed with the packages |
| Group | `sudo usermod -aG libvirt dev` | `sudo gpasswd -d dev libvirt` |
| libvirt `default` network moved from [network range] to [a second network range], autostart on (it collided with L1's own network, T-2) | as devvm's own `.devvm/provision.sh` does: `virsh net-dumpxml --inactive default`, `sed`, `net-define`, `net-autostart`, `net-start` (original saved in `/home/dev/devvm-trial/default-net-orig.xml`) | `sudo virsh net-destroy default; sudo virsh net-define /home/dev/devvm-trial/default-net-orig.xml; sudo virsh net-autostart --disable default` (or purge the packages) |
| `/home/dev` mode 0700 to 0701 (`chmod o+x`), so that `libvirt-qemu` can reach the pool; `setfacl` is not installed and `acl` is not an allowed package | `chmod o+x /home/dev` | `chmod o-x /home/dev` |
| devvm installed | clone in `~/.local/share/devvm`, symlink `~/.local/bin/devvm` by `install.sh` | `rm ~/.local/bin/devvm; rm -r ~/.local/share/devvm` |
| devvm site settings | `~/.config/devvm/site.env` written by `devvm setup`, sizes appended by hand | `rm ~/.config/devvm/site.env` |
| Trial folder | `/home/dev/devvm-trial` (pool, image cache, project, key, logs, agent socket) | `devvm destroy` each VM first, then remove the folder |
| ssh-agent for the trial key | `ssh-agent -a /home/dev/devvm-trial/agent.sock` (PID in `/home/dev/devvm-trial/agent.env`) | `kill` that PID |

Global git config, `~/.ssh`, `~/.claude`, `~/.config/gh` and Claude Code settings of this machine were not changed.

### Install

- `install.sh` on the detached checkout of `2649ab5` (as the brief allows) fails: `You are not currently on a branch. Please specify which branch you want to merge with.` (exit 1, no link made; T-1). After `git checkout main` (same commit) it printed `Linked /home/dev/.local/bin/devvm -> /home/dev/.local/share/devvm/devvm (2649ab5)` and `Next: devvm setup`.
- `devvm setup` (0.3 s) asks two things: `DEVVM_POOL_DIR [/var/lib/libvirt/images/devvm]:` and `Public key that may log in to the VMs [none found]:` (no key in `~/.ssh`), then `Wrote …/site.env` and `dev is in the libvirt group, but this session is not yet. Log in again (or start a shell with: newgrp libvirt) to run devvm without sudo.` It does not check that the pool's parent folders are traversable by `libvirt-qemu`, nor the network (T-2, T-4).

### A. Shared checkout (today's default)

Project `/home/dev/devvm-trial/proj`: `git init -b main`, local `user.name Trial`, `user.email trial@example.invalid`, one commit. VM name `proj-main` (from the branch). Times are wall clock on L1, `date +%s.%N` before and after.

| Step | Command | Seconds | Attended? |
|---|---|---|---|
| Image download (325 MB + `SHA512SUMS`, verified), first create only | inside `devvm create` (curl's own timer) | ~5 | unattended |
| First `create` attempt | `devvm create` | 7.1, failed: network (T-2) | needed a person |
| Second attempt | `devvm create` | 23.4, failed: SSH key (T-3) | needed a person |
| `create` (image cached), to snapshot "clean" | `devvm create` | 120.6 (SSH up at once, cloud-init 84 s after that) | unattended |
| `ssh` with a command | `devvm ssh 'pwd; id; …'` | 0.7 | — |
| `setup-dev` without token | `devvm setup-dev` | 52.3 | unattended, no prompt |
| `snapshot dev` | `devvm snapshot dev` | 12.5 | — |
| `save` | `devvm save` | 5.1 (save file 3.3 GB in `/var/lib/libvirt/qemu/save`) | — |
| `start` after `save` | `devvm start` | 5.2 | — |
| `stop` | `devvm stop` | 6.3 | — |
| `start` after `stop` (boot) | `devvm start` | 16.2 | — |
| `reset` (to clean) | `devvm reset` | 6.1, no question asked | — |
| `reset dev` | `devvm reset dev` | 8.4 | — |

**create.** First try: virt-install `ERROR Requested operation is not valid: network 'default' is not active` (devvm's `virsh net-start "$DEVVM_NETWORK" &>/dev/null || true`, script line 895, hides the cause; by hand: `error: internal error: Network is already in use by interface enp1s0`). The failed run left `pool/proj-main.qcow2` behind; the next `create` said `…/proj-main.qcow2 exists; run 'devvm -n proj-main destroy' first`, and that command said `No VM proj-main for this checkout. Create it with: devvm create…`: a loop (T-5); the file was removed by hand (`rm -f /home/dev/devvm-trial/pool/proj-main.qcow2`, no VM existed). virt-install also warned: `/home/dev/devvm-trial/pool/proj-main.qcow2 may not be accessible by the hypervisor. You will need to grant the 'libvirt-qemu' user search permissions for the following directories: ['/home/dev']`; devvm passed this on but `setup` had not checked it (T-4).
Second try: `SSH is up, but the key cannot be used without interaction (passphrase?).` then `dev@[address]: Permission denied (publickey).` and `SSH to proj-main failed (exit 255)`. Cause: devvm authorises `DEVVM_SSH_PUBKEY_FILE` in the VM but never tells ssh which private key to use (no `-i`, script lines 296 and 489); ssh finds only keys in `~/.ssh` or an agent. The hint guesses a passphrase (T-3). Fix used: a trial ssh-agent with only the trial key.
Third try (after `devvm destroy -y`), full output:

```
Creating proj-main: 4 vCPUs, 4096 MB RAM, 20 GB disk
Starting install...
Creating domain...
proj-main is at [address]
  shares /home/dev/devvm-trial/proj at /workspaces/proj
Waiting for SSH on proj-main ([address]) ...
SSH is up after 0 s. Waiting for cloud-init: packages and the project's
provisioning, usually a few minutes. To watch: devvm ssh sudo tail -f /var/log/cloud-init-output.log
Docker 26.1.5+dfsg1
Docker Compose version 2.26.1-4
cloud-init done after 84 s
Snapshot clean of proj-main created

proj-main is ready, with snapshot "clean" to return to. Next, depending on the use:
  Interactive development:
    devvm setup-dev          git identity from the host, install Claude Code
    devvm snapshot dev       optional: a baseline that keeps Claude Code (devvm reset dev)
    devvm ssh                log in, then: claude
  Test runs:
    devvm test [ARGS...]     after setting DEVVM_TEST_COMMAND in .devvm/config.env, see README
    or by hand: devvm reset, then devvm ssh '...' (runs in /workspaces/proj)
```

The share line does not say "read-write" (it says "(read-only)" only for read-only mounts, line 915).

**In the VM after create** (`devvm ssh '…'`): starts in `/workspaces/proj`; `uid=20335(dev)`, groups `sudo docker adm`; `sudo -n true` works; `git config --global --list`: `user.name=Trial`, `user.email=trial@example.invalid`, `gc.worktreepruneexpire=never` (written at create, before any `setup-dev`: lines 733 to 743); `/workspaces/proj` is `virtiofs rw`; `SSH_AUTH_SOCK` unset; `PATH=/usr/local/bin:/usr/bin:/bin:/usr/games` (no `~/.local/bin`, as the README says). The VM's home also holds `~/devvm-trial/proj -> /workspaces/proj` (a root-owned symlink at the host path of the checkout, `guest_git_links`, line 753; made for a plain repository too, not only for a linked worktree).

**Git identity.** Both `create` (line 735) and `setup-dev` (lines 1443 to 1444) read `git -C <checkout> config user.name/user.email`, i.e. the effective value: the repository's local config if set, otherwise the global one. Here the local `Trial` won; in a checkout without a local identity, the host's global identity (`uellue-bot`) would have gone into the VM. The wrapper also set `GIT_CONFIG_GLOBAL` to a throwaway file, so the global one could not be read. There is no setting to leave the identity out.

**setup-dev** (52.3 s, no prompt, no login): `apt-get install` of `xvfb 2:21.1.16-1.3+deb13u4`, `xterm 398-1`, `xdotool 1:3.20160805.1-5.1`, `imagemagick 8:7.1.1.43+dfsg1-1+deb13u14` (Debian); Claude Code `2.1.333` by `curl -fsSL https://claude.ai/install.sh | bash` (latest, not pinned); marketplace `uellue/skills` cloned over HTTPS from GitHub (HEAD `a5cecd4` of 2026-12-01), plugin `kaizen@uellue 0.6.1-dev.2`; marketplace `mattpocock/skills`, plugin `mattpocock-skills@mattpocock 1.3.2`; Node.js `v22.23.5` (npm 10.9.9) from nodejs.org, SHA-256 checked, into `~/.local`; `@fission-ai/openspec 2.2.0` from npm (66 packages); `OPENSPEC_TELEMETRY=0` at the top of `~/.bashrc`. Disk in the VM: `~/.local` 621 MB, `~/.claude` 9.4 MB, `~/.npm` 29 MB. Nothing is pinned: a rebuild a day later installs whatever is newest (T-12). The installer printed `Native installation exists but ~/.local/bin is not in your PATH` (true for `devvm ssh CMD`, not for a login shell). End of output: `Log in on the first start of claude in the VM, or let setup-dev pass a token, see DEVVM_CLAUDE_TOKEN_FILE in the README.` and `Next: devvm ssh, then: claude. Optionally, to keep Claude Code across resets: devvm snapshot dev, and later devvm reset dev instead of reset`.
What works without a login: `claude --version` (`2.1.333 (Claude Code)`), `claude plugin list` (kaizen and mattpocock-skills enabled, user scope, plus five built-in plugins), `claude plugin marketplace list`, `claude auth status` (`"loggedIn": false, "authMethod": "none"`). Where the login is needed: the first real use; `claude -p "say hi"` printed `Not logged in · Please run /login`. That step was stopped there. `~/.claude/settings.json` holds only `enabledPlugins` and `extraKnownMarketplaces`.

**Files in and out.** Shared folder: a file written on the host is seen in the VM at once and vice versa (`host-file.txt`, `vm-file.txt`, both owned by `dev` on both sides). There is no `devvm cp` (`devvm cp`: `Unknown command: cp`). By hand, `scp` needs the VM's address and devvm's three options, else `Host key verification failed.`:

```
ip=$(devvm ip); P=<DEVVM_POOL_DIR>
scp -o UserKnownHostsFile=$P/proj-main.known_hosts -o HostKeyAlias=proj-main -o StrictHostKeyChecking=yes FILE dev@$ip:/home/dev/
```

Simpler and working: `devvm ssh 'cat ~/f' > f` and `devvm ssh 'cat > ~/f' < f` (stdin and stdout pass through `devvm ssh`), files only, not folders.

**save and start.** A loop writing `date +%s` every second, started before `save`, ran on after `start` (same PID); its log has one gap of 42 s, the time saved; VM clock equal to the host's after `start` (`sync_clock`, line 1110). The save file (3.3 GB for 4 GB RAM) is root's in `/var/lib/libvirt/qemu/save/`.

**reset.** `devvm reset` asked nothing (stdin from `/dev/null`; the code has no `confirm`, lines 1089 to 1104). After it: Claude Code gone, the home files made in the VM (`home-file.txt`, `scp-in.txt`, `ticks.txt`) gone, the git identity still there (written at create), the shared folder unchanged (`host-file.txt`, `vm-file.txt`). `devvm reset dev`: Claude Code back, the home files of after the snapshot gone, the shared folder unchanged.

**status and ls:**

```
VM:         proj-main
State:      running
IP:         [address]
Size:       4 vCPUs, 4096 MB RAM
Workspace:  /home/dev/devvm-trial/proj at /workspaces/proj

Snapshot  Taken
clean     2026-12-01 20:49:28 +0000
dev       2026-12-01 20:51:30 +0000
---
  VM                           STATE      IP                 USED  SNAPSHOTS
* proj-main                    running    [address]    7.6G  clean, dev
```

The disk is 7.6 GB after two live snapshots (they hold the 4 GB of memory each, inside the qcow2).

### B. Without a shared checkout

Linked worktree `/home/dev/devvm-trial/proj-b` on a new branch `b` (`git worktree add -b b`), so the VM is `proj-b`; `DEVVM_SHARE_WORKSPACE=0` given in the environment for `create` only (later commands read the mode from the VM's libvirt metadata, line 805).

| Step | Command | Seconds |
|---|---|---|
| create, unshared, to "clean" | `DEVVM_SHARE_WORKSPACE=0 devvm create` | 93.3 (cloud-init 73) |
| first push | `devvm push` | 0.6 |
| fetch | `devvm fetch` | 0.2 |
| test without reset, VM ahead | `devvm test --no-reset` | 0.4, push rejected, tests not run (exit 1) |
| test with reset | `devvm test` | 6.5 (revert, push, run) |
| reset with an unfetched commit | `devvm reset` | 5.5, no warning |

- `create`'s next steps add `devvm push  the branch checked out here, to ~/proj in the VM` and say the tests run in `/home/dev/proj`; the rest is the same text as in A, including `devvm ssh  log in, then: claude`.
- `devvm push`: `To [address]:proj  * [new branch] b -> b`; the VM has `~/proj` on branch `b`, login shells start there.
- A commit in the VM (`d4b23be Trial <trial@example.invalid> Commit in the VM`, identity from create), then `devvm fetch`: `From [address]:proj * [new branch] b -> proj-b/b`. On this side it lands as `refs/remotes/proj-b/b` in the repository's common git directory (`/home/dev/devvm-trial/proj/.git`), so it is also visible from the main checkout, and so to the VM `proj-main`, which shares that `.git` read-write. The working tree and local branch `b` are untouched; merging is by hand. For the separate security pass: `fetch` brings objects and refs chosen in the VM into the host repository.
- `push` or `fetch` on the shared VM: `proj-main shares /home/dev/devvm-trial/proj at /workspaces/proj, there is nothing to push` (and `… to fetch`).
- `DEVVM_TEST_COMMAND='echo TEST on $(hostname) in $PWD; git log --oneline -3'` in the environment. With a commit `f54af14 Not fetched 1` in the VM: `devvm test --no-reset` pushes first and git refuses (`! [rejected] b -> b (fetch first)`, with git's hint `use 'git pull' before pushing again`, which does not apply here; the devvm way is `devvm fetch`); the tests do not run. `devvm test` (default): `Reverted proj-b to snapshot clean`, push `[new branch] b -> b`, `TEST on proj-b in /home/dev/proj`, `ab5543a Initial commit`. Lost without a word: the commit `f54af14`, a file in the VM's home, and anything installed since "clean" (here the clean snapshot predates the first push, so the VM's checkout is re-created by the test's push).
- Another commit `ba41975 Not fetched 2`, then `devvm reset`: `Reverted proj-b to snapshot clean`, exit 0, no question and no warning; afterwards `no checkout in the VM` (`~/proj` is gone, since "clean" predates the first push). The commit exists nowhere any more.

### C. One full rebuild, timed

**Rotation as the design would do it, with today's commands** (VM without a shared checkout, worktree `proj-b`; old VM `proj-b`, successor `proj-b-r2`). How to get a second VM for the same checkout and branch: `devvm use proj-b-r2` in the checkout (then `create`, `push`, `setup-dev` act on the successor), the old one addressed with `-n proj-b`. `-n NAME` or `DEVVM_VM_NAME=NAME` for every command work as well; nothing in devvm links the two VMs as predecessor and successor. Script `/home/dev/devvm-trial/rotate.sh`, one run:

| Part | Command | Seconds | Attended? |
|---|---|---|---|
| fetch the old VM's branches | `devvm -n proj-b fetch` | 0.2 | unattended |
| create successor, to "clean" | `devvm use proj-b-r2; DEVVM_SHARE_WORKSPACE=0 devvm create` | 66.0 (cloud-init 45) | unattended |
| push the branch | `devvm push` | 0.7 | unattended |
| setup-dev | `devvm setup-dev` | 47.9 | unattended |
| snapshot | `devvm snapshot dev` | 7.0 | unattended |
| destroy the old VM | `devvm -n proj-b destroy -y` | 0.4 | needs a person without `-y` (`confirm`, line 1160) |
| **total** | | **122.3** | |
| not measured: Claude login in the successor | `claude`, `/login` in a browser | — | person |
| not measured: enrolment (Werkstatt) | does not exist in devvm | — | — |

Before the first run, `devvm -n proj-b fetch` on a VM whose checkout had been removed by `reset` failed with git's own words: `fatal: 'proj' does not appear to be a git repository` (no devvm message saying the VM has no checkout yet). After `devvm -n proj-b push` the rotation ran through.

**Plain variant, same name** (shared checkout `proj`, VM `proj-main`, which was in the saved state; script `/home/dev/devvm-trial/plain.sh`):

| Part | Command | Seconds |
|---|---|---|
| destroy | `devvm destroy -y` | 0.5 (also removed the managed save image) |
| create | `devvm create` | 83.5 (cloud-init 55) |
| setup-dev | `devvm setup-dev` | 53.1 |
| snapshot | `devvm snapshot dev` | 6.6 |
| **total** | | **143.7** |

Host key: `[key fingerprint]` in the pool before and after, and the same from `ssh-keyscan` of the new VM: the re-created VM has the old identity, and `ssh` does not complain (`destroy` removes only `<vm>.known_hosts`, line 1166; `<vm>.hostkey` stays, line 1165). The host keys of destroyed VMs stay in the pool (`proj-b.hostkey*` after `proj-b` was destroyed).

**Spread.** Four creates of the same VM size with the image cached took 120.6, 93.3, 66.0 and 83.5 s; cloud-init's share was 84, 73, 45 and 55 s (package downloads for Docker from the Debian mirror). setup-dev took 52.3, 47.9 and 53.1 s. So one full rebuild with today's commands is about 2 to 2.5 minutes unattended (122 to 144 s measured; the image download, ~5 s here, comes once per image release), plus the Claude login, which needs a person.

**Second VM sharing the same checkout.** `devvm -n proj-main-2 create --no-wait` in the shared checkout made a second VM that shares `/home/dev/devvm-trial/proj` read-write while `proj-main` did (23.1 s to booting); no warning. Its last line was `Next: devvm wait && devvm snapshot`, without the `-n proj-main-2` that those commands need, so as printed they would act on `proj-main` (T-11). Destroyed right after.

### D. devvm's own tests on this machine

Second clone `/home/dev/devvm-trial/devvm-dev` at `2649ab5` (`git describe --always`: `2649ab5`).

| Run | Command | Seconds | Result |
|---|---|---|---|
| lint and unit, shell outside the libvirt group (as the GitHub runner) | `tests/run.sh` | 14.8 | `All passed`; shellcheck on 18 files; 76 passed, 9 skipped (all in `cli.sh`: `not in the libvirt group`) |
| lint and unit, in the libvirt group | `sg libvirt -c 'tests/run.sh'` | 15.8 | `All passed`; 85 passed, 0 skipped (cli 13, cloud_init 3, hints 6, mounts 9, save 13, settings 11, snapshots 3, ssh_probe 7, test_command 9, use 11) |
| e2e, one small VM (2 vCPUs, 2048 MB, 8 GB) | `DEVVM_E2E_POOL_DIR=/home/dev/devvm-trial/e2e-pool sg libvirt -c 'tests/run.sh e2e'` | 267.8, including the image download into the empty pool (325 MB, ~5 s) | `lifecycle.sh: 1 passed, 0 failed, 0 skipped`; cloud-init 41 s; it ran setup-dev in its VM; the VM, its host key and known_hosts were removed afterwards, the image stays (326 MB) |

The e2e steps: limit refused; missing mount refused; create; the watch hint; VM user and provisioning; shared workspace; setup-dev; snapshots; stop and start; save and restore with the clock; `use` across a branch switch; a removed shared folder; `test` with reset, arguments, login shell, exit status; destroy of a saved VM. It used the `default` network as moved for this trial (T-2); on an unchanged devvm VM as host it would fail the same way `create` did.

Cost per loop of developing devvm inside a devvm VM: about 15 s for lint and unit, about 4.5 minutes for the e2e test (less once the image is cached, since the test uses a pool given by `DEVVM_E2E_POOL_DIR` or the site's).

**The devvm project's own `.devvm/`** (read, not run, as asked: a devvm VM of devvm here would be a third nesting level).

- `config.env`: prefix `devvm-`; adds `shellcheck libvirt-daemon-system virtinst qemu-system-x86 qemu-utils virtiofsd` to the packages; sizes commented out, so the site's apply (devvm's defaults 8 vCPUs, 16 GB, 80 GB otherwise, as large as this whole machine); `DEVVM_TEST_COMMAND=./tests/run.sh`, so `devvm test e2e` from the host runs the e2e test in that VM, after a reset to "clean" by default.
- `provision.sh` (runs once at create, as the VM user, with `sudo`): adds the user to `libvirt`; moves libvirt's `default` network to the first free 192.168.N.0/24 (exactly the fix this trial needed, T-2); makes `~/.ssh/id_ed25519` without passphrase in the VM for nested VMs (so ssh finds it, which avoids T-3); creates the pool `/var/lib/libvirt/images/devvm` (outside any home, which avoids T-4); writes `~/.config/devvm/site.env` with 2 vCPUs, 4096 MB, 20 GB; links `~/.local/bin/devvm` to the shared checkout's `devvm`, so the devvm under test is the host's working tree (absent with `DEVVM_SHARE_WORKSPACE=0`).
- So the devvm VM of devvm is built on a shared checkout: the VM runs the host's working tree of devvm, and the host sources that checkout's `.devvm/config.env` and `commands.sh` (issue 1). Without a shared checkout, `devvm` is not on the `PATH` in the VM until a push and a link by hand.

### E. devvm's defaults at 2649ab5 against D1 to D10

| | What the design asks | devvm at `2649ab5` | Seen in the trial | Verdict |
|---|---|---|---|---|
| D1 | No shared checkout for agent machines by default; a site can set and lock it | `DEVVM_SHARE_WORKSPACE=1` (`defaults.env` line 44); a project's `config.env` overrides the site (script lines 215 to 218); only `DEVVM_MAX_*` are re-applied after it (lines 214, 219) | `devvm create` shared `/home/dev/devvm-trial/proj` read-write (`virtiofs rw`); `DEVVM_SHARE_WORKSPACE=0` in the environment works per VM (B) | not met |
| D2 | `create` from a trusted remote and commit; `.devvm/` only from there; work branch a separate argument, cloned in the VM | `create` takes only `--no-wait`; `.devvm/config.env` and `commands.sh` are sourced from the checkout of the current directory before any command (lines 215 to 218, 301 to 304), `provision.sh` copied from it (lines 779 to 794) | every command ran from a checkout; nothing to try | not met |
| D3 | No VM branches on the workstation for agent machines | `fetch` writes `refs/remotes/<vm>/*` into the host repository (line 1395); `-n`, `DEVVM_VM_NAME`, `devvm use` find a VM without a checkout of its own name, but every command except `setup`, `init`, `update`, `version` and `ls -a` needs a checkout or `-n` | `devvm fetch` made `refs/remotes/proj-b/b` in `/home/dev/devvm-trial/proj/.git`, the git directory that `proj-main` shares | not met (follows D2) |
| D4 | devvm sets no agent forwarding, no X11, no local command, whatever `~/.ssh/config` says | `SSH_OPTS` has `UserKnownHostsFile`, `HostKeyAlias`, `StrictHostKeyChecking=yes` only (line 296); `devvm ssh -…` passes the user's options through (lines 477 to 478) | no `~/.ssh/config` on this machine; in the VM `SSH_AUTH_SOCK` was unset. Not tried with `ForwardAgent yes` (no file may be created in `~/.ssh`; the rules exclude `ssh -A`) | not met (by the code) |
| D5 | Mounts read-only unless written otherwise, at least where a site says so | bind mounts are writable unless `readonly` (lines 597 to 602, 860); the workspace share is always read-write (line 574); no site setting | `/workspaces/proj` `virtiofs rw`; `create` prints `shares … at /workspaces/proj` without saying read-write | not met |
| D6 | A command to copy a file in or out with the verified host key | none; README: mounts are fixed at creation | `devvm cp`: `Unknown command: cp`; `scp` needs `devvm ip` plus three `-o` options and the pool path; `devvm ssh 'cat > f' < f` works for single files | not met |
| D7 | `reset` and `test` do not destroy work unasked; `test` in a throwaway VM; `reset` lists what is unpushed and asks | `cmd_reset` has no `confirm` (lines 1089 to 1104); `test` resets unless `--no-reset` (line 1427), in the working VM | `devvm reset` with an unfetched commit: `Reverted proj-b to snapshot clean`, exit 0, commit gone. `devvm test` dropped another unfetched commit and a home file. `test --no-reset` refused only because git rejected the push | not met |
| D8 | No git identity and no token by default for agent machines; a new SSH host key on re-creation | identity copied at `create` (lines 733 to 743) and again by `setup-dev` (lines 1443 to 1446); the token only with `DEVVM_CLAUDE_TOKEN_FILE` (empty by default, `defaults.env` line 61); host key kept (line 1165) | VM had `user.name=Trial` right after `create` (the effective value; without the repository's own identity the global `uellue-bot` would have gone in); no token (not set); host key `[key fingerprint]` identical after `destroy -y` and `create` | partly (token off by default; identity and host key not) |
| D9 | `setup-dev` pulls in the site's enrolment (repository and tag); messages name the starter command; README says what a shared checkout does not protect | `setup-dev` runs the fixed `guest/setup-dev.sh` (no site hook, nothing pinned); messages say `devvm ssh  log in, then: claude` (line 824) and `Next: devvm ssh, then: claude` (line 1460); README "Shared folders" says "the VM protects the host system, not the shared files" (README line 174) but not the three ways of issue 1 | setup-dev installed the newest Claude Code (2.1.333), plugins at their marketplace HEAD, Node v22.23.5, OpenSpec 2.2.0; messages as quoted | not met (README partly) |
| D10 | VM user without `sudo` until the host grants it, with a time limit | `cloud-init/user-data.tmpl` lines 17 to 19: groups `sudo, docker, adm`, `sudo: ALL=(ALL) NOPASSWD:ALL`; `provision.sh` and `setup-dev.sh` rely on `sudo` | `sudo -n true` worked as the VM user; also in `docker` | not met |

Beyond D1 to D10, from the trial (details in the findings):

- Rotation and identity of names: an overlap (successor while the old VM exists) needs a new name; the same name needs `destroy` first. Every 30-day rotation with overlap therefore drifts the name (`proj-b`, `proj-b-r2`, …) and updates `devvm use`; devvm has no rename and no "successor of" (T-14).
- What a rebuild re-installs is not pinned (T-12), which matters for a design that re-creates every 30 days and compares behaviour across rebuilds.
- A host that is itself a devvm VM needs the network moved and a key the ssh client finds (T-2, T-3); devvm's own `.devvm/provision.sh` does both for its development VM, the README and `setup` do neither.
- Two VMs can share one checkout read-write without a warning (T-10).

### Findings

- **T-1** (gap) `install.sh` cannot install a fixed version: on a detached checkout (a commit or a tag, as the README's "For a fixed version, check out a tag in the clone" suggests) its `git pull --ff-only` fails with `You are not currently on a branch.` and no link is made. Source: `install.sh` line 270; run in Install.
- **T-2** (gap) On a host that is itself on [network range], as every devvm VM is, libvirt's `default` network cannot start (`Network is already in use by interface enp1s0`), and `create` shows only virt-install's `network 'default' is not active`, because `virsh net-start … &>/dev/null || true` hides the cause. Neither the README's prerequisites nor `setup` mention it; devvm's own `.devvm/provision.sh` (lines 210 to 221 of that file) has the fix. Source: script line 895; A, first create.
- **T-3** (gap) devvm authorises `DEVVM_SSH_PUBKEY_FILE` in the VM but never passes the matching private key to ssh (no `-i`, lines 296 and 489), so a key outside `~/.ssh` and not in an agent does not work; the probe then says `SSH is up, but the key cannot be used without interaction (passphrase?)`, a wrong guess, and `create` ends with `Permission denied (publickey)` after the VM is defined. `setup` proposes only `~/.ssh/id_*.pub` (lines 76 to 78). Source: A, second create.
- **T-4** (friction) `setup` creates the pool and makes it `o+x` but does not check its parent folders; on Debian 13 a home folder is 0700, so a pool under `~` is unreachable for `libvirt-qemu`. virt-install warns (`You will need to grant the 'libvirt-qemu' user search permissions for … ['/home/dev']`); devvm passes the warning on but neither `setup` nor the README say what to do. Source: lines 83 to 88; A.
- **T-5** (gap) A `create` that fails after `qemu-img create` (here: network) leaves `<pool>/<vm>.qcow2` without a VM; the next `create` says `run 'devvm -n proj-main destroy' first`, and `destroy` says `No VM proj-main …. Create it with: devvm create`: a loop that only deleting the file by hand ends. Source: lines 875 to 878, 894, 1158; A.
- **T-6** (gap) `reset` and `test` delete unfetched commits in a VM without a shared checkout without a question or a warning (D7, measured): `devvm reset` with commit `ba41975` in the VM, exit 0, commit gone; `devvm test` likewise. Source: B.
- **T-7** (contradiction) The git identity goes into the VM at `create` (setup.sh, from cloud-init), not only at `setup-dev` as the README and `create`'s next steps say (`devvm setup-dev  git identity from the host, install Claude Code`); it is the effective value, so the global identity of the host user (here `uellue-bot`) goes in whenever the repository has none of its own, and it survives `reset` to "clean". Source: lines 733 to 743, 822, 1443 to 1444; README line 274; A.
- **T-8** (gap) No `devvm cp` (D6). By hand: `scp -o UserKnownHostsFile=<pool>/<vm>.known_hosts -o HostKeyAlias=<vm> -o StrictHostKeyChecking=yes FILE dev@$(devvm ip):PATH`; plain `scp` fails with `Host key verification failed.`. `devvm ssh 'cat > f' < f` and `devvm ssh 'cat f' > f` work for single files. Source: A.
- **T-9** (variation) `devvm fetch` from a VM of a linked worktree writes into the main repository's git directory, which another VM with a shared checkout of the main checkout can read and write. For the separate security pass. Source: B.
- **T-10** (gap) Two VMs can share the same checkout read-write at once without a warning: `devvm -n proj-main-2 create --no-wait` in the checkout of `proj-main`. Source: C.
- **T-11** (friction) After `devvm -n NAME create --no-wait`, the hint is `Next: devvm wait && devvm snapshot`, without `-n NAME`; as printed, those commands act on the checkout's default VM. Source: line 921; C.
- **T-12** (variation) `setup-dev` installs whatever is newest at the time: Claude Code by the installer (`latest`), the plugins at their marketplace's HEAD, the newest Node 22 LTS, the newest OpenSpec. The image is pinned "so that test runs are reproducible" (`defaults.env` line 24), what `setup-dev` adds is not; two rebuilds a month apart differ. Source: `guest/setup-dev.sh` lines 43 to 94; A.
- **T-13** (variation) `create` with the image cached took 66 to 121 s for the same VM size; the spread is cloud-init (45 to 84 s), mostly the Debian packages for Docker downloaded in every new VM. setup-dev was steady at 48 to 53 s. Source: A, B, C.
- **T-14** (friction) Rotation with overlap needs a new name each time (create refuses an existing name, line 841), and the same name needs `destroy` first; over 30-day rotations names drift and `devvm use` has to follow. Nothing records which VM succeeds which. Source: C.
- **T-15** (variation) Host keys of destroyed VMs stay in the pool (`proj-b.hostkey*` after `devvm -n proj-b destroy -y`); with drifting names they accumulate. Source: line 1165; C.
- **T-16** (variation) Each live snapshot holds the VM's memory inside its qcow2: `proj-main` uses 7.6 GB after "clean" and "dev" at 4 GB RAM; `save` writes 3.3 GB to `/var/lib/libvirt/qemu/save`, outside the pool and owned by root. Plan disk by RAM × snapshots, not by `DEVVM_DISK_GB` alone. Source: A.
- **T-17** (friction) When git rejects `test`'s push because the VM is ahead, git's own hint (`use 'git pull' before pushing again`) is all the user sees; the devvm step is `devvm fetch`. Similarly `fetch` from a VM without a checkout ends with `fatal: 'proj' does not appear to be a git repository`. Source: B, C.
- **T-18** (variation) In a VM with a shared checkout of a plain (not linked-worktree) repository, the VM's home gets `~/devvm-trial/proj -> /workspaces/proj` at the host path of the checkout, owned by root. Source: `guest_git_links`, line 753; A.
- **T-19** (unclear) The README says `setup-dev` installs Claude Code "into `~/.local/bin`" and that `devvm ssh CMD` lacks it on the `PATH`; the installer's own note in the `setup-dev` output (`~/.local/bin is not in your PATH. Run: echo 'export PATH=…' >> ~/.bashrc`) reads as a step to do, which a login shell does not need. Source: A.
- **T-20** (idea) For rotations, the measured parts suggest where time goes: cloud-init's packages (45 to 84 s) and `setup-dev` (~50 s) are re-downloads; a local package cache or a base image with Docker and the tools baked in (built from the pinned image) would cut a rebuild to the boot and the snapshot. Source: C.
- **T-21** (question) Should the rotation keep the old SSH host key (devvm today: yes, for the same name) or require a new one (D8)? With a new name each rotation (T-14) the key is new anyway; with the same name it is kept. Source: C.
- **T-22** (variation) Unit tests: 85 pass in 15 to 16 s in the libvirt group; outside it, 9 of `cli.sh` are skipped (76 pass). Source: D.

### F. What did not work, and what stayed on paper

- Network and SSH key at the first two `create`s: fixed once each (T-2, T-3), then everything ran for real.
- On paper only: D4 with `ForwardAgent yes` in `~/.ssh/config` (the rules exclude creating files in `~/.ssh` and `ssh -A`); the Claude login and anything after it (stopped at `Not logged in · Please run /login`); a devvm VM of the devvm project (read only, D); Werkstatt's enrolment (does not exist in devvm).

### Choices made

| Choice | Reason | Undo |
|---|---|---|
| `apt-get install --no-install-recommends` (87 packages instead of 316) | the smallest change that has everything devvm uses (dnsmasq-base, xorriso, libvirt's QEMU driver came as dependencies) | purge, see the table of changes |
| `dev` added to `libvirt` only, not `kvm` | with `qemu:///system`, QEMU runs as `libvirt-qemu`, which has `/dev/kvm`; no step needed `kvm` | `sudo gpasswd -d dev libvirt` |
| devvm through `sg libvirt -c`, not `sudo` | the README's way without a new login; it worked for every command | none |
| `git checkout main` in the install clone after `install.sh` failed on the detached `2649ab5` | `main` was at `2649ab5`, so the installed commit is the one asked for | none |
| libvirt `default` network moved to [a second network range] | it cannot start on [network range] here; the same fix as devvm's own `provision.sh` | see the table of changes |
| `chmod o+x /home/dev` | the pool path was given; `setfacl` would need the `acl` package, which is not on the allowed list | `chmod o-x /home/dev` |
| a trial ssh-agent holding only `id_trial`, socket in the trial folder | devvm does not pass `-i`, and no key may go into `~/.ssh`; agent forwarding stays off (devvm never passes `-A`, there is no `~/.ssh/config`) | agent killed at the end; to resume: `ssh-agent -a /home/dev/devvm-trial/agent.sock` and `SSH_AUTH_SOCK=/home/dev/devvm-trial/agent.sock ssh-add /home/dev/devvm-trial/id_trial` (the wrapper `dv` expects that socket) |
| local identity `Trial` in the project and `GIT_CONFIG_GLOBAL` pointing at a throwaway file, for all devvm commands and the e2e test | `create` and `setup-dev` read the effective identity (lines 735, 1443), which falls back to the global `uellue-bot` | none; the machine's global config is unchanged |
| orphaned `pool/proj-main.qcow2` removed with `rm -f` by its literal path | no VM existed, so `devvm destroy` refused (T-5) | none |
| sizes in `site.env`, with `DEVVM_MAX_*` at the same values | so that no project file or default could make a larger VM | lines appended at the end of `site.env` |
| B on a linked worktree `proj-b` (branch `b`) with `DEVVM_SHARE_WORKSPACE=0` in the environment | a second VM name without changing the shared checkout of `proj-main` | `git -C /home/dev/devvm-trial/proj worktree remove /home/dev/devvm-trial/proj-b` |
| the rotation (C) on the VM without a shared checkout, the plain variant on the shared one | Werkstatt's agent machines share nothing; the plain variant is what a user of today's default does | none |
| `proj-main` saved during C | at most two nested VMs running | none |
| kept `proj-b-r2` (shut off; snapshots `clean` and `dev`, setup-dev done, no shared checkout) | a later measurement can time `reset dev`, `test`, `start`, or a rotation to `proj-b-r3` without building again | `cd /home/dev/devvm-trial/proj-b && /home/dev/devvm-trial/dv destroy -y` (needs the agent above only for SSH, not for destroy) |

### Left behind

- `devvm ls -a`: only `proj-b-r2`, `shut off`, 7.6 GB, snapshots `clean, dev`; no VM running (`virsh list --all`: `proj-b-r2 shut off`); no saved state in `/var/lib/libvirt/qemu/save`.
- Pool `/home/dev/devvm-trial/pool`: 8.0 GB (image cache `base/` 326 MB, `proj-b-r2.qcow2` 7.6 GB, host keys of `proj-b-r2`, `proj-b`, `proj-main`, `proj-main-2`). E2E pool `/home/dev/devvm-trial/e2e-pool`: 326 MB (image only). `/` has 64 GB free.
- devvm installed (`~/.local/share/devvm` on `main` at `2649ab5`, link in `~/.local/bin`), site settings, the trial folder with logs (`*.log`, `C-steps.txt`, `C2-steps.txt`), scripts `dv`, `rotate.sh`, `plain.sh`, the key `id_trial`, and the clone `devvm-dev`.
