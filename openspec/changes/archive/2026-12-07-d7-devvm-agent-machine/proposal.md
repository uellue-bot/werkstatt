# What devvm puts into an agent machine (piece d7)

## For people

**Built:** `devvm -n VM create --agent --from REMOTE` makes an agent machine. It gets no shared folder, forwarded SSH agent, git identity of yours or shared Claude token. `devvm setup-dev` runs your site's enrolment there.

**Changes for you:** agent machines need `--from`. `create` says what it shares before it creates, for every VM. `devvm setup` asks for the default kind and the bot's login, and keeps your other `site.env` lines.

**Decided by you:** the switch; the bot's fork is warned about, not refused; d2's one line moves here. **Not yet read by you:** `setup` no longer asks "overwrite?".

## For agents

Not reviewed by a person. Written 2026-12-02 by an agent (Claude Code, Fable 5.2). Code in `~/devvm`. `Refs uellue-bot/devvm#7`, and `Refs uellue-bot/devvm#2` for what `create` prints about shared folders. The call of the enrolment is the change `d7-6-enrolment-interface`; this change cites its rows and does not restate them.

**Persona.** The manager (`design/stakeholders.md`); for E54 also the colleague enrolling an agent account.

**What the request named.** Issue 7 names three things devvm puts into a machine and one hook. They are one solution to "the principal's keys and mail stay off agent machines" [D 15; D 37: 99] with "devvm general, Werkstatt specific" (round 27). Answer 1 P adds that the enrolment replaces `setup-dev`'s own installs; answer 3 R that there is no `devvm setup-bot` now; answer 54 P that a set `DEVVM_CLAUDE_TOKEN_FILE` stops `setup-dev` for an agent machine; answers 74 P and 76 P how a VM becomes an agent machine and that the mark, not devvm's default, turns sharing off; answer 78 P that the bot's fork may be the source of an agent machine, with a warning; answer 79 P that this change takes the one requirement of the withdrawn piece d2 (issue 2: `create` says what it shares before it creates).

**What changes towards the user.** `devvm -n VM create --agent --from REMOTE` and `--no-agent`; `create --agent` without `--from` is refused; `DEVVM_AGENT_DEFAULT` in `site.env`, which `devvm setup` asks for; a second `devvm setup` no longer replaces `site.env` whole, asks no "exists, overwrite?", and says which lines it changed. `DEVVM_AGENT_ACCOUNT` in `site.env`, asked by `setup` when agent machines are the default. For every VM, `create` prints the shared folders, each as "read-only" or "writable", or that nothing is shared, before it creates anything. For an agent machine, commands read no `.devvm/` of the current folder. For an agent machine: nothing shared, no forwarded SSH agent; no identity copied; `setup-dev --claude-token-file`; `setup-dev` stops where it ran `guest/setup-dev.sh`; `destroy` removes the host key; the hints after `create` and `setup-dev` no longer say "then: claude".

**Premises nobody confirmed.**

- The mark is kept in the VM's libvirt metadata (`design.md`, decision 9).
- `create --agent` requires `--from`; the mark is read before any project file; a marked VM never gets the current folder's `.devvm/`; the mark fails closed (the directing session's decisions after a review, `design.md`, 8a to 8d).
- The name `DEVVM_AGENT_ACCOUNT` and that `setup` asks for it (the directing session, 2026-12-03).
- `create --agent` stops on a bind mount of a workstation folder.
- `devvm setup` keeps the lines of an existing `site.env` that it does not ask about, drops "exists, overwrite?", and does not ask about agent forwarding (the directing session's proposals).
- `setup-dev` on an agent machine without an enrolment named stops; it does not fall back to its own installs.

**Must-examples.** E54 (should) is met by the requirement "An agent machine shares nothing with the workstation". E53 (must) is met on devvm's side for the Claude token: on standard input, never an argument. E52, E55, E56 and E57 are not devvm's: E55 and E56 are scenarios of the change `6-enrolment-machine-half`, E52 and E57 wait for piece 7.

**The guard and its harmless inputs.** This change is a barrier on the workstation: it keeps the principal's identity, shared token, SSH agent and folders out of agent machines, and the machine cannot reach the mark. Two harmless inputs, each a scenario:

- Sharing: `create --agent --from REMOTE` under devvm's default `DEVVM_SHARE_WORKSPACE=1`, in a folder that holds a file `egg`; the machine must have no mount of the workstation and no `egg`.
- A checkout's files: a current folder whose `.devvm/commands.sh` defines `virsh() { echo egg; }` and whose `config.env` allows agent forwarding; `devvm -n VM ssh -A true` on an agent machine must be refused and the file never sourced.

The outcomes are noted in devvm's unit tests and in the log of the test of the whole. **What it does not hold against:** the definition stored for the VM is code on the workstation and can do anything there. **The barrier behind it** is the question of the change `d3-create-from-remote` about that definition's content; when a person answers it unread, nothing holds.
