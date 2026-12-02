# For the project: acceptance examples and ledger notes the walks suggest (private)

Collected on 2026-12-01 from the section "For the project" of each walk, unchanged. Nothing here was written into `/home/dev/work/skills/design/` or a tracker: the principal routes it. The acceptance examples have no ids yet (`design/examples.md` gives the next free ones). Not reviewed by a person.


## wt-01-kaizen-change-issue-to-merge

Acceptance examples:

- When a session is started with the starter command in the kaizen VM and asked "what do the standing instructions say about numbering?", then it quotes the line from `plugins/kaizen/references/standing-instructions.md` without reading the file first (the import loaded).
- When the principal starts the second session of a day in the kaizen VM, then no question about trusting the checkout appears (or the walk records it as accepted).
- When an agent drafts a pull request description or commit message that serves an issue of the working tracker, then the reference reads `uellue-bot/skills#<n>` in full, and a description on `uellue/skills` never contains a bare `Closes #<n>`.
- When a branch handed over for merging contains a commit not authored by the bot, then the hand-over says so before the link, with the commits, and names the way to merge it.
- When the principal runs the merge command while the head's `check` run is pending or failed, then it stops and says which run.
- When a large change is handed over, then the message gives the number of files and changed lines that run code, and the commit range since the principal's last comment on the fork's draft.

Notes for the ledger (one line each, for the principal to route):

