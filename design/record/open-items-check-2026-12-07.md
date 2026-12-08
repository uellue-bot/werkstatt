# `design/open-items.md`, row by row, against the build and the trackers (2026-12-07)

Compared: `design/open-items.md` on `uellue-bot/werkstatt` `build` at `9c21b15` (all 228 rows of its sections A and B), the code and READMEs on `build` of the three forks (Werkstatt `9c21b15`, devvm `f523b4a`, skills `2d0911e`), `openspec/changes/`, `openspec/stage-3-answers.md`, `openspec/build/record.md`, and the issues and pull requests of `uellue-bot/werkstatt` (1 to 59), `uellue-bot/devvm` (1 to 19) and `uellue-bot/skills` (1 to 23), all states. Drafted by an agent (Claude Code, Opus 5.5); not reviewed by a person; nothing filed.

**States.** `built` (where); `issue` (tracker and number; "by reference" where the issue names the row's subject or its piece but not the row); `settled` (by which answer or decision, nothing left to do); `obsolete` (replaced by what); `open, no issue` (with where the draft below takes it: "draft N" or "comment #N"). A row partly built takes the state of what is left. Short tracker names: `w#` is `uellue-bot/werkstatt`, `d#` is `uellue-bot/devvm`, `s#` is `uellue-bot/skills`.

**Counts** (228 rows; the file's own count says 238 open, but its tables hold 228 rows): built 29; issue 86 (of them 37 by reference only, each named in a comment below); settled 12; obsolete 2; open, no issue 99 (61 go to the nine drafts, 38 to comments on existing issues). Five rows carry a "not verified".

## 1. The table

### A. From the sheets, the record and the trackers

| Id | Item, in short | State |
|---|---|---|
| R2 | token period of 30 days, how it feels | issue: w#57 (plan §8 trial "the token period of 30 days: how it feels") |
| R5 | ranks for hidden text and a full login | issue by reference: w#53 (piece 11 rows); comment #53 |
| R6 | re-creation at the token's end; first rotation timed | issue: w#53 (quotes D 59: 149 and the timed rotation), w#57 |
| R7 | Workflows right on the VMs' tokens | settled: deferred (round 37) |
| R8 | anything at `claude.ai/code/routines`; "Remote sessions" | issue: w#7 |
| R9 | Owner asked about the vendor's verification programme | settled: deferred (round 71) |
| R10 | which other provider's tool first | settled: deferred (round 71); w#58 names it |
| R11 | the seat's tier; the clearance | settled: deferred (round 71) |
| R12 | this VM's own "ask each time" | settled: the principal's own `/config`; the template's setting is w#51 |
| R13 | first trial of the reader VM | issue: w#48 (plan §8 trial quoted there) |
| R14 | backing up `~/werkstatt/` | issue: w#57 ("`~/werkstatt/` made and backed up") |
| R15 | rules on `main`, checklist, check | issue: w#56, s#13 |
| R17 | what the officer may later do on a repository | open, no issue: draft 8 |
| R18 | merge and release / update / pin: one mechanism or three | open, no issue: comment #41 |
| R19 | words for the glossary | built: `GLOSSARY.md` (three standings, site file, template, rotation, private record, period, code-running files; "scope" has no entry) |
| R20 | a GitHub App for token churn, flags and the verdict | issue: w#27 point 2 names a GitHub App for per-machine tokens; flags and verdict: comment #53 |
| R22 | the architecture of 2026-11-24 frozen in `design/record/` | built: `design/record/` (138 files) |
| R23 | own code grows (about 38 pieces) | open, no issue: draft 8 |
| R24 | unattended runs must not exhaust weekly limits | issue: w#54 |
| R25 | what a VM sends over the network is seen by nothing | issue: d#11; the week of the name log is in w#57 |
| R26 | "recreation of whatever happened" | open, no issue: comment #48 |
| R27 | where content without a clear home goes | built: one design in `design/`, the rest in `design/record/` |
| R28 | who keeps this list | built: `design/open-items.md`, kept by the directing session |
| R29 | merge command and watcher arrive through the path they guard | settled: plan §3 order (pieces 9 and 10 after 7, the button with `--match-head-commit` until then) |
| R30 | the list for the plan's Owner | open, no issue: draft 8 |
| R31 | Antigravity CLI, Aider, Goose not looked at | open, no issue: comment #58 |
| R32 | the collection's own first list of open points | open, no issue: draft 9 |
| R33 | kaizen ledger rows 327 to 331 | open, no issue: row 327 is s#20; rows 328 to 331 not traced: draft 9 |
| R34 | review request on skills draft pull request 2 | obsolete: draft 2 closed, successor s#19 (w#20, note of 2026-12-03) |
| R36 | the kernel's rules tried on `kaizen-0.6.2` | issue: s#19 (draft pull request, built and reviewed; waits for the principal's read) |
| R38 | 92 acceptance examples of the walks into `requirements.md` | open, no issue: still only in `design/record/debriefs/synthesis/walkthroughs/for-the-project.md`; draft 9 |
| R39 | the sheets' sections "to check or try" | open, no issue: draft 9 |
| R40 | not covered by any sheet (network, other principals, a stop, restore, signed releases, vulnerability report, unattended runs) | open, no issue in part: network d#11, restore w#57, unattended w#54; other principals and a stop: draft 6; signed releases and vulnerability report: comment #41 |
| R41 | when the second provider's review happens | issue: w#53 (quotes D 94: 237); brief built (`design/runbooks/review-brief-second-provider.md`, w#23 merged) |
| R42 | the import probe | built: piece 3 (`/etc/claude-code/CLAUDE.md`, the variable pinned to `0` in `enrolment/claudes-home/managed-settings.json`) |
| R43 | devvm on WSL, otherwise a dev container | issue: w#57 (plan §8), w#31 |
| R44 | self-hosted models for private data | open, no issue: draft 8 |
| R45 | "credentials don't go through" readers | issue: w#48 (quotes it) |
| R46 | the public copy of the record | open, no issue; not verified whether the public copy was brought up to date: draft 9 |

### B. Part 1

| Id | Item, in short | State |
|---|---|---|
| L1-a | `reset` and `test` delete unfetched commits | built: d6 (`devvm` `build`; d#6 closed) |
| L1-b | no command to copy in or out | built: d5 `devvm cp` (d#5 closed) |
| L1-c | `docker cp` for containers, a runbook line | issue by reference: w#31; comment #31 |
| L1-d | live view without a shared folder | issue: d#2 (read-only mounts); trial in plan §8 |
| L1-f | exchange through ignored files of the shared checkout | open, no issue: comment d#1 |
| L1-g | order of the last steps when a shared VM moves | open, no issue: draft 1 |
| L1-h | which checkout "stays behind" and is deleted | open, no issue: draft 1 |
| L2-a | no machine that holds nothing but a login | built: d7 `devvm create --agent` (d#7 closed) |
| L2-b | VM user in the `docker` group | issue by reference: w#58 (a later security pass); comment #58 |
| L2-c | a root grant outlasting runs of hours | issue: d#8 |
| L2-d | Docker leaves the sandbox; a standing list per project | open, no issue: comment #53 (site file, host half) |
| L2-e | rootless Podman | issue: w#57 (plan §8 trial) |
| L2-f | root in a container by `docker exec` | issue by reference: w#31; comment #31 |
| L3-a | the container form of rebuild, record, warning | issue: w#31 |
| L3-b | the container definition shares the checkout | issue by reference: w#31; comment #31 |
| L3-c | no snapshot or reset for a container | issue by reference: w#31 (plan §8 "a reset of a dev container"); comment #31 |
| L3-d | "rebuild" means two things | issue by reference: w#31; comment #31 |
| L3-e | Claude's home in a volume | issue by reference: w#31; comment #31 |
| L3-f | Node.js on the workstation for container definitions | issue by reference: w#31; comment #31 |
| L4-a | `@` imports from an added folder | built: piece 3 (instruction text placed in Claude's home) |
| L4-b | a fresh clone has no hooks path | open, no issue: the enrolment sets no `core.hooksPath` in the checkouts (only `design/runbooks/agent-account.md:96` does, by hand): draft 7 |
| L4-c | a project's skills and hooks from an added checkout | built: piece 3, `werkstatt-claude` (`--setting-sources user --add-dir`) |
| L4-d | the debrief cannot find sessions started from Claude's home | open, no issue: draft 5 (not verified in a machine; `usage.py` finds by starting folder) |
| L4-e | the starter hands over the issue and the resume file | open, no issue: `werkstatt-claude` passes arguments only: draft 7 |
| L4-f | `screen` and the session's title | issue: d#12; w#8, w#10 |
| L4-g | trust question at every start | issue by reference: w#58; comment #58 |
| L5-a | six failures for a first user | issue: d#10 (d10 built; four defects left there) |
| L5-b | a README note that reads as a step; nine tests skipped outside `libvirt` | open, no issue: draft 1 |
| L5-c | host's git identity at `create` | built: d7 (agent machine gets the bot's identity; d#7 closed) |
| L5-d | two VMs share a checkout without warning | issue: d#1 |
| L5-e | a host reboot leaves VMs off | issue: w#57 ("a setting so that a reboot saves and restores VMs") |
| L5-f | `devvm save` for an honest pause and after a flag | open, no issue: comment #53 (the pause, piece 11) |
| L5-g | disk sized by RAM times snapshots | open, no issue: draft 1 |
| L5-h | a base image with the tools baked in | settled: answer 1 P (the enrolment's installs, `enrolment/installs`); the base image line is in w#59 |
| L5-i | `devvm fetch` from a linked worktree | open, no issue: d#1 covers D1 (open), D3 is built; comment d#1 |
| L6-a | no category for data an agent must not see | open, no issue: draft 2 |
| L6-b | no route for a project's own third-party keys | open, no issue: draft 2 |
| L6-c | a scan for private data needs the private values | open, no issue: answer 71 P lets the scan run in a VM with the values handed to it; where they live is answer 15 O: draft 2 |
| L6-d | the field-test recording without a shared checkout | open, no issue: comment #48 |
| L6-e | data-heavy projects keep the index outside every VM | open, no issue: draft 2 |

### Part 2

| Id | Item, in short | State |
|---|---|---|
| I1-a | a half-finished enrolment; no "done" check | built: `enrolment/commands/werkstatt-done`, run by `werkstatt create` and `add` |
| I1-b | the enrolment's check needs a second fork (canary) | open, no issue: comment #53 (host half) |
| I1-c | one Claude token told from another | issue: d#15, w#22 |
| I1-d | where token values travel; the shared token line in `site.env` | open, no issue: answer 54 built in d7 (the line stops `setup-dev` for an agent machine); host half: comment #53 |
| I1-e | the runbook says the bot's token has no end date | open, no issue: `design/runbooks/agent-account.md:38` still says "expiration: none"; comment #59 |
| I1-f | token page in the wrong browser profile; make the VM meanwhile | built: `bin/werkstatt` step `token` ("Open this link in the browser profile of BOT") |
| I1-g | delete the old token in the same sitting | issue by reference: w#53 (pieces 7 and 11); comment #53 |
| I1-h | the bot's second factor; a passphrase per VM per period | open, no issue: comment #57 (part of R2) |
| I2-a | CI on the principal's pull request | issue: w#9; Actions settings trial in w#57 |
| I2-b | runbook lacks invitation, labels, a first brief | open, no issue: `werkstatt create` steps `invite`, `accept`, `label` built; runbook w#24 open; the first session's brief: draft 7 |
| I2-c | three lists must name a new repository | issue by reference: w#53 (piece 9); comment #53 |
| I2-d | the interaction limit's date | issue: w#56 |
| I2-e | who opened energymanager's pull request 1 | settled: answer 14 R (`uellue-bot`) |
| I2-f | examples E52 to E57 describe one token per bot | settled: answer 3 R (no `setup-bot`); the examples' wording: comment #59 |
| I2-g | the colleague's variants of the runbook | issue by reference: w#58 (second round of walk-throughs); comment #58 |
| I2-h | a ruleset exported and imported | issue: w#57 (plan §8) |
| I3-a | a successor's key on its predecessor's branch | open, no issue: comment #53 |
| I3-b | a new branch name closes the pull request | open, no issue: comment #53 |
| I3-c | what `<vm>` in a branch name is | open, no issue: comment #53 (plan §10, one scheme of names) |
| I3-d | VMs of one repository share one git directory | issue: d#1 |
| I3-e | a `screen` window per VM | issue: d#12 |
| I3-f | rescue branch; a session's first 401 | issue by reference: w#53 (pieces 9 and 11); the instruction line is not in `enrolment/instructions.d/`; comment #53 |
| I3-g | old VM stopped before the successor gets the branch | open, no issue: comment #53 |
| I3-h | host keys of destroyed VMs | built: d7, an agent machine's host key goes at `destroy` (`devvm` usage) |

### Part 3

| Id | Item, in short | State |
|---|---|---|
| C1-d | approval for an act whose object does not exist; a colleague's pushes | open, no issue: draft 6 |
| C2-a | a comment of the principal's reaches no session | open, no issue: draft 4 |
| C2-b | a voided comment after the flag is closed | open, no issue: comment #53 |
| C2-c | work from issues the bot wrote; a read-back | open, no issue: draft 4 |
| C2-d | who sends a drafted issue about the plugin | open, no issue: draft 4 |
| C2-e | two inboxes for dropped ideas | open, no issue: draft 4 (`werkstatt create` makes the label `idea`; the second inbox, the ledger, is not joined) |
| C2-f | the ledger's inbox unrouted | open, no issue: draft 5 |
| C3-a | a review's report stays in the VM; two-pass brief | open, no issue: the two passes are in `CODING_STANDARDS.md` on skills `build` (s1; not on `main`, see w#49); the report: draft 4 |
| C3-b | the design a building agent needs was private | built: `design/README.md`, `design.md`, `plan.md` |
| C3-c | no template for a mission brief | open, no issue: draft 5 |
| C3-d | no template for the resume file | open, no issue: draft 5 |
| C3-e | who writes the review brief; first pull requests text only | obsolete: the brief is `CODING_STANDARDS.md` (s1); code went to the forks' `build` [D 115: 294] |
| C3-f | the read-back until the morning | open, no issue: draft 4 |
| C4-a | memory notes about the principal; no template | issue: s#12 |
| C4-b | memory after a reset | open, no issue: comment s#12 |
| C4-c | an agent's proposed change to the template | open, no issue: comment s#12 |
| C4-d | memory read twice | open, no issue: comment #53 (watcher's ranks) |
| C5-a | hidden text fires on templates | issue by reference: w#53 (piece 11); comment #53 |
| C6-a | how long a flag waits while the principal is away | issue by reference: w#53 (piece 9); comment #53 |
| C6-d | Remote Control's push needs a full login | issue: w#1 |
| C6-f | where a login from the laptop is recorded | open, no issue: comment #48 |
| C6-g | two workstations, two lists | issue by reference: w#58; comment #58 |
| C6-h | the bot's browser profile on the laptop | open, no issue: comment #53 (rotation) |

### Part 4

| Id | Item, in short | State |
|---|---|---|
| M1-a | nothing ties the merge to CI | issue by reference: w#53 (piece 10); comment #53 |
| M1-b | commit id after a rebase; the button | issue: w#53 (quotes D 50: 124, D 39: 105) |
| M1-c | page of the last read for short pull requests | issue by reference: w#53 (piece 10); comment #53 |
| M1-d | large changes make the last read hours | issue: s#19 (the trial of the kernel's rules) |
| M1-e | "what changed since you last looked" | open, no issue: comment #53 |
| M1-f | about 5 acts per pull request against 9 | open, no issue: comment #53 |
| M1-h | does a fast-forward push mark a fork's pull request merged | issue: w#57 (plan §8 trial) |
| M2-a | a VM enrolled by hand cannot pass the merge command | issue by reference: w#53 (piece 10); comment #53 |
| M2-b | "no name but the bot's" | issue by reference: w#53 (piece 10); comment #53 |
| M2-c | rewritten history keeps old committer dates | issue: w#57 (plan §8 trial) |
| M3-a | the agents' habits written nowhere; energymanager's clipboard | open, no issue: draft 3 |
| M3-b | record-only pull requests; quiet paths; is `CLAUDE.md` code | built: piece 1, `bin/werkstatt-code-files` |
| M3-c | an agent's inline comments into the review form | issue by reference: w#53 (piece 11); comment #53 |
| M3-d | the mark of an agent's draft in a review | open, no issue: draft 4 |
| M3-e | a draft too long for a link; links in `screen` | issue: w#8 (the link part built by s2, w#6 closed) |
| M4-a | version, tags, order of a release | issue by reference: w#41; comment #41 |
| M4-d | six gaps of the release runbook | issue by reference: w#41; comment #41 |
| M4-e | the switch to `#stable` is three commands | issue by reference: w#41; comment #41 |
| M4-f | the principal's own VMs follow pins | open, no issue: comment #41 |
| M4-g | moving `stable` back | issue by reference: w#41; comment #41 |
| M5-a | who owns what a VM gets | settled: answer 1 P |
| M5-b | tools every agent VM needs | built: `enrolment/installs` |
| M5-c | which pins exist, when one is behind | open, no issue: pins built (`enrolment/installs`, `kaizen.pin`), OpenSpec and Node.js at latest, nothing says when a pin is behind: draft 7 |
| M5-d | Claude Code's first install, channel, pinned references | built: trial in `openspec/changes/6-enrolment-machine-half/trials.md` |
| M5-e | the plugin-development exception | built: `werkstatt-claude`, `plugin_dir` (answer 61) |
| M5-f | what a Compose build pulls | open, no issue: draft 7 |
| M5-g | the `.devvm/` route needs a merge first | built: d3 `create --from` reads the definition from the remote |
| M5-h | what an agent may do with a dependabot pull request | open, no issue: draft 7 |
| M6-a | the base is a branch other than `main` | issue by reference: w#53 (piece 10); not verified what `werkstatt create` takes as base; comment #53 |
| M6-b | the definition on the working branch, or nowhere | built: d3 (definition from the remote, work branch apart) |
| M6-c | where the checkout for `create` lives | built: d3 (devvm stores the definition) |
| M7-a | devvm's installer cannot install a fixed version | issue: w#41 (`install.sh` now leaves a tag or commit checkout alone) |
| M7-b | no update to a named commit | built: piece 2, `bin/werkstatt-update` |
| M7-c | the watcher's timer; the one stop | issue by reference: w#53 (piece 9); comment #53 |
| M7-d | a change meets the workstation only after its merge | settled: the build machine plays the workstation [D 110: 278] |
| M7-e | devvm's own tests make and reset real VMs | built: `tests/run.sh` (lint and unit without a VM; `e2e` apart), d6 |
| M7-f | `devvm` not on the path in a devvm VM of devvm | open, no issue: `.devvm/provision.sh` links it only from a shared checkout: draft 1 |
| M7-g | whether a colleague moves by named commit | open, no issue: comment #41 |
| M7-h | when the button stops being the way in | open, no issue: comment #53 |
| M8-a | a test on the automation PC | open, no issue: draft 3 |
| M8-b | staging has no row | open, no issue: draft 3 |
| M8-c | deploy by hand: acts per commit | open, no issue: draft 3 |
| M8-d | every result crosses by the clipboard | open, no issue: draft 3 |
| M8-e | code run on the PC; commit judged against merged | open, no issue: draft 3 |
| M8-f | writes into production data | open, no issue: draft 3 |
| M8-g | no tie between a backup and a test deploy | open, no issue: draft 3 |
| M8-h | a reproduction has no machine | open, no issue: draft 6 |

### Part 5

| Id | Item, in short | State |
|---|---|---|
| F1-a | "look now" on rebuilt history | issue by reference: w#53 (piece 9); comment #53 |
| F1-b | the principal's own slip gives two flags | issue by reference: w#53 (piece 9); comment #53 |
| F1-c | no start mark | issue by reference: w#53 (piece 9); comment #53 |
| F1-d | a doubt that stays; an hour without GitHub | issue: w#57 (plan §8, the watcher's round on the real forks) |
| F1-e | two VMs that both debrief conflict on ledger rows | open, no issue: draft 5 |
| F2-a | evidence for "a VM, or you" | issue by reference: w#53 (piece 9); comment #53 |
| F2-b | a theme for the bot's account | issue: w#57 (plan §8) |
| F2-d | how often the flag would arise | issue: w#57 (plan §8) |
| F3-a | transcripts lost at a reset | built: d5 `devvm cp`, d6 (d#5, d#6 closed) |
| F3-b | which transcripts are kept, where | issue: w#48 |
| F3-c | a debrief or copy-out before each rotation | open, no issue: comment #53 |
| F3-d | the debrief reads transcripts, the design records the terminal | issue: w#48 |
| F3-e | the recording misses detached `screen` sessions | issue: w#48; w#8, w#10 |
| F3-f | the plugin writes private files into the checkout | open, no issue: draft 5 |
| F4-a | a recording readable for a model | issue: w#48 |
| F4-b | how long a reader lives | open, no issue: comment #48 |
| F4-c | an enrolment mode "a Claude token only" | open, no issue: comment #48 |
| F4-d | a VM made today is not empty | built: d7 (d#7 closed) |
| F4-e | a Claude token per reader | open, no issue: comment #48 |

### Part 6

| Id | Item, in short | State |
|---|---|---|
| V1-a | "is anything worth keeping only in this VM?" | open, no issue: d6 lists unpushed work at `reset`; before a rotation: comment #53 |
| V1-b | end dates drift together | open, no issue: comment #53 |
| V1-c | acting at the warning shortens the period | issue: w#57 (part of R2) |
| V1-d | away across an end date | issue: w#53 (quotes "Before a longer absence, a check across all VMs") |
| V1-e | the enrolment's snapshot stale after weeks | open, no issue: comment #53 |
| V2-a | the move in one stage or two | open, no issue: draft 1 |
| V2-b | the site setting is not a lock | issue: d#2 (d2 withdrawn [D 117: 297]; d7's `--agent` mark built) |
| V3-a | repair a slip by hand, or reset | open, no issue: draft 1 |
| V3-b | the reset's list misreports after a slip | built: d6 (d#6 closed); not verified for a slip |
| V3-c | what may be pushed before a reset | open, no issue: draft 1 |
| V4-a | rehearsal of the steps after a flag | issue: w#57 (plan §8) |
| V4-b | nothing to redo from for work steered in the chat | open, no issue: comment #48 |
| V4-c | what redoing needs beforehand | open, no issue: comment #48 |
| V4-d | hours to read a suspect VM's draft | open, no issue: comment #48 |
| V5-a | the eval budget in dollars, the limit is the seat's window | issue by reference: w#54 (what holds a run's budget); comment #54 |
| V5-b | evals paid with a key of their own | issue by reference: w#54; comment #54 |
| V5-c | automatic continue: VMs race for the window | issue by reference: w#54; comment #54 |
| V5-d | automatic continue on a VM's token | issue: w#57 (plan §8) |
| V5-e | the night's gaps | issue by reference: w#54; comment #54 |
| V5-f | `--bare` with the VM's token | open, no issue: comment #51 |

### Part 7 and across the parts

| Id | Item, in short | State |
|---|---|---|
| P1-a | about 38 pieces of code, not five | open, no issue: draft 8 |
| P1-b | a line-by-line read per fix | issue: w#57 (plan §8) |
| P1-d | when the second provider reviews | issue: w#53 (quotes D 94: 237) |
| P1-e | a reviewer reads the reviewed party's instruction files | built: the review brief treats instruction files as data (`design/runbooks/review-brief-second-provider.md:29`); not verified: the script that renames them in the review clone does not exist |
| P1-f | the reviewer's sign-in, life span, account | issue by reference: w#58; comment #58 |
| X1-b | an organisation's repository: no part for the merge command | open, no issue: draft 6 |
| X1-c | an approval names no commit; a base others merge into | open, no issue: draft 6 |
| X1-d | which fork and base for long-lived work and LiberTEM | open, no issue: draft 6 |
| X1-e | whose name on the crawler's commits | open, no issue: draft 6 |
| X1-f | a colleague's text has no standing | built: piece 4 (`enrolment/instructions.d/40-reading-helper.md`: only `[principal]` lines direct) |
| X1-g | no review VM for someone else's work | open, no issue: draft 6 |
| X1-i | "write our own change" against a project that credits contributors | open, no issue: draft 6 |
| X2-a | the automation PC has no place in the layers | open, no issue: draft 3 |
| X3-a | a copy of a VM | settled: deferred (round 76, 177) |
| X3-c | what a colleague agrees to when recorded | open, no issue: draft 6 |
| X3-d | four ways to see a colleague's run | open, no issue: draft 6 |

## 2. Drafts

Nine new issues, then eleven comments on existing issues. None is labelled `release`: no row below is needed before the code goes upstream by any source I found; the directing session may relabel.

### Draft 1: `uellue-bot/devvm`: Daily use of devvm: moving today's VMs, disk size, a slip, and four small gaps

Label: later.

```markdown
## For people

Eight rows of Werkstatt's `design/open-items.md` are about devvm in daily use and have no issue. Some are the principal's choices, some small gaps.

Moving today's VMs off a shared checkout (the principal's own act, after d6: `uellue-bot/werkstatt#57`):
- L1-g: "the order of the last steps when a shared VM moves"
- L1-h: "\"the checkout that stays behind is deleted\": the worktree, or the main checkout too"
- V2-a: "the move in one stage or two"

A slip in a VM (something pushed or done that should not have been):
- V3-a: "repair a slip by hand, or reset"
- V3-c: "what may be pushed before a reset"

Small gaps:
- L5-b: "a README note that reads as a step; nine tests skipped outside the libvirt group"
- L5-g: "disk is sized by RAM times snapshots"
- M7-f: "in a devvm VM of devvm, `devvm` is not on the path"

What is built: `reset` and `test` list unpushed work and ask (d6); `create --agent` shares nothing (d7); `devvm cp` (d5). `.devvm/provision.sh` links `devvm` into `~/.local/bin` only from a shared checkout, so a VM of devvm made with `--agent` or without sharing has no `devvm` on its path.

To decide: in which order and in how many stages today's VMs move, and which checkout is deleted afterwards; whether a slip is repaired by hand or by a reset, and what may be pushed first. The small gaps need no decision.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Checked on devvm `build` (`f523b4a`): `.devvm/provision.sh` lines 38 to 44; README "Developing devvm" (tests skipped when `shellcheck` or `python3-yaml` are missing; the libvirt-group note was not found by grep: not verified whether L5-b's note still reads as a step); README line 301 names "~100 GB per VM" for the pool, nothing ties the disk to RAM times snapshots.
- The full text of each row and the findings it merges: `design/record/debriefs/synthesis/stepback/open-items-A.md` in Werkstatt.
- Related: `uellue-bot/devvm#1` (shared checkouts), `#2`, `#6`, `#10`, `#17` (libvirt hint).
```

### Draft 2: `uellue-bot/werkstatt`: A project's private data and its own third-party keys in an agent machine

Label: later.

```markdown
## For people

Four rows of `design/open-items.md` ask what an agent machine may hold of a project's private data and keys. None has an issue; three carry a rule the security pass proposed, which is not a decision.

- L6-a: "no category for data an agent must not see". The pass's proposal: "per project the site file names the folders that may be mounted read-only and the data a VM never holds; the one crossing is a stand-in made on the workstation by the principal and copied in by the copy command (devvm 5)".
- L6-b: "no route for a project's own third-party keys". The pass's proposal: "a project's own third-party key is entered at a prompt without echo in the host half of the enrolment, sent over SSH's standard input, and only if the site file names it with its limit".
- L6-c: "a scan for private data needs the private values". The principal (answer 71 on issue 14): "I think we can hand these to a VM -- at some point we have to check, and better in a VM!" Where the values live is open (answer 15).
- L6-e: "data-heavy projects keep the index outside every VM: worth stating".

What is built: `devvm cp` (the copy command); `werkstatt create` hands the Claude token over as a file and the GitHub token on standard input. Nothing names a project's private data or its own keys; `site.env` holds the bot's settings only.

To decide: whether the site file names, per project, what may be mounted read-only, what a machine never holds and which third-party keys it gets; where the values for the private-data scan live.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Sources: rows L6-a to L6-e; `design/record/debriefs/synthesis/security-pass/items-A.md`; `openspec/stage-3-answers.md`, answers 15 and 71.
- Checked: README of Werkstatt on `build` (`site.env`, the token steps); `bin/werkstatt` has no project-key step.
- Related: `uellue-bot/skills#11` (a private-data check for commits and posted texts), `uellue-bot/devvm#2` (read-only mounts), `#53` (the host half of the enrolment).
```

### Draft 3: `uellue-bot/werkstatt`: Deploying to the hardware: the energymanager work, the automation PC and production data

Label: later.

```markdown
## For people

Nine rows of `design/open-items.md` are about the energymanager work and the automation PC, where a test deploy runs on real hardware. The plan lists the move of that work into a VM as the principal's own act (`#57`); the choices around deploying have no issue.

- M8-a: "a test on the automation PC is production running a branch". The principal settled that the agent's test deploy happens: "We need to test against the hardware in fast cycles." [D 94: 236]; the look before a branch runs on hardware is open.
- M8-b: "staging has no row"
- M8-c: "deploy by hand turns one OK into acts per commit" (the pass's question: by hand, a second prompt in the merge command, or a timer on the PC)
- M8-d: "every result crosses by the clipboard"
- M8-e: "code run on the PC; the commit judged is not the commit merged; the agent's login there"
- M8-f: "writes into production data are on no list" (the pass's question: a word each time, or kinds approved in advance)
- M8-g: "no tie between a backup and a test deploy"
- X2-a: "the automation PC has no place in the layers". Given: "keep status quo for now (b)" [D 97: 248].
- M3-a: "the agents' habits are written nowhere; energymanager's `AGENTS.md` names the clipboard"
- The plan's requirement (`design/plan.md`, section 7): "The automation PC | a key per VM that ends with the VM; the PC named in the layers as a host of devices; the account's rights stay as they are for now [D 97: 248]".

What is built: nothing for the PC or deploys.

To decide: when the energymanager work moves into a VM; then how a test deploy is approved, what may write production data, and whether a backup comes before a deploy.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Sources: rows M8-a to M8-g, X2-a, M3-a; `design/record/debriefs/synthesis/security-pass/items-B.md` (K10 is the key on the PC); `design/plan.md` sections 7 and 9.
- Not checked: energymanager's repository itself.
- Related: `#57` (the move as the principal's act; devvm on WSL), `#31` (containers, for devices on the host).
```

### Draft 4: `uellue-bot/werkstatt`: Between the principal and a machine's session: comments that reach it, read-backs, idea inboxes, an agent's review drafts

Label: later.

```markdown
## For people

Seven rows of `design/open-items.md` are about how the principal's words reach a session and how a session's drafts reach the principal. They have no issue.

- C2-a: "a comment of the principal's reaches no session by itself"
- C2-c: "work starts from issues the bot wrote; what a read-back needs"
- C2-d: "who sends a drafted issue about the plugin"
- C2-e: "two inboxes for dropped ideas"
- C3-a, the part left: "a review's report stays in the VM"
- C3-f: "whether the read-back may wait until the morning"
- M3-d: "where the mark of an agent's draft goes in a review"

What is built: the reading helper (`werkstatt-read`) shows the principal's text as `[principal]` lines and the rest as data (piece 4); `werkstatt create` makes the label `idea` on each fork; the ready link marks a pull request description as an agent's draft (s2). Nothing tells a running session about a new comment, carries a review report out of a machine, or marks an agent's draft inside a review.

To decide: how a new comment of the principal's reaches a session (by hand, a command, the watcher); whether work may start from an issue the bot wrote before the principal has read it back, and how late that read-back may be; which inbox holds dropped ideas (the label `idea` on the fork, the kaizen ledger, or both); who sends an issue about the plugin that a session drafted.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Checked: `enrolment/instructions.d/40-reading-helper.md`, `bin/werkstatt` (`LABEL = "idea"`, step `label`); skills `build`, `plugins/kaizen` (s2's `pr_link.py`).
- The pass's proposal for M3-c (a command that makes a pending review with the AI mark) belongs to piece 11 and is in the comment on `#53`.
- Related: `#3` (hand-over checklist), `uellue-bot/skills#4` (only the principal's text counts), `uellue-bot/skills#23`.
```

### Draft 5: `uellue-bot/skills`: The kaizen plugin in agent machines: sessions started from Claude's home, the ledger's inbox, two templates, private files

Label: later.

```markdown
## For people

Seven rows of Werkstatt's `design/open-items.md` are about the kaizen plugin as it is used in agent machines. Four were proposed as issues on this tracker and never filed.

- L4-d: "the debrief cannot find sessions started from Claude's home"
- C2-f: "the ledger's inbox: 39 of 42 notes unrouted"
- C3-c: "no template for a mission brief"
- C3-d: "no template for the resume file"
- F3-f: "the plugin writes private files into the checkout"
- F1-e: "two VMs that both debrief conflict on ledger rows" (the condition named there is item 187, one agent per issue)
- R33: "Ledger rows 327 to 331 of the kaizen ledger, proposed and not applied" (row 327 became `#20`; 328 to 331 are not traced)

What is built: in an agent machine every session starts in `/opt/werkstatt/claude-home` (Werkstatt's piece 3); `usage.py` finds the transcripts of "the current project" by the starting folder. The debrief writes its private report under `.claude/debriefs/` and checks that git ignores it.

To decide: whether the debrief and sync look for sessions by Claude's home as well as by the checkout; where the plugin's private files go in a machine whose checkout is pushed; whether a mission brief and a resume file get templates in the plugin; how two machines' debriefs avoid colliding ledger rows.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Checked on `build` (`2d0911e`): `plugins/kaizen/scripts/usage.py` docstring; `.gitignore`; `GLOSSARY.md` "Inbox". Not run in an agent machine: not verified whether the debrief finds a machine's sessions.
- Sources: rows L4-d, C2-f, C3-c, C3-d, F3-f, F1-e, R33 of `design/open-items.md` on `uellue-bot/werkstatt` `build`; their full texts in `design/record/debriefs/synthesis/stepback/open-items-A.md` and `-B.md`.
- Related: `#12` (memory routed), `#22`, `#23`.
```

### Draft 6: `uellue-bot/werkstatt`: Colleagues and other organisations' repositories: approvals, review machines, recordings, credits

Label: later.

```markdown
## For people

Eleven rows of `design/open-items.md` concern repositories the principal does not own alone (LiberTEM, `modama-rdm`) and colleagues who work beside the agents. They have no issue.

- X1-b: "an organisation's repository: the merge command has no part; rules change hands by request" (the pass: accept for now until such a project comes in)
- X1-c: "an approval there names no commit; a base others merge into" (the pass: ask colleagues to set "dismiss stale approvals")
- X1-d: "which fork, which base, for long-lived work and for LiberTEM" (the principal's lean, round 76, 178)
- X1-e: "whose name on the crawler's commits"
- X1-i: "\"write our own change\" against a project that credits contributors"
- C1-d: "no form of approval for an act whose object does not exist yet; a colleague's pushes"
- X1-g: "a review VM for someone else's work does not exist"
- M8-h: "a reproduction has no machine" (the pass: one kind of throwaway VM that holds nothing, the same as X1-g)
- X3-c: "what a colleague agrees to when recorded"
- X3-d: "four ways to see a colleague's run"
- R40, in part: "other people as principals; a stop by someone affected"

What is built: the reading helper treats every text but the principal's as data (piece 4); `devvm create --agent` makes a machine that shares nothing, but no recipe makes it a review or reproduction machine that holds no token. `werkstatt create` takes public upstreams; a private one is `#29`.

To decide: which of these to take up before the first project not owned by the principal comes in, and whether the throwaway machine of X1-g and M8-h is a mode of `werkstatt create`.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Sources: rows X1-b to X1-i, C1-d, M8-h, X3-c, X3-d, R40; `design/record/debriefs/synthesis/security-pass/items-B.md`; the walk-throughs `design/walkthroughs/libertem-maintainer-*.md`.
- Related: `#32` (a bot organisation), `#29`, `uellue-bot/devvm#9` (reading a machine's code).
```

### Draft 7: `uellue-bot/werkstatt`: Agent machines: the project's git hooks, the issue and resume file at start, pins that fall behind, Compose and dependabot

Label: later.

```markdown
## For people

Six rows of `design/open-items.md` are gaps of the enrolment and the starter command that came up in the walk-throughs and are not built or tracked.

- L4-b: "a fresh clone has no hooks path"
- L4-e: "the starter hands over the issue and the resume file"
- I2-b, the part left: "a brief for the first session"
- M5-c: "which pins exist, when one is behind"
- M5-f: "what a Compose build pulls"
- M5-h: "what an agent may do with a dependabot pull request"

What is built: the enrolment installs Claude Code on the stable channel and the plugins at fixed commits (`enrolment/installs`, `enrolment/kaizen.pin`); Node.js 22 and OpenSpec at their latest. It sets no `core.hooksPath` in the checkouts, so a repository's own commit hooks (such as skills' `.githooks`) do not run in a machine. `werkstatt-claude` passes its arguments to `claude` and hands over nothing else.

To decide: whether a repository's own git hooks are switched on in a machine (they are code from the work branch that runs there); whether the starter takes an issue or a resume file; how the workstation learns that a pin is behind; what an agent may do with Compose pulls and dependabot pull requests.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Checked on `build` (`9c21b15`): `git grep hooksPath` finds only `design/runbooks/agent-account.md:96` (by hand) and the safe configs of `werkstatt-code-files`, `werkstatt-update` and `place.d/50-submodules`; `enrolment/claudes-home/werkstatt-claude` docstring; `enrolment/installs`.
- Related: `#49` (the kaizen pin is skills' `main`), `#41` (releases).
```

### Draft 8: `uellue-bot/werkstatt`: Questions of scope that no piece takes: own code against existing tools, the Owner's list, self-hosted models, the officer's later role

Label: later.

```markdown
## For people

Five rows of `design/open-items.md` are about Werkstatt as a whole and fall to no piece of the plan.

- R23: "Own code on the workstation grows (about 38 pieces by one walk's count) against \"existing tools, linked\"", and P1-a: "about 38 pieces of code, not five"
- R30: "The list for the plan's Owner (usage credits, \"Remote sessions\", Remote Control found on, unattended runs under a named seat)", "when the design is ready to ask"
- R44: "The principal's lean of round 76 (170): self-hosted models for private data, and a deployment an agent can diagnose without seeing private user content"
- R17: "What the officer may later release, deploy or adjust on a repository (114, 126)"

What is built: the first try-out's pieces (Werkstatt `bin/`, `enrolment/`; devvm's agent machine); the pieces of the second try-out (5, 7 to 11) are not specified. The walk's count of about 38 pieces was not checked against what is built.

To decide: whether to count the code against "existing tools, linked" now that a first part is built; when the list for the Owner is put; whether R44 and R17 wait for a deployment and for an officer that is more than scripts.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Sources: rows R17, R23, R30, R44, P1-a.
- Related: `#41` (releases), `#57` (the principal's acts), `#7`.
```

### Draft 9: `uellue-bot/werkstatt`: Stage 1 left-overs: the walks' examples, the public copy of the record, the collection's first open list, the sheets' checks

Label: later.

```markdown
## For people

The plan's stage 1 moved the design into this repository. Five rows of `design/open-items.md` name parts of it that are not done and have no issue.

- R38: "`for-the-project.md`: 92 acceptance examples and the ledger notes of the walks", to go into `design/requirements.md`. They are still only in `design/record/debriefs/synthesis/walkthroughs/for-the-project.md`; `design/examples.md` holds E52 to E66.
- R46: "The public side: the public copy of the record ends with round 83". The principal: pass and terminal research go public after the scan, without `today.md` and `for-this-set-up.md` (round 110, item 277).
- R32: "The collection's own first list of open points: items 40 to 58 of the hand-over of 2026-11-30, and 32, 33, 36", with the choice "recover the list from that message, or drop it".
- R39: "The sheets' sections \"to check or try\" (seven sections, about 60 single checks)", which `wt-09` orders as the building meets them.
- R33: "Ledger rows 327 to 331 of the kaizen ledger": row 327 is `uellue-bot/skills#20`; the other four are in the skills draft of the same date.

To decide: whether the 92 examples move now or with the pieces they test; whether the public copy is brought up to date; whether R32 is recovered or dropped; whether the sixty checks get a list on the tracker.

## For agents

Not reviewed by a person. Drafted by an agent (Claude Code) from a row-by-row comparison of design/open-items.md with build on 2026-12-07.

- Checked: `git ls-tree origin/build design/record` (the file of R38 is there); `design/examples.md` (15 ids). Not verified: the state of the public copy (`design-record`, `103fec6`); I did not look it up.
- Related: `#58`, `#59`.
```

### Comments on existing issues

**`uellue-bot/werkstatt#53`** (open; do not reopen anything):

```markdown
The rows of `design/open-items.md` that belong to these pieces, by id, so that they are on the tracker and not only in the document (row-by-row comparison of 2026-12-07; not reviewed by a person):

- **Key list, host half (pieces 5, 7):** L2-d "Docker leaves the sandbox at every call; a standing list per project"; I1-b "the enrolment's check needs a second fork"; I1-d "where token values travel; the shared Claude token line in `site.env`"; I2-c "three lists on the workstation must name a new repository"; M2-a "a VM enrolled by hand can never pass the merge command"; M6-a "the base is a branch other than `main`".
- **Watcher (piece 9):** R5 and C5-a (ranks for hidden text, "record" and "flag"); C4-d "memory is read twice"; C6-a "how long a flag waits while the principal is away"; C2-b "a voided comment does not come back when the flag is closed"; F1-a "\"look now\" fires on routine rebuilt history"; F1-b "the principal's own slip gives two flags"; F1-c "no start mark, no state \"not enrolled yet\""; F2-a "evidence for \"a VM, or you\" beyond memory"; M7-c "the watcher's timer is a root act; the one command that stops the round"; R20, the part left: a GitHub App as "a sender of flags and the verdict on the page".
- **Merge command (piece 10):** M1-a "nothing ties the merge to CI"; M1-c "the page of the last read for pull requests that live for seconds"; M1-e "\"what changed since you last looked\"; branches now behind; a mark where the signed chain begins"; M1-f "about 5 acts per pull request today against about 9"; M2-b "\"no name but the bot's\" against real branches"; M7-h "when the button stops being the way in for Werkstatt".
- **Rotation and successors:** I1-g "deleting the old token in the same sitting"; I3-a "a successor's key on its predecessor's branch is a flag"; I3-b "a new branch name closes the pull request; records keyed by a changing name"; I3-c "what `<vm>` in a branch name is, against devvm's default names" (plan §10, one scheme of names); I3-g "the old VM is stopped before the successor gets the branch"; I3-f "the rescue branch is a third name; what a session does at its first 401" (the line "your token has ended: stop, commit, say so" is not in `enrolment/instructions.d/`); F3-c "a debrief or copy-out before each rotation"; V1-a "\"is anything worth keeping only in this VM?\""; V1-b "end dates drift together"; V1-e "the enrolment's snapshot is stale after weeks"; C6-h "the bot's browser profile on the laptop"; L5-f "`devvm save` looks the same for an honest pause and one after a flag" (the pause, piece 11).
- **Piece 11:** M3-c "an agent's inline comments into the principal's review form" (the pass's lean: a command makes a pending review with the AI mark).

The rows' full texts and the security pass's proposals: `design/record/debriefs/synthesis/stepback/open-items-A.md`, `-B.md`, `security-pass/items-A.md`, `items-B.md`.
```

**`uellue-bot/werkstatt#57`** (open):

```markdown
Two rows of `design/open-items.md` belong to this checklist and are not in the plan's section 8 by name (comparison of 2026-12-07; not reviewed by a person): I1-h "the bot's second factor and a passphrase per VM per period" (part of R2, the 30-day period) and V1-c "acting at the warning shortens the period; minutes per VM". The rows that are plan §8 trials and so already covered here: R2, R14, R43, L2-e, L5-e, I2-h, M1-h, M2-c, F1-d, F2-b, F2-d, V4-a, V5-d, P1-b.
```

**`uellue-bot/werkstatt#48`** (open):

```markdown
Rows of `design/open-items.md` on the record and the reader that this issue does not name yet (comparison of 2026-12-07; not reviewed by a person):

- R26, the principal in round 59: "Our workflows should allow recreation of whatever happened", with V4-b "nothing to redo from for work steered in the chat", V4-c "what redoing needs beforehand", V4-d "hours to read a suspect VM's draft".
- The reader: F4-b "how long a reader lives"; F4-c "an enrolment mode \"a Claude token only\""; F4-e "a Claude token per reader, or one reused" (the pass: accept for now, one token for readers of a kind; not put to the principal).
- C6-f "where a login from the laptop is recorded"; L6-d "what the field-test recording is without a shared checkout".

Already covered here: R13, R45, F3-b, F3-d, F3-e, F4-a.
```

**`uellue-bot/werkstatt#54`** (open):

```markdown
Four rows of `design/open-items.md` on runs and their budget (comparison of 2026-12-07; not reviewed by a person): V5-a "the eval budget is dollars, the limit is the seat's window"; V5-b "evals paid by use with a key of their own" (the pass's lean: evals stay on the seat; `evals/run.py` is the one way); V5-c "automatic continue: VMs race for the window; three continuations"; V5-e "the night's gaps: network, GitHub down, an ended token". Also R24 and R40's last item ("the specification of unattended runs on a timer"), which this issue already carries.
```

**`uellue-bot/werkstatt#41`** (open):

```markdown
Rows of `design/open-items.md` about releases, for when this is taken up (comparison of 2026-12-07; not reviewed by a person): M4-a "version, tags and the order of a release"; M4-d "six gaps of the release runbook"; M4-e "the switch to `#stable` is three commands"; M4-f "the principal's own VMs follow pins, not the release"; M4-g "moving `stable` back; a commit or a branch for a colleague" (the pass: `stable` moves forward only); M7-g "whether a colleague moves by named commit too"; R18 "Whether merge and release for users, merge and update for the workstation, merge and pin for VMs are one mechanism or three"; from R40, "signed releases" and "a private way to report a vulnerability" (no `SECURITY.md` on `build` of the three forks). M7-a (a fixed version for devvm's installer) is partly answered: `install.sh` now leaves a checkout at a tag or commit alone.
```

**`uellue-bot/werkstatt#58`** (open):

```markdown
Rows of `design/open-items.md` that wait for the work this issue names (comparison of 2026-12-07; not reviewed by a person). For the second round of walk-throughs: R31 "Gemini's successor tool (Antigravity CLI), Aider and Goose: not looked at"; I2-g "the colleague's variants of the runbook"; C6-g "two workstations, two lists"; P1-f "the reviewer's sign-in, life span and account"; L3-a and L6-d are W2 too (tracked in #31 and #48). For a later security pass: L2-b "the VM user stays in the `docker` group, which is root" (a read-only check of the groups of the VM's user); L4-g "the trust question at every start, or trust saved at enrolment" (first check the setting names with the `claude-code-guide` agent).
```

**`uellue-bot/werkstatt#59`** (open):

```markdown
Two more stale lines found in a row-by-row comparison of `design/open-items.md` on 2026-12-07 (not reviewed by a person):
- `design/runbooks/agent-account.md:38` "expiration: none, on purpose": the principal decided on 2026-12-04 one GitHub token per machine, 30 days (`openspec/build/record.md`); `werkstatt create`'s token link sets 30 days. Row I1-e.
- `design/examples.md`, E52 to E57, worded for `devvm setup-bot` and one token per bot: answer 3 R ("No `devvm setup-bot` now"), and one token per machine. Row I2-f.
```

**`uellue-bot/werkstatt#51`** (open):

```markdown
One more row of `design/open-items.md` on the managed settings (comparison of 2026-12-07; not reviewed by a person): V5-f "`--bare` does not work with the VM's token", placed on piece 3 with "The setting names are to be checked with the `claude-code-guide` agent first". `werkstatt-claude` removes `CLAUDE_CODE_SIMPLE` from the environment; not verified whether that is what `--bare` sets, or whether `--bare` passed as an argument still reaches `claude`.
```

**`uellue-bot/werkstatt#31`** (open):

```markdown
The design's rows on containers, for when this is taken up (`design/open-items.md`, comparison of 2026-12-07; not reviewed by a person): L1-c "for containers `docker cp` does it; a line in the runbook"; L2-f "in a container, root from the workstation by `docker exec`"; L3-a "the container form of rebuild, record and warning"; L3-b "the one working definition shares the checkout with the host" (the pass: a named volume, no `initializeCommand`, no host path in the mounts); L3-c "a container has no snapshot or reset"; L3-d "\"rebuild\" means two things for a container"; L3-e "Claude's home in a volume against a root-owned home"; L3-f "the tool that reads a container definition needs Node.js on the workstation".
```

**`uellue-bot/devvm#1`** (open):

```markdown
Two rows of Werkstatt's `design/open-items.md` belong here (comparison of 2026-12-07; not reviewed by a person): L5-i "`devvm fetch` from a linked worktree writes into the main git directory" (the pass: accept for now until D1 and D3 are in and the VMs are moved; D3 is built as `create --from`); L1-f "a project's exchange through ignored files of the shared checkout" (a rule the pass says "costs you attention at each use", not taken without the principal's word).
```

**`uellue-bot/skills#12`** (open):

```markdown
Two rows of Werkstatt's `design/open-items.md` on memory in agent machines (comparison of 2026-12-07; not reviewed by a person): C4-b "whether memory comes back after a reset" and C4-c "how an agent's proposed change reaches the template". The principal on Werkstatt's issue 19 (answer 83): auto memory stays on in machines, and "Sync and debrief will be good places to review MEMORY.md". A reset to a snapshot drops what memory gathered since.
```

## 3. A proposal for `open-items.md`

Yes: give each row its state and tracker reference in its last column, as in the table above (`built: <file or piece>`, `w#53`, `settled: answer 1 P`, `obsolete: …`), and take out the rows that are built or settled with the commit that names why, as the file's own rule says ("a row leaves the list when the principal's words settle it or when its piece is built"). 43 rows would leave (29 built, 12 settled, 2 obsolete), and every row left would point at an issue once the drafts and comments above are filed. Then the file stays a map from the design's ids to the trackers, and the trackers stay the list of work. The count in its "For people" part ("238 rows are open") and the trackers table of 2026-12-02 should be updated in the same commit or dropped in favour of the issue numbers. Committed documentation counts as reviewed, so this is the principal's call, as for `#59`.
