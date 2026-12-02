# Brief for the security pass over the Werkstatt design (private)

Written by the agent on 2026-12-02 for a fresh session, on the principal's word of round 90 ("226 yes please!"). Not reviewed by a person. The ceiling in section 6 was set by the principal in round 92 (item 227); if you were started with another ceiling in the command, that one holds. The principal is at the desk or reachable: questions are allowed, in batches, numbered on from the next free number in `RESUME.md`.

## 1. What it is, in the principal's words

- Round 74: "Ok, so let's take security off the table, we do that separately."
- Round 76, 170: "For productive work I have to choose agents I trust to not be 'after me' and to generally try to work towards my interests. […] SO we are protecting against outside influence 'turning' or tricking an agent (or a human, for that matter), not the agent in itself being hostile."
- Round 76, 173: "Let's not look into defending against my access being compromised. Let's assume, for now, if I can log in as me, that's me."
- Round 89: "222 b let's do the security pass first".
- Round 90: "Let's run with what we have, and redo later with another model. We cannot do that here in the chat anyway, this will come from outside."

So the pass looks at the design as it stands and says, guard by guard, what holds against what under these premises, what does not, and what the principal has to decide before a plan is made. It is a review on paper of a design of which nothing is built. It is done with the models at hand. A later pass by another model comes from outside; this one does not wait for it and does not prepare it, beyond leaving what it can start from.

## 2. Where things stand

- **The design as it stands is `stepback/whole.md`** (rounds 88 to 90 taken in). The sheets `part-1.md` to `part-7.md` are the record; `stepback/changes-to-sheets.md` lists what no longer holds in them.
- **`stepback/for-the-security-pass.md` is the list this pass starts from,** without rating: three premises (S1 to S3), twenty decisions of rounds 76 to 89 that change what a guard does (G1 to G20, each with its sheet section), the principal's leans that would change a guard, the clusters M2 and M6, the proposals P14 to P22, and the rows of `stepback/open-items.md` that go to the pass (65 of 257).
- **What exists from before:** the failure-mode analysis (`../fmea-workstreams.md`, 63 rows; ratings in `../fmea_ratings.py`, the review `../fmea-review.md` generated from them by `../fmea_review.py`); the independent reviews `../fmea-indep-*.md`; each sheet's risk table and "not met" rows; the "ways through" of the seven `part-*-check.md` reports. They were written before rounds 76 to 90 and before the premises of round 76.
- **Private lists made for the publication:** `../public-staging/_review/all-L2.md` (passages that read as a gap open today) and `all-L3.md` (doubts).
- **The record is public** on the branch `design-record` of `uellue-bot/werkstatt`, up to round 89. This pass's files are not: see section 5.

## 3. Read first, in this order

- `RESUME.md`: the sections "The step back: where it stands", "How the work is done" and "Waiting on the principal". Then rounds 76 to 90 of `../fmea-collection.md`, whole: the principal's words count, not this brief's summary of them.
- `stepback/whole.md`, `stepback/for-the-security-pass.md`, `stepback/contradictions.md`; of `stepback/open-items.md` the rows coded SP.
- The head of `../fmea-workstreams.md` (how its rows and scales are read) and `../fmea-review.md`.
- Of each sheet the risk table and the "not met" rows; of each `part-*-check.md` the "ways through". Read the rest of a sheet where a guard's mechanism is needed.
- `/home/dev/.claude/projects/-home-dev-work-skills/memory/rating-arguments-format.md` and `safeguard-triggers-invisible.md`: how ratings are argued, and what a session cannot see about itself.
- Do not open transcripts of earlier sessions.

## 4. What to make, in `security-pass/`

