# The one list of open items

Written by the agent in the step back on 2026-12-02. Not reviewed by a person. It is the list that no part of the design answered (row 57 of the analysis). Each item has one place it goes to first. Three items stand twice, once from the sheets and once from the walks (R42 and L4-a, R13 and F4-a, R41 and P1-d), so the 257 rows are 254 items. Corrected after the independent check (`check.md`).

## For people

- **257 rows: 47 from the sheets and the record, 210 from the walk-throughs.** By where each goes first, after your answers of round 89: 65 to the security pass, 52 to the plan, 46 yours to decide, 30 settled by your rounds 76 to 89 (some in part), 28 a trial, 18 an issue that exists, 7 a second round of walk-throughs, 6 an issue proposed, 5 deferred by you.
- **Settled since the sheets** are the items your rounds 76 to 88 answered; they are closed here with the round.
- **Yours to decide** are mostly choices that come up when a piece is built (which of two ways, what effort is acceptable). They wait in this list and are not put to you one by one. Eight questions went to you with the report (217 to 224) and are answered in round 89; the rows they concern carry the answer.
- **The security pass** gets every item where taking it up would change what a guard does; `for-the-security-pass.md` orders them. **The plan** gets what is clear enough to build or write; `for-the-plan.md` orders that.
- **How far to trust it:** the items from the walks were merged from 380 findings by two agents on Sonnet 5.5 and then placed by this session; the findings' texts were cut at 600 characters in their source, so some items may miss an end clause (the two input files list which). Counts of acts and hours in them are estimates from one busy day.

## For agents

**Where an item goes** (one code per item): **S** settled, with the round and item; **P** the principal's to decide; **SP** the security pass; **PL** the plan; **T** a trial (who runs it is named where it is not the agent); **I** an issue that exists; **IP** an issue proposed, with the tracker; **W2** a second round of walk-throughs; **Def** deferred by the principal, not to be put again unasked. Trackers are the working trackers: `devvm` is `uellue-bot/devvm`, `werkstatt` is `uellue-bot/werkstatt`, `skills` is `uellue-bot/skills`.

### A. From the sheets, the record and the trackers

