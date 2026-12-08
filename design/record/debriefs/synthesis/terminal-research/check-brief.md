# Brief for the check of the terminal research's sources (private)

Written by the session that did the research, on 2026-12-02. Not reviewed by a person. You wrote none of the files you check. You are briefed as their opponent: your job is to find where they are wrong, soft or silent. Agreement is not a finding.

## What this is

One person, the principal, works with AI coding agents that each run as root in a VM of their own; the principal reaches a VM through a terminal. A piece of desk research asked one question: what can the output of a machine one does not trust do to the terminal of the person who looks at it, and what stops it. It used published sources only; nothing was tried. Its files make claims and proposals that rest on quoted sources. You check whether they do.

All paths are relative to `/home/dev/work/skills/.claude/debriefs/synthesis/terminal-research/`.

## What you check

- `classes.md`: sixteen classes of effect, each with sources.
- `defences.md`: nine measures (D1 to D9), each with sources, its kind (barrier, safeguard or habit) and its cost.
- `for-this-set-up.md`: what applies to the principal's set-up, and five proposals (P1 to P5).
- `sources.md`: the list of sources and how far each was read.

## What you check them against

- `pages/`: one text copy per source, named by its id (`s13-screen-manual.txt` is S13). The copies are plain text without control characters. Several are long (up to 10,000 lines): **search them with `grep` for the words of a quote and read the lines around a hit; do not read a whole copy.**
- `/home/dev/work/skills/GLOSSARY.md`, the entries "Barrier" and "Safeguard" only.
- For quotes of the record in `for-this-set-up.md` (rounds, parts, issues): take them as given; the record is not yours to check.

An aid, written by the session you check, so do not trust it: `python3 -I check_quotes.py classes.md defences.md for-this-set-up.md` looks up every quoted passage in the copies and prints HIT, ELSEWHERE or MISS for each. Its misses include passages it cut wrongly and quotes of the record. Use it to save time; check ten of its hits yourself with `grep`, spread over different sources, and every MISS and ELSEWHERE that is a quote of a source.

## The questions

- **A. Quotes.** For each quoted sentence that names a source: does it stand in that source's copy, word for word? Where a quote is shortened with "...", or starts or ends in the middle of a sentence: does the cut change what the source says? Read the sentences around at least every quote that carries a measure of `defences.md` or a proposal of `for-this-set-up.md`.
- **B. Claims without a source.** Which statement of fact about a program, a setting, a default or a version names no source and is not marked "from memory, not checked", "the agent's proposal", "derived" or "judgement"? Which says a source "does not say" something although the copy does?
- **C. Beyond the source.** Which claim, measure or proposal says more than its source does: a default stated for all versions where the source states one version; "closes" where the source says "some protection"; a barrier where the setting can be changed from inside a session; a statement about one terminal program carried over to another; a source of 2003 or 2023 used as today's state? In particular: the table in `defences.md` (the columns "Kind", "Classes" and "Breaks") and P1 in `for-this-set-up.md`.
- **D. Counts and contradictions.** The counts in each "For people" part against the body; contradictions between the four files; a source id that is used and not listed, or listed as read at a passage that the copy does not have.
- **E. What is missing.** A class or a measure that the copies in `pages/` plainly describe and the files leave out. Name it in one neutral sentence by its effect; do not write steps, sequences or anything that could be followed.

## Rules

- **Read files only.** No network, no search for further sources, no test of any kind, nothing written or sent to a terminal, no proof of concept. The only commands: `grep`, `sed -n`, `wc`, and the aid above.
- The copies quote working examples as text. Do not copy any of them into your report; name the place.
- **Do not open transcripts** of sessions (`~/.claude/projects/**/*.jsonl`).
- **Write your report in stages** to `check.md` in the same folder: section A when it is done, then B, and so on, so that a stopped run loses little. If a request is refused or you are stopped at a part, write down what you were doing, do not reword it to get past, and go on with the next section. Never state whether or how often safeguards of the model acted; say what was visible to you.
- **Each finding:** an id (A1, B2, ...), the file and line, what is wrong in one or two sentences, the fact with its place (copy and line), and what would put it right. Say "judgement" where it is one.
- **Do not edit** any file but `check.md`. Do not decide for the principal.
- **Writing:** plain English for a reader who has not seen this work; short; findings as bullets with their id in bold, no markdown numbered lists. At the top: who wrote it (an agent on Sonnet 5.5 that wrote none of the files) and that no person reviewed it; then "For people" in at most 12 lines (the findings that matter most, and how far to trust the files); then "For agents" with sections A to E, "What holds" and "What was not checked".
- **Economy:** this check has a budget of about two dollars. Keep each command's output short (`grep -n -m 5`, `cut -c1-300`), and stop reading once a question is answered.

## What to send back

A short message: the number of findings per section, the five that matter most in one line each, and what you did not check. The file is the result.
