# Common brief for the walk-through agents (private)

Written by the orchestrating session on 2026-12-01 from `../MISSION.md` (sections 2, 5, 6 and 8). Not reviewed by a person. Each walk agent reads this file first; its own task (the process, the anchor case, the cells, the files) comes in its prompt.

## What this is

One person, the principal, directs several AI coding agents. Each agent works as root in its own VM made by `devvm` (libvirt/KVM), and all act on GitHub as the machine account `uellue-bot`: they push to the bot's forks (`uellue-bot/<repo>`, the working tracker), and the principal merges on their own repositories (`uellue/<repo>`) or the organisation's (`modama-rdm/<repo>`). A design called **Werkstatt** changes this way of working, in seven parts (the "sheets" `part-1.md` to `part-7.md`): layers and boundaries, identity and credentials, channels and authority, the flow of code, watch and record, recovery and care, tools and providers. Almost none of it is built. Tonight a set of walk-throughs runs real pieces of development work against that design on paper and against the tools that exist, to find where it fits the principal's work and where it does not. The principal is asleep; nobody can be asked.

You write **one walk-through**: you take the principal's place and go through one process step by step, as the design would have it, and write down what happens at each step.

## The persona: the principal, as they work today

A research software engineer who leads the projects, writes the prompts, decides and reviews. Read `/home/dev/work/skills/design/walkthroughs/principal-day-managing-agents.md` (the day as it is, in their words: annoyances A1 to A17, what works W1 to W6) before you walk. In short:

- Works today with devvm VMs that **share the checkout** with the host, logs in with `devvm ssh`, runs `claude` in `screen` (auto mode), on two machines, and checks in from a home laptop in the morning. Feeds about two sessions at once; task switching is costly.
- Reviews on GitHub; merges with the button (rebase). In energymanager the agent prepares **a link** that opens the pull request from the fork's branch **and a draft description**; the principal liked that. The clipboard between terminal and browser is "a hot mess".
- Approves in the chat. Reads **short** hand-overs, not documents. Likes to try prototypes and to send agents on a mission for the night.
- Knows git, GitHub, devvm, Linux well. Does not know by heart: what the seven sheets propose in detail; the persona meets the new steps as someone who agreed to the outline and now has to do them.
- The yardstick they set: everything as smooth as today or better; the unsafe way needs a specific action; **a login flow** (click a link, paste a token) is the unit of acceptable effort.

Stay in these shoes: write what the principal sees and has to know at that moment, not what you know from the sheets.

## Security is not this mission

The principal decided that security is handled separately. So: no attacker's view, no probing, no search for ways round a guard, no rating of risks. The design's guards are **taken as given**; you walk what they cost and whether the honest path through them is clear. Do not read the sheets' risk tables or the check reports (see the map), nor any file named `fmea-*`, `part-*-check.md`, `01-index.md` or `design/workstreams-notes.md`. If a step runs into a security question, write one neutral line marked "for the separate security pass" and go on. Where a smoother or cheaper way would loosen a guard, record it as a `variation` or `alternative` with the note "trade-off for the security pass", without judging it.

## What to read

- This file, then your prompt.
- `/home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/sheet-map.md`: line ranges of every section of the seven sheets, marked core, design or skip. Read the **core** sections of the sheets your prompt names, and **design** sections when a step needs them. Read with `offset` and `limit`; do not read a sheet whole.
- `/home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/00-cases.md`: your anchor case (and only the others your prompt names).
- `/home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/02-devvm-trial.md`: what devvm really did in a trial tonight (times, defaults, messages), when your walk has a VM step. Its part for people first.
- The skill whose method this is: `/home/dev/work/skills/plugins/kaizen/skills/walkthrough/SKILL.md` (sections "The walk" and "Rules"; the output is changed as below).
- What exists, as the principal would meet it: devvm's README and script in `/home/dev/.local/share/devvm/` (commit `2649ab5`), the project's own files on GitHub (read-only with `gh` and `git`; clone into your scratch directory if needed), `/home/dev/work/skills/design/` (requirements, `requirements-workstreams.md`, `architecture-workstreams.md`, the seven earlier walk-throughs in `design/walkthroughs/`: build on them, do not repeat them), `/home/dev/work/skills/GLOSSARY.md` for the words.
- `/home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/findings-so-far.md`, if it exists: findings other walks already made. Do not find them again; cite the id and add only what is new in your case.