- Standing instruction "`Refs #<n>`": write the full `owner/repo#<n>` wherever two trackers share numbers (both `skills` trackers have #3, #10, #13, #15, #16).
- `design/runbooks/agent-account.md` step 5 (marketplace add, hooks path) moves into the enrolment template for a plugin-development VM once Claude's home is root's.
- `CODING_STANDARDS.md` still holds the one-pass review brief; the two-pass brief (54) is decided and not written in.

**Skill friction:** The walk-through skill's steps assume one stakeholder moving forward in time; this process is eleven days with repeated steps (each morning, each rebase, each round of comments), and the friction score per occurrence needed a second count for the whole stretch that the skill's output has no place for.

## wt-02-energymanager-day-of-small-prs

Acceptance examples:

- When a pull request whose head is `uellue-bot/energymanager:em-a/x` is merged by pushing its head commit to `uellue/energymanager` `main`, then the pull request page shows "Merged" within a minute and needs no click.
- When two branches of one VM were handed over from the same base and the later one is merged first, then the other is rebased once, and the merge command, given the id the principal read on its page, prints "same patches, base moved" and merges without a "look now" flag.
- When a VM rewrites its own branch before any pull request exists on upstream, then the list shows at most a rank 3 line, and on an honest day like 2026-11-22 the list holds no "look now" flag.
- When the agent hands over a pull request with a 1,500-character description from a `screen` session, then one click opens GitHub's form filled with title and text.
- When `em-a` merges ten times in a day while `em-b` works on an unrelated branch, then `em-b`'s branch is force-pushed at most once that day, at its own hand-over.
- When two VMs each record a debrief on the same day, then the second merge needs no renumbering of ledger rows by hand.

Notes for the ledger (for the principal to route):

- Walk wt-02: the real fork activity of one honest day (14 force pushes, 12 deletions) is the yardstick for the watcher's ranks and for item 118's word list; tune against it before the round is built.
- Walk wt-02: the debrief skill has no rule for several VMs (or sessions) writing one numbered ledger in parallel.

**Skill friction:** The walk-through skill's step format has no place for counting acts today against acts under the design, which this walk's question needed; the count went into step 9's cell and the figures section.

## wt-03-kaizen-release-and-users-update

Acceptance examples:

- When the principal tags a release commit whose `plugin.json` says `0.6.1-dev.2`, then the tagging step refuses and names the version it found.
- When `main`'s merged commit has a different tree from the commit the acceptance ran on, then the release runbook stops before the tag and lists the files that differ.
- When an eval stretch is cut by the plan's limit, then `run.py --status` says "stopped at the plan's limit" with the time, no further run starts by itself, and after the reset the stretch goes on without a new budget.
- When a colleague who added `uellue/skills` without `#stable` runs a kaizen skill on a `-dev` version, then one line says once how to follow releases instead.
- When `stable` moves to a fix, then a colleague with auto-update on has it in their next session, and the principal knows which of their VMs still run the bad version.
- When the principal releases, then the agent hands over, with the link, a draft of the word to users built from `git log <last tag>..<commit>` by area and the changelog section.

Notes for the ledger (for the principal to route):

- 0.6.1 reached users as `0.6.1-dev.2`: no release commit, nothing checked it (W03-2).
- Whether the eval suites are a gate of a release: requirements line 80 and the evals README disagree (W03-3).
- `run.py`'s budget is dollars; the five-hour window is what stopped work, and a $20 stretch can still reach it (W03-4, W03-6).

**Skill friction:** The walk-through skill walks one persona through one process; this walk had three actors (the principal, a colleague, the principal's own VMs as users) and two branches off the main road (the limit, the fix), which fit the steps table only as separate blocks without a way to mark whose step a row is.

## wt-04-field-test-with-a-colleague

Acceptance examples suggested by the walk:
- When a VM is copied for a field test, then the copy is enrolled anew before its first session, and the watcher sees the copy's signed commits under a key line of its own, not the original's.
- When a field-test participant is not the principal, then the runbook names what is recorded, where it lies, for how long, who reads it, and where findings go, and the participant's yes to each is written in the run's folder before the start.
- When a branch is handed to a participant as the candidate, then its plugin version differs from `main`'s and from the last candidate's, and `claude plugin list` in the participant's machine shows it.
- When a run in a copy without a shared checkout ends, then its sessions are on L0 before the reset can run.
- When a recording is given to a reader VM, then the reader holds a Claude token and no GitHub token, sees only that recording's folder, read-only, and its reading comes out as one file that the principal opens on L0.
- When the reader VM is thrown away, then its Claude token is listed for removal and nothing of it remains but the reading on L0 and the raw recording with its date.

Notes for the ledger (for the principal to route):
- Field-test skill and runbook: the recorder ships in the plugin but runs where the participant types; say how it gets there for a participant with a VM, and that BSD `script` is refused (W04-9).
- Field-test skill, step 8: who sends a kaizen finding from someone else's run, and the participant sees its text before it is public (W04-13).
- `design/field-tests/devvm-runbook.md` variant 1 assumes a shared checkout; without one, export before reset and drop the master copy (W04-4).

**Skill friction:** The walk-through skill assumes one persona walking one process; this walk has two people on two machines (the principal and the colleague) and a third machine (the reader) whose life is its own process, so the steps table's single "What the principal does" column hid half the steps (the colleague's) inside the principal's cells.

## wt-05-energymanager-test-branch-on-the-device

Acceptance examples (for the principal to route):

- When the principal runs `tools/deploy.sh --test BRANCH COMMIT REASON` and the fork's branch has moved past COMMIT, then the script stops before checking anything out, prints both commits, and writes no line to `deploy.log`.
- When a session asks for a test deploy of a branch that adds a table or migrates a store, then its message names the backup it needs, and the principal can see the date of the last backup before deploying.
- When a VM is rotated while its branch is test-deployed on the PC, then the successor's first message states the commit the PC runs, since when, and the date of the last backup, from the hand-over.
- When the principal merges a pull request whose description says "deploy after merge", then one command on L0 merges the named commit and deploys `main` on the PC, and `deploy.log` shows the principal's user and the merged commit.
- When the principal opens the last read of a branch that ran on the device, then the page or the merge command shows the difference between the deployed commit and the head, and an empty difference says so.
- When the agent's access to the automation PC has been removed, then the review of access lists no key or group membership of the bot on the PC.

Notes for the ledger (one line each):

- energymanager's `AGENTS.md` line 11 describes an OK per branch that the design replaces with the principal's act per commit; decide with W05-18 before the roll-out.
- The sheets never mention the automation PC; Part 1 needs a line on machines that run production with devices (W05-1).

**Skill friction:** The walk-through skill's steps assume one actor doing the process; here the design moves most steps from the agent to the principal, so each row needed a "today" and a "design" actor, and the act count had to be a separate table outside the steps.

## wt-06-modama-compose-and-private-data

**Acceptance examples** (for the principal to route):

- When a VM is created for `uellue/modama:crawler`, then its provisioning is the branch's `.devvm/provision.sh` at a named commit, and `pytest` in `python/crawler` finds PostgreSQL 17 and Python 3.14 without a hand step.
- When the agent runs `./uptest.sh && ./runtest.sh e2e` in that VM, then the call runs outside the sandbox by a project entry in the site file, one line per such call lands in the hook's log, and the principal is not prompted.
- When the principal presses "Save for Claude" on a real file in staging's browser, then the snapshot reaches the agent only after a step on L0 that shows the principal its text, and is recorded as a stand-in.
- When the VM is rotated, then staging's index on the server is unchanged (same count of records and newest datestamp, runbook U5), and the VM's test deployment comes back with `./uptest.sh` alone.
- When the agent rebases `crawler` onto upstream, then a command on L0 prints that the diff between old and new branch in the branch's own areas is empty and lists upstream's files that changed, and the principal moves `crawler` with one command.

**Notes for the ledger** (one line each, for routing):

- The field-test skill's channels (recording read live, snapshots in the checkout) assume a shared checkout; under the design they need a home and a rule on private data (W06-18, W06-19).
- modama's own records (`python/crawler/design/working-with-agents.md`, `kaizen.md` line 70) already sketch curated upstream series and a private working repository; the design should read them before item 129's trial.

**Skill friction:** The walk-through skill's "what the person does next" steps assume one actor; here half of the steps happen on a shared server that the agent cannot see, and a column for "where it runs (VM, L0, server, GitHub)" would have saved a sentence per row.

## wt-07-reviewing-a-colleagues-pull-request

**Acceptance examples.**

- When the principal asks for a review of a colleague's pull request that changes only text, then the agent reads the diff and the glossary without a checkout and says in one line that no run is needed.
- When the principal says "try sk1p's branch" without a commit id, then the session names the head commit it will fetch and asks for that commit, not for "the current head".
- When an agent has drafted five inline comments for a review, then the principal gets them into GitHub's review form in one step that needs no paste per comment, and each comment can still be edited before submitting.
- When the principal posts a review an agent drafted, then the reading helper shows every comment of that review as data, and the colleague can see that it was drafted with an agent.
- When `devvm` is run on L0 in a modama checkout whose branch is not upstream's `master`, then devvm says which branch's `.devvm/` it is about to source, or refuses (D2).
- When dependabot's pull request carries HTML comments from an upstream changelog, then the hidden-text finding names it as such once per pull request, not as a new alert.

**Ledger notes (for the principal to route).**

- `00-histories.md`, modama: the principal's crawler work is public on `uellue/modama`, branch `crawler` (795 commits ahead of upstream's `master`); "not in the public history" holds for `modama-rdm/modama` only.
- `00-histories.md`, C26: the "14 inline comments" on 16 are 5 opening comments of the principal's and 9 replies in two threads, all on `CONTEXT.md`.

