# d4: SSH options devvm sets itself

## For people

Every SSH connection devvm makes switches off agent forwarding, X11 forwarding and local commands, whatever `~/.ssh/config` says. `devvm ssh -A`, `-X` and `-Y` are refused. To forward your agent on purpose you type `devvm ssh --forward-agent`, which prints the warning; a site can refuse that too.

To decide: this changes a default for every user of devvm (d4-a). Today the README says "no agent forwarding", while the code passes your SSH configuration and `-A` through. Harmless input: `devvm ssh -A true` must be refused; with `ForwardAgent yes` for all hosts, the VM must see no agent socket.

## For agents

Not reviewed by a person. Serves piece d4 of `design/plan.md`, section 3. Refs uellue-bot/devvm#4.

### Why

"no `ssh -A` 'if possible'" (`design/design.md`, section 1; D 15, 18). While a forwarded session is open, every process of the VM user can use the agent (devvm's README; risk F25 of the design sheet `part-1.md`). At `2649ab5` devvm sets three options about the host key (line 296) and takes everything else from the user's configuration; `devvm ssh` hands arguments that begin with `-` to `ssh` unchanged (lines 475 to 482).

**Documented behaviour and code differ.** `~/devvm/design/requirements.md`, N1, says "no SSH agent forwarding", and `spec.md` says "No agent forwarding". The code does not forward by itself, and does not prevent it either: a `ForwardAgent yes` in `~/.ssh/config` reaches every VM, also during `push` and `fetch`.

### What changes

- `-o ForwardAgent=no -o ForwardX11=no -o PermitLocalCommand=no` first among the options of every connection (issue 4; sheet D4).
- `devvm ssh` checks what `ssh` would do with the given arguments and refuses a connection that would forward an agent or X11 or allow a local command.
- `devvm ssh --forward-agent`, with a warning (answers file, 7 E).
- `DEVVM_SSH_FORWARD_AGENT=0` in `site.env` refuses the flag (answers file, 7 E: "a site's lock ... can refuse it").

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`), whose SSH configuration serves other hosts as well.
- **What the request named:** three options. I read them as the whole ask. Port forwarding (`-L`, `-R`, and such lines in the configuration) is left as it is: the README documents `devvm ssh -L`.
- **Premises nobody confirmed:** the flag's and the setting's names; that there is no flag for X11.

### Behaviour towards the user

Changes for every user: an agent or X11 forwarding set in `~/.ssh/config` no longer applies to devvm's connections; `devvm ssh -A`, `-X`, `-Y` fail with a message that names `--forward-agent`.

### Examples

No example in `design/examples.md` names this piece. Scenarios come from the acceptance of issue 4 and are marked "(assumed)".

### The guard

- **Harmless inputs:** `devvm ssh -A true` (refused before any connection); and with `ForwardAgent yes` for all hosts, `devvm ssh 'echo ${SSH_AUTH_SOCK:-none}'` prints `none`. Noted in the unit tests, in the log of `tests/e2e/lifecycle.sh`, and as two commands on the page "try this".
- **What holds when a read misses:** before an interactive connection devvm asks `ssh` itself what it resolved (`ssh -G`) and refuses unless the three values are `no`; nobody has to read a configuration file.
- **What it does not hold against:** a connection made with plain `ssh` beside devvm; port forwardings; an `ssh` binary on the workstation that is not OpenSSH.

### Capabilities

- New: `devvm-ssh-options`.

### Impact

`~/devvm/devvm` (line 296, `cmd_ssh`, `vm_ssh`, `usage`), `defaults.env`, `README.md`, `design/requirements.md`, `design/spec.md`, `tests/unit/hints.sh`, `tests/unit/ssh_probe.sh`, `tests/e2e/lifecycle.sh`. No new dependency.
