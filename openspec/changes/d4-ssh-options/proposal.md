# d4: SSH options devvm sets itself

## For people

Every SSH connection of devvm switches off agent forwarding, X11 and local commands, against `~/.ssh/config` too. `devvm ssh -A` is refused by default; the refusal names the one line in `site.env` that allows it and says why forwarding into a VM is seldom a good idea. With that line, `-A` forwards and prints a one-line warning, except into an agent machine, where it is always refused. `-X` and `-Y` are refused.

Decided by the principal (answers 49, 49a, 76); nothing left to decide. Harmless input: `devvm ssh -A true` must be refused; with `ForwardAgent yes` for all hosts, the VM must see no agent socket.

## For agents

Not reviewed by a person. Serves piece d4 of `design/plan.md`, section 3. Refs uellue-bot/devvm#4.

### Why

"no `ssh -A` 'if possible'" (`design/design.md`, section 1; D 15, 18). While a forwarded session is open, every process of the VM user can use the agent (devvm's README; risk F25 of the design sheet `part-1.md`). At `2649ab5` devvm sets three options about the host key (line 296) and takes everything else from the user's configuration; `devvm ssh` hands arguments that begin with `-` to `ssh` unchanged (lines 475 to 482).

**Documented behaviour and code differ.** `~/devvm/design/requirements.md`, N1, says "no SSH agent forwarding", and `spec.md` says "No agent forwarding". The code does not forward by itself, and does not prevent it either: a `ForwardAgent yes` in `~/.ssh/config` reaches every VM, also during `push` and `fetch`.

### What changes

- `-o ForwardAgent=no -o ForwardX11=no -o PermitLocalCommand=no` first among the options of every connection (issue 4; sheet D4).
- `devvm ssh` checks what `ssh` would do with the given arguments and refuses a connection that would forward an agent or X11 or allow a local command.
- `devvm ssh -A` is refused unless `site.env` has `DEVVM_SSH_FORWARD_AGENT=1`; then it forwards, with a warning. "Make the state off, refused the default, and say how to enable when refused, and short reference why that is maybe not the best idea." (the principal; answers file, 49a P, which is later than 49 and 7 E).
- Into a VM marked as an agent machine (`create --agent`, defined in `d7-devvm-agent-machine`), `-A` is refused whatever that line says (answers file, 76 P: one switch, whose mark implies no forwarded SSH agent).
- No second option name: "If people want to forward, they will forward, no matter what we call it" (answers file, 49 P). A `--forward-agent` option, which the first version of this change had, is not built.

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`), whose SSH configuration serves other hosts as well.
- **What the request named:** three options. I read them as the whole ask. Port forwarding (`-L`, `-R`, and such lines in the configuration) is left as it is: the README documents `devvm ssh -L`.
- **Premises nobody confirmed:** the setting's name; the wording of the refusal and of the warning; that nothing allows X11.

### Behaviour towards the user

Changes for every user: an agent or X11 forwarding set in `~/.ssh/config` no longer applies to devvm's connections; `devvm ssh -X` and `-Y` fail; `devvm ssh -A` fails until the workstation's `site.env` allows it, with a message that names the line.

### Examples

No example in `design/examples.md` names this piece. Scenarios come from the acceptance of issue 4 and are marked "(assumed)".

### The guard

- **Harmless inputs:** `devvm ssh -A true` (refused before any connection); and with `ForwardAgent yes` for all hosts, `devvm ssh 'echo ${SSH_AUTH_SOCK:-none}'` prints `none`. Noted in the unit tests, in the log of `tests/e2e/lifecycle.sh`, and as two commands on the page "try this".
- **What holds when a read misses:** before an interactive connection devvm asks `ssh` itself what it resolved (`ssh -G`) and refuses unless the three values are `no` (agent forwarding may be on only where `site.env` allows it and the person typed `-A`); nobody has to read a configuration file.
- **What it does not hold against:** a connection made with plain `ssh` beside devvm; port forwardings; an `ssh` binary on the workstation that is not OpenSSH.

### Capabilities

- New: `devvm-ssh-options`.

### Impact

`~/devvm/devvm` (line 296, `cmd_ssh`, `vm_ssh`, `usage`), `defaults.env`, `README.md`, `design/requirements.md`, `design/spec.md`, `tests/unit/hints.sh`, `tests/unit/ssh_probe.sh`, `tests/e2e/lifecycle.sh`. No new dependency.