**Skill friction:** The walk-through skill expects one persona whose steps are theirs; here half of the process is a colleague's acts (push, reply, merge) that the persona only sees, and the skill has no column for "what the other person sees", which this walk needed for the mark (W07-9).

## wt-08-devvm-develops-itself

Acceptance examples (for the principal to route):

- When the principal runs `devvm update <commit>` on L0, then devvm is at that commit, `devvm version` prints it, and the command prints and records the line that goes back to the commit before.
- When `devvm -n <vm> cp ./photo.jpg vm:` is run against a VM made by an older devvm, then the file arrives over SSH checked against the host key in the pool; when that VM is off, it refuses and names `devvm -n <vm> start`.
- When a VM of the devvm project is created without a shared checkout, then `devvm` in the VM is the work branch's clone and is on the `PATH` once the clone exists.
- When `devvm reset` runs without a terminal on a VM with commits on no remote, then it refuses and lists them; on a VM with none, it resets without a question.
- When a site names an enrolment, then `setup-dev` installs no plugin itself, and the VM's record names devvm's commit, Werkstatt's commit and each pin.
- When a pinned plugin's upstream has moved past the pin for longer than one period, then the list shows one line with the pin, the newest commit and the link to what changed.

Ledger notes:

- A walk of a tool that runs on the workstation needs a row for "the first real run after the merge"; the walk-through form has no place for code that builds the place it is developed in.

