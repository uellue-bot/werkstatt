# d3: create a VM from a Git remote

## For people

`devvm -n VM create --from REMOTE` makes a VM without a workstation checkout. It asks once whether you trust the remote's `.devvm/`; changed content asks again and shows the change. The work repository is cloned inside the VM only.

**Decided by the principal (answer 78):** the bot's fork is not refused. The question always names the remote and its owner; for the bot's account it says so and what follows: agents write the fork's branches, and the session's rules and "from upstream" then come from it.

Harmless input: a commit message that tries to become code in a trusted `.devvm/`.

## For agents

Not reviewed by a person. Serves piece d3 of `design/plan.md`, section 3. Refs uellue-bot/devvm#3. Piece d2, which it once needed, is withdrawn (D 117: 297).

### Why

"A VM is created from the principal's repository, never the bot's fork" (`design/design.md`, section 1; D 27, 31, 34). At `2649ab5` devvm sources `config.env` and `commands.sh` of whatever checkout it is called in, before it knows the command (lines 215 to 218, 301 to 304). The command that continues unfinished work names the fork where the work lies, so the fork's `.devvm/` would run on the workstation (design sheet `part-1.md`, D2). The first try-out starts with "a VM from a repository's remote with nothing shared" (`design/plan.md`, section 4).

### What changes

- `create --from REMOTE [--commit REV] [--work REMOTE] [--branch BRANCH]`, with `-n VM` (issue 3; sheet D2). With the agent switch of `d7-devvm-agent-machine` the one form is `devvm -n VM create --agent --from REMOTE`; `create --agent` requires `--from` (answers file, 5 E), and an agent machine always has a stored definition.
- A question at first use in place of a list: "Maybe instead add a 'do you trust this folder / remote' question like Claude does it? and `-y` to override?" (the principal; answers file, 51 P), settled as a trial with "Let's try that!" (75 P): the remembered answer is tied to the content of `.devvm/` at the commit used; a changed definition asks again and shows what changed; `-y` skips the question only for content already trusted; a separate, longer option stands for "trust whatever is there", here `--trust-unread-definition`.
- No refusal of the bot's fork; the question says what is what: "That is my preference. Warn, say what is what, but no refusal. Especially for testing this will be legitimate. And no matter who created the repository, I have to think and check that it is safe. Also, we have these monitoring scripts as an additional safeguard, and also general monitoring of bot activities." (the principal; D 117: 296; answers file, 78). This replaces "never the bot's fork" (D 27, 31, 34) as far as devvm goes. devvm knows the bot's account from the line `DEVVM_AGENT_ACCOUNT=<login>` in `site.env`, which `d7-devvm-agent-machine` defines; without the line the question names the owner and no more.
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

- **Harmless input found by the review (finding V1), reproduced on 2026-12-02 with git 2.47.3:** the trusted `.devvm/commands.sh` holds `# stamp: $Format:%b$`, the repository's root `.gitattributes` holds `.devvm/commands.sh export-subst`, and a later commit that changes no file of `.devvm/` has `echo INJECTED-ON-WORKSTATION` in its message. The tree id of `.devvm/` is the same for both commits, so nothing is asked; the stored `commands.sh` must hold the line with `$Format:%b$` unchanged and no `echo`. Noted in the unit tests.
- **Further harmless inputs:** (1) a remote whose `.devvm/commands.sh` and `config.env` print `d3-marker`, with the answer "no", with no terminal, and with `-y`: the marker appears in no output and no VM is made. (2) A work remote and branch with the same files: the marker appears in no output on the workstation, whatever is answered. Noted in the unit tests and in the log of the test of the whole on the sandbox (`design/plan.md`, section 4).
- **What holds when a read misses:** this guard asks a person, and a "yes" without reading lets the definition run; that is the trial's known weak side, as with Claude Code's question. A trusted definition is code on the workstation and can do anything there, also to devvm's own settings and to how devvm reads the mark of an agent machine; so the guard is this question and nothing after it. What still holds then: nothing of a definition is sourced before a "yes" for exactly that content, and what is stored is checked, file by file, against the ids that were trusted; a later change of the content cannot ride on the old "yes"; the work repository's `.devvm/` is never sourced; and the answers lie in a file of the workstation that no VM can write.
- **What it does not hold against:** a definition trusted without being read (`--trust-unread-definition`, or a quick "y"); whoever can write the answers file or the pool on the workstation; `provision.sh`, which runs in the VM by design.

### Capabilities

- New: `devvm-create-from-remote`.

### Impact

`~/devvm/devvm` (start-up, lines 118 to 304; `cmd_create`; `cmd_destroy`; `cmd_status`; `cmd_test`; `cmd_push`; `cmd_fetch`; `next_steps`; `usage`), `README.md`, `design/requirements.md`, `design/spec.md`, `tests/`. No new dependency: the definition is written with git alone (the first version used `tar`).
