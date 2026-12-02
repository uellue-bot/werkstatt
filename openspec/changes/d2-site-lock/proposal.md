# d2: a site can lock "no shared checkout", and mounts can be read-only unless stated

## For people

A workstation's `site.env` can list settings that are the site's alone: a project's `config.env` and the environment no longer change them. With `DEVVM_SHARE_WORKSPACE=0` listed, no VM shares its checkout. A second setting makes host folders read-only unless the mount says `readwrite`. One way out, typed on the one command: `devvm --unlock NAME create`. `create` says what it shares before it creates.

Decided (answer 50): the size limits stay as documented. Still open with the principal, and not revised here: what the lock is for an agent machine, and whether "no sharing" becomes devvm's default. Harmless input: a project that sets `DEVVM_SHARE_WORKSPACE=1` on a locked site; `create` must say so and share nothing.

## For agents

Not reviewed by a person. Serves piece d2 of `design/plan.md`, section 3. Refs uellue-bot/devvm#2. Piece d3 builds on it.

### Why

"No shared repository, worktree or host folder between an agent's machine and the workstation, as a trial" (`design/design.md`, section 1; D 15, 26), and "the unsafe way needs a specific action" (D 8). At `2649ab5` the shared checkout is the default (`defaults.env`, line 44), a project's `config.env` overrides whatever the site sets (`README.md`, "Configuration"), and a mount is writable unless `readonly` is written. A `DEVVM_SHARE_WORKSPACE=0` in `site.env` "is not a lock" (open item V2-b).

### What changes

- `DEVVM_SITE_LOCKED` in `site.env`: names of settings whose value the site keeps, against the project and against the environment (issue 2, first proposal; answers file, 4 E).
- The global option `--unlock NAME`: the one named way out, per command (answers file, 4 E; D 8).
- `DEVVM_MOUNTS_READONLY` (default 0, today's behaviour) and the mount word `readwrite` (issue 2, second proposal; design sheet `part-1.md`, D5).
- `create` prints each shared folder with "read-only" or "writable" before it creates anything (issue 2, third proposal). Today it prints them after the VM exists and marks only the read-only ones (lines 914 to 916).

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`) as owner of the workstation; in devvm's own terms the "Host owner" (`~/devvm/design/requirements.md`, users).
- **What the request named:** issue 2 named two settings. I read them as examples of a rule ("a site can keep a setting for itself"), because d3 and d4 need the same for their settings; the rule is the agent's proposal.
- **Premises nobody confirmed:** every name in this change; that a locked value is applied with a message instead of refusing `create`; that under a locked `DEVVM_MOUNTS_READONLY=1` the word `readwrite` counts only with `--unlock`.

### Behaviour towards the user

For a site that sets nothing: `create` prints its list of shares earlier and marks writable ones; the word `readwrite` is accepted. Nothing else changes. For a site that locks: a project's or the environment's value is not applied, and `create` says which and how to lift it.

### Examples

No example in `design/examples.md` names this piece. Scenarios come from the acceptance line of issue 2 and are marked "(assumed)".

### The guard

- **Harmless input:** on a site with `DEVVM_SHARE_WORKSPACE=0` locked, a project `config.env` with `DEVVM_SHARE_WORKSPACE=1`. `create` must print that the value is not applied, and `status` must show no shared workspace. Noted in the log of `tests/e2e/lifecycle.sh` and as a command on the page "try this".
- **What holds when a read misses:** the VM's libvirt definition has no shared folder; a VM cannot add one, and mounts are fixed at `create`.
- **What it does not hold against:** `config.env` is sourced as shell code on the workstation and can change anything in the running devvm, this lock included (N9 of devvm's requirements says so for `.devvm/` in general). The lock holds against a project's settings; against a project's code only d3 holds.

### Capabilities

- New: `devvm-site-lock`.

### Impact

`~/devvm/devvm` (the option loop at lines 159 to 166, the settings at 198 to 220, `plan_mounts`, `cmd_create`, `cmd_setup`, `usage`), `defaults.env`, `README.md`, `design/requirements.md`, `design/spec.md`, `tests/unit/settings.sh`, `tests/unit/mounts.sh`, `tests/e2e/lifecycle.sh`. No new dependency.
