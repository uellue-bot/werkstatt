# Brief for the step back over the whole Werkstatt design (private)

Written by the agent on 2026-12-02 for a fresh session. Not reviewed by a person. Brought up to date on 2026-12-02 after round 87, in which the principal gave the go and agreed the ceiling of $50 (item 185). The principal is at the desk or reachable: questions are allowed, in batches, numbered on from **211**.

## 1. What it is, in the principal's words

- Round 19: "Probably draft and flesh them out one by one, and then take a step back and look at the whole picture again?"
- Round 77, on where the implementation is done: "let's not start now, but finish what we do here, then properly cook a plan."

So the step back ends the design work on paper. It does not plan the building and builds nothing. Its result is what a plan can start from.

## 2. Where things stand

- Seven sheets exist (`part-1.md` to `part-7.md`), each a proposal with the principal's decisions marked. `RESUME.md` says per part what is decided and what each hands "to the step back".
- A night of walk-throughs ran the design against real work (`walkthroughs/REPORT.md`; 380 findings in 36 clusters in `walkthroughs/findings.md`; an independent look in `walkthroughs/review.md`; 22 proposals in `walkthroughs/proposals.md`).
- The principal answered its questions in rounds 76 to 87 of `../fmea-collection.md`. Several answers **override the sheets**, and the sheets were not edited: whom the design protects against (170), the principal's own access (173), rebuilding history and dropping branches (169, 184), the token period (174), who owns what a VM gets (175), relying on the merge command and the watcher (176), no copy of a VM (177), forks of other people's projects (178), references that name the tracker (186), parallel work on one fork (187), a candidate tried before the merge (189), the agent's role upstream (190, 191), the eval suites as a gate and where it applies (188, 196), what moves from the skills repository to Werkstatt and to devvm (209, 210).
- **The record is public since round 86:** branch `design-record` of `uellue-bot/werkstatt`, under `design/record/`, with thirteen Werkstatt files from the skills repository under `design/`. No pull request to `uellue/werkstatt` yet. It is a snapshot that ends with round 83. What was left out and why is in rounds 81 to 86 and in that branch's `design/record/README.md` (the clone is at `/home/dev/work/werkstatt`).
- Security is handled in a separate pass (round 74). In round 81 the principal allowed the FMEA files and the risk tables to be read again ("reading the FMEAs and risk tables should be OK now"); that was said for the publication, and this brief reads it as: reading is allowed here too, an attacker's view and a new rating are still the separate pass. The agent's reading; ask in the first batch if the step back hangs on it.

## 3. Read first, in this order

- `RESUME.md`, whole. Then rounds 76 to 87 of `../fmea-collection.md`, whole: the principal's words count, not this brief's summary of them.
- `00-skeleton.md`; of each sheet the top "For people", the decisions, "what is not covered" and the principal's steps.
- `walkthroughs/REPORT.md` (both parts), `walkthroughs/review.md` (its part for people, the corrections, what was not walked), `walkthroughs/proposals.md`, `walkthroughs/research-kernel-process.md`. `findings.md` and `for-the-project.md` are read by cluster when the list of open items is made, not from top to bottom.
- The sheets' risk tables, the "ways through" of the `part-*-check.md` reports and the FMEA files (`../fmea-*.md`) may be read where a decision of rounds 76 to 87 touches a row, to name the row in `for-the-security-pass.md`. Do not rate, extend or probe: that is the security pass. Two lists made for the publication help here and are private: `../public-staging/_review/all-L2.md` (what read as open today) and `all-L3.md`. Do not open transcripts of earlier sessions.

## 4. What to make, in `stepback/`

