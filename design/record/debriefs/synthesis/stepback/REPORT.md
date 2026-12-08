# The step back over the whole design: report

Written by the agent on 2026-12-02. Not reviewed by a person. Nothing was built, and nothing in the skills checkout was changed. Nothing was written to GitHub while the step back ran; after the principal's answers of round 89 the public copy of the record on the bot's fork was brought up to date (`public-side.md`).

## For people

**Answered since** (round 89, 2026-12-02; the questions below stand as they were put, and the files carry the answers): 217 the reading is right; 218 (a), the officer's code in Werkstatt for now; 219 and 221 no specific instruction: a consolidated view to work from, the earlier texts kept as record, "public is fine"; 220 once a `Closes` line is merged a bot closes what its permissions allow, with a comment that refers to the merged commit; 222 the security pass first; 223 after your own real testing; 224 "we can do both", just no bot merging before proper review and test.

**The design now, in ten lines** (`whole.md`: each statement marked as decided by you, your lean, your practice, a sheet's or walk's proposal, or open)

- You direct several agents; each is root in its own VM and acts on GitHub as `uellue-bot`. No folder is shared with the workstation, as a trial.
- The guards are against outside influence that turns or tricks an agent or a person, not against a hostile agent; your own access is not defended for now (170, 173).
- Each VM has a token for 30 days as a trial, a signing key and a Claude token, and is re-created when the token ends; a copy of a VM is deferred (174, 177).
- A key list that only the workstation writes, and a watcher there, show which VM made which commit; between VMs on one fork there is detection only.
- The terminal sets the scope. Your own unedited text on a tracker counts; all other text informs. An unattended run reads an approval by its intent (172).
- Rebuilding history, a rebase and dropping unused branches are ordinary work on a VM's branches, and a record is kept (169, 213). The agent never merges.
- You open the pull request from a ready link and read the change on GitHub; a merge command takes the commit you read. Release and deploy are yours, by hand for now.
- A timer on the host runs the watch without a model; flags are a list and a notification there, no phone. A session's record is the recording of your terminal.
- After a flag that may be real: pause the VM, delete its token, rebuild it, redo its unmerged work.
- energymanager moves into a VM (215); modama-rdm counts as yours for now (214); upstream the agent is a helper and a bot (190, 191). LiberTEM is the open case.

**What changed against the sheets** (`changes-to-sheets.md`, `contradictions.md`)

- About 90 places in the sheets no longer hold: 46 overridden by a decision of yours (42 from rounds 76 to 88), 20 corrected facts, the rest points a sheet put off.
- The largest change is to acts on a branch (169, 213): the watcher's rules, the list of acts that need your word, the merge section, the ranks of flags.
- Of seventeen places where two texts disagree, thirteen are settled, eleven of them by your words; four are open (two are questions below).

**The independent check** (`check.md`; 32 findings, all taken in)

- Its main finding: in 15 places I had written more as decided than your words say. Worst were 213 on an open pull request, "no copy of a VM" (you deferred it), and 176.
- It also found eight decisions and remarks dropped from `whole.md` (the roles, messaging off, the ready link, your remark on what is at stake for energymanager) and nine wrong counts.
- `whole.md` grew by the additions to about 2,450 words: three pages only in a dense setting.

**Decisions needed**