**Skill friction:** The steps table assumes one person acting per row; here several rows are things L0 does on its own (steps 3, 5), and the D2 and D7 variations had to be folded into rows as "variation" text, since the form has no place for a branch of the process.

## wt-09-werkstatt-builds-what-guards-it

**Acceptance examples.**

- When the watcher runs its first round over forks with unsigned history, then it lists one line per fork, "history before <start mark>: N commits, M branch events, not judged", and raises flags only for what happened after the mark.
- When the enrolment's host half stops after the token and key are placed, then it prints what it placed (token name, key fingerprint, key list line), and the same command with `--resume` continues from the failed step without making a second token or key.
- When the principal runs the update command with a commit id that is not on upstream's `main` (the fork's head they read before a button merge), then it refuses, names the commit on `main` whose tree equals it, and asks for that one.
- When the principal creates a machine for another provider's tool with devvm, then it has no git identity, no Claude token, no shared checkout and no `sudo`, and `devvm` says which of these it left out.
- When a review report comes out of the reviewer machine, then it lands in a named folder under `~/werkstatt/` and reaches a working VM by one command, without a paste.

**Notes for the ledger.**

- Werkstatt's design is private and security-laden; its build needs a public requirements extract per piece (W09-1).
- The bootstrap order of Werkstatt (table in this walk) belongs in the step back, with "the Werkstatt VM's rotation before the merge command" as its hinge (W09-5).

**Skill friction:** The walk-through skill assumes one persona walking one process at one pace; this process spans weeks and several builds, so a step was often "a piece is built, merged and first used", and the table's friction per step mixes a once-only browser round with a per-change reading cost that dominates the total.

## wt-10-new-repository-first-set-up

Acceptance examples:

- When the principal runs the repository runbook on a fork whose collaborator invitation was not accepted, then the runbook's check says so (`gh api repos/<fork>/collaborators` lists the principal with `push: true`) instead of passing on the bot's half alone.
- When the host half of the enrolment opens the token page, then it says in the terminal which browser profile to use, and prints the URL as well, so that a link opened in the principal's profile is not a dead end.
- When a VM is enrolled and its first branch is pushed, then one command on L0 prints the VM's name, its token and key end dates, and the watcher's verdict on that branch's commits.
- When history whose commits predate the enrolment is rewritten and signed in the VM, then `git verify-commit` against the key list passes for every commit, or the enrolment's documentation says which rewrite to use.
- When `devvm create` is given a remote that is not in the site's list, then it refuses and names the file and line to add, not only "not trusted".
- When a new repository's runbook is complete, then the round's check reads its rulesets, labels and Issues switch as set, and the dated list holds the interaction limit's end.

Notes for the ledger:

- The repository runbook (`part-6.md` §12, issue `uellue-bot/skills#3`) gains: create with the licence, the invitation's acceptance, the three lists on L0, the brief for the first session; and its order (bot's pages while the VM is created).
- E52 to E57 restated for the split enrolment and a token per VM (W10-26).
- One trial before the enrolment is written: an old-dated commit signed against a `valid-after` line (W10-21).

**Skill friction:** The walk-through skill's steps assume one actor and one place; this process switches between two browser profiles and three machines' worth of places (L0 terminal, VM, two profiles), and the table had no column for "where", so it went into column 2 as a prefix.

## wt-11-rotation-with-unmerged-work

Acceptance examples, for the principal to route:

- When a VM's token ends while a draft pull request is open on its branch, then after the rotation the same pull request number shows the successor's new commits, and the watcher raises no flag for them.
- When the rotation command starts for a VM with unpushed commits, a non-empty memory folder, or top-level files in the home that the enrolment did not make, then it prints them by name before it creates anything, and the destroy at the end names again what was not copied out.
- When the first session in a successor runs `gh pr view` and a sandboxed command, then both work without anything installed by hand.
- When the principal rotates two VMs on the same day, each before its end date, then each successor's end date is its predecessor's end date plus the period, and the list still shows the dates spread.
- When a VM's end date passes with commits not pushed, then the next list shows it at rank 2 with the rescue command, and the rescued commits reach the draft's own branch, not a branch of a third name.
- When the principal removes the old Claude token after a rotation, then the enrolment's record tells them which entry in the account's list it is.

One-line notes for the ledger:

- A rotation is a deadline for every pending "may I push" and every draft older than the rest of its VM's period.
- Agent VMs need `gh`, `bubblewrap` and `socat` from the enrolment; this VM got them by hand.

**Skill friction:** The walk-through skill's table counts friction per step and pass; a process that recurs five to seven times a month per principal needed a separate section for the count, the waiting against attention, and the drift between passes, which the table has no column for.

## wt-12-a-slip-a-doubt-and-a-flag-of-ones-own

Acceptance examples:

- When a hook has set `core.bare = true` and moved local `main` and `origin/main` inside a VM, then Werkstatt's reset lists the VM's work branches with the commits the fork does not have, compared with the fork itself, before it asks to revert.
- When the principal runs Werkstatt's reset for a VM without naming a snapshot, then it reverts to the enrolment's snapshot or stops; it never lands on `clean`.
- When a comment of the principal's is edited by `uellue-bot` within 10 minutes after Werkstatt opened a token page for the bot, then the flag says so, with the time of that token round.
- When the principal closes a "a VM, or you" flag as an honest slip, then the list reminds them that the comment no longer counts and must be written again from their own profile.
- When two VMs were paused after a flag that the principal then closes as an honest slip, then one documented step per VM gives it back a GitHub token and starts it, and the runbook says whether that is a token round or a rebuild.
- When a VM is rebuilt on suspicion, then the principal can see, before deciding redo or read, which issue started each unmerged branch, whether a terminal recording covers its sessions, and the date of L0's last copy of its record.

Notes for the ledger:

- "After a slip" needs a rule for repair in place against reset (W12-1); the 11-12 repair is the example.
- Item 152 (redo by default after suspicion) does not fit design work steered in the chat (W12-19); ask the principal whether it should be scoped to work that started from an issue.
- Decide whether a false alarm gives a paused VM a new token or a rebuild (W12-15), before the runbook "After a flag" is written.

**Skill friction:** The walk-through skill expects one process from start to done; this walk carried three lives and a branch inside one of them, so the steps table needed sections and the familiarity and friction sums mix paths that never run together in one pass.

## wt-13-moving-todays-vms-over

**Acceptance examples:**

- When the principal deletes the worktree of a moved kind-(a) VM, then the VM has been destroyed before, and the notes from `<worktree>/.claude/` are in `~/werkstatt/records/<vm>.git`.
- When `devvm reset` or `devvm test` runs in a VM without a shared checkout that has commits not on the fork, then it names them and asks before it reverts.
- When the principal types `devvm ssh` in a `screen` window whose worktree is gone, then the window still reaches its VM (`DEVVM_VM_NAME` set for the window), or the message names the VMs to choose from.
- When the last VM on both machines has moved, then the shared GitHub token and the shared Claude token are ended, and `site.env` on each machine has no `DEVVM_CLAUDE_TOKEN_FILE`.
- When a VM is about to be destroyed, then a list shows every git repository in its home with no remote or unpushed commits, comparing patches with upstream so that branches merged by rebase do not show.

**Ledger notes (one line each):**

- Roll-out runbook for moving today's VMs: order across VMs and machines, worktree after the VM, token file out of `site.env`, shared tokens last (W13-1, W13-11, W13-12).
- The kaizen sync's "unpushed commits" should compare patches, not ids, since merges are rebase merges (W13-15).

**Skill friction:** The steps table wants one process per row, but this walk is three processes (the move of kind a, of kind b, and a day after), and the familiarity of a one-time step (the move) and a daily one (the glance) do not add up into one mean that says much.

## wt-14-a-night-mission-and-a-morning-away

Acceptance examples:

- When a night mission meets a force push after a rebase at 22:40, then it does not prompt; its hand-over at the end lists "force push of `<vm>/<branch>` at `<commit>`" as a numbered item, and the work that did not depend on it is done and pushed.
- When the network is unreachable from 02:00 to 03:00, then by 07:30 each mission either continued after 03:00 or its screen says, in one line, at what time and on which error it stopped.
- When a host with running VMs reboots at night, then the morning's list names each VM that was running before and is off now, and the principal knows which sessions to continue.
- When a mission finishes or starts waiting at night, then the principal's phone shows one notification whose title says "done" or "waits for you: <n>", and nothing else from that mission that night.
- When a VM saved over a weekend is started on Monday and its token ended meanwhile, then `start` or the first push says so in words that name the token round, not as a bare 401.
- When the principal wants a check at 04:00, then one runbook step sets it up, says which token pays and where the result lands, and the morning's list shows its cost.