- **`whole.md`: the design as it stands now, on at most three pages.** The seven parts in one text, with every decision of rounds 76 to 87 taken in, and each statement marked as decided by the principal (with the round), proposed by a sheet, or open. This is the text a plan and a later reader start from.
- **`changes-to-sheets.md`: per sheet, what the answers and the walks change.** For each change the section, what it says now, what it has to say, and the source (a round, a finding id, a correction of `review.md`). The sheets themselves are not rewritten in this step; say what a rewrite would cost.
- **`open-items.md`: the one list of open items** (the row that no part answered). Sources: each part's open and "for now" items (97, 99, 120, 135 among them), the deferred items (103, 150, 158, 159, 161), the 36 clusters, the eleven fuzzy areas of the report, `for-the-project.md`, the open issues on `uellue-bot/devvm`, `uellue-bot/werkstatt` and `uellue-bot/skills`. Each item once, with where it goes: settled here; the principal's to decide; the security pass; a second round of walk-throughs; a trial; an issue that exists or is proposed; the plan. Items that an answer of rounds 76 to 87 settled are closed with the round.
- **`contradictions.md`: where two texts disagree,** each settled from the principal's words where they decide it, otherwise put as a question with both readings.
- **`for-the-security-pass.md`: a list, without rating.** The two premises (170, 173); the clusters M2 and M6; the proposals P14 to P22 without P15; the walk findings marked for it; and every decision of rounds 76 to 87 that changes what a guard does, each with the sheet section it touches.
- **`for-the-plan.md`: what a plan has to decide and what it can take as given.** The order of building from `walkthroughs/wt-09-*.md`; the pieces that touch no guard and whose issue is already public; what needs the workstation and the principal's hands; where each line of work would run (the principal's lean of round 77: not started now); the trials still owed; what moves between repositories (209, 210: what belongs to Werkstatt goes there, "same with devvm", and deleting it in the skills repository is part of the plan; "the exact boundaries will probably take some adjustment and rework"); how changes are handed over from now on (the kernel's rules as a trial, 181; a `*-draft` and a `*-clean` branch, 169 and 184). No dates, no assignments: the plan is a later step.
- **`public-side.md`: what is public now and what follows.** The record is on the fork's branch (round 86). List: what the step back's own files add or correct in it, and whether they should follow as an update of the snapshot; what a pull request to `uellue/werkstatt` would need first; which of the thirteen copied files are overtaken by the sheets and should say so at their top. Nothing is pushed in this step without the principal's word.
- **An independent check** by an agent that wrote none of it, briefed as its opponent with `whole.md`, `changes-to-sheets.md` and `open-items.md` against the sheets and rounds 76 to 87: what was dropped, what was decided by the writer and not by the principal, what contradicts. Take its findings in and say so.
- **`REPORT.md`:** for people at most 50 lines (what the design is now in ten lines; what changed against the sheets; the decisions needed, numbered; what goes where), then for agents where things are.

## 5. Rules

- **Questions to the principal** are allowed and are collected: one batch after the reading, one with the report. A choice that cannot wait and is cheap to undo is taken by lean and listed in `stepback/choices.md`.
- **Nothing is written to GitHub and nothing in the skills checkout is changed** without the principal's word in that session. Everything lies in `stepback/`, in the private record.
- **Do not repeat:** no new walk-through, no research already in `walkthroughs/research-*.md`. Where a fact is missing, name the trial or the lookup; do a lookup only when a decision in `whole.md` hangs on it.
- **Do not decide for the principal.** A lean of a sheet stays a lean. "May", "probably" and a sentence ending in a question mark are not decisions (rounds 76 and 77 mark which answers are which).
- **Security is not this step.** Where a change touches a guard, write one neutral line into `for-the-security-pass.md`, with the row of the risk table it touches where you looked it up.
- Claims carry a source; what is from memory says so. Terms: `/home/dev/work/skills/GLOSSARY.md`. Text for people before text for agents. Item numbers run on from 211, as bullets with the number in bold.
- Edit files with the Edit tool, not with scripts that rewrite them; the session before this one slipped on that three times.

## 6. Budget and models

- **Ceiling $50** at list price, agreed by the principal in round 87 ("that sounds about right"). Stop starting new work at $37.50. Measure with `python3 -I /home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/cost.py` after the reading, after the files and after the check.
- Plan as a guide: the reading about $8; the seven files about $20; the check about $10 (on Fable); the report and the closing about $6.
- At most two agents besides the check, for the list of open items by cluster, on Sonnet 5.5. The writing of `whole.md` stays with the session.

## 7. Closing steps

- The private record: from `/home/dev/work/skills/.claude`, `git --git-dir=/home/dev/work/skills-private.git add -A` and `commit`, after every finished file.
- A round in `../fmea-collection.md` (the next free one after the last in the file): the principal's words verbatim where there were any, what was done, the questions put.
- `RESUME.md`: a section "The step back: where it stands", the next free item number, and what waits on the principal.
- The final message: the "For people" part of the report in the size of the principal's terminal, with the numbered questions.

## 8. To start it

In a new window, as one command (single quotes, so that the shell leaves `$50` alone):

```
cd /home/dev/work/skills && claude 'Read .claude/debriefs/synthesis/STEPBACK.md and carry it out as it describes. The ceiling is $50 at list price. I am at the desk: put your questions in two batches, one after the reading and one with the report.'
```
