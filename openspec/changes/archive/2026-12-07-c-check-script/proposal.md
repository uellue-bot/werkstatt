# Piece c: `check.sh` for Werkstatt's repository

## For people

Werkstatt's repository gets one command, `./check.sh`, that every later piece runs before it is called ready. It fails when a `[D …]` mark in `design/design.md` names a round the collection of your words does not have, when a file outside `design.md` carries the heading of a design part, or when a test or the lint of built code fails. Nothing changes at your workstation. On today's tree both checks of the text pass.

Nothing is left for you to decide: the details you were asked about are settled by the agent, as you said (answer 69), and listed in this change's `design.md`.

## For agents

Not reviewed by a person. Piece c of `design/plan.md`, section 3. No issue exists for it.

### Why

`design/plan.md`, section 5, makes "the repository's `check.sh`" a step of every piece and says that in this repository it comes with piece c. The design keeps one authoritative text whose every line carries a mark [D 110: 276]; a mark that names no round, or a second "design as it stands", breaks that silently (`design/README.md`, "Rules that keep it in one piece").

### What changes

- A script `check.sh` at the root of the repository, with three parts: the marks, the headings, the tests and lint of what is built (`design/plan.md`, section 3, row c).
- Tests of the two text checks, the first code in this repository.
- A line in `README.md` at the root that names the command.

### Persona and need

The manager (`design/stakeholders.md`), who "judges behaviour instead of reading generated text": a command that fails is read faster than a design text compared by eye. The plan named a script with three checks; that is the whole request. A hook, CI and further checks of the text were not asked for and are not specified.

### Premises nobody confirmed

- The row of the plan is an agent's proposal (it carries no mark). The principal decided that they read this top before the piece is built [D 110: 283]; they did not decide what the check holds.
- "Names a round" is read as: the round's number has a heading `## Round N` in `design/record/debriefs/fmea-collection.md`. The item after the colon is not checked: items are one running sequence, and which round an item belongs to is only in the collection's prose (agent's reading).
- "The heading of a design part" is read as a heading with its number, such as `2. Identity and credentials` (agent's reading; see `design.md` of this change for why).

### Behaviour towards the user

None at the workstation. An agent that builds a piece, and the principal if they run it, see a list of findings and a non-zero exit status.

### Examples

No example of `design/examples.md` (E52 to E66) concerns this piece. Every scenario is marked "(assumed)".

### What it guards, and what it does not

`check.sh` reports; it stops nothing. It is run by the session whose change it checks, so it is a safeguard against honest slips, not a barrier: a session can skip it or change it. What holds when it is missed: the collection of rounds is frozen record, so a wrong mark stays detectable later; no barrier stops a wrong mark from being merged, and the principal's read of a pull request is detection only.

Harmless inputs the real flow must report, planted by the tests in a temporary copy of the tree and so exercised at every run of `check.sh`: a line `[D 999: 1]` in `design/design.md`; a file `design/second.md` with the heading `## 2. Identity and credentials`. The outcome is noted in the output of `check.sh` that each piece's hand-over quotes.

### What was found on today's tree (run by hand, 2026-12-02, commit `3dd197d`)

- **Marks.** `design/design.md` holds 111 groups of `D` marks in square brackets or parentheses; every round they name (1 to 114) has its heading in the collection. Two groups are in parentheses, lines 84 and 90 (answer 12 R). The `L` and `P` marks name existing rounds too, except one `L` without a round (line 38, "L for the rest") and the legend's `[L …]`, `[P …]` (line 8).
- **Headings.** The nine headings `## 0. Premises` to `## 8. Where it lives, and what comes next` occur in one other file, `design/record/debriefs/synthesis/stepback/whole.md`, all nine. With `design/record/` skipped (answer 11 R) nothing is found. Matched without the number, four more are found in the record and one in `GLOSSARY.md` (line 29, a group title "Identity and credentials").

### Capabilities

- New: `repository-check`.

### Not verified

- No lint or test of built code could be tried: no code exists yet.
