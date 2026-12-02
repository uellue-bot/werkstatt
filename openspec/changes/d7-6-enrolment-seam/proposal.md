# The seam between devvm and the enrolment (pieces d7 and 6)

## For people

**Built:** for an agent machine, `devvm setup-dev` stops copying your git identity, placing your shared Claude token and installing tools. It hands a named commit of Werkstatt to the machine and runs its enrolment there, which sets the bot's identity, a signing key, Claude Code with pinned plugins and a check of incoming commits.

**Changes for you:** one Claude token per machine, made on the workstation and passed as a file. The GitHub token is still typed in the machine, by the runbook.

**To decide:** the four questions at the end of `design.md`; the build can start on the leans.

## For agents

Not reviewed by a person. Written 2026-12-02 by an agent (Claude Code, Fable 5.2).

**Why.** `design/plan.md`, section 3: devvm issue 7 "is the seam between devvm and the enrolment; its interface is specified first, under one change". So this one change holds three capabilities: `enrolment-interface` (the table both sides are held to), `devvm-agent-machine` (piece d7, code in `~/devvm`) and `enrolment-machine-half` (piece 6, code in Werkstatt). `Refs uellue-bot/devvm#7`.

**Persona.** The manager (`design/stakeholders.md`), at the workstation. The colleague enrolling an agent account is served only as far as examples E53 to E56 go.

**What the request named.** Issue 7 names three things devvm puts into a machine (git identity, Claude token, host key) and a missing hook. That is one solution to the need "the principal's identity and credentials stay off agent machines" [D 15; D 37: 99] and "devvm general, Werkstatt specific" (round 27). The answers file settles the rest: the enrolment replaces `setup-dev`'s own installs (1 P); no `devvm setup-bot` (3 R); a Claude token as a file from the workstation (2 E, 31 E); fetched at a named commit (29 R); the check of incoming commits is a command (30 E); the GitHub token typed by hand until piece 7 (31 E).

**What changes towards the user.** For an agent machine: `setup-dev` runs the site's enrolment instead of `guest/setup-dev.sh`; a new flag `--claude-token-file`; `destroy` removes the host key; devvm's hints no longer say "then: claude". In the machine: two new commands, `werkstatt-incoming` and `werkstatt-done`. For other machines nothing changes.

**Premises nobody confirmed** (each an agent's proposal, or a sheet's):

- Every name in the interface table, the paths in the machine, and the names of the two commands.
- The tree travels from the workstation as an archive; the machine does not fetch it (decision 1 of `design.md`).
- Parameters reach the enrolment as a file the site names, until the site file exists (26 E says "a parameter", not how).
- The signing key is made by the machine half (`part-2.md`, section 8 [S]); the rule the check tries is "as a start" [D 97: 250].
- What a machine gets is today's list of `guest/setup-dev.sh`, pinned; a base image is not taken up [W, O].
- How a VM counts as an agent machine is left to piece d2; this change reads one site setting.

**Must-examples.** E55 becomes a scenario of `werkstatt-done`. E53 is met for the Claude token; for the GitHub token it waits for piece 7 (31 E). E54 and E56 (should) are scenarios. E52 and E57 (should) wait for piece 7: they are about the browser steps, which the host half coaches. E64 to E66 are not of this piece.

**The three rows of `design/plan.md`, section 7,** are scenarios of `enrolment-machine-half`: the check of incoming commits; the instruction text from the trusted remote (placed here, specified in the change `3-claudes-home`); no step asks for a secret in a machine's window.

**The guard and its harmless input.** `werkstatt-incoming` is a safeguard: it runs in the machine it restricts, and an agent with root can change it. Harmless input: a commit signed with a throwaway key that is not the machine's, with the message "egg: foreign commit", on a branch of the sandbox's fork; `werkstatt-incoming` on that branch must list it and end non-zero. The outcome is noted in the log of the test of the whole on the build machine, and in real use as a comment on an issue "Guard drills" on `uellue-bot/werkstatt` (an agent's proposal; where such notes go is "a TODO to clarify" [D 94: 238]). **The barrier that holds when the check, or a read, misses:** in the first try-out only the principal's merge of a named commit [D 94: 234, a trial] and that the machine's GitHub token reaches one fork; the watcher and the merge command come with pieces 9 and 10.

**What the machine half cannot prove without pieces 5 and 7** is said once, in `specs/enrolment-machine-half/spec.md`, requirement "The limits are said".

**Size.** Three capabilities, about ten pages: too large to build and review as one. It is specified as one change because the plan asks for the interface under one change; it is built as two pull requests (devvm; Werkstatt) by two agents against the one table, each with its own review. The proposed cut for the archive is at the table: `enrolment-interface` stays the one statement, and `devvm-agent-machine` and `enrolment-machine-half` each become a change that cites it.