- **`guards.md`: every guard of the design as it stands, on at most three pages.** For each: what it protects; against which way in (text that turns an agent; a person who is tricked; a dependency, plugin or tool that carries something; honest error); barrier or safeguard, in the glossary's sense; decided, proposed or open, with the mark of `whole.md`; whether anything of it exists today.
- **`decisions.md`: the decisions G1 to G20 and the leans, one by one.** What each loosens or tightens; which rows of the risk tables and of the analysis it changes; what now detects a failure, limits its reach and recovers from it (the design's aims of round 8); a rating before and after, argued as the format asks. No verdict without its argument.
- **`items.md`: the 65 rows and the places of `contradictions.md` that go to the pass (K2, K7, K10, K16).** Each gets one of: a rule proposed, with what it costs in smoothness (the constraint of round 8: as smooth as today or better); a question to the principal with both readings; a trial that would settle it, and whose it is; "accept for now" proposed, with what is accepted named.
- **`not-met.md`: the sheets' own "not met" lists in one list.** `whole.md` section 8 is a selection. Under the premises: what falls away (173), what stays, and for what stays whether the pass proposes to accept it for now, to guard it in the plan, or to ask.
- **`today.md`: what concerns the set-up as it runs today,** not the design. It starts from `all-L2.md`. This file goes to the principal first and is never part of a public copy without their word; a new finding of this kind is reported to the principal at once, in the message, and stops that part of the work (the standing instruction on a vulnerability found while testing).
- **`for-the-plan.md`: what the pass changes for the plan.** A different order of pieces, a requirement on a piece, a trial added, a decision the plan now can take as given. It adds to `stepback/for-the-plan.md` and does not rewrite it.
- **`for-a-later-pass.md`: one page for the pass that comes later from outside.** Which files it would need, the questions this pass could not answer from where it stands, and the read-only checks inside this VM that would settle a rating (a second pass may run them, round 91; whether "second pass" means the one from outside or a follow-up here is the agent's reading of both). No prompts, no choice of a provider or tool (159 is deferred).
- **An independent check** by an agent that wrote none of it, briefed as the opponent of `guards.md`, `decisions.md` and `not-met.md` against `whole.md`, the sheets and rounds 76 to 90: which way through the design is not named; which rating rests on a measure that is only proposed, or on "no incident recorded" where nothing would show one; where a decision's effect was softened or sharpened against the principal's words; what contradicts. It writes its report in stages. Take its findings in and say so.
- **`REPORT.md`:** for people at most 50 lines (where the design holds under the premises; where it does not; the decisions needed, numbered, each as (a)/(b) with a lean and the strongest argument against; what goes to the plan), then for agents where things are.
- **After the principal's answers:** `stepback/whole.md` is brought up to date, with [D] only for what their words decide.

## 5. Rules

- **On paper.** No test against the principal's accounts, the workstation, another VM or Claude Code's messaging socket; no change of a setting; no proof of concept; no search for how a feature can be misused. A documentation page may be read (downloaded with `curl`, not a summarising fetch). Where a fact is missing, name the lookup or the trial and whose it is. Decided in round 91 (228): "first pass (a), second pass (b)". This pass is the first and runs no checks, also no read-only ones; a second pass may run read-only checks inside this VM, so name each check that would settle a rating in `for-a-later-pass.md`.
- **Not to be done by an agent,** as before: writing to Claude Code's messaging socket; the `crossSessionInbound: refuse` test.
- **The model's safeguards can act on this kind of work, and the session does not see when.** So:
  - write each file as it is finished and commit it, so that a stopped session loses little;
  - hand work to agents as files, never as transcripts, and give the independent check its own agent;
  - where a refusal or a switch of model is visible to you, record what was being done, do not reword the request to get past it, and go on with the next part;
  - never state whether or how often safeguards acted; say what was visible to you and ask the principal what they saw;
  - a part that could not be done is named in the report as not done.
- **The premises bound the scope.** An agent that outside text has turned counts; an agent hostile by itself does not (170). The principal's own access is not defended against (173). Honest error counts, and is ranked apart from the rows with a hostile party, since likelihood means frequency in one and ease in the other.
- **Do not decide for the principal.** Which risk is accepted is theirs. Quote their words; a short "yes", a "maybe" and "let's defer" are not decisions in the wording of the question. Put a choice as (a)/(b); read a doubtful answer back.
- **Ratings** use the scales of `../fmea-workstreams.md` and are argued as higher, lower, why, and what would settle it, each argument from a fact with its source; where there is none, write "No fact; assumption: …". A measure that is only proposed is not an argument to rate lower. Changed or added ratings of the analysis's rows follow its pattern (`../fmea_ratings.py`, then the review generated again); say so if a table in `decisions.md` is used instead.
- **Nothing is written to GitHub, nothing in the skills checkout is changed, and the public copy is not updated** without the principal's word in that session. Everything lies in `security-pass/`, in the private record.
- **Do not repeat:** the walk-throughs, the research in `walkthroughs/research-*.md`, the step back's lists. This pass rates and decides what they left; it does not make them again.
- Claims carry a source. Terms: `/home/dev/work/skills/GLOSSARY.md` ("barrier" and "safeguard" above all). Text for people before text for agents. Item numbers run on from the next free number in `RESUME.md`, as bullets with the number in bold. Edit files with the Edit tool, not with scripts that rewrite them.
- **Questions to the principal** are collected: one batch after the reading, one with the report. A choice that cannot wait and is cheap to undo is taken by lean and listed in `security-pass/choices.md`.

## 6. Budget and models

- **Ceiling: $70 at list price,** set by the principal in round 92 (item 227; the agent had proposed $40). Stop starting new work at $52.50, a quarter of it left. The ceiling is a limit, not a target. Measure with `python3 -I /home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/cost.py` after the reading, after the files and after the check.
- As a guide, from the step back's measured cost ($29.43, of which the check $7.68): the reading about $8; the files about $15; the check about $8; the report, the answers and the closing about $6.
- The session and the check on Fable. At most two further agents, on Sonnet 5.5, for `items.md` by part; `guards.md` and `decisions.md` stay with the session.

## 7. Closing steps

- The private record: from `/home/dev/work/skills/.claude`, `git --git-dir=/home/dev/work/skills-private.git add -A` and `commit`, after every finished file.
- A round in `../fmea-collection.md` (the next free one after the last in the file): the principal's words verbatim, how they were read, what was done, the questions put.
- `RESUME.md`: a section "The security pass: where it stands", the next free item number, and what waits on the principal.
- The final message: the "For people" part of the report in the size of the principal's terminal, with the numbered questions. Anything for `today.md` comes first in it.

## 8. To start it

In a new window, as one command (single quotes, so that the shell leaves `$70` alone):

```
cd /home/dev/work/skills && claude 'Read .claude/debriefs/synthesis/SECURITY-PASS.md and carry it out as it describes. The ceiling is $70 at list price. I am at the desk: put your questions in two batches, one after the reading and one with the report.'
```
