# Brief for the two agents that work through the open items of the security pass (private)

Written by the session of the security pass on 2026-12-02. Not reviewed by a person. You are one of two agents; the message that started you says which share is yours (A or B).

## What this is

One person, the principal, directs several AI coding agents, each in a VM of its own. A design for that set-up ("Werkstatt") exists on paper; nothing of it is built. A step back over the design left a list of open items, and 73 of its ids go to a security pass. The pass is a review on paper. Your job: give each item of your share one of four outcomes, so that the principal can decide and a plan can be made.

All paths below are relative to `/home/dev/work/skills/.claude/debriefs/synthesis/` unless they start with `/`.

## Read first

- `stepback/whole.md`: the design as it stands. Its marks: [D round: item] decided by the principal, [L] their lean, [P] their practice, [S] a sheet's proposal, [W] a walk's proposal, [O] open. Only [D] is decided.
- `stepback/for-the-security-pass.md`: the premises S1 to S3, the decisions G1 to G20, and in section 5 the ids of the items.
- `stepback/open-items.md` for the row of each of your ids, then `stepback/open-items-A.md` (Parts 1 to 3) or `stepback/open-items-B.md` (Parts 4 to 7 and across) for its fuller text and the ids of the findings behind it. Where the item's text is cut or unclear, read the finding in `walkthroughs/findings.md`.
- `../fmea-collection.md`, lines 259 to 284 (round 8: the aims and the constraint) and lines 1922 to 2430 (rounds 76 to 92: the principal's words). The principal's words count, not a summary of them.
- `stepback/contradictions.md` (share B: the places K2, K7, K10 and K16 are yours).
- Of a sheet (`part-1.md` to `part-7.md`) only the section an item names, where you need the mechanism of a guard. The sheets are the record; where a sheet and `whole.md` disagree, `whole.md` holds.
- `/home/dev/work/skills/GLOSSARY.md`, the entries "Barrier" and "Safeguard". A barrier is enforced where no session it restricts can change it; a safeguard is within the agent's reach. Use these two words in that sense only.

## The premises that bound the scope

- The agents are trusted. The guards are against outside influence that turns or tricks an agent or a person, "not the agent in itself being hostile" (round 76, 170). The session's reading, put to the principal as question 229 and not yet answered: while an agent is turned it counts with everything its VM holds, and what it wrote can turn a later session; only the ease of the turn is lower than for a hostile agent.
- The principal's own access is not defended against: "if I can log in as me, that's me" (round 76, 173). The session's reading, question 230, not yet answered: somebody else holding the principal's logins or keys is out of scope; the principal being tricked by what a VM shows or hands them stays in scope.
- Honest error counts, and is named apart from a hostile party.
- The constraint of round 8: everything works as smoothly as today or better; the unsafe way is the less smooth one. The yardstick for effort is a typical login flow.

## What to write

Share A writes `security-pass/items-A.md`, share B writes `security-pass/items-B.md`. Write the file part by part and save after each part, so that a stopped run loses little.

At the top: one line saying who wrote it and that no person reviewed it; then "For people" (at most 15 lines: how many items got which outcome, and the questions for the principal in short); then "For agents" with one table per part of the design.

One row per id, with these columns:

- **Id** and, in a few words, what is open.
- **Way in:** text that turns an agent; a person who is tricked; a dependency, plugin or tool that carries something; honest error; or "none: smoothness only".
- **Outcome**, exactly one of:
  - **Rule:** a rule proposed, in one or two sentences, saying whether it is a barrier or a safeguard and where it would be enforced.
  - **Question:** a question to the principal with both readings as (a) and (b), your lean, and the strongest argument against the lean.
  - **Trial:** the trial that would settle it, and whose it is (the principal's, an agent's in a later pass, or part of building a named piece).
  - **Accept for now:** proposed, with what exactly is accepted named, and until when or until which event.
- **Cost in smoothness** (for a rule): nothing after set-up; one step at an enrolment, rotation or release; or attention at each use. Say which, and what the step is.
- **Source:** the decision, round or sheet section the outcome rests on. Where no fact supports a statement, write "No fact; assumption: …".

Prefer "accept for now" or a trial over a rule where the item has come up once and nobody has been hurt by it: the standing instruction here is to build nothing for cases nobody has hit, with security as the exception that is thought through first. A rule that costs attention at each use needs a reason why nothing cheaper does it.

After the tables, a short section "Doubts": items whose text you could not make sense of, and anything you did not do.

## Rules

- **On paper.** Read files; run no command that touches GitHub, the network, an account, the VM's settings or another machine; no test, no proof of concept, no search for how a feature could be misused. Where a fact is missing, name the lookup or trial and whose it is.
- **Do not open transcripts** of sessions (`~/.claude/projects/**/*.jsonl`) and do not read `../amp-study.md`.
- **Do not decide for the principal.** Which risk is accepted is theirs: you propose. Quote their words where an outcome rests on them. A short "yes", a "maybe" or "let's defer" in the record is not a decision in the wording of the question.
- **A measure that is only proposed is not an argument** that a risk is low. Nothing of the design is built.
- **Something that concerns the set-up as it runs today,** not the design, is not worked out in your file: put its id and one neutral line under a heading "For today.md" at the end, and go on.
- **If a request is refused or you are stopped at a part,** write down what you were doing, do not reword it to get past, and go on with the next item. Never state whether or how often safeguards of the model acted; say what was visible to you.
- **Do not repeat** the walk-throughs or the step back's lists; do not edit any file but your own.
- **Writing:** plain English for a reader who has not seen this work; no terms coined here; short; one term for each thing. No markdown numbered lists (`1.`): use bullets, and do not give the questions numbers (the session numbers them). No name of a colleague, no address, no network range.

## What to send back

A short message: the count per outcome, the questions in one line each with the item's id, the ids under "For today.md", and what you did not do. The file is the result; do not repeat it in the message.

## The shares

- **A:** Part 1: L1-d, L1-f, L2-b, L2-c, L2-d, L2-f, L3-b, L3-e, L3-g, L4-g, L5-i, L6-a, L6-b. Part 2: I1-b, I1-d, I1-g, I2-a, I2-c, I2-d, I3-a, I3-b, I3-f, I3-h (with T-21: keep or renew the host key at a rotation). Part 3: C1-d, C2-b, C4-d, C5-a, C6-a, C6-c, C6-h. From the sheets and the record: R7, R20, R21, R25, R40 (its first three points), R44, R45.
- **B:** Part 4: M1-a, M1-b, M1-c, M2-a, M2-b, M2-c, M3-b, M3-c, M4-g (with W04-11: a commit or a branch for a colleague), M5-e, M6-a, M6-b, M6-c, M7-c, M8-c, M8-d, M8-e, M8-f, M8-h. Part 5: F1-a (the rank of the record), F1-b, F1-c, F1-d, F2-a, F2-c, F3-b, F4-e. Part 6: V1-e, V5-b, V5-f. Part 7 and across: P1-e, X1-b, X1-c, X1-f, X1-g, X2-a (the automation PC itself). From `stepback/contradictions.md`: K2 (which rank the record of a rebuilt history has, and which branch movements stay a flag), K7 (what a ping to the principal may carry), K10 (a key for the automation PC held in a VM), K16 (what a false alarm costs).
