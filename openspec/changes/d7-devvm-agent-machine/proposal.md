# What devvm puts into an agent machine (piece d7)

## For people

**Built:** for an agent machine, devvm no longer copies your git name and e-mail into it, no longer places the one shared Claude token, and makes a new SSH host key when the machine is re-created. `devvm setup-dev` runs the enrolment your site names instead of its own installs.

**Changes for you:** a Claude token per machine, passed with `devvm setup-dev --claude-token-file FILE`. Machines that are not agent machines stay as they are.

**Decided by you:** a left-over shared-token line in `site.env` stops `setup-dev` for an agent machine. **Still open:** how a machine is marked as an agent machine.

## For agents

Not reviewed by a person. Written 2026-12-02 by an agent (Claude Code, Fable 5.2). Code in `~/devvm`. `Refs uellue-bot/devvm#7`. The call of the enrolment is the change `d7-6-enrolment-interface`; this change cites its rows and does not restate them.

**Persona.** The manager (`design/stakeholders.md`); for E54 also the colleague enrolling an agent account.

**What the request named.** Issue 7 names three things devvm puts into a machine and one hook. They are one solution to "the principal's keys and mail stay off agent machines" [D 15; D 37: 99] with "devvm general, Werkstatt specific" (round 27). Answer 1 P adds that the enrolment replaces `setup-dev`'s own installs; answer 3 R that there is no `devvm setup-bot` now; answer 54 P that a set `DEVVM_CLAUDE_TOKEN_FILE` stops `setup-dev` for an agent machine.

**What changes towards the user.** For an agent machine: no identity copied; `setup-dev --claude-token-file`; `setup-dev` stops where it ran `guest/setup-dev.sh`; `destroy` removes the host key; the hints after `create` and `setup-dev` no longer say "then: claude".

**Premises nobody confirmed.**

- How a VM counts as an agent machine: one site setting, here `DEVVM_AGENT_MACHINE=1`; the name and the lock against a project's `config.env` are piece d2's. This is not settled.
- `setup-dev` on an agent machine without an enrolment named stops; it does not fall back to its own installs.

**Must-examples.** E54 (should) is a scenario. E53 (must) is met on devvm's side for the Claude token: on standard input, never an argument. E52, E55, E56 and E57 are not devvm's: E55 and E56 are scenarios of the change `6-enrolment-machine-half`, E52 and E57 wait for piece 7.

**Not a guard, with one refusal.** devvm keeps the principal's identity and the shared token out of agent machines by not placing them; what it refuses is a project that names the enrolment, and the shared token line. Harmless input: a project's `.devvm/config.env` with the line `DEVVM_ENROL_SCRIPT=egg.sh`; `setup-dev` must run the site's script and say that the project's line was ignored. The outcome is noted in devvm's unit tests and in the log of the test of the whole. The barrier behind it: `.devvm/` is read from a trusted remote only (piece d3).
