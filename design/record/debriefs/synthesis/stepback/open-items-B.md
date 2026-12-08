# Open items from the walk-throughs, Parts 4 to 7 and across the parts (input for the one list; private)

Written by an agent on Sonnet 5.5 on 2026-12-02 from the three sources (rounds 76 to 87 of the collection, `proposals.md`, `findings.md` head and clusters M1 to X3) and not reviewed by a person. "Settled" is used only where the principal's own words in rounds 76 to 87 settle an item; leans are marked as leans. A second destination after a semicolon is the place the item goes next. Where a proposal P1 to P22 would answer an item it is named, not recommended. Findings whose text the source cuts off are listed under Doubts.

## M1 The merge: acts per pull request, the last read, the commit id (16 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M1-a | Nothing ties the merge to the result of CI: pull request 20 was merged 19 s before `check` finished, and the merge command does not read the check runs. | W01-11 | security pass | would change what the merge command refuses |
| M1-b | It is not said which commit id the principal gives after a rebase that changed no patch (the one read, no longer on the branch, or the new one), nor how the update command checks that the commit it is given is the one read after a button merge; the watcher's verdict shows only in the merge command's printout, not with the button or `gh pr merge --match-head-commit`. | W02-3, W09-7, W02-16 | confirmed open in the sheets; security pass | sheets leave the id open; any answer changes the merge command's stop rule |
| M1-c | For pull requests that live for seconds, or are stacked and merged together, the last read cannot be on the pull request page; the compare page, several pull requests in one merge, or a difference since the last read are possible pages. P16 would answer the first two. | W02-6, W02-13, W01-13 | security pass | changes which page counts as the read |
| M1-d | Large changes (50 to 90 commits, a draft for days) make the last read hours instead of a minute, against the design's "small branches merged often". | W01-17, W01-12 | settled (round 76, item 169; round 77, item 181) | "so we have to change the work style" towards smaller steps; kernel rules "sounds good, let's try!" |
| M1-e | Hand-over and merge-command output lack three small things: a short "what changed since you last looked" by commit range, a list of the other open branches now behind `main`, and a mark (a signed tag) at the last button merge where the signed chain begins. | W01-18, W02-19, W09-6 | plan | shape is clear; writing or small build |
| M1-f | Per pull request about 5 acts today against about 9 with the merge command (a day of 10 pull requests: about 50 against about 100); whether that is acceptable is open. P1 and P16 would cut it. | W02-8 | principal | what is acceptable |
| M1-g | A second VM on the same fork: whether its branch is rebased once at its own hand-over or after each merge, and whether it hands over during the first VM's stream or waits. P1 would answer the first. | W02-4, W02-17 | settled (round 79, item 187) | "parallel work on the same fork with separate branches and PRs is normal. Rebase as needed" |
| M1-h | Whether GitHub marks a pull request merged when its head is on a fork and the same commits reach upstream's `main` by a push, and whom it shows as merging. | W02-5 | trial | one test pull request settles it |

All 16 findings placed.

## M2 Honest branches the merge command and the watcher would refuse (6 findings; holds; its core is not in the sheets by that look's reading; every way to meet it changes a guard, so it goes to the separate security pass)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M2-a | The merge command can never pass a branch of the VM that builds it, because that VM was enrolled by hand; the enrolment must exist, and the Werkstatt VM be rotated once, before the merge command is used. | W09-5 | security pass | whole cluster; changes the merge command's refusals |
| M2-b | The rule "no name but the bot's" meets real branches: the principal's own commits under the bot's, the principal's display name with the bot's address, a root commit by `web-flow`, and 795 commits made the bot's by a rebase. P17 would answer. | W02-11, W10-22, W01-14, W06-23 | security pass | whole cluster; changes the proof of origin |
| M2-c | Rewritten history signed in a VM enrolled today may fail the key list because the old committer dates are kept; one signed commit with an old date can try it before the enrolment is written. | W10-21 | security pass | whole cluster; a trial would also do |

All 6 findings placed.

