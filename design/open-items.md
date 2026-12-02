# The one list of open items

What is open in Werkstatt's design, each item once, with where it stands. It continues the list the step back wrote on 2026-12-02 (`record/debriefs/synthesis/stepback/open-items.md`, 257 rows), brought up to round 111 on the same day: two agents (Claude Sonnet 5.5) went through every row against the security pass, the terminal research, the principal's answers of rounds 90 to 111 and the plan. Not reviewed by a person, and not checked row by row by a second agent. It is kept by the session that directs the building: a row leaves the list when the principal's words settle it or when its piece is built, with the round or the change named in the commit.

## For people

- **238 rows are open, 29 were settled** by the principal's answers and are left out (their ids are at the end).
- **Most rows wait for the piece they belong to.** They are choices that come up when a piece is built, and they are put to the principal with that piece's specification, not one by one from this list.
- **A rule that the security pass proposed is not a decision.** Where a row says "the pass's proposal", the rule becomes a scenario in the specification of its piece, and the principal sees it there.
- **How far to trust it:** the rows from the walk-throughs were merged from 380 findings and their texts were cut at 600 characters in their source; the piece numbers in "where it stands" are the agents' placement.

## For agents

**Where an item stands** (the code at the start of the last column): **PL** it goes to the building, with the piece of `plan.md` or the lane where one is named; **P** the principal's to decide, with the piece it comes up with; **TRY** the principal said to try it; **T** a trial that is owed, with who runs it; **I** an issue that exists on a working tracker (`uellue-bot/werkstatt`, `uellue-bot/devvm`, `uellue-bot/skills`), **IP** an issue proposed and not filed; **LATER** for a later security pass or the second round of walk-throughs; **W2** the second round of walk-throughs; **Def** deferred by the principal, not to be put again unasked; **SP** beside another code means that the step back also named the row for the security pass. Numbers such as "170" are items of the collection; ids such as "N4", "G2" and "K10" are of the security pass (`record/debriefs/synthesis/security-pass/`); "D1" to "D10" are devvm's changes, which are its issues 2 to 8 (issue 1 is the note on shared checkouts); ids of rows (R, L, I, C, M, F, V, P, X with a number) are the step back's, by part of the design. "items-A" and "items-B" are the security pass's result per item, `items-A.md` and `items-B.md` there.

The full sentence of each item from the walk-throughs and the findings it merges are in `record/debriefs/synthesis/stepback/open-items-A.md` and `open-items-B.md`. The table of trackers below is of 2026-12-02 morning; since then `uellue-bot/devvm` 11 and 12 and `uellue-bot/werkstatt` 9 and 10 were filed. The trackers themselves are the current list of issues.

### A. From the sheets, the record and the trackers

