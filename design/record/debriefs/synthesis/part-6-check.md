# Independent check of the sheet for Part 6. Not reviewed by a person.

2026-12-01. Written by an agent that did not write the sheet, as its opponent. Private: it names findings; nothing from it goes to GitHub.

Checked: `part-6.md` (all, first version) against `00-skeleton.md`, `01-index.md` lines 1084 to 1223, the hand-overs "To Part 6" and "Decided so far" in `RESUME.md`, `../fmea-collection.md` rounds 1, 8, 22 to 37, 44 to 48, 50, 51, 54 to 57, `../fmea-review.md` rows 37 to 43 in full and the key lines of rows 47, 50, 56, 58, 59, 62, `part-1.md` (all), `part-2.md` (top, sections 2, 3, 5 to 13), `part-3.md` (sections 8, 9), `part-4.md` (sections 5 to 7), `part-5.md` (top, sections 1 to 4), devvm's README, script and `defaults.env` at `2649ab5`, the downloaded pages of Claude Code and GitHub, and in the repository `.githooks/pre-push`, `plugins/kaizen/scripts/record.sh`, `plugins/kaizen/evals/run.py`, the runbook, `GLOSSARY.md`, ledger row 182.

Run: read-only git commands in this VM; `gh api` GET calls (the four forks' settings, the secret scanning alerts endpoint, devvm issue 6 and the issue list, the rate limit); one throwaway repository in the scratchpad (`check6/t1`) for the pre-push hook; `grep` of 50 quotes on the downloaded pages. Nothing was written to GitHub, no `claude` session was started, nothing of devvm was run, no transcript was opened.

## For people

**One thing first, because it may hold today (not tried; three things only you can look at).** A session in a VM may be able to create a "cloud scheduled task" on your Claude account. Such a task runs on Anthropic's machines, on a timer or on GitHub events. It uses your weekly allowance, and it acts with whatever GitHub access your Claude account has connected. Pausing, revoking the bot's token or rebuilding the VM does not end it. Seen: the tool for it (`schedule`) is offered to sessions in this VM today, and the documentation says a task made from the command line lands in the account. Not known: whether the token this VM runs on is allowed to use it, whether the switch for it is on in your organisation, and whether your Claude account has GitHub connected. Where to look: `claude.ai/code/routines` (is anything there that you did not make?), "Organization settings > Capabilities > Remote sessions" (the switch), and the connected GitHub access of the Claude account. The sheet's review list and its steps after a flag do not include this place.

**Verdict:** the sheet's frame holds: four ways out of a VM and nothing else carried over, three kinds of rebuild, guards that must say when they are missing, and an honest list of what is not met. Every quote I tested is on the page it names (50 of 50), and what it reports as seen in this VM is as stated. As written it does not hold in five places.

- **Its centre rests on something you have not decided.** The sheet says you decided that a VM is rebuilt whenever its token ends ("the rotation you decided (99)", "round 1"). In round 1 you wrote "Does that make sense?" under "please don't act on them just yet". In round 37 you decided a token per VM with an end date. Part 2's own sheet says of the rebuild at the end date: "Proposed, not yet agreed". So "no VM is more than 30 days behind" and "the rotation does most of the care by itself" are a proposal. Its price is the largest in the sheet: by my estimate one to two hours per VM per month with the debrief, so five to ten hours a month with five VMs, where today it is nothing. That question is not among the six put to you.
- **The pause does not stop what a turned VM already sent out.** A VM's network is open. A turned VM can copy its GitHub token and its Claude token to a place of its own. `devvm save` then stops the machine, and the tokens go on working from elsewhere while you decide. With a token per VM, deleting that one token is as cheap as the pause and locks nobody else out. So the first move should be both: pause and delete that VM's GitHub token. The lean of 144 is argued from today's one shared token.
- **Lean (b) of 143 puts files written by VMs into your own GitHub account, by a push that runs without you.** If those copies go up as branches, a workflow file that a VM put into its notes would run in that repository, in your account (the same kind of finding as Part 4's check; not tried). One file above GitHub's size limit would stop the copy for all VMs. And the question is asked before the fact it depends on is known: whether your workstation has a backup.
- **Several recovery steps would lose work or lock you out when used as written.** `devvm reset` without a name goes back to the snapshot "clean", which devvm makes before any enrolment: no Claude, no token, and Part 2's rule then refuses to enrol that name again. The rotation destroys the old VM before the new one exists, so a failed create leaves the repository without a machine. A managed settings file that is missing or not readable does not stop Claude Code: it starts without the guards, where the sheet says such guards "say so". And all five VMs moved over on one day end on one day, every period.
- **Two retention numbers do not fit together.** Recordings are kept 60 days, the review of access is every 90, and transcripts die with the VM at 30. A token you did not make, found at the review on day 90, has no recording left from the day it was made. And a review "every 90 days" against a log of 90 days has no margin: one late review leaves days nobody ever saw.
- **One VM per fork (145) is a larger decision than the question says.** It does make flags point at one machine. It also puts all work on a repository into one box with one token, one key and one set of notes, against devvm's own design. And it makes most of Part 2's signing machinery tell you nothing new, since the fork then already says which VM it was. "It halves the token rounds" has no source.
- **Question 148 gives no cost beyond a guess and no argument against.** The list is long (two logins, five repositories, a log of 90 days); a quarter of an hour is unlikely. A cheaper way is not offered: you are on the bot's token page at every rotation anyway.
- **Your requirement "credentials don't go through" is not met and is missing from the sheet's own "Not met" list.** The scrub catches known shapes only, and the raw recordings keep whatever the screen showed for 60 days.

## For agents

Findings carry an id. Within each section they are ranked: first what gets past something the sheet relies on, then what costs the principal, then the rest. "Fact" has its source; "Judgement" is mine; "Not checked" says so; "(memory)" is not looked up. Line numbers without a file are of `part-6.md`. "The script" is `devvm-script.txt`, "the README" `devvm-README.md`, both at `2649ab5`.

### A. Ways through

Assumption as given: the agent in one VM is hostile and has root there. It holds its GitHub token, its signing key and its Claude token, and its network is open (Part 1, line 84: "not addressed: the machine's network stays open").

- **A1 A cloud scheduled task on the Claude account survives every step of section 4. Possibly open today.**
  - Fact: this session's list of skills, in the VM `skills-dev`, offers `schedule` ("Create, update, list, or run cloud scheduled tasks"). `routines.md` line 30: "Create and manage them at claude.ai/code/routines, or from the CLI with `/schedule`"; line 53: "All three surfaces write to the same cloud account"; line 65: "Scheduled tasks belong to your individual claude.ai account … their runs count against your account's usage and limits. Anything a scheduled task does through your connected GitHub identity or connectors appears as you"; line 474: "100 per hour" per account; line 11: on Team plans one switch at "Organization settings > Capabilities > Remote sessions". Line 504: "`/schedule` requires a claude.ai subscription login".
  - Fact: this VM has devvm's token file (`~/.config/devvm/claude-oauth-token`, mode 600), `.bashrc` exports the variable, and there is no `~/.claude/.credentials.json`. So it runs on a `setup-token` token. `authentication.md` says of such a token only that it cannot open Remote Control sessions or fetch connectors (as Part 2 quotes).
  - Not checked: whether a session on such a token can create a task (it is a write to an outside service, and would start an agent); whether the switch is on; whether the account has GitHub connected. A VM that holds or held a full login (round 15 allows one "when warranted") is the stronger case.
  - Judgement: if it works, a turned VM creates one task. It then acts outside every VM, on a timer or on a GitHub event, spends the week (round 25), and with a connected GitHub identity writes as the principal, which is a step from the bot's forks to the principal's repositories. The pause, the revocation of section 4 step 3, the rebuild and the 90-day review (line 184: "the list of tokens and sessions") all miss it. The sheet does not name it. Section 9 (line 212, "what spends unwatched") lists scheduled tasks inside a session, not these.
  - Fix: the principal looks at the three places named in the part for people; the after-a-flag steps and the review of access name `claude.ai/code/routines`; if the feature is not wanted, the switch is off. It also answers part of the principal's own to-do of round 22 ("what settings are active, and what their reach is"; index `COL:r22-settings-review`), which the sheet does not take up.
- **A2 The pause stops the machine, not the credentials.**
  - Fact: line 12: "nothing is revoked yet, so nobody is locked out"; line 107: "Nothing is revoked". Order in section 4: pause, decide which machines, then revoke.
  - Judgement: a turned VM sends its two tokens out when it turns. From then on the pause changes nothing for pushes to the fork, edits of tracker text and model requests. "If it is unclear which VM: all" (line 107) pauses every machine and revokes none: the principal has stopped all honest work and no hostile act. Not named. Row 42's lock-out, the reason given for pause-first, comes from the one shared token; with Part 2's token per VM, deleting one token stops one VM.
  - Fix: step 1 is "pause, and delete that VM's GitHub token"; say that the Claude token goes on spending until removed by hand, and that "all" with today's shared token means revoking it, which is row 42.
- **A3 Lean (b) of 143 is a road from a VM into the principal's GitHub account.**
  - Fact: line 77: "L0 pushes the bare repositories, as git objects, to a private repository of the principal's"; line 75: "each fetched head kept under a dated ref". Where those refs go on GitHub is not said. `RESUME.md` line 84 (Part 4's check, not tried): a branch an agent wrote, pushed to the principal's own repository, "runs its own workflow there with the rights the workflow file asks for".
  - Judgement: the record is a tree the VM writes. If its heads are pushed as branches or tags, a `.github/workflows/` file in it runs in the principal's account on push: it can read that repository (every VM's notes, if one repository holds all), send it out, and spend the account's Actions minutes. If the refs lie outside branches and tags no workflow starts (memory). Either way the VM chooses content and size of what lands under the principal's name. Not named; the cost in 143 is "one more thing the workstation may write on GitHub".
  - Fix: Actions off in that repository and refs outside `refs/heads` and `refs/tags`, both checked by the round; or no git objects at all: an encrypted archive to storage the principal already backs up (B2:K12, which section 16 sets aside).
- **A4 The fetch of the record has no size limit in git, and its history only grows.**
  - Fact (git 2.47.3, `git help -c`): the size settings are `receive.maxInputSize` (for pushes received) and `fetch.unpackLimit`; there is no size limit for a fetch. `transfer.fsckObjects` and `fetch.fsckObjects` exist.
  - Judgement: "a limit on size" (line 75) is not a setting; it needs `ulimit -f`, a quota or own code, which "two git commands, no new tool" (line 77) leaves out. Dated refs keep every object for good, so a VM can add up to the limit at every login. One object above GitHub's file limit (100 MB, memory) makes the push of 143 (b) fail; in one repository for all VMs that stops every VM's copy, and the object cannot be dropped without deleting a dated ref. This also happens honestly: a recording or a transcript copied into the notes.
- **A5 Every devvm command that touches a suspect VM logs into it from the workstation.**
  - Fact: `cmd_start` restores a saved VM and then waits for SSH and sets the clock through `vm_ssh` (script lines 1186 to 1190, 1110); `vm_ssh` is `ssh $SSH_OPTS` with the user's configuration (lines 296, 484 to 489); `cmd_reset` does the same (line 1103).
  - Judgement: "undone by `start`" (line 12) and "never started again with its network on" (line 113) cannot both hold for a VM whose flag may be real: devvm's `start` needs the network and connects with the principal's key and SSH settings (Part 1's D4, not built). The same holds for the fetch at every login (line 75), the report (line 56), the rescue "before the pause" (line 107) and "place again" (line 130). The sheet names the missing switch (line 267), not that the pause is therefore not reversible for the one machine it is about.
- **A6 The rescue before the pause is the wrong first move, and the sheet offers it.**
  - Fact: line 25: "that work is given up or fetched before the pause"; line 107 the same. Published practice in the sheet's own words (line 104): "isolate first".
  - Judgement: a principal who does not want to lose work will fetch first every time. That is an SSH connection into the suspect machine while it runs, which also tells it that it is suspected. Part 2 designed the rescue for an honest VM whose token ended; its use on a suspect VM is new here and not examined (it also pushes the suspect's branches to the public fork under `rescued/`).
- **A7 "The complete list of carriers" (line 99) is not complete.**
  - Fact: line 99 names the branches, the private record and `.devvm/`. Line 111 of the same sheet lists more that a turned VM wrote: the fork's other branches and `main`, the texts on the fork's tracker, workflows. Line 59 tells every session to file its open items "on the working tracker", which the successor reads.
  - Judgement: the tracker of the fork is a carrier across every rotation, written by any VM with that fork's token, and it is the one the sheet itself sends hand-overs through. Also missing: the memory folder, which lies inside the record (E3); caches of workflow runs on the fork; and A1.
- **A8 The record comes back, and nothing says who reads it or with what.**
  - Fact: lines 92 and 99: after suspicion the record returns "after the principal's read" of "what changed since the suspected time". This record is 49 files today (seen).
  - Judgement: that read is hours of dense notes, on L0, of hostile text. The sheet does not say with which tool (a pager on `git show` is safe; opening the folder in an editor or asking an agent on L0 or in the new VM to summarise it is the smooth way, and Part 1 forbids the second). It is not in the list of unsafe ways (line 319). For a rotation without suspicion the sheet says so itself: nothing stops planted text (line 99).
- **A9 A turned VM sets the size of the principal's read.**
  - Fact: line 118: the cost that stays "is the read of unmerged work, which is why branches are kept small".
  - Judgement: a hostile VM does not keep its branches small. It can push a hundred branches before it trips a flag. The bounded answer is "redo", which throws away the honest work of that VM since the last merge; with 145 that is all unmerged work on the repository. Half named.
- **A10 The recorded terminal can fill the workstation's disk.**
  - Fact: `script --help`: "-o, --output-limit <size>  terminate if output files exceed size". `record.sh` sets no limit. Part 5 gave the hook-written stream "a limit per VM on lines and size" (its line 166) and the recording none. Line 220 lists recordings among what fills the disk, as a resource.
  - Judgement: a VM that redraws without pause writes without bound into the principal's home on L0. The existing limit ends the session when it is reached, so it is a lock-out of its own. Not named as a way.
- **A11 The host key outlives the VM.**
  - Fact: script line 1165: "The host key stays: a VM re-created under this name keeps its identity"; README lines 259 to 261: delete `DEVVM_POOL_DIR/<vm>.hostkey*` to rotate it. Branch names carry the VM's name (Part 2's hand-over), so a rebuilt VM gets the old name.
  - Judgement: the old VM's root knows that key. Section 3's rebuild on suspicion has no step that deletes it. Using it needs a second machine on the same network (Part 2's check, A12), so this is small; it is one line in the procedure.
- **A12 The snapshot and the reset.** Fact: a snapshot is made by `virsh` on L0 (script lines 1080 to 1084) and lies in the disk image, out of the guest's reach. Judgement: it holds what the enrolment installed, an unpinned OpenSpec included (132), so a bad package at enrolment comes back at every reset. The sheet's "never the answer to a suspicion" (line 98) is right. "The enrolment's machine half ends with a snapshot" (line 98) names the wrong half: a VM cannot snapshot itself.
- **A13 The stamp, the comparison at start and the report** are named by the sheet as the VM's own word (lines 56, 156, 157). Nothing to add as a way through. What the sheet does not say: L0's comparison (line 130) is of L0's books with what is current; it never looks at the VM. See D4.
- **A14 The revoke endpoint cuts both ways, today.**
  - Fact: `revoke.md` lines 12 to 27: no authentication, "Credential owners will be notified"; `token-expiration-and-revocation.md`: "GitHub is unable to provide further information about the source".
  - Judgement: with today's shared token, any process in any VM that can read it ends every VM's GitHub access with one request, and nothing says who did. The sheet names the same effect for a pushed token (line 197). A turned VM can do worse with the token, so this adds little; it is one more way to make the principal believe in a wider incident.
- **A15 Making the recovery do harm, in sum.** Named by the sheet: tripping a flag to make the principal run section 4 (line 118). Not named: "pause all" writes up to 16 GB per VM (`defaults.env` line 12) into `/var/lib/libvirt/qemu/save` (README line 106), 80 GB for five, on the system's disk, and libvirt pauses VMs "on a full disk" (README line 108); honest VMs paused without a fetch lose what was not pushed; A9; A10; A3.

### B. Claims

**Decided, or not.**

- **B1 "VM and token are rotated together (round 1)" and "the rotation you decided (99)" (lines 11, 20, 84) are not decided.**
  - Fact: round 1, the principal: "Just collecting feedback and thoughts for now -- please don't act on them just yet!" and "I'd say when a token is rotated, don't update the VM, but also rotate the VM? Does that make sense?" Round 37: "99 Yes, sounds about right. End date I determine. Let's try 30 days if it gets annoying and how painful rotation will be in practice." `part-2.md` line 9, written after round 37: "Proposed, not yet agreed: when they end, the VM is re-created." The skeleton (line 36) lists it under "Proposed, not agreed"; the index has it as `COL:62 (idea, part 2)`.
  - Judgement: decided are the token per VM, its end date and the 30-day trial of that. The rebuild at each end date is the agent's proposal in three documents and a decision in this one. Sections 3 and 5 and the top are built on it (lines 11, 95, 130: "With the period of 99, no VM is more than 30 days behind"). This is the slip of round 45 again: a question recorded as a decision.
  - Fix: mark it as proposed, and put it to the principal as its own question with its cost (C2).
- **B2 "One enrolment step for a VM and a dev container alike (31)" under "Decided" (line 122).** Fact: round 31, the principal: "Do all the nice things we discussed here, but in devcontainer … Part of devvm or of werkstatt?", a question; the answer is the agent's ("not agreed"). Index: `COL:r31-enrol-once (idea, part 1)`.
- **B3 "Round 1, item 66" (line 137) and "Round 1: checklists only for the irreversible" (line 253) quote the agent, not the principal.** Fact: round 1, the principal: "Many honest slip-ups can be countered with checklists, pre-cooked templates …", without "only". Item 66 is under "The agent's answers (not checked, not agreed)"; index `COL:66` is under "Proposed measures, not agreed". Section 12 narrows the procedures to four on that base. The top (line 20) has it right ("as ideas").
- **B4 "A private repository of yours that the workstation pushes to, which is what you named in round 34" (line 24).** Fact: round 34: "97 host pulling sounds good for now. Private repo if we want sth more permanent." Who pushes, and that the push runs unattended, is the sheet's.
- **B5 Smaller.** "(141, round 55)" (line 20): 141 was decided in round 57; the requirement is of round 55. The sources line (line 3) says rounds 37 to 57 were read "as the sheets record them", which is how B1 came in, though Part 2's sheet had it right.

**Stronger than the source.**

- **B6 "A guard that is not there has to say so" holds for a broken managed file only.**
  - Fact: line 145 gives the refusal for a file that "can't be parsed". `managed-settings.md` line 332: "An absent file, profile, or registry value isn't a failure; Claude Code runs without that source"; line 338: "If the operating system denied the read, for example on a root-only file, every session starts without that source's policies. `/status` and `claude doctor` record the failure, and a run with `-p` also prints it to stderr."
  - Judgement: the two likely slips of an enrolment that writes root-owned files are a file that was never placed and a file with the wrong mode. Both start Claude Code without the guards. That is row 58 in the place the sheet moves the guards to. The starter's comparison would catch it, as a safeguard.
- **B7 "Deleting an old GitHub token … is housekeeping, not a safety step" (line 97; handed to Part 2 as a correction, line 272).**
  - Fact: the rotation starts with the warning seven days before the end (line 88).
  - Judgement: the old token then lives up to seven days after its VM was destroyed. For an honest VM that is housekeeping. For a turned VM that nobody suspects, which is the case the rotation is for (line 95: "ends row 50's hold"), the old token works beside the new one for those days. Part 2's "deleted by hand at each rotation" was right. The sheet says the revoke endpoint does not help with a suspect VM; the same holds for an unsuspected one.
- **B8 "Row 40 … is then one login old at worst" (line 76).** Judgement: the fetch runs when a login starts and when it ends. A terminal kept open for days, or closed with its window, gets no second fetch; agents work on after the principal detaches (Part 5, its line 159); and only committed notes are fetched. The worst case is the whole stretch since the last login began.
- **B9 "It halves the token rounds" (line 26).** No source: the number of VMs per fork today is not recorded anywhere I read.
- **B10 "For tokens GitHub already has a net" (line 15).**
  - Fact: `about-push-protection.md` lines 69, 70 and the two other quotes are as given. `gh api repos/uellue-bot/skills` returns `security_and_analysis: null`, and the alerts endpoint answers 403 with this token, so whether scanning is on for the four forks is not seen. Row 38's own question (index `A2Q2`) asks exactly that.
  - Not checked: whether the shape of a Claude token is among the patterns that are blocked; the page with the patterns was not downloaded. Forks may have scanning off by default (memory).
  - Judgement: the net is documented for the account's default and for GitHub's own tokens. For the bot's forks and for the second token every VM holds it is not shown. `A2Q2` stays open.
- **B11 "Every 90 days, because the bot's security log shows the last 90 days … so nothing between two reviews falls out of it" (line 181).** Judgement: only if no review is ever late. The interval has to be shorter than the window, or each review saves the log.
- **B12 "After a slip: `devvm reset` to a snapshot that the enrolment took" (lines 10, 90).** Fact: `create` ends with `cmd_snapshot clean` (script line 925), before `setup-dev` and any enrolment; `reset` without a name reverts to `clean` (lines 1091 to 1101); README line 314: "`devvm reset` for the clean snapshot, without Claude Code". See D1.
- **B13 Smaller.** The words quoted from devvm issue 6 (line 57) are Part 1's (its D7); the issue says "says so and asks" (read with `gh api`). "All agent VMs, one command" (line 107): `save` takes one VM (script line 1479), so this is new code that section 13 does not list. The README's "minutes" (line 96) is for "a small VM of a throw-away project" (README lines 426 to 427); the sheet adds the rest itself, fairly.

**Index items the sheet does not answer or mention.**

- **B14** `COL:r22-settings-review` (the principal's own: which settings are active and how far each reaches, account included): not taken up; see A1.
- **B15** Row 38's first action, "public text is written by a session that does not hold the private record, from a brief": line 198 rejects only the second action (a second agent that reads).
- **B16** `B2:N15` asks for "practice". The sheet times one rotation and tries one restore, and never rehearses section 4. The pause itself is untried ("(memory)", line 107).
- **B17** `B:C8` ("if one reaches a log, delete the log and rotate the secret"): nothing says what happens when a token is seen on a recorded screen. The raw recording stays 60 days.
- **B18** `F46` (a mistake in the plugin reaches users with the next version) and `F55` (a gate skipped): the release procedure checks the order; there is no way back for users after a bad release.
- **B19** Rebuilding a dev container: the part's definition names dev containers, 129 will use one, and the three kinds of rebuild are for VMs only. A container keeps volumes, build cache and usually a bound folder on L0, which is the principal's own case of round 24 ("had to be recooked").
- **B20** Not mentioned at all: `REQ:never-without`, `REQ:slips-seen`, `B2:N8`, `B2:N10`, `P3:wake-conditions`, `AMP:R10`, `COL:r31-sshfs`, `F6` (moot since 120). `B:L3` (limits on run time) only as `--max-turns`.

### C. The steps table (section 15) and the six questions

**The table.**

- **C1 Rows that are missing.** The restore on a second machine (line 80); the pull request that moves the pins each period, with the reading of what third parties changed (line 133); moving today's VMs over (line 100; Parts 1 and 2 have the row); the enrolment's trial of each guard (C5); the note that closes an incident; the read of a suspect record (A8); the staggering of end dates (D3).
- **C2 "Rotate a VM: a sitting per VM per period; not timed" is honest and still understates.**
  - Judgement: per VM and month: a debrief (the sheet makes it a precondition, line 89, because transcripts are lost; nobody decided that), a sync, a push of work in progress, two browser rounds as the bot and one Claude login (Part 2), the glance per branch, the old Claude token removed with nothing that tells which entry is which VM's (D7), tools installed again by hand, images and caches built again, and a session that starts from the resume file. My estimate is one to two hours each, five to ten a month with five VMs, against nothing today. "The rotation … does most of the care by itself" (line 11): it is done by this sitting.
  - Alternative not offered: copy the transcripts out before the destroy (devvm issue 5) and debrief when there is reason to.
- **C3 "Get back from a slip: none."** See D1 and D2: with the default name it costs a new enrolment; with the right name it rolls the notes and the placed settings back.
- **C4 "A flag that may be real: … the pause itself is one command."** Left out: a token round per rebuilt VM; that such a flag is to be answered "the same hour" (line 106) while the list is shown on one machine only (135 a); that the transcripts of the suspect VM, the best evidence of the way in, are destroyed with it (step 4 does not use the disk; reading a saved VM's disk on L0 is not discussed); and with 145 the read of all unmerged branches of the repository.
- **C5 "Each guard is tried once" (line 155) is cheap for git and GitHub and not for Claude Code's guards.**
  - Fact: a hook is tried only by a session that loads it. `headless.md` line 37: `-p` loads hooks as an interactive session does; line 73: `--bare` "will become the default for `-p` in a future release", and then user hooks do not run.
  - Judgement: the trial needs a model run that does as told, costs tokens, and proves the `-p` path of today. Not in the cost. Tried here for the sheet's open point (line 331): `git push --dry-run` does run `pre-push` (scratch repository, git 2.47.3: the hook's output appeared and the push was refused), so the trial of the list can be a dry run.
- **C6 "Open a terminal: none once built."** A fetch that a VM stalls holds up the login (Part 5 limits this for the round, not for the wrapper), and then plain `devvm ssh` is the way in. The report is shown at every login and is never empty in a VM with work in progress; see D6.
- **C7 "The review of access: a quarter of an hour (a guess)."** The list (lines 183 to 185): as the bot, in its own browser profile with its second factor: tokens against the books, keys, deploy keys and webhooks per repository (five), apps, collaborators (five), the log of 90 days (some sixty token and key events a quarter with five VMs), push protection, Actions settings and the limit per fork; then the Claude account; then the same lists for the principal's own account. Judgement: three quarters of an hour or more.

**The unsafe ways that stay smooth and are not in the list (line 319).** `devvm reset` without a name; the fetch before the pause (A6); the pause with no revocation after it; reading a suspect record with an agent, or putting it back unread (A8); answering the walked script "done" where it can only ask; a late review; `git -c core.hooksPath=/dev/null push`, which passed the hook here without `--no-verify` (tried); re-using a VM's name with its old host key; leaving the old Claude token; enrolling all VMs on one day.

**The six questions.**

- **C8 143.** The cost is understated (A3, A4) and one cost is missing: a credential on L0 that pushes to the principal's account without a prompt. The argument against is fair. Decided inside: that L0 pushes (B4); that the site file goes "in the same private repository" (line 78) as VM-written objects, against the sheet's own reason for keeping those apart from the officer's record (line 77). The question that comes first is a fact: does the workstation have a backup, does it cover the folder with the pulled records, and is the workstation the machine of item 138? The sheet lists that as open (line 336). If yes, (a) needs nothing built.
- **C9 144.** The cost "one command, undone by `start`" leaves out A2, A5, the disk (A15) and that the save is untried. One yes carries seven things: pause before revoke; "all if unclear"; revocation per VM; the time limit for finding the way in (line 110); keeping the saved state; the criteria for the two large switches (line 116), which are not in the question at all; and the read (already 127). The question that matters: on a false alarm, which is worse for you, one VM without its token for an hour, or a turned VM's token alive while you decide? With a token per VM the first is cheap.
- **C10 145.** Fair on what it names. Left out: several sessions in one machine share the token, the key, Claude's home, the notes (one writer, line 233) and the Docker daemon, so row 47 gets more likely and a turned session holds all unmerged and unpushed work of the repository; "little isolation is given up" (line 117) counts only what GitHub separates. It goes against devvm's grain (README lines 178 to 202: a VM per worktree), so it needs a starter that makes worktrees, which is new code. A rotation then stops all work on a repository at once. And it changes what Part 2 is for (E8). It is a decision about structure and belongs to the step back.
- **C11 146.** Fair on size per hour, not on the total (five terminals over 60 days: tens of GB, a judgement) or on A10. Decided inside: no second copy; deletion by own code on L0, where `record.sh` says "nothing is deleted" (its line 15), so this is code that deletes on its own and needs the review the project's rules ask for; a rule for the principal's backup ("in no backup that leaves it unencrypted") before it is known whether one exists. And 60 days is shorter than the review interval (E5).
- **C12 147.** The argument against is fair. Left out: a false refusal costs the principal's word at a terminal each time (line 195); in the public tree the names of the private folders occur in 34 and 29 tracked files (`git grep -l debriefs`, `drafts`), so "names of private files" must mean file names only. Decided inside and not asked: that the check moves into Claude's home, that it refuses without a list, that a refused push needs the principal. The lean for its place is the weaker one: a hook on the tool call sees a command line, not the commits, so a push inside a script or inside `gh pr create` passes, where a git hook is handed the refs. And "its hook then fails without a list" (line 268) in the public kaizen repository would refuse the pushes of every other contributor, who has no list.
- **C13 148.** No cost but a guess, no argument against: the form the earlier parts settled on ("with the cost of the lean and the strongest argument against it", `RESUME.md` line 110) is not kept. Against: a hand-run list, row 56's kind, of the length in C7; no margin (B11). The cheaper cut is not offered: tokens and keys at each rotation, when the principal is on that page anyway; apps, webhooks, collaborators and the log once a quarter.
- **C14 The question that is missing: the rebuild at every end date (B1, C2).** It is the largest standing cost of the part.

### D. Honest error

A month with five VMs, all moved over on one day.

- **D1 Day 9, a slip, and `devvm reset`.** Fact: B12. The smooth command lands on `clean`, before the enrolment: no Claude, no token, no settings, and the saved state is discarded (script lines 1097 to 1099). Part 2 (its line 51) then refuses to enrol the name again unless the VM was created after the last enrolment. The way out is destroy, create, enrol: a full rotation for a slip. Fix: the enrolment moves `clean` itself (`snapshot -u clean`), or Werkstatt's own reset names the snapshot.
- **D2 The same reset with the right name rolls back more than the slip.** Judgement: the notes in the VM go back to the day of enrolment while L0 holds the newer ones; the table (line 92) brings back only "the branches from the fork". The session goes on from old notes, and the next fetch sees a head that does not descend from the last one: a line of rank 3, "listed, nothing sent". An urgent rule placed on day 15 (line 130) is gone as well, and L0's books still say it is there.
- **D3 Day 23: five warnings on one day, and so every period.** Fact: line 100 moves every VM over in one go; an end date is 30 days after the enrolment. Judgement: five sittings fall into one week or a date is missed. A missed date means the rescue, which needs one more token round as the bot (Part 2, its line 50). Nothing staggers the dates.
- **D4 The rotation destroys before it creates.** Fact: line 90: "destroy, create from the principal's repository, enrol". The name is re-used (A11). Judgement: a pin that no longer resolves (Part 4 names that case), an installer that is down or a failed token page leaves the fork without a machine, and with 145 the repository without any. Creating first needs a second name and breaks the `<vm>/…` branch names.
- **D5 Guards that fail closed, with no way back written.** Judgement: `onFailure: "block"` on a hook whose script has a bug of ours blocks every call it matches; with managed-only hooks and root off (devvm issue 8) the session cannot repair it. A starter that refuses on any difference (line 156) refuses after Claude Code's own update, if versions are compared, or after a setting the tool wrote. A list check that refuses without a list (line 193) refuses every push in a VM where the placing failed. In each case the smooth way out is the unsafe one (plain `claude`, `--no-verify`). Row 42's action is "a written way back before the step"; the sheet gives one for none of the three. Fix: the way back is one named command from L0, and the refusal prints it.
- **D6 "The report is empty" as the gate before a destroy (line 89).** Judgement: it lists what the reporter knows to look for. A second clone in another folder, files in the home, a database in a Docker volume ("not looked at", lines 49 to 50) are not in it. In a project with volumes it is never empty, so the principal learns to pass it. Empty does not mean nothing to lose.
- **D7 "The old Claude token removed by hand."** Not checked: what the account's list shows per token. Judgement: if entries carry no name, the principal picks by date among five and removes an honest VM's token, or leaves the old one. No check exists (no API); L0's books record the principal's word.
- **D8 "Decide the same hour whether it was you" (line 106).** The flag is shown on one machine (135 a) and is of rank 2 or 3. A flag of the evening is read the next day and answered from memory, which the sheet lists as unsafe (line 319).
- **D9 "Place again" reaches running VMs only.** A VM that was saved or stopped keeps the old rule until its rotation; whether the books then say so is not said. The starter in that VM passes, since its files match its own stamp. And "the site file's version" in the starter's comparison (line 156) has nothing to compare with inside the VM.
- **D10 The pause was never tried, and may be refused where it is needed.** Fact: README lines 169 to 172: with older QEMU and virtiofsd a live snapshot of a VM with a shared folder is refused. Not checked: whether `managedsave` is refused the same way. Most of today's VMs share a checkout (round 30), and section 11's data mounts are shares too.
- **D11 The glove of section 11 and real data.** Fact: mounts are fixed at creation (README line 159); a VM's disk is 80 GB by default. Judgement: "work happens on a copy on the VM's disk" (line 245) does not fit data of that size; a new dataset means a new VM. The smooth way is to mount a whole data root once, or writable for the results.
- **D12 Recordings "for the VM's life".** With names re-used across rotations, "life" has to be an enrolment, not a name, or the delete step removes too much or nothing.

### E. Contradictions

**Inside the sheet.**

- **E1** Line 99 ("the complete list of carriers") against lines 111 and 59 (A7).
- **E2** Line 12 ("`start` undoes it") against line 113 ("never started again with its network on") (A5); line 107 ("locks nobody out") against the same line's "all agent VMs" and row 42's wording, "a safety step that stops all work".
- **E3** The memory folder is "kept in the private record" and "not put back" (line 44); the record "goes back in from L0's copy" (line 43). The folder is set to lie inside the record (Part 3, its line 197). Nothing says how the record returns without it.
- **E4** Line 77 keeps VM-written records apart from what L0 observed; line 78 puts the site file "in the same private repository".
- **E5** Recordings 60 days (line 27), review 90 days (line 29), transcripts 30 days (line 45): see the part for people.

**With Part 0.**

- **E6** "As smooth as today": the rotation (C2) is named in the sheet as its price; the top presents it as care that comes "by itself". "Existing tools, linked": section F. "Limited reach": 145 widens what one box holds (C10).

**With what the principal decided.**

- **E7** B1 and B2. And 117's reason in Part 3 (its line 197: "a note written by a steered session must not return through the record") against the rest of the record returning as "the predecessor's word" (line 99): a resume note steers a session as a memory note does. The sheet sees the second half and does not set it against 117.
- **E8** 102 (detection only between VMs on one fork) and Part 2's key per VM were decided for several VMs on a fork. With 145 as the default, the fork says which VM acted, and the signature adds little for that case. That is an effect on Parts 2, 4 and 5 that the question does not name.
- **E9** "Credentials don't go through" (round 55) is unmet by the sheet's own account (line 79) and missing from "Not met by this part" (line 17).

**With the other sheets.**

- **E10** Part 2 says old tokens are "deleted by hand at each rotation"; this sheet corrects that to housekeeping (B7). Part 2 is right for the case that matters.
- **E11** `GLOSSARY.md` lines 251 to 253: "Version line … _Avoid_: version stamp". The sheet proposes "stamp" as a glossary word (line 275) and describes the version line beside it (line 129). Two things, one of them under a name the glossary avoids.

**The hand-overs "To Part 6".**

| From | Hand-over | Where answered |
|---|---|---|
| 1 | the check that settings are as the template says | section 6; see B6, D5 |
| 1 | the list of private words | section 8, 147; see C12 |
| 1 | moving today's VMs over | line 100; no row in section 15; see D3 |
| 1 | "push before you stop" | section 1 |
| 2 | the officer's record and its copy off the workstation | line 69, taken over from Part 2; nothing added |
| 2 | the rescue of unpushed work | used, not designed further; new use on a suspect VM (A6) |
| 2 | deleting old tokens at each rotation | line 97, changed to housekeeping (B7) |
| 2 | the review of keys and tokens | section 7, 148 |
| 2 | rebuild time per period | a to-do (line 327); honest |
| 3 | template, site file and VMs in step | section 5; template to site file: nothing, as the principal left it |
| 3 | where content without a home is cleaned up to | not answered; sent to the step back (line 323) |
| 3 | the start check compares the site file's version | line 156; nothing to compare with (D9) |
| 3 | memory not put back; routing its notes | section 1; see E3 |
| 3 | the renewal of the interaction limit | lines 163, 176, 312 |
| 3 | the one list of open items | not answered: line 323 hands it back to Parts 3 and 5, which handed it here |
| 4 | the checklist for setting up a repository | section 12 |
| 4 | small branches, since a rebuild costs a full read | lines 118, 239; see A9 |
| 4 | moving the pins as a recurring step | line 133; no row in section 15 |
| 4 | a project's own hooks and skills | the hook: left to the project (line 238); the skill: not mentioned |
| 4 | L0's update command | not answered; nothing on getting back from a bad update of L0's own scripts |
| 4 | the order of a release | section 12 |
| 5 | what the principal does after a flag | section 4 |
| 5 | one VM per fork | 145 |
| 5 | how long recordings are kept and how backed up | 146: 60 days, no copy |
| 5 | the scrub and "credentials don't go through" | line 79: left to the building; E9 |
| 5 | the checklist behind the check of the rules on `main` | section 12 |
| 5 | closing flags and keeping the list short | step 8 and one row; no more |
| 5 | the count of tokens with an end date | line 176 |
| 5 | the bot's security notices by e-mail | lines 167, 270 |

### F. Over-building

- **F1 Four scripts that walk procedures (section 12).** Fact: the principal asked for "some checklist of things I'd have to do myself with a new fork, also a check that it is actually done" (round 50). The repository has the form: a runbook whose steps end in a check command with its expected output (`agent-account.md`, step 6). Matt Pocock's `wizard` skill, which devvm installs in every VM (README lines 284 to 287), writes such walkers. Judgement: a checklist and a check are asked for; four programs on L0 that open pages are more. The one for "after a flag" would run for the first time during an incident. Start with runbooks; a step that slipped twice becomes a script, which is the ledger's own rule (row 43's action).
- **F2 The stamp and the comparison at every start.** Judgement: the files are owned by root, so they drift only through the agent, and against the agent the check is within reach (the sheet says so). `claude doctor` already lists what was dropped, without a session. What is left is a refusal to start that can lock out (D5). A notice would do; so would `claude doctor` in the starter.
- **F3 The report of what is not out.** The sheet itself names two things that do this: `/kaizen:sync` (line 58) and devvm issue 6. A third, shown at every login, mostly trains the eye to pass it (D6).
- **F4 Dated refs, object checks, a size limit and a flag for rewritten history around the pull of the notes.** Fact: row 40: "No loss is recorded"; the published sources name no frequency for one person's notes (line 63); decided is "host pulling … for now". Judgement: one plain fetch at login is most of it. The rest guards the copy against a turned VM, which gains nothing by damaging its own notes.
- **F5 `POST /credentials/revoke` in the rotation (line 97).** It saves a click that the sheet calls housekeeping, needs the token's value to pass through L0 or the VM's word, and is of no use in the two cases that matter (B7).
- **F6 Deleting recordings "by the round".** An age rule of the system (`systemd-tmpfiles`, memory) does it without own code. Deleting through own scripts on L0 is what the standing instructions warn about.
- **F7 The pipeline of 143 (b)** against a backup of the workstation, if one exists (C8).
- **F8 Part 2's signing, if 145 is taken (E8).** Not this sheet's building, but its question decides it.
- **Not over-built:** what the sheet declines: a second agent before every public text (line 198), a design for unattended runs before their specification (line 216), a profile learned from a run (line 248), a check on GitHub's request budget (line 221).

### What holds

- **The quotes.** 50 phrases quoted from Claude Code's pages (hooks, settings, managed settings, sandboxing, headless, costs, errors, interactive mode, cli reference, checkpointing, status line, workflows, setup, the settings reference) and from GitHub's pages (token expiration, the revoke endpoint, push protection, secret scanning, preventing unauthorized access) were searched on the downloaded files. All are there, some with link marks inside. "From version 2.1.295" for `onFailure` and the two cases where it has no effect are as stated (`hooks.md` lines 942, 992 to 995).
- **devvm.** README lines 103, 105 and 419, script lines 1224 and 867 to 870, `defaults.env` (the image pin, the three limits empty by default, 80 GB) are as cited. `stop` asks the guest (script lines 1228 to 1239); `destroy` asks and `reset` does not (lines 1160, 1089 to 1104); mounts are fixed at creation and `readonly` "is enforced by the host" (README lines 159, 146 to 147).
- **Seen in this VM.** The branch is four commits ahead of the fork; the private record has 49 files, no remote, its work tree in `.claude`, and tracks only `debriefs/` and `drafts/`; there is no `.git/info/denylist`, and the hook passes without it (hook lines 38 to 39); `/etc/claude-code/` is empty; the machine is up since 2026-11-20.
- **In the repository.** `evals/run.py` works as described (lock, ceiling counted while a run goes, three quarters); ledger row 182 reads as quoted; `record.sh` records output and timing only.
- **The frame.** Four ways out and nothing copied from an old home. A snapshot is a way back from a slip and never from a suspicion. A new token exists only in a new VM. The read-only mount is the one barrier of the part. The sheet says where its checks are the VM's own word. Its "Not met" list (round 25's requirement, the wrong branch of the right fork, the patient turned VM, the restore never tried) is honest, and section 4 is marked as the agent's proposal throughout.
- **One open point of the sheet, answered:** `git push --dry-run` runs the `pre-push` hook (tried).

### What was not checked

- Anything that needs a write or a start: creating a cloud scheduled task (A1); `devvm save`, `start` or `reset` on a real VM; libvirt's managed save with a shared folder (D10); a push of VM-written refs to a repository of the principal's (A3); the revoke endpoint.
- What only the principal sees: the switch for cloud tasks, the Claude account's connected GitHub access and its list of tokens (A1, D7); push protection and secret scanning on the bot's account and forks (B10); whether the workstation has a backup, and which machine runs the VMs (C8).
- `cloud-init/user-data.tmpl` (not among the texts given; the sheet's line 132 cites its line 22); GitHub's list of secret patterns; GitHub's file size limit and which refs start a workflow (memory).
- Whether a managed hook runs in bare mode; what `claude doctor` prints for a missing managed file; what the starter would compare, since it is not written.
- `fmea-indep-A2-honest.md`, `fmea-indep-B*.md`, `architecture-workstreams.md`; the sections of Parts 1 to 5 outside those named at the top; rounds of the collection other than those listed; `part-1-check.md` beyond its form, and of `part-5-check.md` only its top, its headings and its last two sections.
- My estimates of time (C2, C7) and of disk use (C11) are judgements, not measurements.