## M3 Small, record-only and stacked changes; the link and the draft (9 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M3-a | energymanager's `AGENTS.md` still says the clipboard carries title and body, and the agents' habits (deleting branches, rebasing others' branches) are written nowhere. | W02-18 | plan | a text change per project |
| M3-b | Record-only pull requests (debrief, decisions, archives) take the full road and the printout lists them as code; there is no list of quiet paths; it is unclear whether `CLAUDE.md` counts as code; a debrief record could travel in the next pull request. P16 would answer. | W02-9, W11-16, W15-18 | security pass | changes what counts as not running code |
| M3-c | No sanctioned way carries an agent's inline comments into the principal's review form (five to fourteen pastes); a pending review made from the agent's draft is one option. P19 and P3 would answer. | W07-6, W07-7 | security pass | a command writing under the principal's login on VM-written input |
| M3-d | Where the mark of an agent's draft goes in a review: on each inline comment or once in the body, and whether it stays when the principal rewrites the comment. | W07-8 | principal | which of two ways; round 79, item 190 says only that it must be recognisable as AI |
| M3-e | A draft description of 2,300 to 6,700 characters does not fit a link; clicking a wrapped link inside `screen` is uncertain; the part for agents could go in a comment on the fork's draft. | W01-9, W02-7 | principal's lean (round 79, the answer on the long link: "Might be a case to post to the issue tracker instead, and I click there"); issue exists: uellue-bot/werkstatt 8 | lean, not decision; issue 6 (one link with the draft) also touches it |

All 9 findings placed.

