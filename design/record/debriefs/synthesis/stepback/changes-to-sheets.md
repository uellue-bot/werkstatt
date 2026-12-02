# What the answers and the walks change in the sheets

Written by the agent in the step back on 2026-12-02. Not reviewed by a person. The sheets themselves are not edited here.

## For people

- **About 90 places in the seven sheets and the skeleton say something that no longer holds** (93 rows below). In 46 of them a decision of yours overrides the text, 42 of these from rounds 76 to 88; 20 correct a fact; the rest are places where a sheet says "later", "for the building" or nothing, and the walks or your answers made the point due. Six further rows stand for about 60 hand-overs between the sheets that were written down and never worked in.
- **The largest single change** is to the acts on a branch: rebuilding history, a rebase and dropping unused branches are ordinary work and only recorded (169, 213). That touches Part 2's watcher, Part 3's list of acts, Part 4's merge section and Part 5's ranks. You confirmed in round 89 (217) that it holds also for a rebase that changes a patch while a pull request is open. That the change is limited to a VM's own branches is also my reading; your words name no limit.
- **The second** is where the design ends: energymanager moves into a VM (215), modama-rdm counts as yours (214), the agent's role upstream is set (190, 191), and LiberTEM stays the open case.
- **What a rewrite would cost:** all seven sheets rewritten and each checked again as before, about $70 to $100 and a day of your reading; only the marked places edited and one check over the difference, about $20 to $25; nothing rewritten, each sheet getting one line at its top that points to `whole.md` and to this file, under $1. My lean is the third: the sheets are the record of how each part was worked out, they are public as they are, and the plan starts from `whole.md`. Against it: a reader who opens a sheet first reads overtaken text. It was question **219** of the report. Your answer in round 89 gave an intent, not an instruction: a consolidated view to work from, the earlier texts kept as record. Done by that: each sheet says at its top that it is the record and points to `whole.md`; a consolidated text per part is my proposal for after the security pass.

## For agents

**How to read the tables.** "Kind": **D** a decision of the principal overrides the text (round and item under "Source"); **F** a fact was corrected; **O** the sheet leaves it out or puts it off, and it is now due or open (it is then also in `open-items.md`); **H** a hand-over from a later sheet that `RESUME.md` lists and the sheet never took in (counted, not restated). Line numbers are of the sheets as they stand in the private record on 2026-12-02. "Says now" is a paraphrase unless quoted.

### The skeleton (`00-skeleton.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 0.1 | Part 0 | principles without a statement of whom the guards are against | the two premises: guards are against outside influence that turns or tricks an agent or a person, not against a hostile agent; the principal's own access is not defended against for now | D | round 76, 170 and 173 |
| 0.2 | Parts 3, 5, 7, "Lives in" | the portfolio as a home | no portfolio in use; a "what is what" list in template and site file | D | round 46, 120; round 48, 123; confirmed round 88, 216 |
| 0.3 | Part 2, "Settled so far" | "Proposed, not agreed: a token and a signing key per VM … rotated together with the VM" | decided as trials: 99, 149, and 30 days | D | rounds 37, 59; round 76, 174 |
| 0.4 | first line; also the title of each sheet, "(sheet, private)" | "Private: it names security findings" | the record is public on the fork's branch | D | rounds 81, 86 |

