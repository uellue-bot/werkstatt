# The security pass over the Werkstatt design: report (private)

Written by the agent on 2026-12-02. Not reviewed by a person. A review on paper of a design of which nothing is built; no state was looked at, and no new way in was looked for. Brief: `../SECURITY-PASS.md`.

## For people

**After your answers of round 94** (the rest of this part is as it went to you)
- **Decided:** a ping says only where to look (239); after a flag, "pause and review, then decide", with "record" and "flag" as two levels (240); shared machines case by case (241); the guard is against spread that is "rapid and/or stealthy" (242); detection is an aim, inside a VM and for what leaves or enters it (243); the public trackers stay open (245); no limit on a VM's network for now (246); the agent's test deploy on the automation PC (236).
- **Tried, if practical:** the merge that names the commit noted at the read (234); the merge command waiting for a review from outside, and other pieces running without your keys (237).
- **Your call each time:** where a candidate is tried, with a VM preferred (235).
- **A to-do:** where the note of an unattended run goes (238).
- **Two facts from you, for the second round:** the machine that runs the VMs is shared, and holds the bot's token and active logins of yours (`today.md`, T17).
- **Since round 95:** the six smaller points are accepted for now by my lean, to be adjusted (247); after a flag nothing is deleted or rebuilt before your review, the flagged VM's token included (249).
- **Since round 97:** the agent's account on the automation PC keeps its present rights for now (248); between VMs, content is taken "with a grain of salt", and code comes "from upstream, own signature, or on my command e.g. via chat", as a start (250).
- **Nothing is open.** `stepback/whole.md` is up to date with all of this; the plan is next.

**Today first** (`today.md`; states from the record, none new, none looked at)
- **T1, rated 320:** the energymanager session runs on your laptop, outside any VM. Your decision 215 is the fix; I propose it as the first piece of the plan, with the VM created so that it shares nothing with the laptop.
- **T2, rated 320:** most VMs still share a checkout with the workstation. The fix is devvm's issues 2 to 8; I propose the move as the second piece.
- **T15, my own error corrected by the check:** by the record your public trackers accept comments from anyone; the limit is on the bot's three forks only (question 245).
- **T3:** your look at `claude.ai/code/routines` (issue 7 on `uellue-bot/werkstatt`) is still owed; until then the reach of the Claude token in each VM is not known.

**Where the design holds under your premises**
- **The bot's account has no rights on your repositories;** merge and publishing are yours. This exists today. It holds while no branch a VM wrote lands in a repository of yours.
- **At the edge of a VM, once nothing is shared** and each VM has its own GitHub token: on GitHub a taken VM then reaches one fork for 30 days.
- **Seven of your twenty decisions change no rating.**

**Where it does not**
- **What you merge need not be what you read** (G2, G6 and G11 together), today and in the design: rated 252.
- **A candidate tried in your own session on the workstation** before you read it: 320. Your decision 189 does not say where it is tried.
- **Inside one fork** one VM can push to another's branch, which takes it at its next pull, and every VM reads the same tracker.
- **Nothing outside a VM sees anything yet,** and once built the watcher and the recording will not see an unattended run or what a taken VM does not draw.
- **Code that agents write will run on the workstation with your keys** (the merge command, the officer): 240 and 210.
- **Eight decisions raise a rating; nine of the fifteen values rest on an assumption or an open point.** Read them for order, not for the number.