| Id | Item | Goes to |
|---|---|---|
| R1 | 97: private notes are pulled by the host from the VM, "for now" | S: stands (round 88, 216) |
| R2 | 99, 174: the token period of 30 days; the principal reports how it feels | T: the principal's, once the system runs |
| R3 | 120, 123: no portfolio; a "what is what" list in template and site file. The requirement behind it (round 47): agents find the right repository, "an entry point and also switchboard" | S: stands (round 88, 216); the list itself PL |
| R4 | 135: flags as a list and a notification on the host, no phone | S: stands (round 88, 216) |
| R5 | 140: the ranks for hidden text and for a full login found in a VM wait for examples | PL: examples are brought when the list of flags is built |
| R6 | 149: a VM re-created whenever its token ends; what "smooth and painless" asks; the first rotation timed | T: with the first draft of the system (round 79) |
| R7 | 103: the Workflows right on the VMs' tokens | Def (round 37); named in SP |
| R8 | 150, what is left: anything at `claude.ai/code/routines` the principal did not make; the switch "Remote sessions" | I: werkstatt 7, assigned to the principal; no answer on 2026-12-02 |
| R9 | 158: whether the Owner is asked about the vendor's verification programme | Def (round 71) |
| R10 | 159: which other provider's tool first; with it, whether authorization code is later written with that tool or only reviewed by it | Def (round 71) |
| R11 | 161: the seat's tier; whether the institute's clearance covers the record for another provider | Def (round 71) |
| R12 | 157: this VM's own "ask each time" setting | P: the principal's own, in `/config` |
| R13 | 142: the first trial of the reader VM (can a model read a terminal recording) | T: when the principal asks; see F4-a |
| R14 | 151: backing up `~/werkstatt/` | P: the principal's to-do (round 61) |
| R15 | 126: rules on `main`, the checklist for a repository's set-up, the check that it is done | PL; I: skills 13, skills 3 |
| R16 | The officer: code in Werkstatt and its record in a private repository of the principal's, against the architecture's "the officer is one repository" | S (round 89, 218): the code in Werkstatt for now, the record in a private repository; a repository of its own maybe later |
| R17 | What the officer may later release, deploy or adjust on a repository (114, 126) | PL: nothing now; named when the officer is more than scripts |
| R18 | Whether merge and release for users, merge and update for the workstation, merge and pin for VMs are one mechanism or three | PL |
| R19 | Words for the glossary: the three standings, "scope", "site file", "template", "rotation", "private record", "period", the list of files that run code | PL: a glossary in Werkstatt's repository, with the move of 209 |
| R20 | A GitHub App of the principal's as one route for token churn, a sender of flags and the verdict on the page | SP; an option for later, not proposed now |
| R21 | Whether the host that runs the VMs holds the principal's keys; two machines of the workstation's standing if VMs run on a separate host | P: a fact only the principal has; then SP |
| R22 | The architecture's conventions 3, 4, 6, 7, 8 and its home "the portfolio", changed by rounds 44 and 46 | PL: `architecture-workstreams.md` is overtaken; see `public-side.md` |
| R23 | Own code on the workstation grows (about 38 pieces by one walk's count) against "existing tools, linked" | PL: see P1-a |
| R24 | Round 25: unattended runs "shouldn't exhaust weekly limits by themselves". Five ways named, none chosen | P: when unattended runs are specified |
| R25 | What a VM sends over the network is seen by nothing | SP |
| R26 | Round 59: "Our workflows should allow recreation of whatever happened" | PL: see V4-c |
| R27 | Where content without a clear home goes | S in part: the design record lies in Werkstatt's repository (rounds 81, 86); the rest moves with 209 and 210, PL |
| R28 | Who keeps this list after the step back, and where | PL: lean, the items become issues on the three working trackers as the plan takes them up |
| R29 | First use: the merge command and the watcher arrive through the path they guard | PL: the order of `wt-09` |
| R30 | The list for the plan's Owner (usage credits, "Remote sessions", Remote Control found on, unattended runs under a named seat) | P: "when the design is ready to ask" |
| R31 | Gemini's successor tool (Antigravity CLI), Aider and Goose: not looked at | W2, with Part 7 |
| R32 | The collection's own first list of open points: items 40 to 58 of the hand-over of 2026-11-30, and 32, 33, 36. Their texts are in a session's hand-over message, which this step may not open; `fmea-independent-summary.md` names them in short (facts only the principal knows: what the workstation does with bot branches, GitHub settings, which clients connect into VMs, session modes; decisions: where the private record lives, how to rank, token expiry, the review brief). Later rounds answered several (97, 99, 154, 54); which are left is not established, so this list is not complete here | P: recover the list from that message, or drop it |
| R33 | Ledger rows 327 to 331 of the kaizen ledger, proposed and not applied ("these will probably go somewhere in" the design) | PL: with the move of 210 |
| R34 | The review request on `uellue-bot/skills` draft pull request 2, left from the trial of 139 | P: housekeeping |
| R35 | The trial's changes to this VM (179), kept "for now" | S (round 76); undo when no further trial needs them |
| R36 | 181: the kernel's rules tried on the next larger change. `kaizen-0.6.2` is 23 commits ahead of `main`; the review it waited for is done (round 80) | T: the rebuild of `kaizen-0.6.2` as a clean series, which also takes the thirteen files out (209) |
| R37 | A second round of walk-throughs: other personas, the thin cells, today's way rated on the same scale, "better than today" as a kind of finding | S (round 89, 223): after the principal's own real testing, not now; the rows coded W2 wait for it |
| R38 | `for-the-project.md`: 92 acceptance examples and the ledger notes of the walks | PL: the examples go with the Werkstatt files (209); the ledger notes through `/kaizen:sync`. Not sorted one by one here |
| R39 | The sheets' sections "to check or try" (seven sections, about 60 single checks) | PL: `wt-09` orders them as the building meets them |
| R40 | Not covered by any sheet: limits on a VM's network; other people as principals; a stop by someone affected; a restore of the workstation's part; signed releases; a private way to report a vulnerability; the specification of unattended runs on a timer | SP for the first three; T for the restore; not proposed for signed releases; PL for the last two |
| R41 | When the second provider's review of the identity pieces happens (said three ways) | P, with 159; 176 settles that reliance does not wait for it |
| R42 | The principal's own to run: the import probe (`bash /home/dev/devvm-trial/import-probe/run.sh`) | T: see L4-a |
| R43 | devvm on WSL for the energymanager work, otherwise a dev container | T (round 88, 215) |
| R44 | The principal's lean of round 76 (170): self-hosted models for private data, and a deployment an agent can diagnose without seeing private user content | P: when a deployment is taken up; named in SP |
| R45 | The principal's requirement of round 55 for readers of recordings: "one needs to make sure that credentials don't go through". Part 6 lists it as not met | SP |
| R46 | The public side: the public copy of the record ends with round 83; "No upstream PR yet I'd say" (round 86) | S in part (round 89, 221: "Public is fine"): the copy is brought up to date on the bot's fork; the pull request upstream when the principal asks |
| R47 | Where the implementation work is done (182 as put: one fresh VM per repository, this VM keeps the record). The answer decided the timing, not the place | PL: `for-the-plan.md`, section 5 |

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

The full sentence of each item and the findings it merges are in `open-items-A.md` (Parts 1 to 3) and `open-items-B.md` (Parts 4 to 7). Where this table and those files name different destinations, this table is the later one: it takes in round 88 and this session's reading.

**Part 1**

| Id | Item | Goes to |
|---|---|---|
| L1-a | `reset` and `test` delete unfetched commits in an unshared VM | I: devvm 6 |
| L1-b | no command to copy a file or folder in or out | I: devvm 5 |
| L1-c | for containers `docker cp` does it; a line in the runbook | PL |
| L1-d | the principal's live view of an agent's run without a shared folder | SP |
| L1-e | the glance at an agent's work and the editor on the workstation | S (round 76, 167); I: devvm 9 |
| L1-f | a project's exchange through ignored files of the shared checkout | SP |
| L1-g | the order of the last steps when a shared VM moves | PL |
| L1-h | "the checkout that stays behind is deleted": the worktree, or the main checkout too | P |
| L2-a | devvm cannot make a machine that holds nothing but a login | I: devvm 7 |
| L2-b | the VM user stays in the `docker` group, which is root | SP |
| L2-c | a root grant has to outlast runs of hours | SP |
| L2-d | Docker leaves the sandbox at every call; a standing list per project | SP |
| L2-e | rootless Podman for a VM's test deployment | T |
| L2-f | in a container, root from the workstation by `docker exec` | SP |
| L3-a | the container form of rebuild, record and warning | W2 |
| L3-b | the one working definition shares the checkout with the host | SP |
| L3-c | a container has no snapshot or reset | T |
| L3-d | "rebuild" means two things for a container | P |
| L3-e | Claude's home in a volume against a root-owned home | SP |
| L3-f | the tool that reads a container definition needs Node.js on the workstation | P |
| L3-g | a container on the automation PC would put credentials there | S in part: the work moves into a VM (round 88, 215); T: R43; SP if it becomes a container |
| L4-a | whether an `@` import loads from an added folder | T: the principal's probe |
| L4-b | a fresh clone has no hooks path | PL |
| L4-c | a project's own skills and hooks do not load from an added checkout | W2 |
| L4-d | the debrief cannot find sessions started from Claude's home | IP: skills |
| L4-e | the starter hands over the issue and the resume file | PL |
| L4-f | whether `screen` takes the session's title as the window name | T |
| L4-g | the trust question at every start, or trust saved at enrolment | SP |
| L5-a | six failures a first user of devvm meets | I: devvm 10 |
| L5-b | a README note that reads as a step; nine tests skipped outside the libvirt group | IP: devvm |
| L5-c | the host's git identity goes in at `create` and survives `reset` | I: devvm 7 |
| L5-d | two VMs can share one checkout without a warning | I: devvm 1 |
| L5-e | a host reboot shuts VMs down and leaves them off | IP: devvm |
| L5-f | `devvm save` looks the same for an honest pause and one after a flag | PL |
| L5-g | disk is sized by RAM times snapshots | PL |
| L5-h | a base image with the tools baked in | P; the principal leans to moving the template to Werkstatt (round 76, 175) |
| L5-i | `devvm fetch` from a linked worktree writes into the main git directory | SP |
| L6-a | no category for data an agent must not see | SP |
| L6-b | no route for a project's own third-party keys | SP |
| L6-c | a scan for private data needs the private values | P |
| L6-d | what the field-test recording is without a shared checkout | W2 |
| L6-e | data-heavy projects keep the index outside every VM: worth stating | PL |

**Part 2**

| Id | Item | Goes to |
|---|---|---|
| I1-a | a half-finished enrolment; no single "done" check | PL |
| I1-b | the enrolment's check needs a second fork | SP |
| I1-c | whether one Claude token can be told from another and revoked alone | T |
| I1-d | where token values travel; the shared Claude token line in `site.env` | SP |
| I1-e | the runbook says the bot's token has no end date | PL |
| I1-f | the token page opens in the wrong browser profile; create the VM meanwhile | PL |
| I1-g | deleting the old token in the same sitting | SP |
| I1-h | the bot's second factor and a passphrase per VM per period | T: part of R2 |
| I2-a | whether CI on the principal's pull request waits for approval | SP |
| I2-b | the runbook lacks the invitation, the labels, a brief for the first session | I: skills 3 |
| I2-c | three lists on the workstation must name a new repository | SP |
| I2-d | the interaction limit's date and the check "that it is done" | SP |
| I2-e | who opened energymanager's pull request 1 | P: a fact |
| I2-f | examples E52 to E57 describe one token per bot | PL |
| I2-g | the colleague's variants of the runbook | W2 |
| I2-h | whether a ruleset can be exported and imported | T |
| I3-a | a successor's key on its predecessor's branch is a flag | SP |
| I3-b | a new branch name closes the pull request; records keyed by a changing name | P; SP |
| I3-c | what `<vm>` in a branch name is, against devvm's default names | PL |
| I3-d | VMs of one repository share one git directory | I: devvm 1 |
| I3-e | a `screen` window per VM, named after it | PL |
| I3-f | the rescue branch is a third name; what a session does at its first 401 | SP |
| I3-g | the old VM is stopped before the successor gets the branch | PL |
| I3-h | host keys of destroyed VMs; keep or renew at a rotation | SP |

**Part 3**

| Id | Item | Goes to |
|---|---|---|
| C1-a | forced pushes and deletions as acts that need a word | S (round 77, 169; round 88, 213; round 89, 217: also on an open pull request) |
| C1-b | who cleans up after a merge | S in part (169); the fork's `main` PL |
| C1-c | what a night mission does at an act that needs a word | S (round 76, 172) |
| C1-d | no form of approval for an act whose object does not exist yet; a colleague's pushes | SP |
| C1-e | filing an issue costs "none", or needs a yes per post | P |
| C1-f | a word per rebase is a switch of windows | S (round 88, 213; round 89, 217) |
| C1-g | who closes the fork's issue | S (round 79, 186; round 89, 220): once a `Closes` line is merged, a bot closes what its permissions allow, with a comment that refers to the closing commit merged upstream. The wording in the standing instructions and the tracker section of the skills repository's `CLAUDE.md` is for the plan |
| C2-a | a comment of the principal's reaches no session by itself | PL |
| C2-b | a voided comment does not come back when the flag is closed | SP |
| C2-c | work starts from issues the bot wrote; what a read-back needs | P |
| C2-d | who sends a drafted issue about the plugin | P |
| C2-e | two inboxes for dropped ideas | P |
| C2-f | the ledger's inbox: 39 of 42 notes unrouted | IP: skills |
| C3-a | a review's report stays in the VM; the two-pass brief is not in `CODING_STANDARDS.md` | PL |
| C3-b | the design a building agent needs was private | S (rounds 81, 86); a "what to build" extract PL |
| C3-c | no template for a mission brief | PL |
| C3-d | no template for the resume file | IP: skills |
| C3-e | who writes the review brief; the first pull requests to Werkstatt text only | P |
| C3-f | whether the read-back may wait until the morning | P |
| C4-a | most memory notes are about the principal, whose template does not exist | I: skills 12 |
| C4-b | whether memory comes back after a reset | P |
| C4-c | how an agent's proposed change reaches the template | P |
| C4-d | memory is read twice | SP |
| C5-a | "hidden text is a finding" fires on ordinary templates | SP |
| C6-a | how long a flag waits while the principal is away | SP |
| C6-b | nothing reaches the principal away from the workstation | S: stands (round 88, 216); a run may ping (round 76, 172) |
| C6-c | a mission's last act as a review request | S (round 76, 172); named in SP |
| C6-d | Remote Control's push needs a full login | I: werkstatt 1 |
| C6-e | whether the home laptop is a terminal of the principal's | S (round 76, 173) |
| C6-f | where a login from the laptop is recorded | T: see F3-e |
| C6-g | two workstations, two lists | W2 |
| C6-h | the bot's browser profile on the laptop | SP |

**Part 4**

| Id | Item | Goes to |
|---|---|---|
| M1-a | nothing ties the merge to CI | SP |
| M1-b | which commit id after a rebase; the verdict with the button | SP |
| M1-c | the page of the last read for pull requests that live for seconds | SP |
| M1-d | large changes make the last read hours | T: smaller steps after the kernel's model are a wish (round 76, 169) with a trial decided (round 77, 181); see R36 |
| M1-e | "what changed since you last looked"; branches now behind; a mark where the signed chain begins | PL |
| M1-f | about 5 acts per pull request today against about 9 | T: seen in practice (130) |
| M1-g | a second VM on a fork: when it rebases, when it hands over | S (round 79, 187; round 88, 213; round 89, 217) |
| M1-h | whether a fast-forward push marks a fork's pull request merged | T: the principal's act |
| M2-a | a VM enrolled by hand can never pass the merge command | SP |
| M2-b | "no name but the bot's" against real branches | SP |
| M2-c | rewritten history keeps old committer dates | SP |
| M3-a | the agents' habits are written nowhere; energymanager's `AGENTS.md` names the clipboard | PL |
| M3-b | record-only pull requests; quiet paths; is `CLAUDE.md` code | SP |
| M3-c | an agent's inline comments into the principal's review form | SP |
| M3-d | where the mark of an agent's draft goes in a review | P |
| M3-e | a draft too long for a link; links in `screen` | I: werkstatt 6, 8 |
| M4-a | version, tags and the order of a release | PL |
| M4-b | the eval suites as a gate | S (round 80, 188; round 87, 196) |
| M4-c | the candidate before or after the merge | S (round 79, 189) |
| M4-d | six gaps of the release runbook | PL |
| M4-e | the switch to `#stable` is three commands | T |
| M4-f | the principal's own VMs follow pins, not the release | P |
| M4-g | moving `stable` back; a commit or a branch for a colleague | SP |
| M5-a | who owns what a VM gets | P; the principal's lean (round 76, 175) |
| M5-b | tools every agent VM needs come from no install step | PL |
| M5-c | which pins exist, when one is behind | PL |
| M5-d | Claude Code's first install, channel and pinned references | T |
| M5-e | the plugin-development exception has no recipe | SP |
| M5-f | what a Compose build pulls | P |
| M5-g | the `.devvm/` route needs a merge before the first rotation | PL |
| M5-h | what an agent may do with a dependabot pull request | P |
| M6-a | the base is a branch other than `main` | SP |
| M6-b | the definition lives on the branch being worked on, or nowhere | SP |
| M6-c | where the checkout for `create` lives, and which commit later commands use | SP |
| M7-a | devvm's installer cannot install a fixed version | I: devvm 10 |
| M7-b | no update to a named commit; no place for Werkstatt's checkout | PL |
| M7-c | the watcher's timer is a root act; the one command that stops the round | SP |
| M7-d | a change meets the real workstation only after its merge | T |
| M7-e | devvm's own tests make and reset real VMs | I: devvm 6 |
| M7-f | in a devvm VM of devvm, `devvm` is not on the path | I: devvm 3 |
| M7-g | whether a colleague moves by named commit too | P |
| M7-h | when the button stops being the way in for Werkstatt | P |
| M8-a | a test on the automation PC is production running a branch | P |
| M8-b | staging has no row | PL; modama-rdm counts as the principal's own (round 88, 214) |
| M8-c | deploy by hand turns one OK into acts per commit | SP |
| M8-d | every result crosses by the clipboard | SP |
| M8-e | code run on the PC; the commit judged is not the commit merged; the agent's login there | SP; the work moves into a VM (round 88, 215) |
| M8-f | writes into production data are on no list | SP |
| M8-g | no tie between a backup and a test deploy | PL |
| M8-h | a reproduction has no machine | SP |

**Part 5**

| Id | Item | Goes to |
|---|---|---|
| F1-a | "look now" fires on routine rebuilt history | S (round 77, 169; round 88, 213); the rank of the record SP |
| F1-b | the principal's own slip gives two flags | SP |
| F1-c | no start mark, no state "not enrolled yet" | SP |
| F1-d | no place for a doubt that stays, or for an hour without GitHub | SP |
| F1-e | two VMs that both debrief conflict on ledger rows | PL: the condition of 187 |
| F2-a | evidence for "a VM, or you" beyond memory | SP; the proposal counts it as touching no guard |
| F2-b | a distinct theme for the bot's account | T |
| F2-c | what a false alarm costs is said two ways | SP; `contradictions.md` K16 |
| F2-d | how often the flag would arise | T |
| F3-a | transcripts are lost at a reset unless copied | I: devvm 5 |
| F3-b | which transcripts are kept, where, and with what credential | SP |
| F3-c | a debrief or copy-out before each rotation | PL |
| F3-d | the debrief reads transcripts, the design records the terminal | P |
| F3-e | the recording misses detached `screen` sessions | T: `screen` on the workstation with recorded windows |
| F3-f | the plugin writes private files into the checkout | IP: skills |
| F4-a | making a recording readable for a model | T |
| F4-b | how long a reader lives | P |
| F4-c | an enrolment mode "a Claude token only" | PL |
| F4-d | a VM made today is not empty | I: devvm 7 |
| F4-e | a Claude token per reader, or one reused | SP |

**Part 6**

| Id | Item | Goes to |
|---|---|---|
| V1-a | "is anything worth keeping only in this VM?" | PL |
| V1-b | end dates drift together | PL |
| V1-c | acting at the warning shortens the period; minutes per VM | T: part of R2 |
| V1-d | away across an end date | P; the principal's lean (round 77, 174) |
| V1-e | the enrolment's snapshot is stale after weeks | SP |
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
| V5-b | evals paid by use with a key of their own | SP |
| V5-c | automatic continue: VMs race for the window; three continuations | P |
| V5-d | whether automatic continue works on a VM's token | T |
| V5-e | the night's gaps: network, GitHub down, an ended token | PL |
| V5-f | `--bare` does not work with the VM's token | SP |

**Part 7 and across the parts**

| Id | Item | Goes to |
|---|---|---|
| P1-a | about 38 pieces of code, not five | PL |
| P1-b | a line-by-line read per fix | T |
| P1-c | reliance before the second provider's review | S (round 76, 176; round 89, 224): "we can do both. Just not a bot doing that before proper review and test"; "that" is read as the merge and read back as item 225 |
| P1-d | when the second provider reviews | P; see R41 |
| P1-e | a reviewer reads the reviewed party's instruction files | SP |
| P1-f | the reviewer's sign-in, life span and account | W2; waits for 159 |
| X1-a | the two trackers' numbers overlap | S (round 79, 186) |
| X1-b | an organisation's repository: the merge command has no part; rules change hands by request | SP; modama-rdm counts as the principal's own (round 88, 214) |
| X1-c | an approval there names no commit; a base others merge into | SP |
| X1-d | which fork, which base, for long-lived work and for LiberTEM | P; the principal's lean (round 76, 178) |
| X1-e | whose name on the crawler's commits | P: a small open item. Round 78 read it as fallen away, but "will probably be completely rewritten" (round 77, 183) is a lean (`contradictions.md` K11) |
| X1-f | a colleague's text has no standing | SP |
| X1-g | a review VM for someone else's work does not exist | SP |
| X1-h | the agent's part in upstream conversations | S in part (round 79, 190, 191); the workflow itself P |
| X1-i | "write our own change" against a project that credits contributors | P |
| X2-a | the automation PC has no place in the layers | S in part (round 88, 215); the PC itself SP. The principal on what is at stake (round 76, 170): "not protecting the PC, but the devices in the home. For that it doesn't make a difference if a VM or the host directly talks to them." |
| X2-b | where energymanager's session runs | S (round 77, 180) |
| X2-c | whose the GPU machine is | S (round 79, 192); what follows for a shared machine P |
| X3-a | a copy of a VM | Def (round 76, 177: "Let's defer copy, unless we identify that we need it for what we do here") |
| X3-b | whose decision a colleague's recording is | S (round 76, 177) |
| X3-c | what a colleague agrees to when recorded | P |
| X3-d | four ways to see a colleague's run | P |

### C. The eleven fuzzy areas of the walk-throughs' report, each placed

| Fuzzy area | Item |
|---|---|
| what a false alarm costs | F2-c |
| when the second provider reviews | P1-d, R41 |
| "at a tag" or at a commit | settled here, `contradictions.md` K12 |
| where dropped ideas go; whether filing costs a yes | C2-e, C1-e |
| decision 96 against the plugin's paths | F3-f |
| the bot's token without an end date; examples E52 to E57 | I1-e, I2-f |
| D10 takes `sudo`, the `docker` group stays | L2-b |
| the look before a branch runs on hardware; "write our own change" | M8-a, X1-i |
| which commit builds devvm's own VM | M6-c |
| whether `CLAUDE.md` is code; where the mark goes | M3-b, M3-d |
| `devvm save` with a shared folder | corrected, `changes-to-sheets.md` 6.3 |
