# d5: a command to copy files into and out of a VM

## For people

`devvm cp VM:SRC DEST` copies a file or folder out of a VM, `devvm cp SRC VM:DEST` into it, with the rules of `docker cp` (what happens when the destination exists, `SRC/.` for a folder's contents, links kept as links). It uses the VM's verified host key; a VM that is off is refused.

To decide: one departure from docker. A folder copied out of a VM is never merged into a folder that already exists on the workstation (d5-a): a second copy into the same folder can otherwise be steered to write outside it. Harmless input for the standing test: exactly that second copy, which must be refused.

## For agents

Not reviewed by a person. Serves piece d5 of `design/plan.md`, section 3. Refs uellue-bot/devvm#5 (its `sshfs` note for the README is not part of this change and stays open there).

### Why

Without a shared folder there is no quick way to get a file out of a VM or into it; "this is the step where the shared folder would come back first" (design sheet `part-1.md`, D6). Plain `scp` fails on the host key (comment on issue 5, tried 2026-12-01). The gap was met in eight places of the walk-throughs (open item L1-b).

### What changes

- A new command `cp` (issue 5; sheet D6), modelled on `docker cp`: "follow docker here, as far as practical / applicable" (the principal; answers file, 8 P). The landing-folder rule of the first specification is not taken (same answer).
- `design.md` of this change says point by point what of `docker cp` is followed and what does not apply to a VM reached over SSH.

### Where copies land on the workstation: what was looked at

`design/plan.md` asks for this look before the piece. Found, on the build machine with GNU tar 1.35, 2026-12-02 (commands in `design.md`):

- An archive member with `..` in its name, or an absolute name, is not written outside the folder: tar strips or refuses it (exit 2).
- A link and a file "through" it in one archive: tar does not follow the link (it fails).
- **Two copies into the same folder: the first leaves a link `d -> ../outside`, the second writes `d/f`, and `f` lands in `outside`.** This is how tar works, not a defect of devvm; `docker cp` has the same shape. A VM decides what its archive holds, so the second copy is the VM's to steer.
- The record's earlier rule (one folder outside every repository; security pass, `items-A.md`, L1-f) is the rule the principal did not take. What this change does instead: a copy out of a VM is unpacked into a new, empty folder and moved into place, and is refused where a folder of that name exists.

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`): a screenshot or a paper into a VM, a report or a transcript out.
- **What the request named:** `scp`-like syntax in the issue; the principal then named docker as the model. I read docker's rules as the ask and the transport as free.
- **Premises nobody confirmed:** `:PATH` for the VM of this checkout; a path in the VM relative to the VM user's home; no `-a`, `-L`, `-q`, no `-` stream; the departure above.

### Behaviour towards the user

A new command; nothing existing changes. A project's own command named `cp` in `.devvm/commands.sh` would be hidden by it (built-in commands win).

### Examples

No example in `design/examples.md` names this piece. Scenarios come from the acceptance of issue 5 and from docker's documented rules, and are marked "(assumed)".

### The guard

- **Harmless input:** in a VM, a folder `out` with a link `d -> ../outside-marker`; `devvm cp VM:out ./x`; then, with `out/d/f` in place of the link, `devvm cp VM:out/. ./x`. The second run must be refused and no file may appear in `./outside-marker`. Noted in the unit tests, the log of `tests/e2e/lifecycle.sh`, and the page "try this".
- **What holds when a read misses:** the unpacking into a new empty folder by a process that is not root. Nobody is asked to look at an archive.
- **What it does not hold against:** what the copied files are. A copy out of a VM is data written by the VM; where the person puts it, and what opens or runs it there, is not checked.

### Capabilities

- New: `devvm-cp`.

### Impact

`~/devvm/devvm` (a new `cmd_cp`, the dispatch, `usage`), `README.md`, `design/requirements.md`, `design/spec.md`, `tests/unit/`, `tests/e2e/lifecycle.sh`. `tar` on the workstation and in the VM becomes a named dependency (N7 of devvm's requirements); it is part of Debian's base system, no third party.