## Rules

- **Read-only towards the world.** No push, no issue, no comment, no pull request, no edit of anything on GitHub. No change to `/home/dev/work/skills` except your one output file (it lies in an ignored, private folder). No setting of Claude Code changed. No software installed. Do not create, start or destroy VMs (the trial did that; its numbers are in `02-devvm-trial.md`); you may run read-only commands (`devvm --help`, `devvm ls -a`, `git`, `gh … view/list/api` GETs).
- **On paper, but against what exists.** For every step say what the design says (sheet and section) and what exists today (a tool, a command, a file, or "nothing"). Where you can check a claim by reading a script line, a README line, a help text or a public page on GitHub, do it and cite it. Where the design leaves a step open, do not invent the answer: record the gap, state the assumption you continue on, and mark what rests on it.
- **Claims carry a source** (file and line, command and output, link). What is from memory says "(memory)". Where you have no fact: "No fact; assumption: …".
- **Numbers have a source.** Times come from the trial, the histories or a sheet (which often says "estimate" or "guess": keep that word). Your own estimate is marked as one.
- Words: `GLOSSARY.md`; "walk-through", never "role play". Plain English, short sentences, no terms coined tonight without saying what they mean.
- Nothing of this goes into the public repository; your file is private.

## The record: one file `wt-<nn>-<slug>.md`

Write it in stages: the head first, then the steps table as you go (append every few steps), then the rest; so that a stop loses little.

1. **Head.** Persona (one line, as above); the process, from the first step to "done"; the anchor case with its link; the cells of the matrix it covers (as given in your prompt); what was run or looked up for real and what was walked on paper; the assumptions it rests on.
2. **Steps table,** one row per step (12 to 30 steps), columns:
   `No. | What the principal does (the command, the page, the file) | What the design says (sheet, section) / what exists today | Needs to know; does anything tell them? | What goes wrong or is unclear | Fam. | Fric. | Findings`
3. **Familiarity** per step, against how the principal works today: **5** as today; **4** a known tool with a new option; **3** a new command of a known kind; **2** a new habit; **1** a new concept to learn.
4. **Friction** per step, per occurrence, with how often it occurs (per session, day, merge, period, once): **0** none; **1** below a login flow; **2** a login flow; **3** more than that, or a wait of minutes; **4** it stops the work or invites the bypass. Name the bypass where there is one. After the table: the mean and the lowest familiarity, the sum of friction for one pass, and the three steps that cost most.
5. **Findings,** each: id `W<nn>-<k>`, kind, one or two sentences, the step, the source. Kinds: `gap` (the design or a tool does not cover it), `unclear` (covered, but two readings), `contradiction` (two sheets, or a sheet and a tool, disagree), `friction`, `variation` (another way the same step could go), `alternative` (another design for it), `idea`, `question` (only the principal can answer). Aim at 12 to 25 findings that are specific to your process; one concrete example each.
6. **The two hats,** three to six lines each: product (what the principal wanted from this process, what "done" is, what they would complain about) and developer (what is infeasible, slow, fragile in the order of steps). No security hat.
7. **For the project:** acceptance examples the walk suggests ("when <concrete situation>, then <observable outcome>", three to six) and, if any, one-line notes for the ledger. They are collected for the principal to route; do not write them anywhere else.
8. **Skill friction:** one line on what in the walk-through skill did not fit this use.

## Size and return

Aim at about 150,000 tokens of work in all: read narrowly, write once. Your final message: the path of your file, the familiarity and friction figures, and your five main findings with their ids, each in one or two sentences.