- **217** Read-back of your answer to 213. I read: a VM may rebase and force-push its own branch without your word also while a pull request is open, even if a patch changes; "append, or withdraw and resubmit" (184) is the way to hand over, not a limit on pushes. Right? Against: your "yes" may have meant my lean, that such a rebase is a withdraw and resubmit.
- **218** The officer: (a) its code in Werkstatt, public, and its record (key list, enrolments, verdicts) in a private repository of yours, or (b) one private repository, as the architecture said. Lean: (a). Against: two places to keep in step, one more repository to back up.
- **219** The sheets: (a) one line at each top that points to `whole.md` (under $1), (b) the marked places edited and checked ($20 to $25), (c) rewritten and checked ($70 to $100 and a day of your reading). Lean: (a). Against: who opens a sheet first reads overtaken text.
- **220** Closing an issue on the working tracker: (a) once a `Closes` line that you confirmed is merged, the agent closes it by hand without asking again, or (b) it asks each time. Lean: (a). Against: "we close by hand" (186) may have meant you.
- **221** Shall the step back's files, rounds 84 to 88 and the hand-over note follow as one commit on `design-record` of the bot's fork, with "overtaken, see `whole.md`" at the top of four of the thirteen copied files? Lean: yes. Against: the list for the security pass then says in public which decisions loosened which guard, before the pass has looked.
- **222** What comes next: (a) the plan now for the pieces that touch no guard, the security pass before any piece that does, or (b) the security pass first, then one plan. Lean: (a). Against: the pass may move a boundary, and early pieces are then redone.
- **223** A second round of walk-throughs (other personas, the thin spots, today's way on the same scale): now, or not before first pieces exist? Lean: not now. Against: LiberTEM with co-maintainers was walked once, from your side only.
- **224** Read-back of 176. To "rely on the merge command and the watcher before a second provider's review, or keep the button until then?" you said "yes sounds good". I read: rely on them before the review. Right? Against: the "yes" may have meant the button.

**What goes where**

- One list of open items (`open-items.md`, 257 rows): 65 to the security pass, 52 to the plan, 49 yours when a piece is built, 27 settled by your rounds, 28 trials, 24 issues (18 exist), 7 a second round of walks, 5 deferred by you.
- The security pass gets a list without rating: 3 premises, 18 decisions that change a guard, two clusters, eight proposals (`for-the-security-pass.md`).
- The plan gets the order of twelve pieces, about a dozen it can start before anything else is settled, about fifteen steps that need your hands, twenty trials (`for-the-plan.md`).
- The public side: nothing pushed; what an update of the public copy and a later pull request upstream need (`public-side.md`).

## For agents

### Where things are

All under `/home/dev/work/skills/.claude/debriefs/synthesis/stepback/`, in the private record:

| File | What |
|---|---|
| `whole.md` | the design as it stands; marks [D round: item], [L], [P], [S], [W], [O] |
| `changes-to-sheets.md` | per sheet: section, says now, has to say, kind, source; the cost of a rewrite |
| `open-items.md` | the one list; A from the sheets and record (R1 to R47), B from the walks (210 rows by cluster), C eleven fuzzy areas placed |
| `open-items-A.md`, `open-items-B.md` | the two agents' inputs with full sentences, finding ids and doubts |
| `contradictions.md` | K1 to K17 and four slips of the record |
| `for-the-security-pass.md` | S1 to S3, G1 to G18, M2, M6, P14 to P22, item ids by part |
| `for-the-plan.md` | given, order, pieces without a guard, the principal's hands, trials, moves between repositories, what the plan decides |
| `public-side.md` | what is public, what the step back adds, what a pull request upstream needs, the thirteen copied files |
| `choices.md` | choices taken by lean (211 to 216 before the answers; C1 to C5) |
| `check.md` | the independent check: 8 dropped, 15 decided by the writer, 9 contradictions or counts, 10 doubts |

Round 88 of `../../fmea-collection.md` holds the principal's words of this session; `../RESUME.md` has the section "The step back: where it stands".

### What the check changed

- **`whole.md`:** rewritten with a new form of marks (round: item). Narrowed to the principal's words: 213 for an open pull request (open, question 217), 177 (a copy is deferred), 168 (practice, not a decision), 176 (read back, question 224), 169 (a wish; the trial 181 is decided), 172 ("ideally"), 191 (its condition), "the plan is next" (question 222), six lost "for now" and "to try", the sheet's wording under marks of rounds 8, 15, 26, 31 and 33. Added: the roles, messaging off, 95, 96, 100, 117, 134, "rebuilt, never cleaned", the requirement of round 55, what is at stake for energymanager, who merges in modama-rdm, the cut clauses of 178, 186, 190, 192 and 210.
- **`changes-to-sheets.md`:** counts corrected (93 rows, about 60 hand-overs); rows 0.4, 1.4, 2.3, 3.1, 4.1 to 4.5, 5.1, 5.4, 6.1 reworded or given another kind; row 1.17 added.
- **`open-items.md`:** R44 to R47 added, R32 rewritten (the old list is in a hand-over message this step may not open), X3-a deferred, M1-d a trial, X1-e one state, the three rows that stand twice named, counts corrected and counted by script.
- **`contradictions.md`:** K1 and K5 say that they rest on a reading that is put back; the count of open ones corrected. K1 was annotated, not moved to "Open".
- **`for-the-security-pass.md`:** G2, G6, G9, G11, G16 reworded; R44 and R45 added.
- **Left as doubts in `check.md`:** whether 182's "yes" confirmed the place of the work; whether the role upstream holds in modama-rdm; rows 2.11 and 6.2; the study of a third-party plugin left out of the public copy as a whole by the agent's lean (round 83, 205).

### How it was done, and what was not

- **Read:** the brief's list. The sheets, the skeleton, rounds 76 to 87, the walk-throughs' report, proposals, the independent look, the kernel research, `wt-09`. No transcript of an earlier session was opened.
- **Agents:** two on Sonnet 5.5 merged the 380 findings into 210 items; the session placed each. One agent on Fable checked `whole.md`, `changes-to-sheets.md` and `open-items.md` as their opponent against the sheets and rounds 76 to 88.
- **Not checked by the independent agent:** the two input files against the 380 findings beyond four rows; `for-the-plan.md`, `for-the-security-pass.md` and `public-side.md` beyond searches; the hand-over rows one by one; the table of tracker issues.
- **Not done:** the older open items of the collection's first list (R32). The thirteen copied files were judged from their heads; three research files were not judged. The 92 examples of `for-the-project.md` are one row, not sorted. `01-index.md` and `fmea-review.md` were not regenerated.
- **Security:** nothing was rated, extended or probed. Risk-table rows are named only where a decision touches them (211).
