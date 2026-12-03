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
| 3 | Agent forwarding is off and `-A` refused by default; one line in `site.env` allows `-A`; the refusal says which line and, in one sentence, why forwarding into a VM is seldom a good idea. No second option name. | the principal (answers file, 49 P and 49a P) | yes |
| 4 | The line is `DEVVM_SSH_FORWARD_AGENT=1`; the default in `defaults.env` is 0. It is read from `site.env` only: the value is saved after `site.env` and restored after the project's file and the environment, as lines 214 and 219 do for the limits. Reason: "the workstation's settings" allow it, not a project and not a variable left exported (D 8). This holds against a project's file that only sets values; for an agent machine the refusal of 4c does not depend on this line. | the name and the mechanism are the agent's | yes |
| 4a | How devvm tells `-A` from the user's configuration: its own `-o ForwardAgent=no` comes first and beats the configuration file and any later `-o`; only the flag `-A`, alone or in a group, beats it (table above). So `forwardagent` other than `no` in the output of `ssh -G` means the person typed `-A`. Where the line allows it, devvm prints the warning and connects; otherwise it refuses. A plain `devvm ssh` never forwards, on any site. | agent's proposal, from what was tried | yes |
| 4b | The refusal, on standard error: `devvm ssh -A is refused: agent forwarding into a VM is off. To allow it on this workstation, add DEVVM_SSH_FORWARD_AGENT=1 to <site.env>.` and the sentence `While such a session is open, every process in the VM can use your keys.` The builder may polish the words; both parts stay. | the principal for the content (49a P); the wording is the agent's | yes |
| 4c | Into a VM marked as an agent machine, `-A` is refused whatever the line in `site.env` says; there is no way out short of an ordinary VM. The mark is read as d7 stores it; this change does not define it. Until d7 is built, no VM carries the mark and this rule has no case. | the principal's switch (answers file, 76 P); that the mark implies no forwarded agent is the build session's statement of it | yes |
| 5 | Nothing allows X11 or local commands: nobody asked for either. A user who needs X11 from a VM says so, and a line comes then. | agent's proposal | yes |
| 6 | Port forwardings are not touched. `ClearAllForwardings` would also drop the `-L` the README documents. A `RemoteForward` in the user's configuration still gives a VM a way to a port of the workstation; it is named in the README. | agent's proposal | yes |
| 7 | The warning when `-A` is allowed is one line on standard error, the sentence of 4b. | the principal: "Warning on `-A` would be enough IMO." (answers file, 49 P); that it is one line, and its wording, are the agent's | yes |

## Questions

None open. d4-a (a changed default for every user of devvm) is answered by 49a P: "Make the state off, refused the default". For devvm's other maintainers it stays a point of the pull request upstream, which is the principal's to open.

## Seam with d7

- needs from d7: the mark of an agent machine, stored with the VM for its life, and one way for `cmd_ssh` to ask "is this VM an agent machine?" (`d7-devvm-agent-machine` defines both).
- gives to d7: whatever d7 sends into a VM over SSH (a token on standard input) goes through `vm_ssh` and so carries the three options; the refusal of `-A` into an agent machine, so that d7 need not specify it again.

## Not verified

- An `ssh` older than Debian 13's, or another implementation: `-G` exists since OpenSSH 6.8 (from memory).
- Whether git's own handling of `GIT_SSH_COMMAND` adds options before devvm's (not expected; not tried).
- The scenario with a running agent was not tried on a VM.

## Who builds and who reviews

A piece that guards: code Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test Sonnet 5.5 (`design/plan.md`, section 5).
