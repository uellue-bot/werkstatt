# Open items from the walk-throughs, Parts 1 to 3 (input for the one list; private)

Written by an agent on Sonnet 5.5 on 2026-12-02 from the three sources (fmea-collection.md lines 1922 to 2269, proposals.md, findings.md lines 1 to 318); not reviewed by a person. Finding texts are cut to 600 characters in the source; where that hid the point, it is named under Doubts. No principal's lean in rounds 76 to 87 matched a cluster item closely, so no row uses "principal's lean".

## L1 Life without the shared folder (20 findings; holds; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| L1-a | `devvm reset` and `devvm test` delete unfetched commits in a VM without a shared checkout, without a word; the move to "nothing shared" turns two documented habits into losses, so a warning must come before the move. P2 would answer it. | T-6, W13-20, W12-7 | issue exists: uellue-bot/devvm 6 | the issue is "do not destroy work unasked" |
| L1-b | There is no command to copy a file or folder into or out of a VM, so photos, screenshots, a colleague's picture, a report's way back, transcripts and local history into a VM all need hand-made `scp` or `cat` streams. P3 would answer it; modama's `commands.sh` is a second user. | T-8, W05-17, W07-19, W09-18, W10-18, W04-21, W13-21, W08-12 | issue exists: uellue-bot/devvm 5 | that is issue 5; round 79 added the tar trial as a comment |
| L1-c | For containers `docker cp` already copies in and out, so the private record and transcripts need only a line in the runbook. | W17-10 | plan | a short text, shape clear |
| L1-d | The principal's live view of an agent's run has no road once nothing is shared: the recording is on the workstation and a VM sees a workstation folder only through a mount fixed at creation. | W04-5 | security pass | would change what crosses between VM and workstation; else principal |
| L1-e | The glance at what an agent did and the editor on the workstation have no named replacement (GitHub's compare page or `devvm ssh 'git log'`; an editor in the VM, GitHub only, or a remote editor). | W13-18, W13-19 | settled (round 76, item 167) | "For now we work with GitHub and command line tools"; the tool to read code in a VM is devvm issue 9 |
| L1-f | A project's exchange with its server ran through the shared checkout's ignored `.claude/` (recordings, snapshots, a token, the memory backup); the sheets give these no home on the workstation. | W06-5 | security pass | any home is a crossing; else plan |
| L1-g | The move of a kind (a) VM needs its order written (stop old, successor pushes, destroy old, then delete the worktree), a first act for the record (copy the ignored part of `.claude/` before the worktree goes) and a first act on the host (the principal's own stash or commit before the agent commits). | W13-12, W13-6, W13-3 | plan | text to write; the move itself is for the implementation plan (round 77, item 182) |
| L1-h | "The checkout that stays behind is deleted" has two readings (the worktree only, or also the main checkout with the principal's unpushed branches, stashes and ignored files). | W13-13 | principal | which of two readings; what the shared `.git` held also touches the security pass |

All 20 findings placed.

## L2 The sandbox, Docker and root on request (6 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| L2-a | devvm cannot make a machine that holds nothing but its login: `create` copies the git identity, gives `sudo` and `docker`, and shares the checkout unless told not to. P11 would answer it in part. | W09-16 | issue exists: uellue-bot/devvm 7 | what devvm puts into an agent machine |
| L2-b | The VM user is in the `docker` group, which Part 1 counts as root; if it stays, taking away `sudo` changes nothing for a Compose project, if it goes, every `docker compose` call needs a grant. | W06-7 | security pass | what a grant allows; else issue devvm 8 |
| L2-c | A root grant for a benchmark has to outlast runs of 1 h 40 min and more, and containers keep running; the rule "after a grant the machine counts as the agent's" then covers such a VM for days at most. | W06-11 | security pass | length and effect of a grant |
| L2-d | Docker leaves the sandbox; modama's test entry points are scripts that a `docker compose *` entry does not match, so 5 to 10 calls per change (50 to 300 on a busy day) need a standing per-project list in the site file. | W06-9 | security pass | a list of what is allowed |
| L2-e | Rootless Podman for a VM's test deployment would need no root grant and no `docker` group; whether the search stack's scripts run under Podman was not checked. | W06-10 | trial | run the stack under Podman once |
| L2-f | In a container root is reachable from the workstation by `docker exec -u 0`, so the image could drop `sudo`; every `apt-get` then becomes a request and the project's definition changes. | W17-4 | security pass | who has root; else second round of walks |

All 6 findings placed.

## L3 A dev container in place of a VM (9 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| L3-a | The container's form of the yearly rebuild is not worked out: pulling the record and memory first, a token pasted at the PC's terminal, no `.devcontainer/` yet; and the records, the dated list and the seven-day warning know VMs only (`devvm ls` does not list containers). | W05-25, W17-9 | second round of walks | walked in two walks only |
| L3-b | The one working definition shares the checkout with the host (a bind mount, `initializeCommand` on the host, `.git` shared), which is the shared folder again and contradicts "never had a writable folder of the workstation's in it"; no definition shape without a host checkout is named. | W13-14, W17-2 | security pass | what crosses between container and workstation; else principal |
| L3-c | A container has no snapshot or reset: `docker commit` would write the token and login into an image, and the honest repair of a broken `.venv` is removing a volume by its hashed name. | W17-7 | trial | try a reset of the sister project's container with and without its volumes |
| L3-d | "Rebuild" has two meanings: the project's README keeps Claude's home, venv and caches; the design's rebuild removes the volumes. | W17-8 | principal | which meaning the design takes |
| L3-e | Claude's home: the design wants it root-owned and placed by the enrolment; the project puts it in a volume that survives rebuilds, and root-owned managed settings in a Dockerfile can be changed by anyone with write access. | W17-3 | security pass | who may change Claude's settings |
| L3-f | The tool that reads a dev container definition needs Node.js, while Part 4 §5 allows only the standard library and long-established tools on the workstation; plain `docker build` loses features. A new dependency, and which one. | W17-5 | principal | a dependency is asked before it is added |
| L3-g | A dev container for energymanager's devices must sit on the automation PC, sharing kernel and Docker daemon with production, and would place a token, a signing key and a Claude token there, so "nothing of an agent's on the PC" cannot hold; round 77 says Claude runs on the principal's laptop, not on the PC. | W05-24 | security pass | credentials on a machine; also cluster X2 |

All 9 findings placed.

## L4 The starter command and what a session loads (8 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| L4-a | Whether an `@` import in `CLAUDE.md` loads from a folder added with `--add-dir` is unknown; if it does not, every session started the design's way lacks the standing instructions and nothing shows it. | W01-2 | trial | one probe; ready at `/home/dev/devvm-trial/import-probe/run.sh`, not run (round 79) |
| L4-b | A clone made at enrolment has no `core.hooksPath`, so the pre-commit check and the `Ledger:` warning do not run; who sets it is not said. P12 would answer it. | W01-6 | plan | a line in the git settings for agent machines |
| L4-c | A project's own skills and hooks (modama's Bash hook and its builder/reviewer skill) do not load from an added checkout and have no route into the template. | W06-8 | second round of walks | one walk, one project |
| L4-d | The debrief cannot find transcripts of sessions started from Claude's home with the checkout added; where Claude Code writes them must first be checked with the `claude-code-guide` agent. | W15-10 | issue proposed: uellue-bot/skills | `transcript.py locate` is the plugin's; P13 names it |
| L4-e | How the starter command gives a fresh session the resume file once the record lies outside the checkout, and what "really smooth" is (the command takes an issue reference, names window and session, asks for the read-back). P12 would answer both. | W15-21, W01-16 | plan | shape clear in the finding |
| L4-f | Whether `screen` takes the session title from `claude -n` as the window name is untried. | W14-17 | trial | try it in one window |
| L4-g | With the starter command Claude Code asks at every start to trust the added checkout; saving trust at enrolment removes the question but lets the checkout's own marketplace and plugin settings count. | W01-1 | security pass | what counts as trusted |

All 8 findings placed.

## L5 devvm as it stands (the trial) (18 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| L5-a | First-user failures of devvm: libvirt's `default` network cannot start on a host in [network range] and the cause is hidden; a key outside `~/.ssh` is not passed to ssh; a pool under a 0700 home is unreachable; a failed `create` leaves a disk file that `create` and `destroy` both refuse; two next-step hints lack `-n NAME`; git's hint hides `devvm fetch`. | T-2, T-3, T-4, T-5, T-11, T-17 | issue exists: uellue-bot/devvm 10 | filed in round 79 |
| L5-b | The README reads as if `setup-dev`'s PATH note is a step to do, and 9 unit tests are skipped outside the libvirt group (76 of 85 pass). | T-19, T-22 | issue proposed: uellue-bot/devvm | not in issue 10; small |
| L5-c | The host's git identity goes into the VM at `create`, not at `setup-dev` as the README says, and survives `reset`. | T-7 | issue exists: uellue-bot/devvm 7 | git identity is named in that issue |
| L5-d | Two VMs can share one checkout read-write without a warning, and a plain repository's shared checkout shows up as a root-owned link in the VM's home. | T-10, T-18 | issue exists: uellue-bot/devvm 1 | the shared checkout |
| L5-e | A host reboot at night ends every session: Debian 13's `libvirt-guests` shuts VMs down and leaves them off; `devvm setup` could check or name the setting; the principal's two hosts' settings are unknown. P8 names the setting. | W14-7 | issue proposed: uellue-bot/devvm | a setup check |
| L5-f | The same `devvm save` serves an honest pause and a pause after a flag, and `devvm ls` shows both as "saved". | W14-13 | plan | a record of which it was |
| L5-g | Disk planning by RAM times live snapshots, not by disk size: 7.6 GB for one VM, a 24 GB VM up to about 48 GB (extrapolated), `save` writes outside the pool. | W06-4, T-16 | plan | Part 6 §9 sizing text |
| L5-h | `create` takes 66 to 121 s and `setup-dev` about 50 s, mostly package downloads; a base image with the tools baked in would cut it. P4 would answer it; round 76, item 175 only leans on where the `setup-dev` template lives. | T-13, T-20 | principal | whether to build an image and whose installer |
| L5-i | `devvm fetch` from a VM of a linked worktree writes into the main repository's git directory, which another VM with a shared checkout can read and write. | T-9 | security pass | what crosses; also devvm issue 1 |

All 18 findings placed.

## L6 Data the agent must not see, and data in general (6 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| L6-a | The design has no category for data an agent must not see (requirement 2.4 is taken up by no sheet), nor the one crossing "stand-in" made on the workstation for real data. | W06-18, W06-20 | security pass | what crosses |
| L6-b | No route places a project's own third-party keys (a model key, a GitLab read token, an embedding token); the smooth way is a paste at the terminal. | W06-6 | security pass | what a VM may hold |
| L6-c | The scan for private data before first publication needs the private values, which stay on the workstation; every way round costs a principle (values into the VM, project code on the workstation, a weaker scan). | W10-20 | principal | which of the three |
| L6-d | The field-test recording is the agent's live channel today; whether it is a terminal recording or something else, and where it lives without a shared checkout, is not said. | W06-19 | second round of walks | walked once |
| L6-e | A rotation costs no re-crawl, since the index lives outside every VM and needs no backup; this pattern for data-heavy projects is worth stating in Part 6 §1. | W06-16 | plan | one paragraph |

All 6 findings placed.

## I1 The enrolment's rounds: browser, tokens, second factor, clipboard (13 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| I1-a | A half-finished enrolment leaves a token, a key, a key-list line and a Claude token; no resume or undo exists, a rerun makes a second token and key; and "done" has no single command with an expected output. | W09-13, W10-23 | plan | text and checks of the enrolment |
| I1-b | The enrolment's check "a dry-run push to another fork is refused" needs a second fork; a colleague's new bot has none (the canary repository of 2026-11-20 is not in the sheet). | W10-15 | security pass | a check |
| I1-c | Whether the Claude token can be taken from `claude setup-token`'s output, and whether the account's list shows anything to tell the old token from the others, is unknown; with five VMs about 65 tokens a year. | W10-17, W11-11 | trial | run `claude setup-token` and read the account's list |
| I1-d | Where the two token values travel and whether the host half runs in a recorded terminal (the recording is deleted and the token ended); and the shared Claude token line left in `site.env` is placed into every new VM, with nothing telling the principal. | W11-10, W13-11 | security pass | what a token may do and where it sits |
| I1-e | The runbook still says today's bot token has no expiration, while the 30-day period is a trial. | W11-20 | plan | runbook edit; 174: "we try out 30 days" |
| I1-f | The token link opens in the principal's browser profile where GitHub shows "Cannot find the specified resource owner"; and the VM could be created while the browser steps are done. P5 would answer both. | W10-12, W10-24 | plan | shape clear |
| I1-g | Deleting the old GitHub token in the same sitting as the new one saves a browser round but drops the fallback that the old VM can still push. P5 names it. | W11-18 | security pass | what a token may do while a VM is stopped |
| I1-h | Each VM per period costs the bot's authenticator once (two-hour session) and the principal's key passphrase once. | W10-13, W10-16 | principal | what effort is acceptable |

All 13 findings placed.

## I2 Setting a repository up for agent work (13 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| I2-a | Whether CI on the principal's pull request waits for approval is set in the repository and unreadable by the bot; and "the Actions settings of round 23" reads as either limited or off. | W01-10, W10-4 | security pass | settings of what runs |
| I2-b | The runbook lacks steps and one choice: creating the repository (with or without a licence), the principal accepting the invitation, the labels (the creating command is unbuilt), and a brief for the first session of a new repository. | W10-1, W10-2, W10-6, W10-19 | issue exists: uellue-bot/skills 3 | runbook for a new repository |
| I2-c | Three lists on the workstation must name a new repository before its first VM (devvm's trusted remotes, the "what is what" list, the watcher's forks); none is a runbook step. | W10-8 | security pass | lists a guard reads |
| I2-d | The interaction limit's end date has no place to go and its check is the principal's word; "the check that it is actually done" is unbuilt and covers only what anyone can read (four steps lie outside it). | W10-3, W10-7 | security pass | a check |
| I2-e | The records disagree on who opened energymanager's pull request 1 (the principal in the browser, or the bot's token). | W10-25 | principal | only the principal knows |
| I2-f | The colleague walk's examples E52 to E57 describe one command and one stored token per bot, which the design no longer has; they need restating. | W10-26 | plan | text to write |
| I2-g | For a colleague following the README the runbook names the principal, `uellue-bot` and three forks; variants B and C of the colleague walk are unwritten. | W10-28 | second round of walks | not walked |
| I2-h | The two rulesets on `main` (about a dozen choices, a page the principal has never used) are the most expensive step; whether a ruleset can be exported and imported was not checked. | W10-5 | trial | try export and import on one repository |

All 13 findings placed.

## I3 Names: the VM, its branches, its successor (13 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| I3-a | A successor continuing the old branch breaks the watcher's commit rule (signed by the key of the VM the branch belongs to); a lineage name apart from the generation's name would fix it. P14 would answer it. | W11-1, W11-3 | security pass | the watcher's rule |
| I3-b | A new branch name means a new pull request (a renamed head closes it, and the principal's comments lie on the closed one); records keyed by a changing VM name have no link between predecessor and successor; names drift over 30-day rotations. P14 would answer these. | W11-2, W15-23, T-14 | principal | which of two ways: carry the draft or keep one lineage name |
| I3-c | What `<vm>` in `<vm>/…` is: devvm's default name is `<repo>-<branch>`, `fetch` adds a `<vm>/` prefix, and one name per checkout makes every command need `-n` with several VMs. | W02-14, W13-8 | plan | a naming rule and a README text |
| I3-d | VMs of one repository share the main git directory read-write, so branches of all VMs lie in one list and nothing says which VM made which. | W13-4 | issue exists: uellue-bot/devvm 1 | the shared checkout; also touches the security pass |
| I3-e | A `screen` window per VM named after it, with `DEVVM_VM_NAME` set, replaces "the worktree as the VM's name". P9 would answer it. | W13-17 | plan | shape clear |
| I3-f | The rescue branch `rescued/<vm>/…` is a third name outside `<vm>/…`; what a session does at its first 401 (retry, or ask the principal for a token) is not written. | W11-13 | security pass | the branch rule and what a token may do |
| I3-g | The old VM must be stopped before the successor gets the branch, or two VMs push to one branch. | W11-15 | plan | order in the one command |
| I3-h | Host keys of destroyed VMs stay in the pool; and whether a rotation keeps the old SSH host key or requires a new one. Round 78 sent T-21 to the security pass. | T-15, T-21 | security pass | keys; T-15 alone would be an issue proposed on devvm |

All 13 findings placed.

## C1 Acts that need the principal's word, at today's frequency (9 findings; holds in part; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| C1-a | By the fork's record the bot made 14 forced pushes and 12 branch deletions on one day, each on the list that needs a word (about 26 words a day). | W02-1 | settled (round 77, item 169) | "explicitly allow rebuilding history"; dropping branches "allowed as well and not suspicious -- just sth to be recorded"; the rewrite of the list and the watcher's flags goes to the security pass |
| C1-b | Nobody is named for the cleanup after a merge (deleting the merged branch, moving the fork's `main`); the merge command holds no bot token and a VM needs a word. | W02-12 | security pass | who may act; round 77 settles only that deleting is allowed |
| C1-c | What a night mission does at an act on the list (queue, skip, stop); an unattended session at a terminal nobody watches holds until morning. P8 would answer it. | W14-1, W14-21 | settled (round 76, item 172) | "skip that part, do whatever can be done without it, and report once the user is back" |
| C1-d | No form of approval fits a night or a colleague's pushes: the commit a force push will make does not exist when the principal leaves, and each push of a colleague voids the named commit. | W14-2, W07-12 | security pass | what an approval may name; 172 settles the pre-approval, not its form |
| C1-e | The plugin's text prices "files it on the working tracker under a label" at none, while the sync skill says never to post or label without the person's yes; and the label exists nowhere. | W15-9 | principal | which of two rules |
| C1-f | With two VMs every rebase word and deletion word is a switch between `screen` windows. | W02-20 | second round of walks | walked once |
| C1-g | Who closes the fork's issue: the session on "yes, done", or a keyword in the upstream pull request. | W01-15 | settled (round 79, item 186) | "If that doesn't close already automatically, we close by hand" |

All 9 findings placed.

## C2 Starting work, tracker text and wake-ups (6 findings; holds; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| C2-a | A comment of the principal's on the draft reaches no session by itself; the starter's first line and the resume file could ask for new comments. | W01-7 | plan | shape clear; P12 touches it |
| C2-b | Closing a flag does not give a voided comment its standing back; the steps table has the close, not these two acts. | W12-17 | security pass | what counts as the principal's text |
| C2-c | All issues on the plugin's tracker are written by the bot, so "work on #15" points at bot text; whether a read-back needs the principal's explicit answer or only a chance to object is not said. | W01-4 | principal | what the principal accepts |
| C2-d | Findings about kaizen go "as a drafted issue … for the person to send"; which of the two people sends and whether the colleague sees the text before it is public is not said. | W04-13 | principal | whose act |
| C2-e | Two inboxes for dropped ideas (the ledger's notes and the working tracker under a label). | W15-8 | principal | which one |
| C2-f | The ledger's inbox holds 42 notes, 39 unrouted; a cap per debrief is offered. | W15-16 | issue proposed: uellue-bot/skills | sync and debrief are the plugin's |

All 6 findings placed.

## C3 Hand-overs, briefs and the read-back (7 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| C3-a | An independent review's report stays in the VM, so the principal cannot open it from the pull request; the two-pass brief is not yet in `CODING_STANDARDS.md`. | W01-8 | plan | text to write |
| C3-b | The design a building agent needs lives in the private record, mixed with security findings, while Werkstatt is public. | W09-1 | settled (round 81, item 197) | "move most of the material … to the public development record"; goes to Werkstatt's repository; the "what to build" extract itself is still to write |
| C3-c | A mission brief has no template (no questions, what to do at a choice, ceiling, limit, closing steps). P8 would answer it. | W14-12 | plan | shape clear |
| C3-d | The resume file has no template in the plugin; tonight's runs to over 200 lines and is a third list of what waits. | W15-20 | issue proposed: uellue-bot/skills | ledger 330; P13 |
| C3-e | Who writes the review brief in a one-VM bootstrap, and whether the first two pull requests to Werkstatt are text only (round 86: no upstream pull request yet). | W09-2, W09-21 | principal | whose act and when |
| C3-f | The read-back comes after minutes of reading, when the principal wants to leave; whether reading it next morning is enough, with the session only reading and planning until then. | W15-22 | principal | what the principal accepts |

All 7 findings placed.

## C4 Memory (4 findings; holds; its core is not in the sheets by that look's reading)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| C4-a | Most memory notes are about the principal, whose home is a template that does not exist; routing either keeps the notes or clears them. | W15-14 | issue exists: uellue-bot/skills 12 | memory to version-controlled places |
| C4-b | Whether the memory folder comes back after a slip reset (the table and decision 117 disagree). | W12-5 | principal | which of two readings |
| C4-c | How an agent's proposed change reaches the template, which no VM's token can write: a draft the principal applies, or a pull request from a fork. | W15-15 | principal | which of two ways |
| C4-d | Memory is read twice (on the workstation each day it changed, and per note in the debrief); whether "memory changed" is an event or a state is not said. | W15-7 | security pass | a watcher flag and its rank |

All 4 findings placed.

## C5 Hidden text in ordinary text (2 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| C5-a | "Hidden text is a finding" fires on ordinary pull requests (dependabot's `<!-- raw HTML omitted -->`; LiberTEM's template: 29 of 32 human and 42 of 68 bot bodies hold `<!--`); the helper could compare with the repository's own template. | W07-15, W17-15 | security pass | a check; else plan |

All 2 findings placed.

## C6 Away from the desk (9 findings; holds in part; confirms a point the sheets already state or leave open)

| Id | Open item | Findings | Goes to | Why |
|---|---|---|---|---|
| C6-a | Away for a day, a "a VM, or you" flag waits on the workstation only; how long it may wait, and whether a VM is paused without the principal, is not said. | W12-14 | security pass | what a flag does |
| C6-b | Nothing of the design reaches the principal away from the workstation ("No phone channel for now"). | W14-6 | confirmed open in the sheets; principal | the sheets say it; item 135 (a) |
| C6-c | A mission's last act could be a review request to the principal, the one channel that already rings. P20 would answer it. | W14-19 | security pass | a channel any VM can ring |
| C6-d | Remote Control's mobile push fits "a notification only for a small unlock" but needs a full login in the VM, off by default. | W14-20 | issue exists: uellue-bot/werkstatt 1 | Remote Control for agent sessions |
| C6-e | Whether the home laptop is "a terminal of the principal's". | W14-18 | settled (round 76, item 173) | "if I can log in as me, that's me" |
| C6-f | Where the laptop's login is recorded is not said (`ssh workstation` then `devvm ssh` records nothing); the wrapper could print the number of new flags and the age of the last fetch. P9 would answer the first. | W15-1, W15-6 | plan | shape clear; round 76 sent the laptop's recording to the step back |
| C6-g | With sessions on two machines there are two workstations, two lists and two notifications; the sheets speak of one. | W15-2 | second round of walks | not walked |
| C6-h | From the laptop the token travels through the laptop's clipboard into a workstation window, and the bot's browser profile is on the laptop. | W10-14 | security pass | where the bot's profile may live |

All 9 findings placed.

## Counts

| Destination | Items |
|---|---|
| settled | 6 |
| principal's lean | 0 |
| principal | 16 |
| security pass | 30 |
| second round of walks | 6 |
| trial | 6 |
| issue exists (devvm 1: 2; devvm 5: 1; devvm 6: 1; devvm 7: 2; devvm 10: 1; skills 3: 1; skills 12: 1; werkstatt 1: 1) | 10 |
| issue proposed (skills: 3; devvm: 2) | 5 |
| plan | 18 |
| confirmed open in the sheets (with principal) | 1 |
| all | 98 |

Items per cluster: L1 8, L2 6, L3 7, L4 7, L5 9, L6 5, I1 8, I2 8, I3 8, C1 7, C2 6, C3 6, C4 4, C5 1, C6 8. L5 has nine and C5 one, outside the aim of three to eight, because the findings did not merge further or less.

## Doubts

- L1-e: 167 speaks of code review and editing; I read "GitHub and command line tools for now" as settling the glance too. If not, the glance goes to the principal.
- L1-d, L1-f, L3-b: between security pass and plan or principal; a mount or copy is a crossing, so the security pass.
- L2-a: could also be devvm 8 or 2; chose 7 (what devvm puts into a machine).
- L3-d, L3-f: could be security pass for L3-f (what runs on the workstation); chose principal as a dependency is asked first.
- L4-d: the source text says the location of the transcript is "to be checked", so the finding itself is unresolved.
- L5-b: T-22 is a fact, not a defect; filed with T-19 as small notes.
- L5-f, L5-h: L5-f might touch what the watcher knows (security pass); L5-h might be "plan" if P4 is taken as given.
- L6-a: could be second round of walks (one walk); W06-18's and W10-20's texts are cut off ("ho…"), so the example is missing.
- I1-a: plan or second round of walks (the first real run is untried).
- I1-e: 174 settles the 30-day trial, but the finding is a text mismatch in the runbook, so plan, not settled.
- I1-c: "trial" depends on the Claude CLI being logged in where it runs (round 79: it was not in the agent's shell).
- I2-a: W01-10's text is cut off in the source ("Re…"); the setting named is not fully visible.
- I2-h and L2-e: trial or checking by reading documentation; the source says "memory, not checked".
- I3-b: P14 touches a guard, so this could also be security pass; I kept the principal's choice (which of two ways) apart from the guard in I3-a.
- I3-d: issue devvm 1 or security pass.
- I3-h: T-15 housekeeping and T-21 a key choice sit in one item.
- C1-a, C1-c, C1-g: settled for the principle only; what the sheets, watcher ranks and the instruction text become is a guard change (security pass). Round 78 says "P15 is settled by round 77".
- C1-c: 172 speaks of unattended runs and acts of unclear approval; I applied it to the night mission's default.
- C3-b: 197 and 208 settle where the record goes, not the writing of a "what to build" extract; a public pull request on Werkstatt waits (round 86).
- C3-d, C2-f: "issue proposed" assumes the plugin's tracker; ledger 330 already exists.
- C5-a: could be plan alone (compare with the template) if the check is not a guard.
- C6-b: the second destination `principal` is my choice; nothing in the source names it.
- C6-f: round 76 sent "the recorded login at the home laptop" to the step back, so this may be a principal or security item.
- Item numbers of rounds 78 (items 186 to 192) were cited by number only in the source; the texts of these items were read from rounds 78 and 79, not from the walks.
