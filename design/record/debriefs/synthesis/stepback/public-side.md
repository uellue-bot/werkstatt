# The public side: what is public now, and what follows

Written by the agent in the step back on 2026-12-02. Not reviewed by a person. Nothing was pushed while the step back ran.

**Since then (round 89, 2026-12-02):** to question 221 the principal said "I have no specific opinion. Public is fine." By that, the public copy on the bot's fork was brought up to date with one commit after `13488e4`: the files of section 2, rounds 84 to 89 of the collection, the hand-over note and the brief as they are now, a note at the top of each sheet and of four of the thirteen copied files, and the README's paragraph on where the design stands. No pull request upstream was opened or prepared. The text below is as it was written before that answer.

## For people

- **Public today:** the design record on the branch `design-record` of `uellue-bot/werkstatt` (105 files). It is a snapshot that ends with round 83; its README says that a step back is the next piece of work.
- **The step back's files could follow as one more commit on that branch.** They were written to be publishable under your rulings of round 83 and, as you asked, frank. With them would go rounds 84 to 88 of the collection and the hand-over note. My lean: yes, and with it one line at the top of each sheet and of four of the thirteen copied files that points to `whole.md`. It is question **221**.
- **A pull request to `uellue/werkstatt` needs five things first** (section 3); you said "No upstream PR yet", and nothing was prepared.

## For agents

### 1. What is public now

- `uellue-bot/werkstatt`, branch `design-record`, head `13488e4`, eight commits on top of upstream's `main` (`cd56138`), 105 files and about 20,400 lines, all under `design/` (seen in the clone at `/home/dev/work/werkstatt` on 2026-12-02).
- `design/record/`: the record (92 files) with a README written by the session of round 84. Its collection ends with round 83; its `RESUME.md` and `STEPBACK.md` are of that state.
- `design/`: thirteen files copied from the skills repository (round 85).
- Left out or changed, as that README says: the two drafts to the vendor, the debrief report and raw feedback notes, the study of a third-party plugin; three passages and the plugin's findings cut with a marker; addresses, network ranges and one key fingerprint replaced.
- Upstream `uellue/werkstatt` holds a README only (seen in the clone's `upstream/main`).

### 2. What the step back adds or corrects in the record

| What | Where it would go | Note |
|---|---|---|
| `stepback/whole.md`, `changes-to-sheets.md`, `open-items.md` with its two input files, `contradictions.md`, `for-the-security-pass.md`, `for-the-plan.md`, `public-side.md`, `choices.md`, the independent check, `REPORT.md` | `design/record/debriefs/synthesis/stepback/` | nothing in them falls under the cuts of round 83: no address, no network range, nothing of the third-party plugin's findings, nothing from the drafts to the vendor. `for-the-security-pass.md` names which decisions change which guard; the sheets it points to are public already |
| rounds 84 to 88 of the collection | `design/record/debriefs/fmea-collection.md` | brought in again as a whole, with the cut in round 9 and the placeholder for the network range made again by hand |
| `RESUME.md` and `STEPBACK.md` as they are now | the same folder | — |
| the README's sentence "The newest decisions are not yet worked into the sheets … A step back over the whole design is the next piece of work" | `design/record/README.md` | has to say: `stepback/whole.md` is the design as it stands; the sheets are the record of how each part was worked out |
| two slips of the record (`contradictions.md`, last section) | stay as written; the correction is in `contradictions.md` | the README's rule: "The record is left as it was and not corrected in hindsight" |
| `01-index.md` and `fmea-review.md` | — | generated files; they do not know the step back. Not regenerated: `map_design.py` would need the new items first |

Not for the public copy: `public-staging/` (working papers of the publication), as before.

### 3. What a pull request to `uellue/werkstatt` would need first

- **The principal's word.** Round 86: "No upstream PR yet I'd say."
- **A decision on what lands on `main`:** the whole record (about 20,000 lines of working papers), or `whole.md` and the lists with the record kept on a branch or under a tag. Not asked yet.
- **The tops of the sheets and of the overtaken files** (section 4), so that a first reader is not led into overtaken text.
- **A glossary in Werkstatt's repository:** the record's README sends readers to `GLOSSARY.md` of `uellue/skills` for "principal", "working tracker" and the other words (R19 of the open items).
- **A licence and a README for the repository** that say what Werkstatt is and that nothing is built: upstream's README holds a title and a description only.
- The link and the draft description for it, when asked, in the usual form (a ready link posted on the fork's draft, 134).

### 4. Which of the thirteen copied files are overtaken

Judged from each file's head, read in the clone on 2026-12-02, and from what the sheets and the walks say about it. The files themselves were not read through in this step.

| File | Overtaken? | What its top should say |
|---|---|---|
| `architecture-workstreams.md` | yes, in part | accepted on 2026-11-25 as something to try; since changed: the portfolio as a home is not in use (120), what runs or allows comes from Werkstatt (convention 6; round 31), conventions 3, 4, 7 and 8 as changed by rounds 44 and 46, "the officer is one repository" is open (question 218). Current text: `whole.md` |
| `workstreams-notes.md` | yes | "the one-page state of the topic", updated 2026-11-25, with a resume point of 2026-12-01; the state is now `RESUME.md` and `whole.md` of the record |
| `walkthroughs/principal-day-managing-agents-could-be.md` | in part | its needs N1 to N47 still feed the requirements; how they are met is in the sheets and `whole.md` |
| `walkthroughs/colleague-enroll-agent-account.md` | yes | it imagines `devvm setup-bot` with one stored token per bot; the design has a token per VM and an enrolment in two halves (99, 107). Its examples E52 to E57 need restating (I2-f) |
| `requirements-workstreams.md` | no; two notes | requirements stand. Notes: whom the guards are against and the principal's own access (170, 173), which put "for now" beside the proof that an approval was the principal's (N41); its own first lines say it moves "to where the result belongs", which is now this repository |
| `walkthroughs/principal-day-managing-agents.md` | no | the day as it is; the walk-throughs used it as the persona's source |
| `walkthroughs/libertem-maintainer-release.md`, `libertem-maintainer-maintenance.md` | no | the source for the open case of a project with co-maintainers (X1) |
| `research/claude-code-features.md` | dated | checked on 2026-11-24 against version 2.1.331; later look-ups against 2.1.333 are in the record (`walkthroughs/research-claude-code.md` and the sheets) |
| `research/remote-control-alternatives.md` | no | Remote Control is off by default (117); `uellue-bot/werkstatt` issue 1 |
| `research/multi-agent-prior-art.md`, `workstreams-mapping.md`, `workstreams-tools.md` | not judged | research of 2026-11-24; not read in this step |

All thirteen say "(ledger 326)" and cite `design/…` paths of the skills repository; after the move (209) those references point across repositories and need the tracker or repository named, as 186 asks for issues.

### 5. What follows, in order

- The principal's answer to question 221 (the update of the snapshot, and the lines at the tops).
- If yes: one commit on `design-record` with the files of section 2, after the same scan as before the first push (no address, no secret, nothing of the plugin study, no draft to the vendor); pushed to the bot's fork only.
- The pull request upstream when the principal asks for it.
- With the plan: the thirteen files deleted in the skills repository, the to-do of 210, and the glossary.