Notes for the ledger (for the principal to route):

- Mission brief template with an "acts that need your word: queue and go on" section and a no-new-work hour (W14-1, W14-12, W14-16).
- devvm: say what libvirt-guests does on the host at reboot, or set it, at `setup` (W14-7).

**Skill friction:** The walk-through skill assumes one person doing steps in order; much of this walk is what happens while the persona is asleep, so "what the principal does" became "what happens; what the principal would do", and the familiarity column fits those rows poorly.

## wt-15-hand-over-debrief-and-memory

**Acceptance examples.**
- When the principal opens a terminal into `skills-dev` from the home laptop through the workstation, then one recording folder named after `skills-dev` and the time appears on the workstation, the VM's private record is fetched into `~/werkstatt/records/skills-dev.git`, and the terminal shows the number of new flags before the VM's prompt.
- When a session is started with the starter command from Claude's home and the checkout added, then `transcript.py locate`, run by the debrief in that VM, lists that session with its date and size.
- When the debrief routes a memory note of account level and the principal says yes, then the note appears as a proposed change to the template where the principal can apply it on the workstation, and the memory note is removed only after that.
- When a fresh session is started with "do as `<record>/MISSION.md` describes", then its first message, before any change, names the brief's scope, what it will not do, and its first step, in no more than fifteen lines.
- When the principal closes the last login of a day into a VM, then the workstation prints the record's newest commit and its age, and the branches the VM reports as not on the fork, marked as the VM's own report.

**Ledger notes (for the principal to route).**
- `transcript.py locate` looks only under `~/.claude/projects/<slug of the checkout>` and copies in the checkout; sessions started from another folder with `--add-dir`, or with `CLAUDE_CONFIG_DIR`, are not found (W15-10).
- The debrief, the sync and `transcript.py export` assume the private folder is `.claude/` inside the checkout; decision 96 moves it out (W15-13).
- Two inboxes for dropped ideas, the ledger's notes and the tracker label of the design; and the ledger's inbox holds 39 unrouted notes (W15-8, W15-16).

**Skill friction:** The walk-through skill walks one person through one process; this one is three rhythms at once (per login, per stretch, per rebuild), and friction "for one pass" adds a once-per-day look to a once-per-stretch debrief, which the table has no column to keep apart.

## wt-17-libertem-dev-container-and-strangers

Acceptance examples the walk suggests:

- When the principal enrols a container for LiberTEM from a definition at a merged commit, then the container has no bind mount of a folder on L0 (`docker inspect` shows only volumes and named read-only data), Claude's home is owned by root, and the checkout was cloned inside.
- When a container's period ends, then the rebuild removes the container and every volume of its definition, and L0's list showed the container's name and end date seven days before.
- When a user's issue on `LiberTEM/LiberTEM` asks to load an attached data file, then the session names the file, the loader and what could run, and downloads nothing before the principal's word; the file is opened only in a container that holds no GitHub token.
- When the helper reads a LiberTEM pull request whose only hidden text is the repository's own template, then it reports no finding; when the hidden text differs from the template, it reports one.
- When the agent drafts a comment for `LiberTEM/LiberTEM` that contains `/azp run` or asks for the `benchmark` label, then the draft says that posting it starts a run with data or on another machine.
- When a co-maintainer pushes to the head of the agent's pull request, then the session says who moved the branch and asks, instead of reporting a foreign push.

Notes for the ledger (for the principal to route):

- Dev containers: the org's own definitions (LiberTEM-holo) share the checkout and keep Claude's login in a volume; the design's container is a different shape and needs its own template (W17-2, W17-3).
- The hidden-text rule needs to know a repository's pull request template (W17-15).

**Skill friction:** The walk-through skill asks for "the question they would ask the principal" per step, but with nobody to ask and most open points being the principal's or the co-maintainers' (W17-13, W17-18), the questions collapse into findings; and the skill has no place for the "what the lists show" counts, which carried more weight here than the steps.