### Part 1: Layers and boundaries (`part-1.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 1.1 | top, "Needed from you" | 97 and 98 are open | 97: the host pulls, for now; 98: the changes are issues 2 to 8 on `uellue-bot/devvm` | D | round 34; `RESUME.md`; round 88, 216 |
| 1.2 | top line 11; §2 row L1 ↔ L1; §5 row F6 | VMs share "the portfolio's text" | no portfolio in use; what VMs on a fork share is the fork, its tracker and, until tokens per VM exist, the token | D | round 46, 120 |
| 1.3 | §1, table of layers | L1 is a devvm VM or a dev container on the workstation | adds: the energymanager work, today on the principal's laptop in WSL outside any VM, moves into a VM (devvm on WSL to try, otherwise a dev container); shared GPU workstations and a staging server are named as not worked out | D, O | round 77, 180; round 88, 215; round 79, 192; clusters X2, M8 |
| 1.4 | §1 | nothing on copies | a copy of a VM is deferred "unless we identify that we need it"; the principal's lean is to re-create and keep track of what a VM needs | D for the deferral, O for the rest | round 76, 177 |
| 1.17 | §3, D2 | a VM is created from the principal's repository, never the bot's fork | unchanged for the principal's own projects; for a project like LiberTEM the principal's lean is a fork as `uellue-bot` directly, and what the trusted remote is then is open | O | round 76, 178; `contradictions.md` K17 |
| 1.5 | §2 row "L1 → L0, terminal"; §4 "no remote editor for now" | no replacement for opening an agent's files | code is read on GitHub and with command line tools for now; a tool that does not let the VM reach the host is sought | D | round 76, 167; `uellue-bot/devvm` 9 |
| 1.6 | §3 D7 | `reset` and `test` wipe a VM without asking (read from the script) | measured: both delete unfetched commits in an unshared VM without a word; the warning comes before any VM is unshared | F | trial T-6; `uellue-bot/devvm` 6 |
| 1.7 | §3 | ten changes as a list | none of D1 to D10 is met at `2649ab5`; seven further defects of a first use | F | `02-devvm-trial.md`; `uellue-bot/devvm` 10 |
| 1.8 | §3 D9; §4 "one enrolment step" | `setup-dev` pulls in what the site names and runs the enrolment | who owns what a VM gets is open: the principal leans to moving the `setup-dev` template to Werkstatt; two installers exist on paper | O | round 76, 175 (a lean); cluster M5 |
| 1.9 | §4 "a VM or a dev container alike" | one enrolment step for both | the container form, its way in, a snapshot and the record are not worked out; Part 6's top already says this line was the agent's | O | cluster L3; `part-6.md` line 22 |
| 1.10 | §4, the starter command | starts `claude` from Claude's home with the checkout added | the checkout's `CLAUDE.md`, imports and rules load only with `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1`; its hooks do not load; the project's own hooks and skills need a decided home; whether an `@` import loads is the principal's probe to run | F, O | `research-claude-code.md` B1; cluster L4; round 79 |
| 1.11 | §4, the sandbox | on by default, left on request | the sandbox needs `bubblewrap` and `socat` and runs commands unsandboxed without them unless `sandbox.failIfUnavailable` is set; "`docker` is incompatible with the sandbox"; projects on Docker leave it at every call | F, O | `research-claude-code.md` B6; cluster L2 |
| 1.12 | §6, "Rebuild" | "minutes plus enrolment" | measured once: 122 s unattended on a small nested VM, without the Claude login and without an enrolment | F | `02-devvm-trial.md` |
| 1.13 | §6, "Move today's VMs over" | each VM re-created after its work is pushed | a move in two stages is proposed (unshare first, enrol at the first rotation), after `reset` and `test` warn | O | P2; cluster V2 |
| 1.14 | §6, "Try a branch on host hardware" | "open; the hardest step to keep smooth" | tried in the crawler work in modama-rdm, which counts as the principal's own for now | D | round 50, 129; round 88, 214 |
| 1.15 | §7 | data only by folder and mode | no category for data an agent must not see, nor for a project's own secrets | O | cluster L6 |
| 1.16 | whole sheet | — | eight hand-overs from Parts 3, 5, 6 and 7 not taken in (the reader VM as a kind of machine; the starter compares before `claude` starts; `switchModelsOnFlag` in managed settings; and others) | H | `RESUME.md`, "To Part 1's sheet" (four places) |