## M4 The release as a second act (17 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M4-a | The order version, QA, tag does not survive a rebase merge by the button (new commit id); nothing checks that a release carries a release version (0.6.1 went out as `0.6.1-dev.2`); users on the plain line silently follow `-dev`; the past releases have no tags, so the first release has no last tag. P10 would answer. | W03-1, W03-2, W03-9, W03-12 | plan | shape clear; the tag name for 0.6.1 is the principal's call |
| M4-b | Whether the eval suites are a gate of a release, and how much a fix release must carry. | W03-3, W03-13 | settled (round 80, item 188; round 87, item 196) | "yes, that should be a gate, generally"; not for "a typo fix or a bug fix in one of the scripts" |
| M4-c | Whether the candidate is installed from the fork's branch before the merge or from upstream after it. | W03-19 | settled (round 79, item 189) | "Yes, we want to try and test things before merging upstream!" |
| M4-d | Release runbook gaps: a participant can only get the candidate from a branch with the same version string as `main`; no home for release notes; the next development version after a release; "from L0 on the bare repository" names no clone; `pre-push` compares with the fork's `main`; the README on `main` describes the development line. | W04-10, W03-15, W03-16, W03-17, W03-18, W03-10 | plan | texts and small checks |
| M4-e | The switch to `#stable` is three commands plus the auto-update switch; removing a marketplace uninstalls its plugins; whether "your settings files" includes a project's shared settings is not known. | W03-8 | trial | try on a fresh install |
| M4-f | The principal's own VMs follow Werkstatt's pins, not `stable`; a release reaches them only after a pull request that moves the pin and a re-enrolment; unclear whether the pin follows release tags. | W03-11 | principal | which of two ways |
| M4-g | Rolling back by moving `stable` back is forbidden by the ruleset; and whether the colleague gets a commit instead of a branch (a branch the bot's VMs can move). | W03-14, W04-11 | security pass | ruleset and what a token may move |

All 17 findings placed.

## M5 What a machine gets: two installers and the pins (14 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M5-a | Who owns what a VM gets: devvm's `setup-dev` (no opt-out, installs plugins unpinned) or Werkstatt's enrolment (pins); the record of what was placed names Werkstatt's commit but not devvm's. | W08-18, W08-5, W08-16 | principal's lean (round 76, item 175: "We may want to move setup-dev config template to Werkstatt"); principal | "may" is a lean |
| M5-b | Tools every agent VM needs (`gh`, `bubblewrap`, `socat`, `rg`) come from no install step, though a current `gh` in every VM was promised. P4 would answer. | W11-4, W10-11 | plan | shape clear |
| M5-c | Nothing says which pins exist, when one is behind, or what a pin move costs: `setup-dev` installs the newest of everything; Node and OpenSpec are named in no decision; the versions printout has nothing to compare with at the first rotation. P4 would answer in part. | W08-15, T-12, W11-17 | plan | a list and a printout |
| M5-d | Claude Code's first install and channel (latest, then `stable`), the minimum version for a pinned marketplace reference, whether `marketplace add owner/repo#ref` takes a commit; versions inside a project's own container come from its definition, not the pins. | W08-17, W17-6 | trial | to check on the CLI and with the `claude-code-guide` agent |
| M5-e | The plugin-development exception has no recipe: the marketplace is registered from inside the VM today, and a root-owned Claude home needs the template to hold the clone's path and decide `disableSideloadFlags`. | W01-3 | security pass | changes what a VM may load |
| M5-f | Images and packages a Compose build pulls are in no row of the table of what comes in; whether "a known good domain such as Docker" covers `ghcr.io` and the model host. | W06-22 | principal | what is acceptable |
| M5-g | The `.devvm/` route needs a merged pull request into the project before the first rotation, and `provision.sh` is code that runs in the VM. | W11-5 | plan | steps for the runbook |
| M5-h | What an agent may do with a dependabot pull request, read-only (check the commit against the tag, two lines of release notes); it helps only if the principal wants or offers it to modama. | W07-17 | principal | whose idea it is |

All 14 findings placed.

## M6 The machine's definition from a trusted remote (D2) against real projects (11 findings; holds; its core is not in the sheets by that look's reading; every way to meet it changes a guard, so it goes to the separate security pass)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M6-a | The enrolment fixes the base as the local `main` following `upstream/main`; here the base is a non-default branch (`crawler`), so it needs a base branch per VM. | W06-2 | security pass | whole cluster |
| M6-b | D2 takes `.devvm/` only from a merged commit of the main branch, but the crawler's definition lives on its branch, a project without `.devvm/` has none, LiberTEM's would be a co-maintainer's merge, and a pull request that changes `.devvm/` cannot be tried at its own. P18 would answer. | W06-3, W10-9, W17-1, W07-3 | security pass | whole cluster; changes D2 |
| M6-c | Where the checkout used by `create` lives, which commit the later commands source `commands.sh` from, how a VM is named without a checkout, whether the commit may be left out, and what `PROJECT_DIR` means once the host repository is removed. | W13-7, W13-10, W10-10, W08-11, W08-13, W08-4 | security pass | whole cluster |

All 11 findings placed.

## M7 Code that runs on the workstation: trying, updating, going back (16 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M7-a | `install.sh` cannot install a fixed version: on a detached checkout its `git pull --ff-only` fails. | T-1 | issue exists: uellue-bot/devvm 10 | filed as one of the trial's seven defects |
| M7-b | There is no update to a named commit, no record of where an update came from, no named place for the Werkstatt checkout or install script, and the machine half is fetched "at a tag" though no repository of the principal's has a tag; the order in which D1 to D10 can land without breaking an old VM. | W08-6, W08-7, W09-8, W09-23, W08-9 | plan | texts and a small command |
| M7-c | The watcher's system timer is a root act on the workstation: no sheet names the install step, the user it runs as, or the one command that stops the round when it floods. | W09-14 | security pass | root unit and the watcher's stop |
| M7-d | A change to devvm or to the watcher meets the real workstation only after the merge; a stand-in workstation, a scratch repository pair with two enrolled test VMs, or the real watcher against the public forks could try it first. | W08-1, W09-11, W09-12 | trial | try the stand-in and the scratch pair |
| M7-e | devvm's own tests make real VMs and `devvm test e2e` resets the project's VM first; `reset`'s question fails without a terminal and names `-y`, which becomes a habit. | W08-2, W08-10 | issue exists: uellue-bot/devvm 6 | `reset` and `test` and unasked loss |
| M7-f | In a devvm VM of devvm, `devvm` is not on the `PATH` under D2, so every change to `.devvm/` is "merge, then see". | W08-3 | issue exists: uellue-bot/devvm 3 | consequence of the definition from a remote |
| M7-g | The colleague runs each devvm merge before the principal's workstation: whether they move by named commit too; and whether the principal's "I want the result" is CI on the upstream pull request or a throwaway KVM host. | W08-8, W08-19 | principal | which of two ways |
| M7-h | The way in for a fix to a broken guard is always the button; when it stops being the normal way for Werkstatt, and who says so, is not named. | W09-15 | principal | a choice only the principal makes |

All 16 findings placed.

## M8 Work that needs a real device, real data or a shared server (23 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| M8-a | The automation PC has one device and one data folder, so a test deploy is production running a branch for days; two branches share one deploy; who decides whether `main` is deployed during a four-day test; whether the look before a branch runs is a glance or the review. | W05-12, W05-13, W05-9, W05-5 | principal | "only the principal can choose" |
| M8-b | Staging is a Compose project of about fifteen services on the server's NFS: the sheet gives it no row though item 129 names it, and it does not say where staging's tree comes from. | W06-14, W06-15 | confirmed open in the sheets; principal | item 129 names the work |
| M8-c | Deploy by hand turns one OK per branch into about five acts per first deploy (about 7 acts a week become about 215), invites keeping the agent's SSH login, and the edit loop on a real file takes seconds today; options are a deploy at the end of the merge command or a timer on the PC. | W05-4, W05-22, W06-21 | security pass | bypass and timer change what a guard allows |
| M8-d | Every result crosses the principal's hands by the clipboard; the backup as the data channel is one option (copy in, query the copy). P3 would answer in part. | W05-10, W05-16 | security pass | household data in a VM |
| M8-e | Code written in a VM and run by the principal on the PC; `deploy.sh --test` fetches a branch by name and learns the commit afterwards; the commit judged on the device is not the commit merged; the review of access lists keys held, not keys accepted; whether energymanager is the named exception of item 129 (the agent keeps a login on the PC). Round 76, item 170 gives it as today's fact, not as a decision. | W05-15, W05-8, W05-21, W05-23, W05-18 | security pass | commands, keys and a login on a production machine |
| M8-f | Writes into the production data folder and the PC's `.env`, and configuring Home Assistant through its API, are in no list of acts; a per-project list of device-writing paths could be printed first. | W05-19, W05-20, W05-2 | security pass | list of acts that need the principal's word |
| M8-g | Nothing ties a backup to a test deploy or records the last backup; a rebase between two deploys makes the next look the whole branch; a rotation under the exception adds an act on the PC and the resume file must carry the PC's state. | W05-3, W05-11, W05-14 | plan | steps and rules to write |
| M8-h | A reproduction has no machine: the working container must not run a stranger's file, and the device-test container holds no agent; a throwaway container with an agent but no GitHub token is missing. | W17-12 | security pass | what a machine may hold |

All 23 findings placed.

## F1 Flags on an honest day (11 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| F1-a | The rank "look now" for a forced push that changes a patch fires on routine history rebuilt by area, and a branch outside `<vm>/…` fires one flag each; about 10 to 12 flags on a busy day, tens a week. Round 77, item 169 allows rebuilding history and dropping unused branches ("not suspicious -- just sth to be recorded"); how the watcher then ranks them is its own change. P15 would answer. | W02-2, W12-24, W15-17 | security pass | changes the watcher's ranks and the list of acts |
| F1-b | The principal's own honest slip (a merge inside the fork) gives two "look now" flags and needs a word for the bot's repair; the account named by GitHub could settle it. | W02-15 | security pass | watcher's rule |
| F1-c | The watcher has no start mark and no state "not enrolled yet", so the first round meets about 90 honest flags and every push of a hand-enrolled VM is a flag during the roll-out. P6 would answer. | W09-9, W09-10 | security pass | changes what the watcher flags |
| F1-d | The list has no place for a doubt that stays (a fourth outcome), for a slip the principal knows of, for what an hour without GitHub looks like, or for a flag only the principal can answer shown above the groups. | W12-23, W12-8, W14-14, W12-25 | security pass | ranks and outcomes of the list |
| F1-e | Two VMs on one fork that both debrief write numbered ledger rows and conflict on rebase, which gives a changed patch and a flag. Round 79, item 187 requires that work is "structured to avoid merge conflicts". | W02-10 | plan | debrief skill or ledger numbering |

All 11 findings placed.

## F2 "A VM, or you?" (7 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| F2-a | The design names no evidence beyond memory for "a VM, or you"; the evidence lies on the workstation (the bot profile's browser history, the token rounds' times, the recordings); the flag could show what changed. P7 would answer; P7 is listed as touching no guard. | W12-9, W12-13, W12-10 | security pass | changes what a flag carries; "never carries a doubtful text" |
| F2-b | A distinct theme for the bot's account would mark its pages in any browser; whether GitHub keeps the appearance per account is to check. | W12-12 | trial | one check |
| F2-c | The price of a false alarm is "a browser round" in one sheet and a rebuild in another; a wrong "not me" costs about 17 acts with two VMs, a wrong "it was me" costs one act now. | W12-15, W12-16 | security pass | sheets disagree; cost of a wrong answer for the guard |
| F2-d | How often the flag would arise: 1 edit of 22 comments, three wrong-place acts in ten days. | W12-11 | trial | watch over the trial period |

All 7 findings placed.

## F3 The recording, the transcripts and the debrief (13 findings; holds; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| F3-a | Without a shared checkout, a run's sessions and the VM's transcripts are lost at a reset unless copied out first; the only way is a `tar` stream through `devvm ssh`. | W04-4, W12-4 | issue exists: uellue-bot/devvm 5 | the copy command |
| F3-b | "Transcripts worth keeping" has no decider or destination (a rule "keep all, 90 days" is one option; transcripts hold what the session read); a field test's evidence and another person's transcript would enter the backed-up record; the watcher's unattended push to the private record has no named credential. | W11-7, W04-12, W09-24 | security pass | what crosses and what a key may do |
| F3-c | Transcripts are deleted after 30 days without a message, so a debrief or a copy-out belongs before each rotation; neither is a step yet. | W15-11 | plan | a step of the rotation |
| F3-d | The debrief reads transcripts, the design's record is the recording, and the two never meet; the sheets do not say the recording is not a debrief input. | W15-12 | confirmed open in the sheets; principal | principal may expect it as an input |
| F3-e | The recording holds only attached minutes because the principal always uses `screen`, and nothing of a night; `screen` on the workstation with one recorded window per VM is one option (P9); whether the recorded-login wrapper records, skips or refuses a port forward. | W15-4, W14-15, W15-5, W06-17 | trial | P9's questions (a session surviving a dropped connection, disk, days-long login) need trying |
| F3-f | The plugin writes private files into the checkout (debrief, drafts, transcripts) once the record leaves it, and needs one setting for the private folder; the recorder ships in the plugin but must run where the participant types. | W15-13, W04-9 | issue proposed: uellue-bot/skills | P13 names it as a change to kaizen |

All 13 findings placed.

## F4 The reader VM's first trial (7 findings; not checkable from here; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| F4-a | A recording cannot be looked through before sharing (30 MB an hour, escape codes); replaying with `scriptreplay` into an xterm under Xvfb and taking shots could make it readable by a model. | W04-14, W04-15 | trial | tools already in every VM |
| F4-b | How long a reader lives (one record, one source, one trial), how many may exist, and whether a reader-shaped VM does the watching of a field test. | W04-18, W04-6 | principal | which of two ways |
| F4-c | One enrolment mode "a Claude token only" would serve the reader, the rehearsal machine and any watching VM. P11 would answer. | W04-23 | plan | shape clear |
| F4-d | A VM made by today's devvm copies the checkout's git identity and installs plugins at their newest, so a reader is not empty. | W04-16 | issue exists: uellue-bot/devvm 7 | what devvm puts into an agent machine |
| F4-e | A Claude token per reader means a browser login for a machine that lives an hour; one reader token reused is cheaper. | W04-19 | security pass | what a token may do |

All 7 findings placed.

## V1 The rotation: what it costs and what it misses (12 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| V1-a | Nothing the principal can run answers "is anything worth keeping only in this VM?": names in the home that are not commits (`~/devvm-trial`, `~/sem-agent`), repositories without a remote, stale against new branches, a list by commit id that misreports rebase-merged branches (use patches), and the path of the private record in each VM. | W11-6, W13-16, W15-19, W13-15, W11-12, W15-3 | plan | a list built at destroy |
| V1-b | The spread of end dates erodes because a successor's date is the rotation day plus 30; the starter command could compare the token's end with a run's expected end. P5 and P8 would answer. | W11-9, W11-21 | plan | small changes |
| V1-c | Acting at the seven-day warning shortens the period to 23 days; the hours per month (2.5 to 5.5 against the earlier five to ten) and whether 20 minutes of reading per VM is acceptable. | W11-8, W11-19 | trial | round 76, item 174: "we try out 30 days and I report how it feels" |
| V1-d | The principal away longer than seven days across an end date: rotate before leaving, let the VM lapse, or a longer period. | W11-14 | principal's lean (round 77, item 174: "I guess what one should do is check across all VMs for 'unfinished business' before leaving for holidays?"); principal | ends in a question mark |
| V1-e | What the enrolment's snapshot brings back after three weeks is stale; `devvm snapshot -u` could move the way back later but keeps the credentials and costs disk. | W12-6 | security pass | its own text: trade-off for the security pass |

All 12 findings placed.

## V2 Moving today's VMs over (3 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| V2-a | The order of the move across VMs and two machines is not given (the shared tokens end only after the last VM moved; mid-task VMs cannot move that day); and whether it is one stage or two (unshare first, enrol at the first rotation). P2 would answer; devvm issue 6 is its first step. | W13-1, W13-2 | principal | which of two ways |
| V2-b | `DEVVM_SHARE_WORKSPACE=0` in each machine's `site.env` on the roll-out day is not a lock, since a project's `config.env` overrides it. | W13-9 | plan | small step for the roll-out list |

All 3 findings placed.

## V3 A slip: repair or reset (4 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| V3-a | Nothing decides between repairing a slip by hand (refs, config, worktrees) and the reset. | W12-1 | principal | which of two ways |
| V3-b | The reset's list of what is unpushed is wrong after a slip like 2026-11-12 (`core.bare`, moved `origin/main`), and its question will always say "unpushed" in a rehearsal copy, which trains `-y`. | W12-2, W04-20 | issue exists: uellue-bot/devvm 6 | the warning before `reset` |
| V3-c | "What is not out is lost" reads as if nothing may be pushed before a reset; a broad push from a damaged repository carries moved branches and raises flags; push only the `<vm>/…` branches after comparing with the fork. | W12-3 | plan | sentence in the sheet |

All 4 findings placed.

## V4 A doubt that stays: redo or read (5 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| V4-a | The rehearsal of "After a flag" needs a throwaway VM with its own token (two browser rounds) and the first try of `devvm save` on a VM with a shared folder, neither in the runbook. | W12-18 | trial | the rehearsal is the trial |
| V4-b | For work steered in the chat over days there is no source to redo from (no issue, no recording), so reading is the only way back; and the "limit on the time" for looking has no value. | W12-19, W12-22 | confirmed open in the sheets; principal | the value is the principal's |
| V4-c | What redoing needs beforehand: a start written by the principal or recorded, the recording kept 90 days, frequent pulls of the private record. | W12-20 | plan | list for the runbook |
| V4-d | Reading a suspect VM's draft like a stranger's pull request costs two to four hours (40 files, all text), and what it steers later sessions with. | W12-21 | principal | what is acceptable |

All 5 findings placed.

## V5 Limits, the night, the network (13 findings; holds; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| V5-a | The eval budget is dollars at list price while the limit that stops work is the seat's shared window; self-tests and review agents are outside `run.py`'s stretch; what an eval run does at the limit is unknown and `run.py` counts a cut run at its ceiling. | W03-20, W03-4, W03-6 | plan | a change to `run.py` and the budget text |
| V5-b | Evals billed by use with a key of their own, passed only to the eval runner. P21 would answer. | W03-5 | security pass | one more credential per VM |
| V5-c | Automatic continue resumes every waiting session at the reset (the VMs race for the window), stops after three continuations, and does not wait for a weekly reset; whether the plugin VM counts as unattended. | W03-7, W14-4 | confirmed open in the sheets; principal | the sheets name the setting, not these ends |
| V5-d | Whether automatic continue applies to a session on the VM's `setup-token` token at all; tonight's transcript can show it. | W14-5 | trial | look for "Continuing automatically" |
| V5-e | The night has gaps the sheets do not name: a network outage ends a mission, a mission ends during a GitHub outage with nothing to push later, a VM resumed after a pause finds an ended token, an unattended run on a timer has no specification, waking is possible only by `/loop` in an open session, and no new work should start after an hour that keeps the morning's window. P8 would answer part. | W14-3, W14-8, W14-9, W14-11, W14-16 | plan | texts and a brief; round 76, item 172 covers acts, not these |
| V5-f | `--bare` is listed as an unsafe way but does not work with the VM's token; a bare run needs an API key, which means billing by use, a choice not made. | W14-10 | security pass | list of unsafe ways; a credential |

All 13 findings placed.

## P1 The size of Werkstatt and the second provider's review (8 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| P1-a | The sheets name about 38 code pieces, not "five short scripts" (2,000 to 5,500 lines, a first read of 4 to 18 hours); only three have prior art named. | W09-4 | plan | correct the count and the order |
| P1-b | A line-by-line read per fix (15 to 20 minutes for 100 lines), several fixes a day in the first weeks. | W09-22 | trial | the first weeks show it |
| P1-c | Whether to rely on the merge command and the watcher before a second provider's review exists, or keep the button for Werkstatt. | W09-19 | settled (round 76, item 176) | "yes sounds good" (rely on the merge command and the watcher) |
| P1-d | When the second provider reviews is said three ways: per change, at each release of Werkstatt, and Werkstatt has no releases. | W09-3 | principal | which of three ways |
| P1-e | A review of Werkstatt carries agent-written `AGENTS.md` and `CLAUDE.md`; how the reviewer is kept from taking the reviewed party's instructions is not said. | W09-17 | security pass | its own text names the security pass |
| P1-f | The reviewer's sign-in over `devvm ssh` depends on the tool's headless login (not known for any of the three), the reviewer machine has no life span (per review, login revoked the same day is one option), and the address the account signs up with. | W09-25, W09-26, W09-20 | second round of walks | no provider chosen; item 159 deferred (round 78) |

All 8 findings placed.

## X1 Other people's repositories: colleagues, organisations, co-maintainers, strangers (31 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| X1-a | The two trackers' issue numbers overlap (`uellue/skills#15` and `uellue-bot/skills#15`), and a bare `Refs #n` or `Closes #n` can point at the wrong one; the same for devvm's two trackers. | W01-5, W08-14 | settled (round 79, item 186) | "Let's add Closes and Refs statements that makes clear we reference the issue in our own tracker, not the upstream tracker"; P13 names the change |
| X1-b | The sheets do not say that the merge command does not apply to an organisation's repository, nor how an organisation's rules and settings change hands (a request to the owners); a project's own `AGENTS.md` says the agent never pushes; a stacked pair across forks is read head against head; a review from the diff without a checkout covers wording. P22 would answer. | W07-14, W10-27, W06-12, W07-18, W07-5 | plan | one house-rules sheet or lines per project; round 76, item 171 says co-maintainers merge in turn |
| X1-c | On an organisation's repository an approval does not name the commit read, the work VM bases on a branch others merge (dependabot included), a mechanical check after a rebase could stand in for the read, and one machine serving one project across organisations needs more than one fork on its token. | W07-13, W07-16, W06-24, W17-20 | security pass | the commit read, the trusted base, and a token's reach |
| X1-d | Which repository the token selects and where the work is based for long-lived work on the principal's own fork, which fork the pull requests into LiberTEM come from, and that the road of a branch changes for devvm and skills at the move. | W06-1, W17-18, W13-5 | principal's lean (round 76, item 178: "we may fork e.g. LiberTEM directly as uellue-bot"); principal | lean |
| X1-e | Whose name the colleague sees on the crawler's 795 commits (the bot's, or the principal's with a trailer). | W06-25 | principal's lean (round 77, item 183: "will probably be completely rewritten and restructured over several repositories"); principal | "probably"; round 78 reads it as fallen away |
| X1-f | A colleague's or co-maintainer's text has no standing in the design: a colleague's pull request has no category, an honest edit makes a comment doubtful, the principal's comment to a colleague is read as a direction, a co-maintainer's review reaches the session only through the principal, a co-maintainer's push raises the stop meant for a turned VM, a stranger's attachment has no row, and a comment that starts a heavy run is on no list. P22 would answer. | W07-1, W07-11, W07-10, W17-19, W17-11, W17-16 | security pass | what counts as an instruction; list of acts |
| X1-g | A review VM for someone else's work does not exist (the bot has no fork and only `pull`; the reader VM has no token), and the look before checkout assumes a working checkout to protect. | W07-2, W07-4 | security pass | what a VM holds |
| X1-h | The agent's part in upstream conversations: whether it replies at all after the opening review, which mark a reply carries, what the colleague sees, and whether LiberTEM's trackers count as spaces the principal controls. | W07-9, W17-14, W07-20, W17-13 | principal's lean (round 79, items 190 and 191: "recognizable as AI"; "I'd look very closely before deploying such a workflow"); principal | 190 settles that a review is recognisable as AI; the rest is lean |
| X1-i | "Take the idea and write our own change" against LiberTEM's credit rule; the project's load is bots, the design's weight is strangers; an integration branch per VM merged once a day; the project's wish for a private working repository against the public fork. | W17-17, W17-21, W06-13, W06-26 | principal | which of two ways |

All 31 findings placed.

## X2 Machines the four layers do not name (4 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| X2-a | The automation PC has no place in the layers (a device host where only the principal acts, with the agent's reach a named exception, is one option), and the host's clone and `.env` appear to live in the bot user's home while the principal deploys under their own account. | W05-1, W05-6 | principal | round 76, item 170 describes today; no decision on the kind |
| X2-b | Where energymanager's session runs and how it reaches the PC. | W05-7 | settled (round 77, item 180) | "Claude runs on my laptop in WSL, and controls the dedicated automation PC via SSH" |
| X2-c | Whether the GPU machine is the principal's own or shared. | W17-22 | settled (round 79, item 192) | "the GPU workstations are shared, but I'm one of the admins" |

All 4 findings placed.

## X3 A copy of a VM, and another person's session (7 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| X3-a | The design has no word for a copy of a VM, a copy carries its original's three credentials and host key, its life against the original's tokens is open, and whether "warts and all" is worth a copy. P11 would answer. | W04-2, W04-1, W04-3, W04-22 | settled (round 76, item 177) | "Let's defer copy, unless we identify that we need it for what we do here" |
| X3-b | Whose decision it is to give a colleague's recording to a reader VM. | W04-17 | settled (round 76, item 177) | "It is my decision: If I have access to the recording, I can read it" |
| X3-c | What a colleague agrees to when their session is recorded or read, how long it is kept, who may read it, and how a deletion on request reaches the workstation, a VM and the private record's history. | W04-7 | principal | round 76, item 177 covers a recording the principal holds, not these |
| X3-d | The four ways for the agent to see a colleague's run differ in who carries the cost; the principal relaying is the only live one that needs nothing built. | W04-8 | principal | which of four ways |

All 7 findings placed.

## Counts

Items by first destination (112 items). A lean is counted under its second destination and shown on the last two rows.

| Destination | Items |
|---|---|
| security pass | 33 |
| plan | 21 |
| principal | 17 |
| trial | 12 |
| settled | 10 |
| issue exists | 7 |
| confirmed open in the sheets | 5 |
| principal's lean, then principal | 5 |
| issue proposed | 1 |
| second round of walks | 1 |
| principal's lean, then issue exists (within the 7 above) | 1 |

The principal's lean rows are M5-a, V1-d, X1-d, X1-e and X1-h; M3-e is a lean counted under "issue exists". The five items "confirmed open in the sheets" are M1-b, M8-b, F3-d, V4-b and V5-c; their second destinations are security pass 1, principal 4. The 7 issue items are devvm 10 (1), devvm 6 (2), devvm 3 (1), devvm 5 (1), devvm 7 (1), werkstatt 8 (1). Total 33+21+17+12+10+7+5+5+1+1 = 112.

## Doubts

- M1-b: put under "confirmed open" because the sheets leave the id open, but taking it up changes the merge command's stop rule, so it also goes to the security pass.
- M1-e: the signed tag at the last button merge (W09-6) is a plan item, but a mark that tells a later reader where the proof of origin begins could be read as touching the proof of origin; security pass is the other reading.
- M1-g: round 79, item 187 says "Rebase as needed" and parallel work is normal; it does not say outright whether a waiting branch is rebased once at hand-over or after each merge (P1). Read as settled in the sense that either is allowed.
- M3-e: the principal's words on the long link are leans ("I think it gets broken", "Might be a case to post to the issue tracker"); round 79 lists them as decided. Issue 6 on werkstatt (one link with the draft) also fits W01-9.
- M4-a: W03-12 says the tag name for 0.6.1 is the principal's call; kept in a plan item. Checks at tagging (refuse a `-dev` version, compare trees) are a check in the release runbook, not in a guard; if read as a guard, security pass.
- M4-b: round 80 settles that the suites are a gate and that a typo or script fix does not need them. The order of version and QA (W03-3) and the remaining cost of a fix release (self-tests, review, debrief, version jump; W03-13) are not settled by those words.
- M5-d: W17-6 (container versions from the project's definition) belongs to the dev-container cluster L3 of Part 1; placed here with W08-17 as both ask what Claude Code and a pinned reference do.
- M7-f: W08-3 is about D2, which devvm issue 3 covers, but D2 is a guard in M6; if read that way, security pass.
- M8-e and X2-a: round 76, item 170 describes the agent's own account on the PC and the SSH agent as today's facts; I did not read it as a decision that the exception stays. Round 77, item 180 says only where sessions run.
- F1-a: round 78 says P15 is settled by round 77. The principal's words allow rebuilding history and dropping branches; they do not say what the watcher flags. I sent the watcher side to the security pass.
- F2-a: P7 is listed under "no guard touched", but showing a difference or the times of the principal's token rounds in a flag changes what a flag carries; I chose security pass. The principal's round 76, item 173 ("if I can log in as me, that's me") is about the principal's own access; I did not read it as settling "a VM, or you", which asks who used the bot's login.
- F3-e: round 76, item 173 mentions the recorded login at the home laptop going to the step back; I did not read it as settling the screen and recording questions.
- F4-b and V2-a: "which of two ways" is my reading; the finding texts propose a way but do not name the principal.
- X1-b: W07-14 and W10-27 are one-line sheet changes, but "whose merge" is the principal's call (round 76, item 171 is a fact about three maintainers in turn, not a decision); plan may hide a principal choice.
- X1-e: round 78 says W06-25 "fell with 183"; the words are "will probably be completely rewritten", which is a lean, so I did not mark it settled.
- X1-h: W07-9's first half ("what should the colleague see") is answered by round 79, item 190 ("recognizable as AI"); I grouped it with leans because the other three findings are leans.
- X1-d: W13-5 (the road of a branch changes at the move) is a fact more than a question; grouped with the fork choice.
- X2-a: W05-1 could be plan (name the machine in the sheets); I chose principal because the sheets would have to say whether the agent's login stays.
- X3-a and X3-b: "defer copy" and "recreate" settle the copy for now; the existing field-test runbook still uses a copy, which this does not resolve. W04-17 also asks whether the first trial uses the rehearsal's recording; not settled.
- V1-c: W11-8 is placed under the 30-day trial because it follows from the period; "act at the warning or on the last day" is a rule that could be a plan.
- P1-f: three findings with three different gaps, grouped because none can be answered before a provider is chosen (item 159 deferred).
- Cut-off or unclear texts in findings.md (cut at 600 characters, so the proposal or the end is missing): W03-8, W03-1, W03-13 (complete), W01-3, W08-17, W08-5, W08-15, W17-1, W08-4, W07-3, W08-1, W08-2, W08-6, W08-9, W08-3, W08-19, W09-14, W14-8, W14-9, W12-1, W13-1, W13-2, W04-6, W04-2, W17-11, W17-16, W17-13, W17-18, W01-5, W07-2, W17-17, W05-1. Items built on these may miss a recommendation or an end clause.
- The findings give "step" numbers of the walks; I did not use them.