**Decisions needed** (lean, then the strongest argument against). The first six shape the order of the plan.
- **234** The merge takes the commit from your read: (a) the id is noted when you read and the merge names it (`gh pr merge --match-head-commit` now, the merge command later); (b) the plain button stays allowed. Lean (a). Against: a step at each read; and whether the button already refuses a head pushed after the page loaded is not looked up.
- **235** Where a candidate is tried before the merge: (a) in a VM only, your own session loads it after your read and merge; (b) also in your own session when you choose. Lean (a). Against: your real environment is what finds real friction.
- **236** The agent's account on the automation PC once the work runs in a VM; in both cases a key per VM and no `docker` group: (a) fixed read-only commands, test deploys by your hand; (b) also a test deploy at a named commit. Lean (b), after your answer to 232. Against: it runs code an agent wrote against the home's devices without your look.
- **237** A read-back of 176 and 224: your own use of the merge command and the officer on the workstation, before a review by a party that did not write them: (a) pieces that read what a VM wrote run as a user of their own without your keys, and the merge command waits for that review; (b) you use all pieces as they are built, your read being the review. Lean (a). Against: the second provider is deferred (159), so the merge command may wait long.
- **242** A read-back of 229, "rapid spread beyond the VM": (a) rapid is spread that needs nobody's step; guard it by a check in each VM that its branch takes only commits under its own key or from upstream; text another VM reads is not counted as rapid; (b) text a VM reads at the start of its work counts as rapid too, so VMs on one fork need trackers apart or the reading helper first. Lean (a). Against: sessions read the tracker at their start without anyone's step; and (a) costs a step whenever you or a second VM put a commit on a VM's branch.
- **243** A read-back of 229, inside a taken VM: (a) detection inside stays an aim (round 8), after containment in the order; (b) not for now: guards are judged by spread alone. Lean (a). Against: with root in the VM, whatever reports from inside is the VM's own word; real detection sits on the host and costs.
- **238** The note of an unattended run: (a) posted on the fork's tracker when the act is done; (b) collected for the hand-over. Lean (a). Against: noise, and it guards honest error only.
- **239** What a ping may carry: (a) where to look, never what to do; (b) free text. Lean (a). Against: a round trip for you at each ping.
- **240** After a flag on a fork with several VMs: (a) pause every VM of that fork and delete its tokens at once, unless a log outside the VMs shows the act was yours; (b) your memory of the act is enough. Lean (a). Against: a wrong "not me" costs about 17 acts with two VMs (a walk's estimate), which invites the tired "it was me".
- **241** Machines other people use (the shared GPU workstations, a staging server): (a) no agent's session there until the machine has its own sheet; (b) case by case. Lean (a). Against: it holds up hardware tests for LiberTEM.
- **246** What a VM sends and reaches over the network: (a) accepted for working VMs for now, bounded by what a VM holds, with the reader VM as the exception; (b) a limit on the VMs' network goes into the plan. Lean (a), with a week's name log as the trial. Against: it is the second way from VM to VM beside the fork, and what a VM holds includes a token of your Claude account.
- **247** Six smaller points of `not-met.md` accepted for now, each named there (N4, N8, N10, N16, N21, N27): (a) all six; (b) you name the ones you do not accept. Lean (a). Against: six in one answer is close to a short yes; say so and I put them one by one.
- **244, 245** Two facts only you have: does the machine that runs the VMs hold your keys today; and is the limit on comments also set on `uellue/skills` and `uellue/werkstatt`?

**What goes to the plan** (`for-the-plan.md`): the two moves first; a token per VM by hand before any identity code; rules on `main` and `stable` early, and tried; requirements on pieces; trials. Three rules of the items cost you attention at each use and are not taken without your word (L1-f, C1-d, R45).

## For agents

- **Files, in `security-pass/`:** `guards.md` (46 guards; kind; today), `decisions.md` (G1 to G20 and the leans; one table of ratings), `not-met.md` (27 points), `items.md` over `items-A.md` and `items-B.md` (80 rows), `today.md` (private; never in a public copy without the principal's word), `for-the-plan.md`, `for-a-later-pass.md`, `check.md` (the independent check), `choices.md`, the three briefs.
- **The independent check** (one agent on Fable, briefed as opponent of `guards.md`, `decisions.md` and `not-met.md`): 66 findings, all taken in. What it changed:
  - **One entry was wrong:** guard 18 said strangers cannot comment on the public trackers. The limit is on the bot's three forks (D1, B11). Corrected in `guards.md`, `decisions.md` (G18: row 5 now argued up, not unchanged) and `today.md` (T15).
  - **Readings of the answer to 229 had been written as the principal's acceptance** (C1, C2): no detection inside a taken VM, and "rapid" defined so that text between VMs was accepted. Both are questions now (242, 243); N3, N9 and N12 moved from "accept" to "ask".
  - **"One rule closes it" was wrong as worded** (B1): a commit named at the merge is the head of that moment. G2's value after the decision is 252; 108 holds only with the id taken at the read. Question 234 is reworded.
  - **Ratings corrected:** G1 two values by who keeps the record (B2); G5 D 7 (B3); G6 P 3 (B4); G4 E P 5 and an argument dropped (B5, C6); G8 S 8 (B6); G13 E unchanged (B7); G14 argued from the runbook's quote (B8); G15's "lower" marked as assumption (B9); G16 in three cases (B10, A9); row 4 moved (B13); the sorting into two scenarios dropped (B14); the baselines' own review named (B15); every rating with four parts or "not rated" (B16); one table (F3).
  - **Ways through added as limits or points:** an agent's branch in a repository of the principal's (N22; guards 9, 28, 33); the Claude token as the principal's own account, with no end date (N20, N25; guards 13, 14, 41); what a VM reaches over the network (N15; guard 1); the pull of the private records (guard 42; T16); agent-written text under the principal's name, and an answer bound to nothing (N23; guards 15, 16, 28); the approval of an unattended run (N5; G4); a stop used to steer (guard 16); OpenSpec unpinned (guard 34); the review's own limits (guard 36); what the watcher and the recording do not see (N24; guards 37, 39); a ping to other people (G5).
  - **Words:** G6 no longer written as a decision on the principal's own use (C3; question 237); N5 "falls in part" (C4); G3, G9, G14, G17 and guards 8 and 21 reworded to the principal's words (C5, C6, C10); the summary of 232 (C7); N4, N15 and N17 no longer change a decided rule inside an acceptance (C8); "outside by decision" apart from "open" (C9).
  - **Kinds and "today":** guards 3, 8, 13, 22, 24, 25, 28, 32, 33, 40 (D2 to D10); P in the way-in column (D11); two guards added (45, 46; F1); the summary line "most decisions cost little" replaced by the count (E1).
  - **Not taken as proposed:** none. Two findings concern today's set-up (D1, A5); both are in the record and are in `today.md` as T15 and T16.
- **Ratings** are the table in `decisions.md` (the principal, 231: "(a) and we put it together after"); `../fmea_ratings.py` and `../fmea-review.md` are unchanged. Six rows are new and carry no number of the analysis.
- **Premises as answered in round 93:** two scenarios (an episode; a taken VM); a tricked principal in scope without a question per command; the home's devices at cost and discomfort, their own barriers a separate layer.
- **Not done:** no state looked at; no search for new ways in; the analysis's rows 1 to 63 not gone through again; the 42 rules of the items not checked one by one, and the item files, `today.md`, `for-the-plan.md` and `for-a-later-pass.md` not checked by an agent that did not write them; `all-L3.md` (the doubts of the publication) not read; the principal's words before round 76 taken from `whole.md`'s marks, not compared again; `stepback/whole.md` is brought up to date only after the principal's answers.
- **What was visible of the model's safeguards:** in this session and in the three agents' reports, no refusal and no notice of a changed model. A session does not see when they act; what the principal saw is the evidence.
- **Nothing was written to GitHub, nothing in the skills checkout was changed, the public copy was not touched.**
