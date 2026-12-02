# Design: d4, SSH options devvm sets itself

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02.

## What was checked about `ssh`

With OpenSSH 10.0p2 (Debian 13) on the build machine, 2026-12-02, with `ssh -G` (prints the resolved configuration and connects nowhere) and a configuration file that sets `ForwardAgent yes`, `ForwardX11 yes`, `PermitLocalCommand yes`:

| Tried | Result |
|---|---|
| `-o ForwardAgent=no -o ForwardX11=no -o PermitLocalCommand=no` against the file | all three `no`: an option on the command line holds against the file (`ssh_config(5)`: "the first obtained value will be used") |
| `-o ForwardAgent=no -o ForwardAgent=yes` | `no`: among `-o` options the first holds |
| `-o ForwardAgent=no -A`, and `-A -o ForwardAgent=no` | **`yes` both times: the flag `-A` beats `-o`, in any order.** The same for `-X` |
| `-o ForwardAgent=no -G HOST -tA echo hi` | `yes`: flags after the host count, also inside a group |
| `-o ForwardAgent=no -G HOST -L 8080:localhost:80` | `no` |
| `HOME=<folder with .ssh/config> ssh -G` | the file is not read: `ssh` takes the home folder from the user database, not from `HOME` |

So setting the three options is not enough for `devvm ssh`, which passes the user's arguments on: `-A` has to be caught, and a list of ssh's flags kept in devvm would have to follow ssh.

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The three options go first in `SSH_OPTS` (line 296), so `vm_ssh`, `vm_run` and `vm_git` (line 507) all carry them. | issue 4, sheet D4; D 15, 18 for the aim | yes |
| 2 | `devvm ssh` with arguments of the user first runs `ssh` with the same options and arguments and `-G`, and connects only if the output has `forwardagent no`, `forwardx11 no` and `permitlocalcommand no`. Reason: the table above; ssh parses its own arguments, devvm keeps no copy of ssh's flags. | agent's proposal | yes |
| 3 | A flag for agent forwarding stays, with its warning, on `ssh` only: `--forward-agent` as the first argument after `ssh`. It puts `-o ForwardAgent=yes` before devvm's own options and makes the check of decision 2 expect it. | endorsed lean (answers file, 7 E); the name is the agent's | yes |
| 4 | A site refuses the flag with `DEVVM_SSH_FORWARD_AGENT=0`, read from `site.env` only. With d2 built, this is d2's mechanism with the name always listed; without d2, the value is saved after `site.env` and restored after the environment, as lines 214 and 219 do for the limits. d4 does not wait for d2 (`design/plan.md`, section 3: "needs nothing"). | endorsed lean for the lock (7 E); the rest agent's proposal | yes |
| 5 | No flag for X11 and none for local commands: nobody asked for either. A user who needs X11 from a VM says so, and the flag comes then. | agent's proposal | yes |
| 6 | Port forwardings are not touched. `ClearAllForwardings` would also drop the `-L` the README documents. A `RemoteForward` in the user's configuration still gives a VM a way to a port of the workstation; it is named in the README. | agent's proposal | yes |
| 7 | The warning's text is the README's reason, in one sentence, on standard error. | agent's proposal | yes |

## Questions

- **d4-a (the build can start on the lean):** this changes a default for every user of devvm, also upstream: forwarding from `~/.ssh/config` stops, and `devvm ssh -A`, `-X`, `-Y` fail. Lean: yes for everyone. devvm's own requirement N1 already says "no SSH agent forwarding"; the change makes the code do what the documents say. The other choice is a site setting that switches the three options on.

## Seam with d7

- needs from d7: nothing.
- gives to d7: whatever d7 sends into a VM over SSH (a token on standard input) goes through `vm_ssh` and so carries the three options; `DEVVM_SSH_FORWARD_AGENT=0` is the line a site sets for agent machines.

## Not verified

- An `ssh` older than Debian 13's, or another implementation: `-G` exists since OpenSSH 6.8 (from memory).
- Whether git's own handling of `GIT_SSH_COMMAND` adds options before devvm's (not expected; not tried).
- The scenario with a running agent was not tried on a VM.

## Who builds and who reviews

A piece that guards: code Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test Sonnet 5.5 (`design/plan.md`, section 5).