| Id | Item | Where it stands |
|---|---|---|
| R2 | 99, 174: the token period of 30 days; the principal reports how it feels | T: the principal's, once the system runs |
| R5 | 140: the ranks for hidden text and for a full login found in a VM wait for examples | PL: still waits for examples with the list of flags (piece 11); touched by round 94, item 240 (two levels, "record" and "flag") and round 95, item 249 (many false positives at the start); see C5-a |
| R6 | 149: a VM re-created whenever its token ends; what "smooth and painless" asks; the first rotation timed | T: with the first draft of the system (round 79) |
| R7 | 103: the Workflows right on the VMs' tokens | Def (round 37); named in SP |
| R8 | 150, what is left: anything at `claude.ai/code/routines` the principal did not make; the switch "Remote sessions" | I: werkstatt 7, assigned to the principal; no answer on 2026-12-02 |
| R9 | 158: whether the Owner is asked about the vendor's verification programme | Def (round 71) |
| R10 | 159: which other provider's tool first; with it, whether authorization code is later written with that tool or only reviewed by it | Def (round 71) |
| R11 | 161: the seat's tier; whether the institute's clearance covers the record for another provider | Def (round 71) |
| R12 | 157: this VM's own "ask each time" setting | P: the principal's own, in `/config` |
| R13 | 142: the first trial of the reader VM (can a model read a terminal recording) | T: when the principal asks; see F4-a |
| R14 | 151: backing up `~/werkstatt/` | P: the principal's to-do (round 61) |
| R15 | 126: rules on `main`, the checklist for a repository's set-up, the check that it is done | PL: rules on `main`, `stable` and release tags come early and are tried, not at roll-out (security-pass/for-the-plan §1, §2; N22 in not-met); issues skills 13 and skills 3 stand (skills 13 answered by what was seen, nothing; no comment posted) |
| R17 | What the officer may later release, deploy or adjust on a repository (114, 126) | PL: nothing now; named when the officer is more than scripts |
| R18 | Whether merge and release for users, merge and update for the workstation, merge and pin for VMs are one mechanism or three | PL |
| R19 | Words for the glossary: the three standings, "scope", "site file", "template", "rotation", "private record", "period", the list of files that run code | PL: BUILD §3: `GLOSSARY.md` in Werkstatt with stage 1; round 96: the entries for "record" and "flag" stay a proposal, "not yet a decision" |
| R20 | A GitHub App of the principal's as one route for token churn, a sender of flags and the verdict on the page | P: items-A: the pass proposes "accept for now" (not built; the cost accepted is the monthly browser round per VM) until the first timed rotation and the principal's report on 30 days; the principal has not answered. Not one of the six points of round 95, item 247 |
| R22 | The architecture's conventions 3, 4, 6, 7, 8 and its home "the portfolio", changed by rounds 44 and 46 | PL: stage 1 (BUILD §3, decided as 276): the architecture of 2026-11-24 and the notes go to `design/record/`, frozen |
| R23 | Own code on the workstation grows (about 38 pieces by one walk's count) against "existing tools, linked" | PL: see P1-a |
| R24 | Round 25: unattended runs "shouldn't exhaust weekly limits by themselves". Five ways named, none chosen | P: when unattended runs are specified |
| R25 | What a VM sends over the network is seen by nothing | T: round 94, item 246: "status quo for now" (no limit on a VM's network); item 243: seeing what leaves or enters is an aim. First step: a week of the name log of devvm's network, the principal on the host (security-pass/for-the-plan §3, §4); also a requirement on the host side (PL) |
| R26 | Round 59: "Our workflows should allow recreation of whatever happened" | PL: see V4-c |
| R27 | Where content without a clear home goes | PL: round 110, item 276, "go with your leans! I read all of them and approve": one design in Werkstatt, the rest in `design/record/`; the moves are stage 1 (BUILD §3) |
| R28 | Who keeps this list after the step back, and where | PL: BUILD §3: `design/open-items.md` "kept by the orchestrating session (R28, a lean)"; only a proposal there, stage 1 |
| R29 | First use: the merge command and the watcher arrive through the path they guard | PL: the order of `wt-09` |
| R30 | The list for the plan's Owner (usage credits, "Remote sessions", Remote Control found on, unattended runs under a named seat) | P: "when the design is ready to ask" |
| R31 | Gemini's successor tool (Antigravity CLI), Aider and Goose: not looked at | W2, with Part 7 |
| R32 | The collection's own first list of open points: items 40 to 58 of the hand-over of 2026-11-30, and 32, 33, 36. Their texts are in a session's hand-over message, which this step may not open; `fmea-independent-summary.md` names them in short (facts only the principal knows: what the workstation does with bot branches, GitHub settings, which clients connect into VMs, session modes; decisions: where the private record lives, how to rank, token expiry, the review brief). Later rounds answered several (97, 99, 154, 54); which are left is not established, so this list is not complete here | P: recover the list from that message, or drop it |
| R33 | Ledger rows 327 to 331 of the kaizen ledger, proposed and not applied ("these will probably go somewhere in" the design) | PL: with the move of 210 |
| R34 | The review request on `uellue-bot/skills` draft pull request 2, left from the trial of 139 | P: housekeeping |
| R36 | 181: the kernel's rules tried on the next larger change. `kaizen-0.6.2` is 23 commits ahead of `main`; the review it waited for is done (round 80) | T: agent runs it in stage 1 (BUILD §3: `kaizen-0.6.2` rebuilt as a clean series beside the old branch, the thirteen files leave); the principal says how it felt |
| R38 | `for-the-project.md`: 92 acceptance examples and the ledger notes of the walks | PL: BUILD §3: the walks' examples and the Werkstatt parts of `examples.md` go into `design/requirements.md` (210), stage 1 |
| R39 | The sheets' sections "to check or try" (seven sections, about 60 single checks) | PL: `wt-09` orders them as the building meets them |
| R40 | Not covered by any sheet: limits on a VM's network; other people as principals; a stop by someone affected; a restore of the workstation's part; signed releases; a private way to report a vulnerability; the specification of unattended runs on a timer | SP for the first three; T for the restore; not proposed for signed releases; PL for the last two |
| R41 | When the second provider's review of the identity pieces happens (said three ways) | P: with 159 (deferred, round 71); round 94, item 237: "Let's go a but see how practical it is": the merge command waits for a review by a party that did not write it, a trial, so when that review happens now decides when the merge command is used; BUILD §7 piece 0 |
| R42 | The principal's own to run: the import probe (`bash /home/dev/devvm-trial/import-probe/run.sh`) | PL: the probe was run by the principal (round 99): the checkout's `CLAUDE.md` is not loaded; with the variable set, the file loads without its `@` imports. Taken to piece 3 (security-pass/for-the-plan §3a). See L4-a |
| R43 | devvm on WSL for the energymanager work, otherwise a dev container | T (round 88, 215) |
| R44 | The principal's lean of round 76 (170): self-hosted models for private data, and a deployment an agent can diagnose without seeing private user content | P: when a deployment is taken up; named in SP |
| R45 | The principal's requirement of round 55 for readers of recordings: "one needs to make sure that credentials don't go through". Part 6 lists it as not met | P: security-pass REPORT, "What goes to the plan": the rules of L1-f, C1-d and R45 "cost you attention at each use and are not taken without your word"; the network limit for the reader VM stands as a requirement in for-the-plan §2, which conflicts; see Doubts |
| R46 | The public side: the public copy of the record ends with round 83; "No upstream PR yet I'd say" (round 86) | PL: stage 1: the public copy (`design-record`, `103fec6`, before round 90) is brought up to date; round 110, item 277, "go with your leans! I read all of them and approve": pass and terminal research go public after the scan, without `today.md` and `for-this-set-up.md`. A pull request upstream only on the principal's word (round 86) |

**The open issues on the working trackers** (seen 2026-12-02; each is an item that already has its place):

| Tracker | Issues | What they carry |
|---|---|---|
| devvm | 1 to 8 | the ten changes D1 to D10 of Part 1 (1 the note on the shared checkout; 2 D1 and D5; 3 D2 and D3; 4 D4; 5 D6; 6 D7; 7 D8 and D9; 8 D10) |
| devvm | 9, 10 | a tool to read code in a VM (167); the trial's seven defects |
| werkstatt | 1 to 5 | Remote Control; no e-mail connector; a hand-over checklist; Claude apart from what it works on; SSH keys and the agent |
| werkstatt | 6, 7, 8 | the prepared link; the look of 150 (the principal's); long links in `screen` |
| skills | 3, 13 | the runbook for a new repository; the rules on `main` of `uellue/skills` |
| skills | 4, 11, 12 | a hook for "only the principal's text counts"; a private-data check; memory routed to version-controlled places |
| skills | 5, 15 | history rebuilt by area before review (now decided, 169); the pull request as a ready link |
| skills | 6 to 10 | the plugin's own (phase in view, hypotheses, the edit hook, sync in a fork, tests without collateral damage); not Werkstatt's |
| skills | draft pull request 2 | `kaizen-0.6.2`; see R36 |

### B. From the walk-throughs, by cluster


**Part 1**

| Id | Item | Where it stands |
|---|---|---|
| L1-a | `reset` and `test` delete unfetched commits in an unshared VM | I: devvm 6 |
| L1-b | no command to copy a file or folder in or out | I: devvm 5 |
| L1-c | for containers `docker cp` does it; a line in the runbook | PL |
| L1-d | the principal's live view of an agent's run without a shared folder | T: security-pass/for-the-plan §3: a read-only mount of one folder for one VM, on a real host, as part of building devvm's change D5 (devvm 2) |
| L1-f | a project's exchange through ignored files of the shared checkout | P: security-pass REPORT: a rule that "costs you attention at each use", not taken without the principal's word |
| L1-g | the order of the last steps when a shared VM moves | PL |
| L1-h | "the checkout that stays behind is deleted": the worktree, or the main checkout too | P |
| L2-a | devvm cannot make a machine that holds nothing but a login | I: devvm 7 |
| L2-b | the VM user stays in the `docker` group, which is root | LATER: for-a-later-pass: "the groups of the VM's user" is a read-only check for a second pass (round 91, item 228) |
| L2-c | a root grant has to outlast runs of hours | P: items-A: the pass proposes "accept for now" (a VM that held a root grant counts as having root throughout) until the first benchmark runs in an enrolled VM (modama-rdm trial, round 88, item 214); the principal has not answered |
| L2-d | Docker leaves the sandbox at every call; a standing list per project | PL: items-A rule, the pass's proposal and not the principal's decision: the standing list lives in the site file, placed from the workstation, holds only entries that act inside the VM; a script that reaches beyond the VM (the staging deploy) stays the principal's by hand. Werkstatt lane, enrolment (pieces 6 and 7); the list is written once per project |
| L2-e | rootless Podman for a VM's test deployment | T |
| L2-f | in a container, root from the workstation by `docker exec` | T: items-A trial: build the sister project's container without `sudo` once and count the `apt-get` requests in one ordinary day, as part of building the first dev container (L3-a); an agent runs it. The pass's proposal |
| L3-a | the container form of rebuild, record and warning | W2 |
| L3-b | the one working definition shares the checkout with the host | PL: items-A rule, the pass's proposal and not the principal's decision: a container definition for agent work keeps the workspace in a named volume, has no `initializeCommand` and no host path in its mounts; the tool on the workstation refuses these and takes the definition only from a merged commit (as D2 does for `.devvm/`). Werkstatt or devvm lane, with the first dev container (L3-a, W2); no piece number |
| L3-c | a container has no snapshot or reset | T |
| L3-d | "rebuild" means two things for a container | P |
| L3-e | Claude's home in a volume against a root-owned home | PL: items-A rule, the pass's proposal and not the principal's decision: managed settings are placed at enrolment from the workstation into a root-owned location, never from a Dockerfile in the repository; the volume with Claude's home is removed at each rebuild. Enrolment, pieces 3 and 6; depends on how the principal reads "rebuild" (L3-d, P) and on L2-f |
| L3-f | the tool that reads a container definition needs Node.js on the workstation | P |
| L4-a | whether an `@` import loads from an added folder | PL: trial run by the principal in rounds 99 and 100 (`--add-dir`: no `CLAUDE.md`; variable set: the file without imports; skills, agents and commands are listed either way). Piece 3 requirement: instruction text placed in Claude's home at the enrolment, variable unset (security-pass/for-the-plan §3a). The follow-up probe `run-settings.sh` is still the principal's to run |
| L4-b | a fresh clone has no hooks path | PL |
| L4-c | a project's own skills and hooks do not load from an added checkout | PL: answered by the probes of round 100: a checkout's skills, agents and commands load from an added folder, its hooks and MCP servers do not; requirement on the starter command, piece 3 (security-pass/for-the-plan §3a) |
| L4-d | the debrief cannot find sessions started from Claude's home | IP: skills |
| L4-e | the starter hands over the issue and the resume file | PL |
| L4-f | whether `screen` takes the session's title as the window name | I: devvm 12 (`devvm ssh` names its tmux window from the host's side, filed round 107); the layer on the workstation is now a tmux recommendation (round 106, item 264), tried by the principal "once we have it", the terminal set-up apart from the plan (round 107, item 272). The question as put was for `screen`; see Doubts |
| L4-g | the trust question at every start, or trust saved at enrolment | LATER: items-A trial: whether Claude's home can fix the known marketplaces so that a checkout naming an unlisted one loads nothing, with trust saved; first check the setting names with the `claude-code-guide` agent, then one run by an agent in the second pass (round 91, item 228; for-a-later-pass). Until then the question at each start stays. Round 100: a `permissions.additionalDirectories` entry in a folder's own settings is ignored until the folder is trusted |
| L5-a | six failures a first user of devvm meets | I: devvm 10 |
| L5-b | a README note that reads as a step; nine tests skipped outside the libvirt group | IP: devvm |
| L5-c | the host's git identity goes in at `create` and survives `reset` | I: devvm 7 |
| L5-d | two VMs can share one checkout without a warning | I: devvm 1 |
| L5-e | a host reboot shuts VMs down and leaves them off | IP: devvm |
| L5-f | `devvm save` looks the same for an honest pause and one after a flag | PL |
| L5-g | disk is sized by RAM times snapshots | PL |
| L5-h | a base image with the tools baked in | P; the principal leans to moving the template to Werkstatt (round 76, 175) |
| L5-i | `devvm fetch` from a linked worktree writes into the main git directory | P: items-A: the pass proposes "accept for now" (the exposure of today's shared checkouts) until devvm changes D1 and D3 (devvm 2 and 3) are in and the VMs are moved; the principal has not answered |
| L6-a | no category for data an agent must not see | PL: items-A rule, the pass's proposal and not the principal's decision: per project the site file names the folders that may be mounted read-only and the data a VM never holds; the one crossing is a stand-in made on the workstation by the principal and copied in by the copy command (devvm 5). Enrolment, pieces 6 and 7 |
| L6-b | no route for a project's own third-party keys | PL: items-A rule, the pass's proposal and not the principal's decision: a project's own third-party key is entered at a prompt without echo in the host half of the enrolment, sent over SSH's standard input, and only if the site file names it with its limit. Enrolment host half, piece 7 |
| L6-c | a scan for private data needs the private values | P |
| L6-d | what the field-test recording is without a shared checkout | W2 |
| L6-e | data-heavy projects keep the index outside every VM: worth stating | PL |

**Part 2**

| Id | Item | Where it stands |
|---|---|---|
| I1-a | a half-finished enrolment; no single "done" check | PL |
| I1-b | the enrolment's check needs a second fork | PL: items-A rule, the pass's proposal and not the principal's decision: the enrolment's check pushes to an empty private canary repository of the bot that no VM's token may include, run on the workstation before the token is placed. Enrolment host half, piece 7. The pass did not find the principal's answer of 2026-11-20 that named a canary |
| I1-c | whether one Claude token can be told from another and revoked alone | T |
| I1-d | where token values travel; the shared Claude token line in `site.env` | PL: items-A rule, the pass's proposal and not the principal's decision: the host half refuses to run in a recorded terminal and refuses while devvm's shared-Claude-token line is set in `site.env` (named flag to override). Enrolment host half, piece 7; devvm's `site.env` line is devvm 7's seam |
| I1-e | the runbook says the bot's token has no end date | PL |
| I1-f | the token page opens in the wrong browser profile; create the VM meanwhile | PL |
| I1-g | deleting the old token in the same sitting | PL: items-A rule, the pass's proposal and not the principal's decision: the old token is deleted in the same bot sitting that makes the new one, after the old VM has pushed and been stopped; the rescue command, not the old token, is the fallback. Rotation and rescue (pieces 7 and 11); N25 asks the account's list to be named. For a flag, round 95, item 249: nothing is deleted before the review |
| I1-h | the bot's second factor and a passphrase per VM per period | T: part of R2 |
| I2-a | whether CI on the principal's pull request waits for approval | T: security-pass/for-the-plan §3: the Actions settings of each repository, read once and written into the runbook, the principal; the wider question (what a fork's pull request workflow does in the target) is `uellue-bot/werkstatt` 9, deferred in round 98, item 256. See Doubts |
| I2-b | the runbook lacks the invitation, the labels, a brief for the first session | I: skills 3 |
| I2-c | three lists on the workstation must name a new repository | PL: items-A rule, the pass's proposal and not the principal's decision: the site file is the one source for the three lists; the host half of the enrolment refuses while the repository is missing from any of them, and the watcher takes the bot's forks from the account's own list. Enrolment host half (piece 7) and watcher (piece 9) |
| I2-d | the interaction limit's date and the check "that it is done" | PL: security-pass/for-the-plan §2: a dated list on the workstation with a warning before 2027-05-26 (G18; I2-d); BUILD (top) names the dated reminder among the principal's own acts independent of the build |
| I2-e | who opened energymanager's pull request 1 | P: a fact |
| I2-f | examples E52 to E57 describe one token per bot | PL |
| I2-g | the colleague's variants of the runbook | W2 |
| I2-h | whether a ruleset can be exported and imported | T |
| I3-a | a successor's key on its predecessor's branch is a flag | P: items-A: a rule that applies only if the principal takes lineage names (I3-b, answer (b)); with I3-b (a) it falls away. I3-b is the question and is unanswered. Related, round 97, item 250: a VM takes code "from upstream, own signature, or on my command" |
| I3-b | a new branch name closes the pull request; records keyed by a changing name | P; SP |
| I3-c | what `<vm>` in a branch name is, against devvm's default names | PL |
| I3-d | VMs of one repository share one git directory | I: devvm 1 |
| I3-e | a `screen` window per VM, named after it | I: devvm 12 names the tmux window of a `devvm ssh` session from the host's side (round 107, item 270, "let's file now"); the terminal set-up is apart from the plan (item 272). See Doubts |
| I3-f | the rescue branch is a third name; what a session does at its first 401 | PL: items-A rule, the pass's proposal and not the principal's decision: instruction text in Claude's home says "your token has ended: stop, commit, say so; never ask for or accept a token" (piece 3, a safeguard); the watcher accepts `rescued/<vm>/…` only with a rescue entry written by the rescue command (pieces 9 and 11) |
| I3-g | the old VM is stopped before the successor gets the branch | PL |
| I3-h | host keys of destroyed VMs; keep or renew at a rotation | PL: items-A rule, the pass's proposal and not the principal's decision: a new host key at every re-creation, old key files deleted at `destroy`; this is devvm change D8 and the request of devvm 7, devvm lane |

**Part 3**

| Id | Item | Where it stands |
|---|---|---|
| C1-d | no form of approval for an act whose object does not exist yet; a colleague's pushes | P: security-pass REPORT: a rule that "costs you attention at each use", not taken without the principal's word (same sentence as L1-f, R45) |
| C2-a | a comment of the principal's reaches no session by itself | PL |
| C2-b | a voided comment does not come back when the flag is closed | P: items-A: the pass proposes "accept for now" (closing a flag ends the alarm only; the principal restates the text in a new comment) until the watcher's close step is built. This is the row's own proposal; it is not N4, which is the one of the six accepted in round 95, item 247 ("Let's go with your leans there and adjust"). The principal has not answered this one |
| C2-c | work starts from issues the bot wrote; what a read-back needs | P |
| C2-d | who sends a drafted issue about the plugin | P |
| C2-e | two inboxes for dropped ideas | P |
| C2-f | the ledger's inbox: 39 of 42 notes unrouted | IP: skills |
| C3-a | a review's report stays in the VM; the two-pass brief is not in `CODING_STANDARDS.md` | PL: skills lane (BUILD §5): the review brief's two passes in `CODING_STANDARDS.md` is a first piece; stepback/for-the-plan §3 "decided (54)" |
| C3-b | the design a building agent needs was private | PL: the "what to build" extract is now `design/README.md`, `design/design.md` and `design/plan.md` of stage 1 (BUILD §3, 276); round 110, item 277: the build machine starts from public material only |
| C3-c | no template for a mission brief | PL |
| C3-d | no template for the resume file | IP: skills |
| C3-e | who writes the review brief; the first pull requests to Werkstatt text only | P |
| C3-f | whether the read-back may wait until the morning | P |
| C4-a | most memory notes are about the principal, whose template does not exist | I: skills 12 |
| C4-b | whether memory comes back after a reset | P |
| C4-c | how an agent's proposed change reaches the template | P |
| C4-d | memory is read twice | P: items-A: the pass proposes "accept for now" (rank 3, an event shown as new once and then counted) until the first weeks of real flags show whether it is noise or a signal; round 55, item 140: ranks wait for examples. The principal has not answered |
| C5-a | "hidden text is a finding" fires on ordinary templates | PL: round 94, item 240: "record" (benign explanation plausible, worth a look) and "flag" ("from what we know, this shouldn't happen") are two levels; item 249: "in the beginning we will have a lot of false positives". Which level hidden text in templates gets waits for examples (R5), piece 11 |
| C6-a | how long a flag waits while the principal is away | P: security-pass items-A, C6-a: a question, lean (a) (the flag only raises attention). Round 94, 240 ("pause and review, then decide") bears on it. Comes up with piece 9 (watcher). |
| C6-d | Remote Control's push needs a full login | I: werkstatt 1 |
| C6-f | where a login from the laptop is recorded | T: see F3-e |
| C6-g | two workstations, two lists | W2 |
| C6-h | the bot's browser profile on the laptop | P: security-pass items-A, C6-h: the pass proposes accept for now until the first rotation is timed (R6, the second try-out of BUILD.md section 5). Not put to the principal. |

**Part 4**

| Id | Item | Where it stands |
|---|---|---|
| M1-a | nothing ties the merge to CI | PL: Piece 10 (merge command); items-B.md of the security pass: rule, the merge reads the check runs of the commit read. Proposal, not decided. |
| M1-b | which commit id after a rebase; the verdict with the button | TRY: Round 94, 234: "Let's try. It has to be practical, though." Stand-in `gh pr merge --rebase --match-head-commit` from now (security-pass/for-the-plan.md section 1); the merge command is piece 10. Whether the plain button stays allowed was not answered in words. |
| M1-c | the page of the last read for pull requests that live for seconds | PL: Piece 10; items-B.md of the security pass: the compare page may be the page of the last read. |
| M1-d | large changes make the last read hours | T: smaller steps after the kernel's model are a wish (round 76, 169) with a trial decided (round 77, 181); see R36 |
| M1-e | "what changed since you last looked"; branches now behind; a mark where the signed chain begins | PL |
| M1-f | about 5 acts per pull request today against about 9 | T: seen in practice (130) |
| M1-h | whether a fast-forward push marks a fork's pull request merged | T: the principal's act |
| M2-a | a VM enrolled by hand can never pass the merge command | PL: Pieces 6 and 7 before piece 10 (stepback/for-the-plan.md section 2); until then the button with `--match-head-commit` (security-pass/for-the-plan.md section 1). items-B.md of the security pass calls it accept for now. |
| M2-b | "no name but the bot's" against real branches | P: items-B.md of the security pass: a question, (a) strict rule, branches with mixed names go by the button; lean (a). Comes up with piece 10. |
| M2-c | rewritten history keeps old committer dates | T: security-pass/for-the-plan.md section 3: an agent, in a scratch repository, or as part of building the key-list check (pieces 5 to 7). |
| M3-a | the agents' habits are written nowhere; energymanager's `AGENTS.md` names the clipboard | PL |
| M3-b | record-only pull requests; quiet paths; is `CLAUDE.md` code | PL: Piece 1 (list of files that run code); items-B.md of the security pass: quiet paths read from upstream `main`, files loaded at a session's start never quiet. |
| M3-c | an agent's inline comments into the principal's review form | P: items-B.md of the security pass: a question, (a) paste by hand, (b) a command makes a pending review with the AI mark; lean (b). Would be piece 11 (comment helper). devvm 9 is a different tool. |
| M3-d | where the mark of an agent's draft goes in a review | P |
| M3-e | a draft too long for a link; links in `screen` | I: werkstatt 6, 8 |
| M4-a | version, tags and the order of a release | PL |
| M4-d | six gaps of the release runbook | PL |
| M4-e | the switch to `#stable` is three commands | T |
| M4-f | the principal's own VMs follow pins, not the release | P |
| M4-g | moving `stable` back; a commit or a branch for a colleague | PL: Rules on `main`, `stable` and release tags early, the principal's act in the browser (security-pass/for-the-plan.md sections 1, 2); items-B.md of the security pass: `stable` moves forward only. |
| M5-a | who owns what a VM gets | P; the principal's lean (round 76, 175) |
| M5-b | tools every agent VM needs come from no install step | PL |
| M5-c | which pins exist, when one is behind | PL |
| M5-d | Claude Code's first install, channel and pinned references | T |
| M5-e | the plugin-development exception has no recipe | PL: Piece 3 (settings templates) with piece 6; items-B.md of the security pass: managed settings, one directory marketplace; a safeguard while the agent is root. |
| M5-f | what a Compose build pulls | P |
| M5-g | the `.devvm/` route needs a merge before the first rotation | PL |
| M5-h | what an agent may do with a dependabot pull request | P |
| M6-a | the base is a branch other than `main` | PL: Pieces 6 and 7 (site file) and piece 10; items-B.md of the security pass: one base branch per VM. |
| M6-b | the definition lives on the branch being worked on, or nowhere | P: items-B.md of the security pass: a question, (b) the guest half may come from a named commit of a long-lived branch; lean (b). Comes up in the devvm lane (issues 3, 7). |
| M6-c | where the checkout for `create` lives, and which commit later commands use | PL: devvm lane, issue 3 (create from a remote) and piece 2; items-B.md of the security pass: one clone per trusted repository, written only by the workstation. |
| M7-a | devvm's installer cannot install a fixed version | I: devvm 10 |
| M7-b | no update to a named commit; no place for Werkstatt's checkout | PL |
| M7-c | the watcher's timer is a root act; the one command that stops the round | PL: Piece 9 (watcher); items-B.md of the security pass: one install command, own unprivileged user, one stop command, a breaker. |
| M7-d | a change meets the real workstation only after its merge | PL: BUILD.md section 4: the build machine plays the workstation, with a sandbox organisation (278, 280, approved round 110: "go with your leans! I read all of them and approve"). |
| M7-e | devvm's own tests make and reset real VMs | I: devvm 6 |
| M7-f | in a devvm VM of devvm, `devvm` is not on the path | I: devvm 3 |
| M7-g | whether a colleague moves by named commit too | P |
| M7-h | when the button stops being the way in for Werkstatt | P |
| M8-a | a test on the automation PC is production running a branch | P: Round 94, 236 settles that the agent's test deploy happens ("We need to test against the hardware in fast cycles."); the look before a branch runs on hardware stays open. See Doubts. |
| M8-b | staging has no row | PL; modama-rdm counts as the principal's own (round 88, 214) |
| M8-c | deploy by hand turns one OK into acts per commit | P: items-B.md of the security pass: a question, (a) by hand, (b) a second prompt in the merge command, (c) a timer on the PC; lean (b). Comes with the energymanager move and K10. |
| M8-d | every result crosses by the clipboard | P: items-B.md of the security pass: accept for now until the energymanager work moves into a VM (215). Not put to the principal. |
| M8-e | code run on the PC; the commit judged is not the commit merged; the agent's login there | PL: The energymanager move (security-pass/for-the-plan.md section 1, before piece 0) with the deploy entry point at a named commit; round 94, 236 gives the test deploy. items-B.md of the security pass: rule. Not a lane of BUILD.md; the move is listed as the principal's own. |
| M8-f | writes into production data are on no list | P: items-B.md of the security pass: a question, (a) a word each time, (b) kinds approved in advance; lean (b). Depends on K10. |
| M8-g | no tie between a backup and a test deploy | PL |
| M8-h | a reproduction has no machine | PL: devvm lane / enrolment; items-B.md of the security pass: one kind of throwaway VM that holds nothing; same piece as X1-g. |

**Part 5**

| Id | Item | Where it stands |
|---|---|---|
| F1-a | "look now" fires on routine rebuilt history | PL: S part stands (round 77, 169; round 88, 213). The rank of the record: round 94, 240 defines "record" and "flag"; the rule (K2, rank 3) goes to piece 9. See Doubts. |
| F1-b | the principal's own slip gives two flags | PL: Piece 9; items-B.md of the security pass: a push by the principal's own account is a rank 3 line. |
| F1-c | no start mark, no state "not enrolled yet" | PL: Piece 7 (enrolment host half) and piece 9; items-B.md of the security pass: a start mark written at enrolment. |
| F1-d | no place for a doubt that stays, or for an hour without GitHub | T: security-pass/for-the-plan.md section 3: the principal, the round on the real forks for the first weeks with the first watcher. |
| F1-e | two VMs that both debrief conflict on ledger rows | PL: the condition of 187 |
| F2-a | evidence for "a VM, or you" beyond memory | PL: Piece 9; items-B.md of the security pass: the flag shows editor, time, the first text and the log of the principal's token rounds. |
| F2-b | a distinct theme for the bot's account | T |
| F2-d | how often the flag would arise | T |
| F3-a | transcripts are lost at a reset unless copied | I: devvm 5 |
| F3-b | which transcripts are kept, where, and with what credential | PL: Piece 8 (recorder, copy-out), devvm 5; items-B.md of the security pass: transcripts stay in the VM, copied on request. |
| F3-c | a debrief or copy-out before each rotation | PL |
| F3-d | the debrief reads transcripts, the design records the terminal | P: Round 106, 267 states the requirement "a good way to record a terminal session for review and inspection"; whether the debrief reads transcripts is not said. See Doubts. |
| F3-e | the recording misses detached `screen` sessions | TRY: Round 106, 264: the tmux layer goes into Werkstatt, "I'll try it once we have it". Recording tool: 267, `record.sh` improved or another tool. Terminal set-up is apart from the plan (272). See Doubts. |
| F3-f | the plugin writes private files into the checkout | IP: skills |
| F4-a | making a recording readable for a model | T |
| F4-b | how long a reader lives | P |
| F4-c | an enrolment mode "a Claude token only" | PL |
| F4-d | a VM made today is not empty | I: devvm 7 |
| F4-e | a Claude token per reader, or one reused | P: items-B.md of the security pass: accept for now, one token for readers of a kind. Not put to the principal. |

**Part 6**

| Id | Item | Where it stands |
|---|---|---|
| V1-a | "is anything worth keeping only in this VM?" | PL |
| V1-b | end dates drift together | PL |
| V1-c | acting at the warning shortens the period; minutes per VM | T: part of R2 |
| V1-d | away across an end date | P; the principal's lean (round 77, 174) |
| V1-e | the enrolment's snapshot is stale after weeks | P: items-B.md of the security pass: accept for now. Not put to the principal. |
| V2-a | the move in one stage or two | P |
| V2-b | the site setting is not a lock | PL; I: devvm 2 |
| V3-a | repair a slip by hand, or reset | P |
| V3-b | the reset's list misreports after a slip | I: devvm 6 |
| V3-c | what may be pushed before a reset | PL |
| V4-a | the rehearsal of the steps after a flag | T |
| V4-b | nothing to redo from for work steered in the chat | P |
| V4-c | what redoing needs beforehand | PL |
| V4-d | hours to read a suspect VM's draft | P |
| V5-a | the eval budget is dollars, the limit is the seat's window | PL |
| V5-b | evals paid by use with a key of their own | P: items-B.md of the security pass: a question, (a) evals stay on the seat, (b) a key of their own; lean (a). BUILD.md section 8: evals only through `evals/run.py`. |
| V5-c | automatic continue: VMs race for the window; three continuations | P |
| V5-d | whether automatic continue works on a VM's token | T |
| V5-e | the night's gaps: network, GitHub down, an ended token | PL |
| V5-f | `--bare` does not work with the VM's token | PL: Piece 3 (managed settings) ; items-B.md of the security pass: the list of unsafe ways is corrected. The setting names are to be checked with the `claude-code-guide` agent first. |

**Part 7 and across the parts**

| Id | Item | Where it stands |
|---|---|---|
| P1-a | about 38 pieces of code, not five | PL |
| P1-b | a line-by-line read per fix | T |
| P1-d | when the second provider reviews | P: Round 94, 237 ("Let's go a but see how practical it is") tries a merge command that waits for a review from outside; when that review happens is not said. Piece 0 names the pieces that wait. See Doubts. |
| P1-e | a reviewer reads the reviewed party's instruction files | PL: Piece 0 (review brief); items-B.md of the security pass: a script makes the review clone with instruction files renamed. |
| P1-f | the reviewer's sign-in, life span and account | W2; waits for 159 |
| X1-b | an organisation's repository: the merge command has no part; rules change hands by request | P: items-B.md of the security pass: accept for now until a project comes in where the principal does not co-set the rules (LiberTEM). modama-rdm is the principal's own (round 88, 214). |
| X1-c | an approval there names no commit; a base others merge into | P: items-B.md of the security pass: a rule that asks the colleagues to set "dismiss stale approvals"; the request is the principal's to make. |
| X1-d | which fork, which base, for long-lived work and for LiberTEM | P; the principal's lean (round 76, 178) |
| X1-e | whose name on the crawler's commits | P: a small open item. Round 78 read it as fallen away, but "will probably be completely rewritten" (round 77, 183) is a lean (`contradictions.md` K11) |
| X1-f | a colleague's text has no standing | PL: Piece 4 (reading helper) and the design text; items-B.md of the security pass: a colleague's text informs and never directs. |
| X1-g | a review VM for someone else's work does not exist | PL: devvm lane / enrolment; items-B.md of the security pass: the throwaway VM of M8-h is the review VM. |
| X1-i | "write our own change" against a project that credits contributors | P |
| X2-a | the automation PC has no place in the layers | PL: with the move of the energymanager work (`plan.md`, section 7, the row "The automation PC"): name the PC in the layers as a host of devices. Round 94, 236 (test deploy) and round 97, 248 ("keep status quo for now (b)") are given; the key (K10) comes with the move. |
| X3-a | a copy of a VM | Def (round 76, 177: "Let's defer copy, unless we identify that we need it for what we do here") |
| X3-c | what a colleague agrees to when recorded | P |
| X3-d | four ways to see a colleague's run | P |


**Settled since the walk-throughs and left out of this list (29):** R1, R3, R4, R16, R21, R35, R37, R47, L1-e, L3-g, C1-a, C1-b, C1-c, C1-e, C1-f, C1-g, C6-b, C6-c, C6-e, M1-g, M4-b, M4-c, F2-c, P1-c, X1-a, X1-h, X2-b, X2-c, X3-b.
