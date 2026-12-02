# d3: create a VM from a Git remote

## For people

`devvm -n VM create --from REMOTE` makes a VM without a checkout on the workstation. devvm takes the project's `.devvm/` only from a remote that `site.env` lists as trusted, at a commit on its main branch, and keeps that copy for the VM's life. The work repository (`--work`, `--branch`) is cloned inside the VM only.

To decide: on a site with such a list, devvm no longer reads `.devvm/` from the folder it is called in unless you type `--unlock` (d3-a). Harmless input: a work branch whose `.devvm/commands.sh` prints a marker; the marker must never appear on the workstation.

## For agents

Not reviewed by a person. Serves piece d3 of `design/plan.md`, section 3; needs d2. Refs uellue-bot/devvm#3.

### Why

"A VM is created from the principal's repository, never the bot's fork" (`design/design.md`, section 1; D 27, 31, 34). At `2649ab5` devvm sources `config.env` and `commands.sh` of whatever checkout it is called in, before it knows the command (lines 215 to 218, 301 to 304). The command that continues unfinished work names the fork where the work lies, so the fork's `.devvm/` would run on the workstation (design sheet `part-1.md`, D2). The first try-out starts with "a VM from a repository's remote with nothing shared" (`design/plan.md`, section 4).

### What changes

- `create --from REMOTE [--commit REV] [--work REMOTE] [--branch BRANCH]`, with `-n VM` (issue 3; sheet D2).
- `DEVVM_TRUSTED_REMOTES` in `site.env`, the site's alone (issue 3; answers file, 5 E).
- A stored definition per VM in the pool; later commands on that VM read `.devvm/` from there and from nowhere else (answers file, 6 E).
- On a site with trusted remotes, `.devvm/` of the current folder is not read and `create` without `--from` is refused, unless `--unlock DEVVM_TRUSTED_REMOTES` (answers file, 5 E; whether this also holds for the principal's own VMs is open there: question d3-a).
- For a VM made from a remote: `push` and `fetch` refuse (sheet D3); `test` runs only with `--no-reset`.

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`) at the workstation; and the colleague enrolling an agent account, who meets the refusal for a remote that is not listed.
- **What the request named:** the issue named the split (definition from a trusted remote, work branch apart). That is the whole need of this piece; `push`, `fetch` and `test` for such a VM follow from it.
- **Premises nobody confirmed:** the option names; that the main branch is the remote's default branch; that `-n` is required; that the work repository is cloned without credentials at `create`; the refusal of `test` with a reset.

### Behaviour towards the user

None for a site without `DEVVM_TRUSTED_REMOTES`. With it: the new form of `create`; commands in a checkout need `--unlock DEVVM_TRUSTED_REMOTES` to read that checkout's `.devvm/`.

### Examples

No example in `design/examples.md` names this piece (E52 to E57 are the enrolment's; answers file, 3 R). Scenarios come from the acceptance of issue 3 and the walk-through `wt-10` and are marked "(assumed)".

### The guard

- **Harmless inputs:** (1) a remote that is not listed: refused before any git command sees it. (2) A work remote and branch whose `.devvm/commands.sh` and `config.env` print `d3-marker`: the marker appears in no output on the workstation. (3) On a site with trusted remotes, the same file in the current folder, and `devvm ls`. Noted in the unit tests and in the log of the test of the whole on the sandbox (`design/plan.md`, section 4).
- **What holds when a read misses:** devvm sources `.devvm/` only from the stored definition, which it filled from a commit that git found on the trusted remote's main branch. No read by a person is part of it.
- **What it does not hold against:** a bad commit merged into the trusted main branch (the merge is Part 4's matter); whoever can write `site.env` or the pool on the workstation; `provision.sh`, which runs in the VM by design.

### Capabilities

- New: `devvm-create-from-remote`.

### Impact

`~/devvm/devvm` (start-up, lines 118 to 304; `cmd_create`; `cmd_destroy`; `cmd_status`; `cmd_test`; `cmd_push`; `cmd_fetch`; `next_steps`; `usage`), `README.md`, `design/requirements.md`, `design/spec.md`, `tests/`. `tar` on the workstation is used for the first time and is to be named in N7 of devvm's requirements; no third-party dependency.
