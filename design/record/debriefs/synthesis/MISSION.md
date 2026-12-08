# Mission for one unattended night: walk-throughs of development work under the Werkstatt design (private)

Written by the agent on 2026-12-01 for a fresh session, from the principal's words of rounds 73 and 74 in `../fmea-collection.md`. Not reviewed by a person. The principal is asleep while you run: do not ask them anything, decide by the rule in section 8, and report at the end.

## 1. What the principal asked for (round 73, verbatim)

> WIth everything you know:
> * The requirements analysis and walkthroughs here for the new Werkstat
> * Requirements, walkthroughs, tests, hallway tests and scenarios for skills and devvm
> * Real development work that was witnessed in debriefs, PRs, commit histories in the repos we know about (in uellue, uellue-bot and modama-rdm)
>
> Can you role play some walkthroughs through these development processes incl VM lifecycles with the new system we are designing? Please run them against the design on paper and any existing tools. Please record any perceived gaps, uncertainties, possible variations or alternatives. Also rate how similar to existing workflows and tools it will be to people (familiarity), and where friction is to be expected. In the end I'd like to get a list of open points, questions, fuzzy areas, options/alternatives and also new ideas and perspectives.
>
> Also let an independent agent look at the findings vs the design, see what holds up, and also perform some research where gaps/undertainty exist, and think about possible improvements to reduce friction, reduce cost and improve security -- ideally all at the same time! Please describe the trade-offs.
>
> If you encounter a choice, go with your lean if it is strong and cite reasons/facts, or explore several options if it is not clear. Please run as much as possible unattended and report in the end with a report and proposal for next steps.

## 2. What the principal decided about it (round 74; read that round for the words)

- **Security is off the table:** "let's take security off the table, we do that separately." Read as: no attacker's view, no probing, no search for ways through, no rating of risks. The design's guards are taken as given. Where an improvement for smoothness or cost would loosen a guard, record it as a trade-off "for the separate security pass" and do not judge it. This narrows the last paragraph of section 1: improvements aim at friction and cost; for security only the trade-off is described.
- **Model switching:** stay with "switch automatically", "and try to see if and where we got downgraded" (section 9).
- **Budget:** $130 at list price; "ok to resume if session limit is exhausted". "Just no repetitions or redundant work, we want good variation and coverage."
- **Sources:** "the public parts are enough". No other VM's debriefs, no session transcripts.
- **devvm:** "You can install devvm here and play with it, including its dependencies. Just no unknown new third party software that we didn't look at yet. Assume the specified dependencies in uellue, uellue-bot and modama-rdm are approved".
- **Which walk-throughs:** "I'd like variety and coverage, so I would be inclusive"; add more that "improve parameter space coverage".
- **Persona:** "For the time being, let it be me (coarse pass). We refine with other personas later."
- **Tie-breaker** when friction, cost and guards pull apart: round 8, as smooth as today or better, the unsafe way needing a specific action, a login flow as the yardstick for effort.
- **Agreed as proposed:** a fixed record per step; a list of every choice made by lean; the word and the skill "walk-through"; phases with a commit after each finished piece; the report form; the model mix (Fable for orchestration, review and report; Opus 5.5 for walk-throughs; Sonnet 5.5 for web research); a fresh session.

## 3. Read first, in this order

