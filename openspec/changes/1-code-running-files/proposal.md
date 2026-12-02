# Proposal: the list of files that run code (piece 1)

## For people

**Built:** a command that takes a repository and two commits and prints which changed files count as code: every file the project has not declared quiet, and quiet files changed in a way that can run something (file mode, link, binary, a skill's command line). It points; it clears nothing.

**For you:** nothing changes until the merge command calls it; you can run it by hand. It gives the drill of your read its marked places, by file.

**Know:** no line of `design.md` carries this piece as your decision; it follows a design sheet.

**To decide:** nothing; your answers of 2026-12-02 are taken in.

## For agents

Not reviewed by a person. Piece 1 of `design/plan.md`, section 3; lane Werkstatt; no issue exists for it on a working tracker. Sources are named at each statement; "[S]" is a design sheet's proposal, "agent's proposal" is this text's own.

## Why

- **The need:** "Highlight code sections for human review that deserve special attention" (the principal, round 13; `design/requirements.md`, 3.2.7). The list is one solution to it, at the level of files, proposed by the sheet (`design/record/debriefs/synthesis/part-4.md`, section 2) [S].
- **Persona:** the manager (`design/stakeholders.md`), who reads a diff that an agent wrote.
- **What the request named:** the plan names "the list of files that run code"; `openspec/stage-3-answers.md`, 16 and 18 (E), say it follows the sheet. I read that as the whole ask for this piece. The callers (merge command, enrolment's host half, the look before a foreign branch, `devvm test`) are other pieces.
- **Standing of the sources:** `design/design.md` has no line on this piece. The sheet records one decision that touches it, "the list that counts goes into the merge command" (round 50, item 125, in the sheet's top); everything else is the sheet's proposal, endorsed as a basis by answers 16 and 18.

## What Changes

- A command in Werkstatt's repository that, for a git repository, a base commit and a head commit, prints the changed files that count as code, each with the reason, and the number of quiet files.
- A way for a project to declare its quiet paths, read from the base commit and never from the head [S; `security-pass/items-B.md`, M3-b].
- Werkstatt's own declaration of quiet paths.
- **Behaviour towards the user:** new command; no existing behaviour changes.

## Premises nobody confirmed

- The whole of the sheet's section 2: quiet paths named by the project and everything else code (the sheet's check, A11); the rules by kind and by content; the list read from `main` [S].
- That files a session loads at its start are never quiet (`security-pass/items-B.md`, M3-b: an agent's rule).
- Confirmed since, by the principal's reply on `uellue-bot/werkstatt` issue 14 (`openspec/stage-3-answers.md` on the branch `build`, answers 65 and 66, P): the git attribute, as a trial; the version-only rule left out; marks by file.
- The length from which an encoded run counts (agent's proposal).

## Examples

No example of `design/examples.md` (E52 to E66) is about this piece, so every scenario is marked "(assumed)" and cites the sheet. No must-example is left without a scenario.

## The guard

The piece reports and keeps nothing out. **Harmless input the real flow must report:** a branch whose one commit adds a line to the project's quiet declaration that covers a script, and changes that script by one comment line; the command must list both files as code. **Where the outcome is noted:** in the printout of the caller; until a caller exists, in the report of the test of the whole on the build machine (the agent's decision, listed below). **What holds when the read misses:** nothing of this piece. The barriers are elsewhere: the bot's token cannot write to the principal's repository, and the merge is the principal's act on the commit they read [D 50: 124, 131].

## What it leaves out, and why

- **"A change that only raises the version string counts as quiet"** (sheet, section 2). Left out: a line `"version": …` can also pin a dependency, so the rule needs each project to name which file holds its own version; and no caller of the first try-out meets the noise it removes. The principal: "yes!" (answer 65, P).
- **The report of invisible and bidirectional characters** (sheet, section 2, a lean). Left out: the sheet asks to look for an existing tool before a line is written, and that lookup is not done.
- **Imports of an instruction file** as never quiet (M3-b names "anything they import"). Left out: it needs a parser of `@` imports; the named instruction files themselves are covered.
- **A form of output for another program.** No caller exists yet.

## Questions, as answered

Source: `openspec/stage-3-answers.md` on the branch `build`, "The principal's reply on issue 14" (P, 2026-12-02, not recorded as rounds). No question is open.

- **1-a** Quiet paths are a git attribute in `.gitattributes`: "I like it, let's try!" (answer 65). A trial.
- **1-b** The version-only rule is left out: "yes!" (answer 65).
- **1-c** For the drill of the principal's read, marked files are enough: "ok!" (answer 66).
- **1-d** Where the outcome of a guard's trial on the workstation is noted is decided with the first caller. Decided by the agent and listed, as the answers file has it for a question of detail (answer 69).
- The piece is built as a guard: "Ok!" (answer 68).

## Capabilities

### New Capabilities

- `code-running-files`: splitting the changed files between two commits into files that count as code and quiet files.

### Modified Capabilities

None.

## Impact

- New code in `uellue-bot/werkstatt`: one command and its tests; a `.gitattributes` at the root.
- No change to devvm or the skills repository. Their quiet declarations come with their first caller.
- Needs git 2.40 or later (the option `--source` of `git check-attr`); the build machine has 2.47.3.
