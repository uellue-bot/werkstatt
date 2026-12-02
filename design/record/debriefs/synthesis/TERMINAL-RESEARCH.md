# Brief for the research on the terminal as a crossing (private)

Written by the agent on 2026-12-02 for a fresh session, on the principal's word of round 103 ("258 yes let's do that!"). Not reviewed by a person. The ceiling in section 6 is the agent's proposal; a figure in the command that starts the session holds instead. The principal is reachable: questions are allowed, in one batch with the report, numbered on from the next free number in `RESUME.md`.

## 1. What it is, in the principal's words

- Round 98, to the agent's candidate "what a VM's output can do to the principal's terminal and `screen`": "258 oh that's a good one! We should look into that. First research, I think -- that one should be pretty well understood, and practical tests may trigger safeguards."
- Round 103: "258 yes let's do that!"
- Round 94, on what is guarded against: spread that is "rapid and/or stealthy", among it "Underhanding me or others code or instructions that look benign or are not looked at".
- Round 93, on a tricked principal: guards are "to prevent sth ending up in my hand, not stopping me at every turn or overly second-guessing every command".

So this is research from published sources on one question: **what can the output of a machine one does not trust do to the terminal of the person who looks at it, and what stops it.** No practical test is part of it. It ends in proposals for the design and for the principal's own set-up, which the principal decides.

## 2. Why it matters here

- The design keeps two ways into a VM, the terminal and GitHub (`stepback/whole.md` §1). The terminal is the one crossing between a VM and the principal's machines that stays by necessity, and it was never looked at: Part 1 §5, row F52, names as remaining "escape sequences beyond the clipboard, a faked local prompt, pasting VM output into a host shell: not researched". The analysis rates the row 2/10/8 (row 52).
- The chain today, by the record: the principal's laptop at home, SSH into the workstation, `screen` there, `devvm ssh` into a VM, and often `screen` again inside the VM (rounds 76, 79; `whole.md` §5). Long links and copied text break in `screen` (issue 8 on `uellue-bot/werkstatt`), so the terminal set-up is open for a change anyway.
- Decided for later: a recording of the principal's terminal on the host, output only (round 57, 141). A recording that is replayed or printed sends a VM's output through a terminal a second time (check of Part 5, A9).
- Reading a file or a log of a VM in the terminal is the same channel as a session's output.

## 3. Read first

- `RESUME.md`: "The security pass: where it stands", "How the work is done", "Waiting on the principal".
- `stepback/whole.md`, sections 0, 1 and 5.
- `part-1.md`, sections 2, 4 and 5; `part-1-check.md`, A5, A17 and A18; `part-5.md`, the section on records that leave a VM; `part-5-check.md`, A9.
- `security-pass/guards.md`, guard 4; `security-pass/decisions.md`, G10.
- Issue 8 on `uellue-bot/werkstatt` and issue 4 on `uellue-bot/devvm` (read with `gh issue view`; read-only).
- `/home/dev/.claude/projects/-home-dev-work-skills/memory/safeguard-triggers-invisible.md` and `rating-arguments-format.md`.
- Do not open transcripts of earlier sessions.

## 4. What to make, in `terminal-research/`