### Part 2: Identity and credentials (`part-2.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 2.1 | top line 9 | "Proposed, not yet agreed: when they end, the VM is re-created" | decided as a trial, to be made "smooth and painless", else a longer period; 30 days tried; first timed when the first draft of the system is tested | D | round 59, 149; round 76, 174; round 79 |
| 2.2 | §2 | the rescue command for a missed date | adds the principal's lean: before a longer absence a check across all VMs for unfinished business; what happens across an end date while away stays open | O | round 77, 174 (a lean); W11-14 |
| 2.3 | §4, the watcher's rules for branches (line 79) | "every force push, deletion and non-fast-forward update is a flag" | rebuilding history, a rebase with its forced push and dropping unused branches are ordinary work; the watcher records them. The limit to a VM's own branches is the agent's reading (the words name none); which movements stay a flag (another VM's branch, the fork's `main`) is for the security pass | D | round 77, 169; round 88, 213 |
| 2.4 | §4, "a branch outside `<vm>/…` is a flag" | branch names start with the VM's name | how `*-draft` and `*-clean` and a successor VM fit that scheme is open; a renamed head branch closes its pull request | O | round 77; cluster I3; `research-github.md` A1; P14 |
| 2.5 | §4, the rules for commits and the merge command's stop on names | any author or committer but the bot's is flagged, and the merge stops | real branches carry the principal's own commits, the principal's display name with the bot's address, and commits of a VM enrolled by hand; either the rule or the habit changes: for the security pass | O | cluster M2; `review.md` corrections 2; P17 |
| 2.6 | §4, "The command", and §10 "Merge" | lean: the commit id is read from the principal's approving review | the id is pasted from the page of the principal's own pull request | D | round 50, 124 |
| 2.7 | §4 and §8 (line 169) | built here, tried, then reviewed with a second provider | adds: the merge command and the watcher are relied on before that review exists | D | round 76, 176 |
| 2.8 | §5 | detection only between VMs on a fork | adds: one VM per branch and parallel work on a fork are normal; the conditions are a structure that avoids conflicts and no two instances on one issue | D | round 59, 145; round 79, 187 |
| 2.9 | §8, table (line 163) | the machine half comes from "Werkstatt, at a tag" | at a commit the principal names while the code changes often, at a signed tag once it settles, as Part 4 §7 says | F | W09-23; `contradictions.md` K12 |
| 2.10 | §8, "To settle at the step back" | code of the officer in Werkstatt, its record in a private repository, against the architecture's "the officer is one repository" | decided as the sheet proposed: the code in Werkstatt for now, the record in a private repository of the principal's; the architecture's line changes | D | round 89, 218; `contradictions.md` K14 |
| 2.11 | §10, "Suspicion about a VM" | delete the token, end the key, destroy the VM | pause the VM and delete its token at once, no fetch; the old VM is stopped, not destroyed, until its successor is enrolled | D | round 59, 144; `RESUME.md`, "To Part 2's sheet" |
| 2.12 | sources line; §12 | the runbook's bot token as it is | today's token has no end date by the runbook; it gets one when tokens per VM come; examples E52 to E57 still describe one token per bot | F | W11-20, W10-26 |
| 2.13 | §10, "Enrol a VM" | one browser round per token | two browser profiles, the bot's second factor within a two-hour window, token values by clipboard, a half-finished enrolment | O | cluster I1; `research-github.md` A3; P5 |
| 2.14 | whole sheet | — | about twenty corrections handed over by Parts 3 to 7 not taken in (the rule "every edit"; the round on a system timer; the snapshot after enrolment; another provider's login as a credential per VM; and others) | H | `RESUME.md`, "To Part 2's sheet" (five places) |

### Part 3: Channels and authority (`part-3.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 3.1 | §2, the list (line 77) | "a force push or the deletion of a branch" needs the principal's word | both come off the list for a VM's own branches (the limit is the agent's reading): rebuilding history, a rebase and dropping unused branches are recorded, not asked, also while a pull request is open and when a patch changes (round 89, 217) | D | round 77, 169; round 88, 213 |
| 3.2 | §2, the list, "closing issues" | needs a word | `Closes` and `Refs` name the tracker in full; once a `Closes` line is merged, a bot closes what its permissions allow, with a comment that refers to the closing commit merged upstream | D | round 79, 186; round 89, 220; W01-15; `contradictions.md` K15 |
| 3.3 | §5, "Unattended runs" (line 145) | a run denies instead of prompting; what needs a word is queued and waits for a session at a terminal | a run is walked through dry and gets plausible acts approved in advance; at a new act the approval is read by its intent: reversible, reasonably safe and of a kind approved, then note it and go ahead; otherwise skip, do the rest, report | D | round 76, 172 |
| 3.4 | §5, "An approval holds for the thing named" | bound to the exact act | stays for attended work; for an unattended run the scope of an approval is read by its intent ("ok to install devvm" includes its dependencies) | D | round 76, 172 |
| 3.5 | §5, "Proof and log … not met at the terminal" | named as not met | not sought for now: "if I can log in as me, that's me"; a login from the home laptop over SSH is the principal | D | round 76, 173 |
| 3.6 | §7 | flags and reports reach the principal on the workstation | adds: an unattended run may ping the principal by a mention or an assignment | D | round 76, 172; P20 |
| 3.7 | §2, "Co-maintainers of other projects: a list per project, later"; §12 "other people as principals" | put off | the agent's role upstream is set: a helper and a bot, not a maintainer; its part of a review is recognisable as AI and later posted by `uellue-bot`; modama-rdm counts as the principal's own for now; for LiberTEM and other projects the rules per project are open | D, O | round 79, 190, 191; round 88, 214; cluster X1; P22 |
| 3.8 | §2, T: "What 'really smooth' needs … is not designed" | open | still open; a starter that takes an issue is the proposal | O | P12; cluster C2 |
| 3.9 | §8, memory | memory in the private record, not put back | most memory notes are about the principal, whose template does not exist; how a proposed change reaches the template is open | O | cluster C4 |
| 3.10 | §6, hand-overs | a line that names the file or issue | no template for the resume file or a mission brief; a review's report stays in the VM | O | cluster C3; P8, P13 |
| 3.11 | §9, changes per repository | — | adds: the standing instructions of the kaizen plugin write `Refs owner/repo#n` in full | D | round 79, 186 |
| 3.12 | §13, first bullet of "to check" | whether an import in the checkout's `CLAUDE.md` loads from an added folder | the probe is ready and is the principal's to run | F | round 79 |
| 3.13 | whole sheet | — | about fourteen hand-overs from Parts 4 to 7 not taken in (a shared branch as a standing approval; any VM can assign the principal; a reviewer's report enters through the reading helper; and others) | H | `RESUME.md`, "To Part 3's sheet" (four places) |

### Part 4: The flow of code (`part-4.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 4.1 | top line 12; §3 (line 127); §11 "A second branch waits" | after each merge every other open branch needs a rebase and a forced push, which needs a word and is a flag | a fast-forward needs only the branch being merged on top of `main`, so when a waiting branch is rebased is a choice (proposal P1: at its own hand-over; its cost is that conflicts show later); and the forced push after a rebase needs no word and is recorded | F, O, D | W02-4, P1; round 88, 213 |
| 4.2 | §3 | nothing on a branch after its pull request is open | append for minor fixes and extensions; withdraw, rebuild clean and resubmit for a major overhaul; the rebuilt series as a new `*-clean` branch beside the `*-draft` one (the principal's proposal with "maybe", taken up by the agent's reading) | D for 184, O for the branch names | round 77, 169; round 78, 184 |
| 4.3 | §3, item 130 | a rebase that changes no patch is accepted mechanically; one that changes a patch needs a word | the first stays, to try; a rebase as such is normal and recorded (213). That holds also for one that changes a patch on an open pull request (round 89, 217). What the merge command then does when the commit that was read is gone (a second read, or a read of the difference) is open | D, O | round 88, 213; W02-3; `contradictions.md` K1 and K2 |
| 4.4 | §3, item 124 | the last read is on the principal's own pull request | adds the principal's practice so far: best seen on GitHub when the pull request is created, where the length of the history shows, and possibly again before the merge | F | round 76, 168 (the round lists it under "Decided" and reads it as a fact about today) |
| 4.5 | §3 and §7 | the identity pieces are reviewed with a second provider | adds: the merge command and the watcher are relied on before that | D: the answer to the read-back says "we can do both" (the merge command and watcher, or the button), "just not a bot doing that before proper review and test"; this replaces the reading in rows 2.7 and 7.1 as well | round 76, 176; round 89, 224 |
| 4.6 | new section | nothing on the size of a change | smaller, self-contained steps after the Linux kernel's model, tried on the next larger change; the five rules of `research-kernel-process.md` are the proposal for that trial | D | round 76, 169; round 77, 181 |
| 4.7 | §4, QA (line 166) | QA runs on the release commit; the candidate is installed from its commit in a fresh VM | a candidate is tried and tested before the merge upstream, from the fork's branch; the eval suites are a gate when a skill's text or behaviour changes, not for documentation or a script with its own tests; the release notes say which | D | round 79, 189; round 80, 188; round 87, 196 |
| 4.8 | §4 | the order version, QA, tag, branch | with the button the commit ids change between QA and tag; four small checks are proposed | F, O | cluster M4; `review.md` correction 10; P10 |
| 4.9 | §1, the road out | a pull request on the principal's repository, head on the fork | adds a second road, as the principal's lean: a project like LiberTEM forked as `uellue-bot`, the pull request opened by the principal upstream from a link | O | round 76, 178 (a lean) |
| 4.10 | §2 | the review brief | adds for a colleague's pull request: the agent's part is recognisable as AI and quoted as such by the principal until the bot posts it itself | D | round 79, 190 |
| 4.11 | §5 | pins in Werkstatt; `setup-dev` installs the newest | two installers on paper; nothing says when a pin is behind; one base image is proposed | O | cluster M5; P4; round 76, 175 (a lean) |
| 4.12 | §5 and Part 1's D2 | the machine's definition only from a merged commit of the main branch | real projects define their machine on the branch being worked on: for the security pass | O | cluster M6; P18 |
| 4.13 | §7, "First use is the open point" | open | an order of twelve pieces exists as a proposal; no update of devvm or Werkstatt to a named commit exists today (`devvm update` is a plain pull) | O, F | `wt-09`; cluster M7; `review.md`, finding 9 |
| 4.14 | §8, last row and item 129 | the split is tried in the crawler work in modama-rdm | stands, also after the crawler's rewrite; modama-rdm counts as the principal's own for now | D | round 77, 183; round 88, 214 |
| 4.15 | §8 | "the agent inside a dev container" as the alternative in use | adds the case that exists: for energymanager the agent has its own account and key on the automation PC, steered from the laptop; it moves into a VM. A test there is production running a branch | D, O | round 76, 170; round 88, 215; cluster M8 |
| 4.16 | §12 | "Item 33 … stays open" | done: the branch is pushed | F | round 80 |
| 4.17 | §11, "Open the pull request" | the link is posted on the fork's draft | adds why: a long link breaks in `screen` | F | round 79; `uellue-bot/werkstatt` 6, 8 |
| 4.18 | §3, "no tie to CI" | — | the merge command does not look at CI; open | O | W01-11 |
| 4.19 | whole sheet | — | six hand-overs from Parts 5 and 6 not taken in (the order of the merge command's printout; the old VM destroyed last; and others) | H | `RESUME.md`, "To Part 4's sheet" (two places) |

### Part 5: Watch and record (`part-5.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 5.1 | §3, rank 2 (line 114) | "a branch moved by a forced push that changes a patch, or deleted by another VM's signature" is "look now" | a VM's forced push of its own branch is recorded, not flagged; a deletion by another VM's signature is not touched by 169 and stays as it is. Which rank the record has is for the security pass | D | round 77, 169; round 88, 213 |
| 5.2 | §3 | the watcher judges all history | a start mark and a state "not enrolled yet" are proposed, since the first round meets weeks of honest history | O | cluster F1; P6 |
| 5.3 | §4, item 141 | the record is the recording of the principal's terminal | the principal always works in `screen` inside the VM, also from the home laptop, so the record holds the attached minutes only; `screen` on the workstation with recorded windows is the proposal | F, O | cluster F3; P9; round 76, 173 |
| 5.4 | §5 and §10 "Recording or reading other people's sessions" | not covered | a recording the principal holds is the principal's to give to a reader VM; a copy of a VM is deferred, so a reader is a fresh machine | D | round 76, 177; P11 |
| 5.5 | §3, "(b) the phone as a bell"; top line 13 | any VM can ring the phone, so a push carries no content | stays; adds that an unattended run may ping by a mention or an assignment | D | round 76, 172 |
| 5.6 | §9, "A flag that is, or may be, real" | "it argues for one VM per fork and small branches"; rebuild all, read all | one VM per fork is not the default; after a flag: pause and delete the token at once, redo as the default | D | round 59, 144, 145; round 60, 152 |
| 5.7 | §9 against `part-6.md` §4 | a flag on a tracker makes every VM of the fork a suspect, with rebuilds | Part 6 prices a false alarm at one browser round; the two are not reconciled | O | W12-15; `contradictions.md` K16 |
| 5.8 | §2 | the round runs on the host on a system timer | on Debian 13 the host shuts VMs down at a reboot and leaves them off unless `libvirt-guests` is set otherwise | F | `research-vm-containers-git.md` C1 |
| 5.9 | whole sheet | — | seven hand-overs from Parts 6 and 7 not taken in (the recorded login fetches the private record; recordings need a size limit; no model line in a sheet; and others) | H | `RESUME.md`, "To Part 5's sheet" (two places) |

### Part 6: Recovery and care (`part-6.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 6.1 | §1, §3 | four ways out of a VM | adds: a copy of a VM is deferred; the principal's hope is that work is pushed often and a VM's needs are kept track of, "so we just recreate" | D for the deferral, O for the rest | round 76, 177; round 77, 174 (a proposal, not decided) |
| 6.2 | §3, the rotation's cost | one to two hours per VM per period (the check's estimate) | both estimates: the walk's 28 to 66 minutes of attention beside the check's one to two hours; machine time measured once at 122 s; the first rotation is timed when the first draft is tested | F, D | `review.md` correction 18; round 79 |
| 6.3 | §4 (line 148) and §17 (line 404) | `devvm save` with a shared folder: untried | tried in the trial on QEMU 10.0.13 and it works there; the workstation's QEMU may differ | F | `review.md` correction 13 |
| 6.4 | §4 (line 147) against §15 and Part 5 §9 | a false alarm costs one browser round | see 5.7 | O | W12-15 |
| 6.5 | §7 | the dated list | adds the principal's lean: a check across all VMs before a longer absence; an end date that passes while away is open | O | round 77, 174 (a lean) |
| 6.6 | §9 | unattended runs: not designed | the rule for an act without a clear approval is decided; automatic continue stops after three continuations and is not offered with `-p`; a network error ends a turn after ten retries | D, F | round 76, 172; `research-claude-code.md` B8 |
| 6.7 | §8 | private text in public places | most of the private record is public by decision; what stays private is named: addresses, network ranges, a key fingerprint, the findings about a third-party plugin, the drafts to the vendor | D | rounds 81, 83 |
| 6.8 | §12, the four runbooks | a release runbook | adds the eval gate and the candidate tried before the merge; the runbook for a repository lacks the invitation, the lists on the workstation and the labels | D, O | rounds 79, 80; cluster I2 |
| 6.9 | §16, "content without a clear home" | open, to the step back | the design record has a home: `design/record/` in Werkstatt's repository; the Werkstatt files of the skills repository move there, and what belongs to devvm to devvm, as part of the plan | D | rounds 81, 86, 87 |
| 6.10 | §16, "the one list of open items" | nobody's | `stepback/open-items.md` is that list as of today; who keeps it and where is for the plan | O | this step |
| 6.11 | §4, "one VM per fork (145)" | to decide at the step back | decided in round 59, as the top of the sheet says: several VMs on a fork are normal | D | round 59, 145; round 79, 187 |
| 6.12 | whole sheet | — | five hand-overs from Part 7 not taken in (144 and 148 extend to another provider's credentials; the guard trial checks that a hook ran; and others) | H | `RESUME.md`, "To Part 6's sheet" |

### Part 7: Tools and providers (`part-7.md`, `part-7-tools.md`)

| No. | Section | Says now | Has to say | Kind | Source |
|---|---|---|---|---|---|
| 7.1 | §4, "first jobs", 3 | the review "once before the first reliance" | the merge command and the watcher are relied on before a second provider's review; when that review comes is open with 159 | D | round 76, 176; W09-3 |
| 7.2 | top and `part-7-tools.md` | Gemini CLI, its successor not looked at | Google's current tool is Antigravity CLI: it prints a URL and takes back a code, and reads `AGENTS.md` (from documentation) | F | `research-other-tools.md` D2 |
| 7.3 | §4 | nothing found on signing in without a browser | Codex CLI documents four ways to sign in without a local browser and a read-only default sandbox; its ChatGPT sign-in also serves cloud tasks and connectors | F | `research-other-tools.md` D1 |
| 7.4 | §7 | no way chosen for unattended runs | unchanged and open; adds what ends a night early (see 6.6) | O | cluster V5 |
| 7.5 | whole sheet | — | the part was hardly walked: no walk met a flagged request under "ask each time" | O | `review.md`, finding 16 |

### What a rewrite would cost (estimates, at list price)

- **The sheets hold about 430,000 characters,** roughly 110,000 tokens. Writing them anew is about $5 of output and a few dollars of reading. The checks decide the cost: each sheet's check cost $8 to $10 on Fable (Part 7's is measured, the others are in `RESUME.md` as token counts), so seven checks are $55 to $70, and Part 6's ran into the account's five-hour limit.
- **Edits at the marked places only:** about 90 rows and about 60 hand-overs, the latter sentences already written in `RESUME.md`. About $10 to $15 of writing and one check over the difference at about $10. An estimate; the first count of places was too low (`check.md`, C3).
- **One line at each sheet's top:** seven edits and a new commit on the public branch.
- Not counted in any of the three: the principal's reading.
