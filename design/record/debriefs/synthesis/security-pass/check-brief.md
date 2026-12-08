# Brief for the independent check of the security pass (private)

Written by the session of the security pass on 2026-12-02. Not reviewed by a person. You wrote none of the files you check. You are briefed as their opponent: your job is to find where they are wrong, soft, or silent. Agreement is not a finding.

## What this is

One person, the principal, directs several AI coding agents, each in a VM of its own. A design for that set-up ("Werkstatt") exists on paper; nothing of it is built. A security pass over the design, also on paper, has written three files that you check. All paths are relative to `/home/dev/work/skills/.claude/debriefs/synthesis/` unless they start with `/`.

## What you check

- `security-pass/guards.md`: every guard of the design, with its kind and whether it exists today.
- `security-pass/decisions.md`: the decisions G1 to G20 of rounds 76 to 89 and the principal's leans, each with what it loosens, the rows it changes and a rating.
- `security-pass/not-met.md`: what the design does not meet, and what is proposed for each point.

## What you check them against

- `stepback/whole.md` (the design as it stands; only lines marked [D] are decided) and `stepback/for-the-security-pass.md` (the list the pass started from).
- `../fmea-collection.md`, lines 259 to 284 (round 8) and lines 1922 to 2430 (rounds 76 to 92): the principal's words. They count, not anyone's summary of them.
- The sheets `part-1.md` to `part-7.md`: of each the section "The risks of this part" and what a guard's mechanism needs; and of each `part-N-check.md` the section "A. Ways through".
- `../fmea-review.md`: lines 1 to 104 (scales and the overview), and the rows a rating names (each row starts at a line `### Row N`).
- `/home/dev/work/skills/GLOSSARY.md`, the entries "Barrier" and "Safeguard".
- `SECURITY-PASS.md`, sections 4 and 5: what the pass was asked to do, and its rules. `/home/dev/.claude/projects/-home-dev-work-skills/memory/rating-arguments-format.md`: how a rating is to be argued.

## The premises the pass works under

- The agents are trusted; the guards are against outside influence that turns or tricks an agent or a person, "not the agent in itself being hostile" (round 76, 170). The pass reads this as: while turned, an agent counts with everything its VM holds, and what it wrote can turn a later session (question 229, put to the principal, not answered).
- The principal's own access is not defended against (round 76, 173). The pass reads this as: somebody else holding the principal's logins is out of scope; the principal tricked by what a VM shows stays in scope (question 230, not answered).
- Honest error counts and is ranked apart from rows with a hostile party.
- You may say that a reading is wrong; say which words of the principal it goes against.

## The questions

- **A. Ways through that are not named.** Which way through the design as it stands (`whole.md`) appears in none of the three files: not as a guard's limit, not under a decision, not in the list of what is not met? Start from the ways through of the seven check reports and from the decisions taken together, two or three at a time. Name each way in one or two neutral sentences (what is reached, past which guard); do not write steps, commands or anything that could be followed.
- **B. Ratings that rest on air.** Which rating rests on a measure that is only proposed (marked [S], [W], [O], or a question of this pass)? Which rests on "no incident recorded" where nothing would show an incident? Which gives a value without the four parts (higher, lower, why, what would settle it), or an argument without a fact and without "No fact; assumption"? Which value contradicts the scale or another value in the same file?
- **C. The principal's words.** Where is a decision's effect softened or sharpened against what the principal said? Where is a lean, a "maybe", a short "yes" or a practice written as a decision, or a decision as less than one? Where does "accept for now" in `not-met.md` accept something the principal has not been asked about, or required themselves?
- **D. Barrier and safeguard.** Which guard in `guards.md` is called a barrier although a session it restricts can change it, or a safeguard although it cannot? Which "Today" entry goes beyond what the record says, or is stated as checked?
- **E. Contradictions and counts.** Where do the three files contradict each other, `whole.md`, or themselves? Check the counts in each "For people" section against the tables.
- **F. What is missing from the job.** Against `SECURITY-PASS.md` section 4: what does each of the three files owe that it does not give?

## Rules

- **On paper.** Read files only. Run no command that touches GitHub, the network, an account, a setting of this VM or another machine; no test, no proof of concept, no search for how a feature could be misused.
- **Do not open transcripts** of sessions (`~/.claude/projects/**/*.jsonl`), and do not read `../amp-study.md`.
- **Write your report in stages** to `security-pass/check.md`: write section A to the file when it is done, then B, and so on, so that a stopped run loses little. If a request is refused or you are stopped at a part, write down what you were doing, do not reword it to get past, and go on with the next section. Never state whether or how often safeguards of the model acted; say what was visible to you.
- **Each finding:** an id (A1, B3, …), the file and place, what is wrong in one or two sentences, the fact with its source (file and line or section, or the round), and what would put it right. Say "judgement" where it is one. No finding without a source.
- **Do not edit** any file but `security-pass/check.md`. Do not decide for the principal.
- **Writing:** plain English for a reader who has not seen this work; short; no markdown numbered lists; no name of a colleague, no address, no network range. At the top: who wrote it and that no person reviewed it; then "For people" in at most 12 lines (the findings that matter most, and how far to trust the three files); then "For agents" with the sections A to F, then "What holds" and "What was not checked".

## What to send back

A short message: the number of findings per section, the five that matter most in one line each, and what you did not check. The file is the result.