- `RESUME.md` in this folder: what the design is, what is decided per part, the lessons under "How the work is done". Do not open transcripts of earlier sessions.
- The seven sheets `part-1.md` to `part-7.md`: of each the top "For people", the section "The principal's steps, with their real cost", and "Changes per repository" or its like. These are the design on paper that the walks run against. Leave the risk tables, the "ways through" of the check reports and the FMEA files (`../fmea-*.md`) unread: they are the security side.
- `/home/dev/work/skills/design/`: `stakeholders.md`, `requirements.md`, `requirements-workstreams.md`, `architecture-workstreams.md`, `examples.md`, `testing.md`, `walkthroughs/` (seven exist; do not repeat them, build on them), `field-tests/`, `research/vm-clone.md` and `research/workstreams-tools.md`, `runbooks/agent-account.md`, the ledger `kaizen.md` and `feedback.md` (what debriefs left in the project). `/home/dev/work/skills/benchmarks/` and `GLOSSARY.md`.
- The skill `kaizen:walkthrough` (`/home/dev/work/skills/plugins/kaizen/skills/walkthrough/SKILL.md`): its method is the method here, with the output changed as section 6 says.
- Public histories, read-only with `gh` and `git`: `uellue/skills` (11 pull requests), `uellue/energymanager` (32), `modama-rdm/devvm` (17), `modama-rdm/modama`, `uellue/werkstatt`, the bot's forks, and the issues 1 to 8 of `uellue-bot/devvm` (the changes D1 to D10 that Part 1 asks of devvm).

## 4. Phases

Commit the private record after every finished file (section 10). Check the cost after every batch (section 9).

- **Phase 0, cases and plan** (you, plus one agent on Sonnet 5.5 for the histories). From the public histories and `design/`, collect real pieces of work as anchors: for each a link, what was done, in which steps, with which tools, and what went wrong or took long. Write `walkthroughs/00-cases.md`. Then write `walkthroughs/01-plan.md`: the walks you will run, each with its anchor case, the cells of the matrix in section 5 it covers, and the files its agent gets. Aim at 14 to 18 walks; drop a walk that covers no cell another walk leaves open.
- **Phase 1, tools for real** (one agent on Opus 5.5, or you). Install devvm in this VM from `modama-rdm/devvm` at a commit you name, with the dependencies its README names (this VM: 8 CPUs, 15 GB memory, 72 GB free disk, `/dev/kvm` present, `sudo` without password; the user is not yet in the `kvm` or `libvirt` group). Walk a VM's life for real and time each step: create, `setup-dev` as far as it goes without any login, ssh, a file in and out, a snapshot, `save` and start, `reset`, destroy and re-create. The time of one full rebuild is a number the design waits for (Part 6: "one timed rebuild"). Note what the defaults are against changes D1 to D10. No credential goes into a nested VM: no Claude token, no GitHub token, no git identity of the principal's; stop a step that needs a login and record that it does. Write `walkthroughs/02-devvm-trial.md`. If nested VMs do not work here, say what failed, with the output, and go on from the README and the script.
- **Phase 2, the walks** (agents on Opus 5.5, three or four at a time). One agent per walk, briefed with: the persona, the process and its anchor case, the files to read, the record format of section 6, the findings of phase 1 that bear on it, and the rule of section 2 on security. After each batch, read what came back and adjust the remaining walks so that they do not repeat findings already made; note the adjustment in `choices.md`.
- **Phase 3, merge** (you). `walkthroughs/findings.md`: every finding once, with the walks it came from, sorted by kind (section 6) and by part of the design.
- **Phase 4, the independent look** (one agent on Fable that wrote none of the walks, briefed as their opponent). It gets the findings, the sheets as in section 3 and the plan. It says for each cluster of findings what holds up against the design and the existing tools, what is an artefact of a walk on paper, and what the walks missed; and where a gap or uncertainty could be settled by looking something up, it lists the question. Report: `walkthroughs/review.md`.
- **Phase 5, research** (agents on Sonnet 5.5, at most four, one per group of questions from phase 4). Published documentation and practice only, quotes read on downloaded pages (`RESUME.md`, "How the work is done"), nothing installed that section 8 does not allow. Reports: `walkthroughs/research-<topic>.md`.
- **Phase 6, improvements and report** (you, on Fable). Proposals that reduce friction or cost, each with its trade-off, and where it touches a guard the note for the security pass. Then `walkthroughs/REPORT.md` and the closing steps of section 10.

## 5. The space the walks should cover

Not a list to run in full; a matrix to cover with as few walks as possible. One walk usually crosses several rows.

