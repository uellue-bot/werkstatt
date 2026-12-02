# The development record of Werkstatt's design, 2026-11-27 to 2026-12-02

## For people

This folder is the record of how the design for Werkstatt came about: a failure-mode analysis done by hand, independent reviews of it, seven design sheets with a check each, and a night of walk-throughs of real development work under the design. It was kept privately while the work ran and is published here as it was written.

**What Werkstatt is meant to be:** one person, called the principal in these files, directs several AI coding agents. Each agent works as root in its own virtual machine and acts on GitHub through a machine account. The design asks what such an agent can reach, how a mistake or a steered session is noticed and contained, and how all of that stays as smooth as working without it.

**What to know before reading:**

- **Nothing here is built.** It is a design on paper. The sheets are proposals; what the principal decided is marked with the round in which it was decided.
- **The design as it stands is `debriefs/synthesis/stepback/whole.md`** (2026-12-02): the seven parts in one text, each statement marked as decided by the principal, their lean, a proposal, or open. The sheets are kept as the record of how each part was worked out and are not edited further; rounds 76 to 89 of the collection change several of their points, and `stepback/changes-to-sheets.md` lists each place. A security pass over the design is the next piece of work, then a plan for the building.
- **It was written by AI sessions (Claude Code) directed by one person,** and most files were not reviewed by a person; where a file says nothing else at its top, take it as not reviewed. It contains errors that later rounds correct. The record is left as it was and not corrected in hindsight.
- **The analysis names gaps in the set-up as it stood on the dates in the files.** They are improvements of defence in depth; the principal's reading, and that of two readings made before publication, is that none is a way in without a foothold first.
- **The principal's words are quoted verbatim,** including sharp ones.

**Where to start:**

- `debriefs/synthesis/stepback/REPORT.md`, then `stepback/whole.md`: the design in ten lines and on three pages, and what is open.
- `debriefs/synthesis/RESUME.md`: the hand-over note between sessions. What exists, what is decided per part, what is open.
- `debriefs/synthesis/00-skeleton.md`, then the top ("For people") of `part-1.md` to `part-7.md`.
- `debriefs/synthesis/walkthroughs/REPORT.md`: what a night of walk-throughs found when the design was run against real work.
- `debriefs/fmea-collection.md`: the principal's words and decisions, round by round. It is the source the sheets cite.

## For agents

Not reviewed by a person. Written by the session that prepared the publication, on 2026-12-02.

**What is where**

| Path | What |
|---|---|
| `debriefs/fmea-workstreams.md`, `fmea-workstreams-2026-11-30b.md`, `fmea_ratings.py`, `fmea_review.py`, `fmea-review.md` | the failure-mode analysis by hand, its ratings as data, and the review generated from them |
| `debriefs/fmea-indep-*.md`, `fmea-independent-summary.md` | independent reviews and practice research |
| `debriefs/fmea-collection.md` | the principal's words by round, with what was read from them, decided and done |
| `debriefs/synthesis/00-skeleton.md`, `part-1.md` to `part-7.md`, `part-*-check.md`, `part-7-tools.md` | the design: principles, seven sheets, the independent check of each |
| `debriefs/synthesis/01-index.md`, `map_design.py`, `map-*.tsv`, `render.py` | an index of every item under the seven parts, and what generates it |
| `debriefs/synthesis/RESUME.md`, `MISSION.md`, `STEPBACK.md` | the hand-over note and two briefs for sessions |
| `debriefs/synthesis/stepback/` | the step back over the whole (added 2026-12-02): the design as it stands, what changes in the sheets, the one list of open items, where texts disagree, lists for the security pass and the plan, an independent check, a report |
| `debriefs/synthesis/walkthroughs/` | the walk-throughs: public histories and cases, a real trial of devvm, sixteen walks, merged findings, an independent look, research, proposals, the report |
| `drafts/` | drafts of issues and comments for public trackers, some of them posted since, and an earlier draft of a public summary |

**Paths inside the files.** The files refer to each other by the paths they had in the private record, which lived in the ignored `.claude/` folder of a checkout of the skills repository (`.claude/debriefs/…`, `/home/dev/work/skills/.claude/debriefs/…`). Here the same tree lies under `design/record/`. Paths that point into `/home/dev/work/skills/design/` are files of the skills repository, where this work began. Those that concern Werkstatt lie in `design/` of this repository under the same names: `requirements-workstreams.md`, `architecture-workstreams.md`, `workstreams-notes.md`, five files in `research/` and five in `walkthroughs/`. The others (`requirements.md`, `examples.md`, `stakeholders.md`, the ledger `kaizen.md`, `runbooks/agent-account.md`) are in `uellue/skills`, and what this work added to them is on the branch `kaizen-0.6.2` of `uellue-bot/skills` until it is merged.

**What was left out or changed for publication**

- Left out as whole files: two drafts addressed to the vendor of the model; a debrief report and raw feedback notes, which are about how the principal and the agent work together; a study of a third-party agent-messaging protocol and its plugin (`amp-study.md`), because it holds findings about that project which were not reported to its authors. The index and other files still cite that study by keys of the form `AMP:…`.
- Cut inside files, each with a marker in square brackets that begins with `cut:`: three passages that quote the drafts to the vendor (`part-7.md`, `part-7-check.md`); the findings about the third-party plugin in round 9 of the collection and in the entries `AMP:W1` to `AMP:W4` of the index and its data file.
- Replaced by placeholders in square brackets: addresses, network ranges and one key fingerprint of machines (`[address]`, `[network range]`, `[a second network range]`, `[key fingerprint]`), in the trial of devvm and where it is summarised.
- Everything else is as it was written, including the state of account and repository settings on the dates given, names and handles that are public record, and how the model's safeguards acted in sessions.
- `01-index.md` and `fmea-review.md` are generated files. The cuts were made by hand in the index and in its data file `map-practices.tsv`; the generators were not run again.

**How the publication copy was made.** A copy of the private record was read whole by fifteen agents under written rules and checked by ten others that edited nothing; the principal then ruled on what stays (rounds 81 to 83 of the collection). The rules, the reports and the lists made for those rulings are working papers and are not part of this record.

**Terms.** The words used here ("principal", "working tracker", "walk-through", "hallway test") are set in `GLOSSARY.md` of `uellue/skills`.
