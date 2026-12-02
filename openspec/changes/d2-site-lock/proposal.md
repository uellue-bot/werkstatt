# d2: `create` says what a VM shares; the lock is replaced by the agent switch

## For people

**The review and the writer both propose to withdraw this piece.** If you agree, its one remaining requirement moves to d7; until you say so, d7 does not take it and this change stands.

Little is left: you chose one switch, `devvm -n VM create --agent --from REMOTE`, whose mark means nothing shared (specified in `d7-devvm-agent-machine`). So the list of locked settings, `--unlock` and the read-only default for mounts are dropped. What remains: `create` prints, before it creates anything, each folder the VM will share and whether it is writable, or that it shares nothing.

## For agents

Not reviewed by a person. Serves piece d2 of `design/plan.md`, section 3. Refs uellue-bot/devvm#2. The folder and the capability keep their first names (`d2-site-lock`, `devvm-site-lock`) so that references to them hold; no lock is specified here any more.

### Why

"No shared repository, worktree or host folder between an agent's machine and the workstation, as a trial" (`design/design.md`, section 1; D 15, 26), and "the unsafe way needs a specific action" (D 8). At `2649ab5` the shared checkout is the default (`defaults.env`, line 44), a project's `config.env` overrides whatever the site sets (`README.md`, "Configuration"), and a mount is writable unless `readonly` is written. A `DEVVM_SHARE_WORKSPACE=0` in `site.env` "is not a lock" (open item V2-b).

The principal answered this with one switch instead of a lock: `devvm -n VM create --agent --from REMOTE` (answer 76 writes `--agent NAME`; the name is the VM's, given with `-n`), the mark stored with the VM for its life, `DEVVM_AGENT_DEFAULT=1` in `site.env` to make it the workstation's default, `--no-agent` for the other kind ("sounds good!", answers file, 76 P; "One switch sounds good", 55 P). devvm's default for sharing stays as it is for ordinary VMs; only the agent switch turns sharing off (74 P).

### What changes

- `create` prints each shared folder with "read-only" or "writable" before it creates anything, or one line that nothing is shared (issue 2, third proposal). Today it prints them after the VM exists and marks only the read-only ones (lines 914 to 916).

### What was dropped from the first version, and why

| Part | Kept or dropped | Why |
|---|---|---|
| `DEVVM_SITE_LOCKED`, the site's list of settings a project and the environment cannot change | dropped | Its one requirement was "no shared checkout for an agent machine that a project cannot override" (issue 2, first proposal). That now follows from the VM's mark, which d7 specifies. Its other users are gone too: d3 has no list of trusted remotes any more (75 P), d4 reads its one line from `site.env` by itself, and the size limits stay as documented (50 P). |
| `--unlock NAME` | dropped | Nothing is locked. The deliberate step for an ordinary VM on a workstation whose default is `--agent` is `--no-agent` (76 P). |
| `DEVVM_MOUNTS_READONLY` and the mount word `readwrite` | dropped | Issue 2 and the sheet (D5) asked for it so that an agent machine gets host folders read-only. An agent machine now shares nothing. For ordinary VMs nobody asked, and `readonly` exists as a word today. The second proposal of issue 2 stays open on the issue. |
| `create` says what it shares before it creates | kept | Issue 2, third proposal. It is also where a person sees that a VM marked as an agent machine shares nothing. |

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`) as owner of the workstation; in devvm's own terms the "Host owner" (`~/devvm/design/requirements.md`, users).
- **What the request named:** issue 2 named two settings and a line of output. The principal's switch replaces the two settings; the line of output is what is left.
- **Premises nobody confirmed:** the wording of the lines.

### Behaviour towards the user

For every user: `create` prints its list of shares before the VM exists and marks writable ones as well as read-only ones. Nothing else changes.

### Examples

No example in `design/examples.md` names this piece. Scenarios come from issue 2 and are marked "(assumed)".

### The guard

This change no longer guards. That an agent machine shares nothing, the harmless input for it, and what holds when a read misses belong to `d7-devvm-agent-machine`. One point is handed to it: the acceptance of issue 2 asks that a project's `config.env` cannot give an agent machine a shared checkout or a mount (design, seam).

### Capabilities

- New: `devvm-site-lock` (the name is kept; it holds one requirement, on what `create` prints).

### Impact

`~/devvm/devvm` (`cmd_create`, lines 847 and 914 to 919), `README.md`, `design/spec.md`, `tests/unit/mounts.sh`. No new dependency.
