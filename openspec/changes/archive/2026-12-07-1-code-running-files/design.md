# Design: the list of files that run code (piece 1)

Not reviewed by a person. Marks as in `design/design.md`; "[S]" is the sheet `design/record/debriefs/synthesis/part-4.md`, section 2; "E" is an endorsed lean of `openspec/stage-3-answers.md`.

## Context

- Nothing of Werkstatt is built; this is among its first code. The plan gives "git on a bare repository" as what the piece needs first (`design/plan.md`, section 3). Checked on the build machine on 2026-12-02 with git 2.47.3, in a scratch bare clone: `git diff --raw -z --no-renames` shows a changed file mode (`100644 100755`) and a symbolic link (`120000`); `git diff --numstat` shows a binary file as `-	-`; `git check-attr --source=<commit>` reads an attribute from a named commit without a working tree; `git log --format=%s` prints a subject's escape bytes as they are. Not tried: a submodule's entry, which git stores with the mode `160000`; it decides where code comes from and counts as code by kind (review of 2026-12-02, V18; the test of its scenario shows the mode in the raw diff).
- No caller exists in the first try-out. The first use the building order foresees is by hand, before the button merge of Werkstatt's own next pull request (`wt-09`, table of pieces).
- The drill of the principal's read "needs first: a section that is marked (the list of files that run code, piece 1, or a code owners file)" (`security-pass/for-the-plan.md`, section 3b). **This piece provides that mark at the level of files:** once a repository has a quiet declaration, every file outside it is a marked place, and the command says for any change whether it touches one. It marks no section inside a file. The principal's words name "a code section that we configured as needing special attention with the code owner marks" [D 101: 253]; files are enough: "ok!" (answer 66, P).

## Goals / Non-Goals

**Goals:** the behaviour of `specs/code-running-files/spec.md`; Werkstatt's own quiet declaration.

**Non-Goals:** the callers; a report of invisible characters; the version-only rule; quiet declarations for devvm and the skills repository; any judgement of what a listed file does.

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The project names quiet paths; everything else is code | E (answers 16, 18), from [S] | yes |
| 2 | The quiet paths are the git attribute `werkstatt-quiet`, set in `.gitattributes` and read with `git check-attr --source=<base>`. Why: git's own path matching and an existing format instead of a parser of our own. Against it: every `.gitattributes` at any depth counts, and git also reads the repository's `info/attributes` and the user's attributes file | the principal, as a trial: "I like it, let's try!" (answer 65, P) | yes, at the cost of the reading code and each project's declaration |
| 3 | The command reads attributes from the base commit only and switches off the user's and the repository's own attribute files. To verify while building: that `-c core.attributesFile=/dev/null` and an empty `info/attributes` leave only the tree's files in effect | agent's proposal, for "never from the branch" [S] | yes |
| 4 | The caller passes upstream's `main` as the base; the command does not find `main` itself. The diff is from the merge base of base and head to the head, which is what a pull request's page shows | agent's proposal | yes |
| 5 | Renames are not followed (`--no-renames`), so that a move into a quiet path shows the old path | agent's proposal | yes |
| 6 | An encoded run counts from 200 characters of base64 or hexadecimal without a break. The number is a first value; task 3.3 measures it against the history of the three repositories | agent's proposal | yes |
| 7 | A skill file is a file named `SKILL.md`; the frontmatter is the block between the first two `---` lines | agent's proposal, from [S] and the skills page as the sheet's check read it | yes |
| 8 | Git is called with external diff programs and text conversion off (`--no-ext-diff`, `--no-textconv`) and with no hooks path; nothing is checked out | agent's proposal, for "runs nothing of the branch" [S] | no reason to reverse |
| 9 | Python with the standard library, and git; no other package | [S] (`part-4.md`, section 7), an agent's proposal | yes |
| 10 | The command lies in `bin/` of Werkstatt's repository under the name `werkstatt-code-files`; no common entry command is made for it. The name is free to change with the names of piece 3 (answer 25 is open) | agent's proposal | yes |
| 11 | Werkstatt's own declaration: `design/record/**`, `design/research/**` and `design/walkthroughs/**` are quiet. Not `design/runbooks/` (commands a person runs) and not `openspec/` (read by a tool) | agent's proposal | yes |
| 12 | The version-only rule of the sheet is left out | the principal: "yes!" (answer 65, P) | yes |
| 13 | The marks for the drill are whole files | the principal: "ok!" (answer 66, P) | theirs |
| 14 | The piece is built as a guard | the principal: "Ok!" (answer 68, P) | theirs |
| 15 | The outcome of the harmless input is noted in the report of the test of the whole; where a trial on the workstation is noted is decided with the first caller | the agent, listed and not asked (answer 69) | yes |

## Questions that block, and assumptions to start on

Nothing blocks and no question is open. "Answer N, P" in this file is the principal's reply on `uellue-bot/werkstatt` issue 14, as `openspec/stage-3-answers.md` on the branch `build` gives it; the replies are not recorded as rounds.

## Who builds and who reviews

The table of `design/plan.md`, section 5, lists as guards the enrolment, the key list, the watcher, the merge command and the reading helper; this piece is not on it. It is one of the looks from outside a VM and its output reaches the principal's terminal, so it is built as a guard (the principal: "Ok!", answer 68, P): code on Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test on Sonnet 5.5.

## Risks / Trade-offs

- **A harmful line in a listed file, or in ordinary code, is not found.** The list says which files to read, not what is in them [S].
- **A quiet declaration that is too wide hides code.** The declaration is read from the base, so widening it is itself a listed change; the first declaration of a project is the principal's read.
- **In Werkstatt and devvm nearly every file runs code,** so the list shortens little there (`part-4.md`, section 7).
- **Not verified:** how git treats `info/attributes` under `--source` (decision 3); the frontmatter keys of a skill against Claude Code's documentation (taken from the sheet's check of 2026-12-01).