- **Repository and kind of work:** the kaizen plugin in `skills` (a plugin loaded from its checkout, evals, a field test with a colleague, a release and a user's update); `energymanager` (hardware on an automation PC, a test branch tried on the real device); the search and crawler work in `modama` (Docker Compose, services, data that must not be changed); devvm itself (a tool that runs on the host and builds the VMs it is developed in); Werkstatt itself (the enrolment and the scripts on the workstation, which arrive through the path they guard); a repository that is new to agent work (first set-up).
- **A VM's life:** create and enrol; the first session of a day; pause and resume; root or Docker needed for a task; the token's end with unmerged work, and the rebuild; a slip and a reset to the enrolment's snapshot; a rebuild because the principal has doubts (walk the procedure, not the attack); moving one of today's VMs with a shared checkout over; two VMs on one fork for two features.
- **The road of a change:** issue to branch to draft pull request on the fork, the link and draft description for the principal's own pull request, the read, the merge (fast-forward, with a second open branch that must be rebased), the release as a second act; a small docs-only change; a dependency or plugin update; a contribution or an issue from a stranger; review of someone else's pull request.
- **Around the work:** starting work from the chat; a hand-over between two sessions and across a rebuild (the private record, memory routed out); a debrief; the principal away from the desk; the recorded login and the list of flags as a daily habit; a flag that turns out to be the principal's own act; a usage limit reached mid-task; GitHub or the network down for an hour; an unattended run on a timer.
- **Tools beside Claude Code:** a machine for another provider's tool (its life only: create, sign in, hand a brief in, get a report out); a dev container in place of a VM.

## 6. The record

Every walk is one file `walkthroughs/wt-<nn>-<slug>.md`, written by its agent, with:

- **Head:** persona (the principal, as they work today), the process, the anchor case with its link, which cells of section 5 it covers, what was run for real and what was walked on paper, the assumptions it rests on.
- **Steps table,** one row per step, with these columns: no.; what the principal does (the command, the page, the file); what the design says (sheet and section) and what exists today (tool, command, file, or "nothing"); what they need to know and whether anything tells them; what goes wrong or is unclear; familiarity; friction; findings (ids).
- **Familiarity,** against how the principal works today (devvm with a shared checkout, terminal and GitHub, the merge button, the clipboard, the link and draft description for a pull request as in energymanager): 5 as today; 4 a known tool with a new option; 3 a new command of a known kind; 2 a new habit; 1 a new concept to learn.
- **Friction,** per occurrence and with how often it occurs: 0 none; 1 below a login flow; 2 a login flow (click a link, paste a token); 3 more than that, or a wait of minutes; 4 it stops the work or invites the bypass. Name the bypass where there is one.
- **Findings,** each with an id `W<nn>-<k>`, a kind, one or two sentences, the step, and the source (a file and line, a command and its output, a link): `gap` (the design or a tool does not cover it), `unclear` (covered, but two readings), `contradiction` (two sheets or a sheet and a tool disagree), `friction`, `variation` (another way the same step could go), `alternative` (another design for it), `idea`, `question` (only the principal can answer). Where you have no fact: "No fact; assumption: …".
- **The two hats** of the skill (product, developer), three to six lines each. Leave the security hat out.
- **Skill friction:** one line on what in the walk-through skill did not fit.

Differences from the skill's own output rules, on purpose: nothing is written under `/home/dev/work/skills/design/` or anywhere else in the skills repository, which is public; acceptance examples and ledger lines are collected in `walkthroughs/for-the-project.md` for the principal to route.

## 7. The report

`walkthroughs/REPORT.md`, for people first and short (the principal reads short hand-overs, not documents; what needs them stands in the short part and in your final message):

- **For people,** at most 60 lines: what was run and what was only walked on paper; the ten findings that matter most; the numbers measured (rebuild time above all); where the design is close to today's work and where it is furthest; the proposals with their trade-offs in one line each; the questions only the principal can answer, numbered on from **167** as bullets with the number in bold; what you chose by lean and they may want to overrule; where a model other than the one asked was recorded; the cost.
- **For agents:** the lists the principal asked for (open points, questions, fuzzy areas, options and alternatives, new ideas and perspectives), each item with its finding ids; what held up in the independent look and what did not; the research with its sources; a proposal for next steps in an order, with what each needs.

## 8. Rules for the night

- **No questions to the principal.** At a choice: if your lean is strong, take it and write one line into `walkthroughs/choices.md` (the choice, the lean, the fact or reason, how to undo it). If it is not, explore the options in the walk or the report and do not decide.
- **Nothing leaves this VM except reads.** No push, no issue, no comment, no pull request, no edit of anything on GitHub. No change to the skills checkout or its branch. No setting of Claude Code changed. Nothing on the principal's Claude account.
- **Software:** devvm and what its README and scripts name as dependencies, and what the repositories of `uellue`, `uellue-bot` and `modama-rdm` specify, may be installed in this VM or in a nested VM. Nothing else that is new. If a step would need other software, record the need and walk the step on paper.
- **Security is not this mission** (section 2). Do not read or restate attack findings; if a walk runs into one, write "for the separate security pass" and one neutral line.
- **Claims carry a source;** what is from memory says so. Claims about Claude Code's behaviour that go into a proposal are looked up on the downloaded page first. Before you propose a mechanism, search the repositories for one that exists (`RESUME.md`, the slips of Parts 5 and 7).
- **No repetition:** one walk per anchor case; a finding already made is cited by its id, not found again; agents get the list of findings so far.
- **Briefs for agents** state the goal, the files, what is already known, the record format and the token aim (about 150,000 for a walk); each agent writes its file in stages and returns the path and its five main findings.
- **Terms:** `GLOSSARY.md`; "walk-through", not "role play".

## 9. Budget, limits and models

- **Ceiling $130** at list price for the whole mission. Stop starting new work when $97.50 is spent, and use what is left only to merge, report and close.
- **Measure, do not guess:** after phase 0 and after every batch run `python3 /home/dev/work/skills/.claude/debriefs/synthesis/walkthroughs/cost.py` (the newest session of the project, which is yours; or give your session's id). It sums your session and its agents from the plugin's `usage.py`; the price of cache writes in it is an assumption, stated in the script. Keep the running figure in `walkthroughs/cost.md`.
- **Plan as a guide:** phase 0 about $6; phase 1 about $8; the walks about $50 (about $3 each); the independent look about $10; research about $8; your own session about $25. If the walks cost more each, run fewer and say which cells stay open.
- **The plan's usage limit:** if the session stops at it, it continues by itself after the reset; that is agreed. An agent that failed at the limit is continued with SendMessage, not started again.
- **Models:** start walk agents with `model: "opus"`, research with `model: "sonnet"`, the independent look with `model: "fable"`.
- **Where a model was switched** (the principal: "try to see if and where we got downgraded"): the setting is "switch automatically", so a flagged request is re-run on another model and the run goes on. Keep `walkthroughs/agents.md`: per agent its label, the model asked, its id. At the end set the models recorded by `cost.py` beside it, for your own session too, and report every difference with the phase and the file it concerns. What the record's field holds after a re-run is not known (Part 7, section 2); say that with the table. Do not state from your own view whether a safeguard acted. If an agent fails with a refusal, note it, and re-brief it once without the material that is most likely the cause; do not open its transcript.

## 10. Closing steps

- The private record: `git --git-dir=/home/dev/work/skills-private.git add -A` and `commit`, after every finished file and at the end.
- A round in `../fmea-collection.md` (the next is 75): what was done, the figures, the questions put, no words of the principal.
- `RESUME.md`: a section "Walk-throughs: where they stand", and what the walks hand to the step back; the next free item number.
- The final message to the principal: the "For people" part of the report, in the size of their terminal, with the numbered questions; then stop.
