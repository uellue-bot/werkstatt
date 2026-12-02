# The interface between devvm and a site's enrolment (pieces d7 and 6)

## For people

**Built:** nothing by itself. One table of nine rows says how devvm calls a site's enrolment in an agent machine: what you set in `site.env`, how a named commit of Werkstatt reaches the machine, the call, and what crosses. Pieces d7 and 6 are built against it.

**Changes for you:** four new lines in `site.env`.

**Decided by you:** the workstation sends the tree; the four lines stay in `site.env`.

**To decide (d7-e):** the enrolment's upstream is the remote you typed at `create`. If that is a fork, the fork supplies the session's rules.

## For agents

Not reviewed by a person. Written 2026-12-02 by an agent (Claude Code, Fable 5.2). `Refs uellue-bot/devvm#7`.

**Why.** `design/plan.md`, section 3: devvm issue 7 "is the seam between devvm and the enrolment; its interface is specified first, under one change". This change holds only the interface, capability `enrolment-interface`. The two sides are the changes `d7-devvm-agent-machine` and `6-enrolment-machine-half`; both cite the rows by number and neither restates them.

**Persona.** The manager (`design/stakeholders.md`), who sets the site's lines once.

**What the request named.** Issue 7 asks for "a way for a site to run its own enrolment … without devvm knowing about any of it", with "a repository on the list of trusted remotes …, at a tag, and a script in it". That is the whole of this change; the tag became a named commit (answer 29 R), and the list of trusted remotes is gone (answer 75 P), so the remote is the site's own line and the commit id fixes what runs.

**What changes towards the user.** The lines `DEVVM_ENROL_REMOTE`, `DEVVM_ENROL_COMMIT`, `DEVVM_ENROL_SCRIPT` and `DEVVM_ENROL_PARAMS` in `~/.config/devvm/site.env`.

**Premises nobody confirmed.** Every name and path in the table is an agent's proposal. That parameters travel as a file is a proposal (26 E says "a parameter of the enrolment until the site file exists", not how). That `--upstream` is the remote typed at `create` follows from d3 and is open with the principal (`design.md`, decision 10).

**Must-examples.** None of `design/examples.md` is of the interface alone; the two scenarios come from issue 7's acceptance line and are marked.

**Not a guard.** The interface keeps nothing out by itself. What it must not weaken is row I1 (neither a project nor the environment names what runs in a machine) and row I9 (only the Claude token crosses as a secret); the guards are named in the two changes that build the sides.
