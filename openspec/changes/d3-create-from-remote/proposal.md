# d3: create a VM from a Git remote

## For people

`devvm -n VM create --from REMOTE` makes a VM without a checkout on the workstation. At first use it asks whether you trust the remote's `.devvm/`, as Claude Code asks about a folder, and remembers the answer for that content. A changed `.devvm/` asks again and shows what changed. The copy is kept for the VM's life. The work repository (`--work`, `--branch`) is cloned inside the VM only.

A trial, as you decided (answer 75); no list of remotes. Harmless input: a remote whose `.devvm/commands.sh` prints a marker, and the answer "no"; the marker must never appear on the workstation.

## For agents

Not reviewed by a person. Serves piece d3 of `design/plan.md`, section 3. Refs uellue-bot/devvm#3. It no longer needs d2.

### Why

"A VM is created from the principal's repository, never the bot's fork" (`design/design.md`, section 1; D 27, 31, 34). At `2649ab5` devvm sources `config.env` and `commands.sh` of whatever checkout it is called in, before it knows the command (lines 215 to 218, 301 to 304). The command that continues unfinished work names the fork where the work lies, so the fork's `.devvm/` would run on the workstation (design sheet `part-1.md`, D2). The first try-out starts with "a VM from a repository's remote with nothing shared" (`design/plan.md`, section 4).

### What changes

- `create --from REMOTE [--commit REV] [--work REMOTE] [--branch BRANCH]`, with `-n VM` (issue 3; sheet D2).
- A question at first use in place of a list: "Maybe instead add a 'do you trust this folder / remote' question like Claude does it? and `-y` to override?" (the principal; answers file, 51 P), settled as a trial with "Let's try that!" (75 P): the remembered answer is tied to the content of `.devvm/` at the commit used; a changed definition asks again and shows what changed; `-y` skips the question only for content already trusted; a separate, longer option stands for "trust whatever is there", here `--trust-unread-definition`.
- `DEVVM_TRUSTED_REMOTES`, which the first version of this change had, is gone: "I'm too lazy to maintain sth like that" (51 P). With it go the check that the commit lies on the remote's main branch, and the rule that a site with such a list reads no `.devvm/` from the current folder.
- A stored definition per VM in the pool; later commands on that VM read `.devvm/` from there and from nowhere else (answers file, 6 E).
- For a VM made from a remote: `push` and `fetch` refuse (sheet D3); `test` runs only with `--no-reset`.

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`) at the workstation; and the colleague enrolling an agent account, who meets the question at their first VM.
- **What the request named:** the issue named the split (definition from a trusted remote, work branch apart); the principal named a question in place of a list. I read the question as asked for `create --from` only. The same question for the `.devvm/` of a checkout ("this folder") is not specified here: it would change every command of devvm for every user (design, questions).
- **Premises nobody confirmed:** the option names; where the answers are kept and that an answer is tied to the remote and the content together; what the question shows; that `-n` is required; that the work repository is cloned without credentials at `create`; the refusal of `test` with a reset.

### Behaviour towards the user

None for commands in a checkout. New: the form `create --from`, with its question.

### Examples

No example in `design/examples.md` names this piece (E52 to E57 are the enrolment's; answers file, 3 R). Scenarios come from the acceptance of issue 3 and the walk-through `wt-10` and are marked "(assumed)".

### The guard

- **Harmless inputs:** (1) a remote whose `.devvm/commands.sh` and `config.env` print `d3-marker`, with the answer "no", with no terminal, and with `-y`: the marker appears in no output and no VM is made. (2) A work remote and branch with the same files: the marker appears in no output on the workstation, whatever is answered. Noted in the unit tests and in the log of the test of the whole on the sandbox (`design/plan.md`, section 4).
- **What holds when a read misses:** this guard asks a person, and a "yes" without reading lets the definition run; that is the trial's known weak side, as with Claude Code's question. What still holds then: nothing of a definition is sourced before a "yes" for exactly that content; a later change of the content cannot ride on the old "yes"; the work repository's `.devvm/` is never sourced; and the answers lie in a file of the workstation that no VM can write.
- **What it does not hold against:** a definition trusted without being read (`--trust-unread-definition`, or a quick "y"); whoever can write the answers file or the pool on the workstation; `provision.sh`, which runs in the VM by design.

### Capabilities

- New: `devvm-create-from-remote`.

### Impact

`~/devvm/devvm` (start-up, lines 118 to 304; `cmd_create`; `cmd_destroy`; `cmd_status`; `cmd_test`; `cmd_push`; `cmd_fetch`; `next_steps`; `usage`), `README.md`, `design/requirements.md`, `design/spec.md`, `tests/`. `tar` on the workstation is used for the first time and is to be named in N7 of devvm's requirements; no third-party dependency.