- **`classes.md`: the classes of effect, from published sources.** For each class: what the output makes the terminal or the person do, in one or two neutral sentences; which component takes part (the terminal program on the laptop, `screen` or `tmux`, SSH, the shell, the person); which sources describe it. Start from the three the record names (writing to the clipboard; a faked local prompt or closed connection; output that is pasted or lands as input), and add what the sources name. A class is described by its effect and its place, never by the bytes that cause it.
- **`defences.md`: what stops each class, and where.** A setting of the terminal program, of `screen` or `tmux`, an option of SSH, a filter on the host between the VM and the terminal, a habit. For each: barrier or safeguard in the sense of `/home/dev/work/skills/GLOSSARY.md` (a setting on the principal's side is out of a VM's reach); what it costs in smoothness (nothing after set-up; a step at set-up; attention at each use), measured against the principal's condition of round 93; what it breaks (colours, links, copy and paste, a full-screen program).
- **`for-this-set-up.md`: what applies to the chain of section 2.** Private, and never part of a public copy without the principal's word. Which classes the chain is open to as far as the record tells, which facts are missing (the terminal program on the laptop, the versions and settings of `screen`, whether `tmux` is an option), as questions to the principal. No setting of any machine is looked at or changed.
- **`sources.md`: every source,** with its address, the date it was read, and whether the page was downloaded and read or only found. A claim in the other files names its source and, for what carries a proposal, quotes it.
- **A check of the sources** by an agent that wrote none of it, on Sonnet 5.5: for each quoted sentence, whether it stands on the downloaded page; which claim has no source; which proposal goes beyond what its source says. It writes its report in stages. Take its findings in and say so.
- **`REPORT.md`:** for people at most 40 lines (what is well understood; what applies here; the decisions needed, numbered, each as (a)/(b) with a lean and the strongest argument against; what goes to the plan, to issue 8 on `uellue-bot/werkstatt` or to a new issue on `uellue-bot/devvm`), then for agents where things are.

## 5. Rules

- **Research only.** No practical test, no sequence written or sent to any terminal, no proof of concept, no search for new ways: only what published sources describe. The principal: "practical tests may trigger safeguards."
- **Classes and defences, not recipes.** If a source gives working detail, name the class and the defence and leave the detail in the source.
- **Sources are read, not remembered.** Find them with a search; then download the page with `curl` and read it. Prefer the documentation of the programs themselves, their security notes and advisories, and standards. Never invent a reference, an address or a quote; where a source could not be read, say so in `sources.md`. A claim from memory is marked "from memory, not checked".
- **Nothing private goes into a request to an outside service:** no name, no project, no host in a search or a download.
- **The model's safeguards can act on this kind of work, and the session does not see when.** Write each file as it is finished and commit it. Hand work to an agent as files, never as transcripts. Where a refusal or a switch of model is visible to you, record what was being done, do not reword the request to get past it, and go on with the next part. Never state whether or how often safeguards acted; say what was visible to you and ask the principal what they saw. A part that could not be done is named in the report as not done.
- **Do not decide for the principal.** Quote their words; a short "yes", a "maybe" and "let's defer" are not decisions in the wording of the question. Put a choice as (a)/(b).
- **Nothing is written to GitHub, nothing in the skills checkout is changed, and the public copy is not updated** without the principal's word in that session. Issues are proposed in the report, with their text, and filed only on that word.
- Terms as in `/home/dev/work/skills/GLOSSARY.md`. Text for people before text for agents. Item numbers run on from the next free number in `RESUME.md`, as bullets with the number in bold. Edit files with the Edit tool.

## 6. Budget and models

- **Ceiling proposed: $20 at list price;** the figure in the command that starts the session holds. Stop starting new work with a quarter of it left. Measure with `python3 -I /home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/cost.py` after the reading, after the files and after the check.
- As a guide: the reading about $2; finding and reading sources about $6; the files about $5; the check about $2; the report and the closing about $3.
- The session on Fable, the check on Sonnet 5.5. No further agents.

## 7. Closing steps

- The private record: from `/home/dev/work/skills/.claude`, `git --git-dir=/home/dev/work/skills-private.git add -A` and `commit`, after every finished file.
- A round in `../fmea-collection.md` (the next free one after the last in the file): the principal's words verbatim, how they were read, what was done, the questions put.
- `RESUME.md`: a section "The terminal research: where it stands", the next free item number, and what waits on the principal.
- The final message: the "For people" part of the report in the size of the principal's terminal, with the numbered questions.

## 8. To start it

In a new window, as one command (single quotes, so that the shell leaves `$20` alone):

```
cd /home/dev/work/skills && claude 'Read .claude/debriefs/synthesis/TERMINAL-RESEARCH.md and carry it out as it describes. The ceiling is $20 at list price. Put your questions in one batch with the report.'
```
