# What devvm puts into an agent machine (piece d7)

## For people

**Built:** `devvm create --agent NAME` makes an agent machine, marked for its life. It shares no folder, gets no forwarded SSH agent, none of your git identity and not the shared Claude token, and a new SSH host key when re-created. `devvm setup-dev` runs your site's enrolment there.

**Changes for you:** `--agent` at `create`, or the line `DEVVM_AGENT_DEFAULT=1` in `site.env` and `--no-agent` for the other kind; a Claude token per machine with `devvm setup-dev --claude-token-file FILE`. Ordinary VMs stay as they are.

**Decided by you:** the switch above; a left-over shared-token line stops `setup-dev` for an agent machine.

## For agents

Not reviewed by a person. Written 2026-12-02 by an agent (Claude Code, Fable 5.2). Code in `~/devvm`. `Refs uellue-bot/devvm#7`. The call of the enrolment is the change `d7-6-enrolment-interface`; this change cites its rows and does not restate them.

**Persona.** The manager (`design/stakeholders.md`); for E54 also the colleague enrolling an agent account.

**What the request named.** Issue 7 names three things devvm puts into a machine and one hook. They are one solution to "the principal's keys and mail stay off agent machines" [D 15; D 37: 99] with "devvm general, Werkstatt specific" (round 27). Answer 1 P adds that the enrolment replaces `setup-dev`'s own installs; answer 3 R that there is no `devvm setup-bot` now; answer 54 P that a set `DEVVM_CLAUDE_TOKEN_FILE` stops `setup-dev` for an agent machine; answers 74 P and 76 P how a VM becomes an agent machine and that the mark, not devvm's default, turns sharing off.

**What changes towards the user.** `create --agent` and `--no-agent`, and `DEVVM_AGENT_DEFAULT` in `site.env`. For an agent machine: nothing shared, no forwarded SSH agent; no identity copied; `setup-dev --claude-token-file`; `setup-dev` stops where it ran `guest/setup-dev.sh`; `destroy` removes the host key; the hints after `create` and `setup-dev` no longer say "then: claude".

**Premises nobody confirmed.**

- The mark is kept in the VM's libvirt metadata (`design.md`, decision 9). The lock that keeps a project's `config.env` from setting `DEVVM_AGENT_DEFAULT` is piece d2's.
- `create --agent` stops on a bind mount of a workstation folder.
- `setup-dev` on an agent machine without an enrolment named stops; it does not fall back to its own installs.

**Must-examples.** E54 (should) is met by the requirement "An agent machine shares nothing with the workstation". E53 (must) is met on devvm's side for the Claude token: on standard input, never an argument. E52, E55, E56 and E57 are not devvm's: E55 and E56 are scenarios of the change `6-enrolment-machine-half`, E52 and E57 wait for piece 7.

**Not a guard, with one refusal.** devvm keeps the principal's identity and the shared token out of agent machines by not placing them; what it refuses is a project that names the enrolment, and the shared token line. Harmless input: a project's `.devvm/config.env` with the line `DEVVM_ENROL_SCRIPT=egg.sh`; `setup-dev` must run the site's script and say that the project's line was ignored. The outcome is noted in devvm's unit tests and in the log of the test of the whole. The barrier behind it: `.devvm/` is read from a trusted remote only (piece d3).
