# Independent review of the walk-throughs and their merged findings (private)

Written on 2026-12-01 by an agent that took no part in the walks, the trial or the merge, briefed as their opponent. Not reviewed by a person. Subject: `findings.md` (380 findings in 36 clusters), the sixteen walk files `wt-*.md`, `02-devvm-trial.md`, `00-cases.md` and `01-plan.md` in this folder, checked against the seven sheets (`../part-1.md` to `../part-7.md`, core and design sections only), devvm at `2649ab5`, this repository and GitHub (read-only). Security is not part of this review: the risk tables, the check reports, the `fmea-*` files and `design/workstreams-notes.md` were not read; where a point would loosen a guard it says "trade-off for the separate security pass" and stops.

Status of this file: complete.

## For people

**What I checked and how.** I read the merged findings in full, the brief, the plan, the cases, the trial, and the core sections of all seven sheets plus the design sections a verdict needed. I re-ran or re-read 32 facts myself (devvm's script, this repository, GitHub with `gh`) and had 13 quoted sentences of Claude Code's documentation checked by an agent that read the pages. Of these 45, 38 held as written and 7 were off in a detail (a count, a line number, a quote not found). I opened the walk files only where a verdict needed them. Verdicts for the 36 clusters: 15 hold, 20 hold in part, 1 is not checkable from here, none is an artefact as a whole.

**Ten that hold up and matter most**

- **1** `devvm reset` and `devvm test` delete unpushed work in an unshared VM without a word (L1, V2; script lines 1089 to 1104 and 1427, trial B). Unsharing is possible tomorrow, so this bites first.
- **2** Agents rebuild history before a pull request and delete merged branches as routine: 31 forced pushes and 33 deletions on one fork in six active days. As written, the list of acts that need a word catches both, and the watcher's "look now" rank catches the rewrites (C1, F1).
- **3** The merge command would refuse honest branches: all of the last 30 commits on energymanager's `main` carry the principal's display name with the bot's address, and `kaizen-0.6.2` holds three commits of the principal's own (M2).
- **4** A successor VM has no name to continue under. The sheets leave it "for the building"; as written, every commit of a successor on its predecessor's branch is a flag (I3).
- **5** Work in other people's repositories is put off by the design, yet modama is named as the first project for a trial. There a colleague wrote 43 of 54 pull requests and merges, and the principal's own branch is 795 commits ahead with no pull request (X1).
- **6** A test on the automation PC is production running a branch. The deploy script takes a branch name and learns the commit afterwards. The sheet itself calls this row unsolved (M8).
- **7** The terminal's recording misses every session in `screen` once detached, so every night. Transcripts go after 30 days or at a rebuild, and the debrief cannot find a session started from Claude's home (F3, L4).
- **8** The release: 0.6.1 went out as `0.6.1-dev.2`, there is no tag, and moving a user to `#stable` is remove, add, install and auto-update again; the documentation confirms it (M4).
- **9** Nothing can update devvm or Werkstatt on the workstation to a named commit: `devvm update` is a plain pull and the installer fails on a detached commit (M7).
- **10** A night mission ends earlier than expected: three automatic continuations at most, a network error ends the turn after ten retries, and Debian shuts VMs down when the host reboots. All three are in the documentation or in the files on this machine (V5, L5).

**Five that do not hold up, or are overstated**

- **11** "An ordinary day raises ten or more 'look now' flags, and the first round about ninety" (F1). The day is the busiest of six, the ten are an inferred count, and the ninety ignore the sheet's own ranks and grouping.
- **12** "About 26 words a day" (C1). It is the same peak day; the mean active day has about 11 such acts, and the cluster's example, a forced push after a rebase, is the case item 130 already lets pass.
- **13** "About 38 code pieces, not five" (P1). The five are Part 2's scripts only. The 38, the lines and the hours are one walker's estimates.
- **14** "The merge command about doubles the acts" (M1). One walker's count, on a day with a second VM that the walk added. Four walks rate the same merge at friction 1, 2, 3 and 4.
- **15** "The principal's acts landed under the other login three times in ten days" (F2). The three are pull requests opened or merged in the wrong place, not edited comments, which is what the flag is about (1 in 22). One of the three is inferred.

**What the walks missed**

- **16** Part 7 was hardly walked, which is why it has 8 findings. No walk met a flagged request under "ask each time" (item 157), though the sheet says work then "stalls while away", which is the night mission.
- **17** Never walked: the review of access, a day inside the sandbox with root off, the restore of the workstation's part, a hallway test of the plugin. The other provider's machine and the reader VM got six steps each on paper.
- **18** Nobody asked what gets better. The kinds of finding had no place for "fine" or "better than today", so 380 findings do not say how much of the design passed.
- **19** The trial settled a point the sheets mark untried (`devvm save` with a shared folder works here), and no walk joined the two.

**How far the whole can be trusted.** The facts about what exists today can be relied on: tools, files and histories were looked at, and what I re-checked held with small errors. The readings of the design are weaker. About four clusters in ten have a core the sheets already state or decided, so they confirm open points more than they find new ones, and six cluster statements claim more than their findings. Counts of acts, flags and hours are estimates from one busy day and a handful of pull requests; they give the order of size at best. The familiarity and friction figures cannot be compared between walks. Take the result as a list of gaps to route, with sources, and not as a measurement of what the design costs.

## Per cluster

How to read this. "Checked" means I ran the command or read the line myself tonight; the source follows. "Docs" means a `claude-code-guide` agent I started read the page on code.claude.com tonight and quoted it; I did not read those pages myself. "Not checked" means I took the walk's word. Sheet lines are of `../part-<n>.md`. No cluster is an artefact of the walk as a whole; single findings that are, are named under their cluster.

### Part 1

**L1 Life without the shared folder (20): holds.**
- Checked T-6: `cmd_reset` has no confirmation (devvm script lines 1089 to 1104) and `test` calls it unless `--no-reset` (line 1427). Trial B shows the lost commit. Holds.
- Checked W13-19 against the design: `part-1.md` line 76 says "no remote editor for now". The question is real; only the principal can answer it.
- Restates the design: the lost glance (`part-1.md` line 100, "gone: a glance into the folder"), the missing copy command (D6, line 63; steps table line 104), `reset` and `test` (D7, line 64). The cluster's second sentence is D7 in other words.
- New against the design: a project's exchange through ignored files (W06-5, not checked), kind (a) of the move (W13-6, W13-12, W13-13), local history into a VM (W10-18).
- Double counting: one gap, a picture across the boundary, is four findings (W04-21, W05-17, W07-19, W13-21). W13-20 is T-6 again.

**L2 The sandbox, Docker and root on request (6): holds in part.**
- Checked W06-7: `cloud-init/user-data.tmpl` line 17 puts the VM user in `sudo, docker, adm`. D10 (`part-1.md` line 68) speaks of `sudo` only. Holds.
- Docs, W06-9: "`docker` is incompatible with the sandbox" is on the sandboxing page. The sentence about scripts that call `docker` is there too, but about `excludedCommands`, not about permission rules in general. The count of calls per day is the walker's estimate.
- Restates the design: `part-1.md` line 74 already says "how often a normal day leaves the sandbox; if leaving becomes the habit, it covers little", and `part-4.md` line 260 that `srt` does not fit Compose.
- W09-16 belongs to P1 and is the same gap as W04-16 (F4) and T-7. W17-4 and W06-10 change a guard: trade-off for the separate security pass.

**L3 A dev container in place of a VM (9): holds in part.**
- Checked W17-2 and W17-3: `LiberTEM-holo`'s `.devcontainer/devcontainer.json` has `workspaceMount … type=bind` (line 16), a volume at `/home/vscode/.claude` (line 24) and `CLAUDE_CONFIG_DIR` (line 30). Holds for that file.
- Overstated: "the dev containers that exist" is one definition, in another project. LiberTEM and energymanager have none (the walks say so: W17-1, W05-25). W13-14's "mounts its workspace from the host by default" is marked memory.
- Misreads the design in one place: `part-1.md` line 72 has one enrolment step "for a VM or a dev container alike", so enrolment is named. What is not worked out is its container form, which the cluster then lists correctly.
- W05-24 is X2's finding (the PC is not L0) under another heading.

**L4 The starter command and what a session loads (8): holds in part.**
- Docs, W01-1: the first quote (Claude Code asks to trust an added folder) is on the permissions page. The second, that the answer is not saved, was not found on the pages read (permissions, CLI reference, memory). So "the trust question returns at every start" is not confirmed. To try.
- Checked W15-10: `plugins/kaizen/scripts/transcript.py` lines 4 to 8 look under the slug of the checkout. Docs: transcripts are stored under the working directory's slug. Holds.
- Restates the design: W06-8's hook that does not load is `part-1.md` line 52 (the probe of 2026-11-30). W01-2 is the sheet's own "to try" (`part-3.md` lines 182 and 265) with its consequence spelled out, which is worth having.
- Docs, W14-17: `-n` shows the name in `/resume` and the terminal title; the prompt bar is named only for `/rename`. The idea stands; the quote differs from the page.

**L5 devvm as it stands (18): holds.**
- Checked T-6 (above), T-1 (the fact holds; the line is wrong, see Corrections), W14-7 (`/usr/lib/libvirt/libvirt-guests.sh` lines 34 and 35: `ON_BOOT="ignore"`, `ON_SHUTDOWN="shutdown"`; devvm's comment near line 413, which expects libvirt-guests to save). Not checked: whether `/etc/default/libvirt-guests`, which exists here, changes them.
- Numbers: every time is from one small nested VM (4 CPUs, 4 GB; `choices.md` C4), four creates. "About two minutes" is a measurement of that machine, without the Claude login and without an enrolment that does not exist. On the workstation's 16 GB VMs, snapshot and save times will differ.
- Most of the 18 are defects of devvm for devvm's tracker, not findings about the design. They count towards Part 1's 67 all the same.

**L6 Data the agent must not see (6): holds in part.**
- Checked W06-18's source: `design/requirements-workstreams.md` line 175 has "not shown to the agent: a filtering or anonymisation stage, or the scenario recreated". The sheets I read have no such category. Holds.
- Not checked: W06-5, W06-6, W06-16, W06-20 (their sources are files on `uellue/modama`, branch `crawler`).
- W10-20 and W06-19 touch what a guard keeps where: trade-off for the separate security pass.

### Part 2

**I1 The enrolment's rounds (13): holds in part.**
- Docs, W10-17 and W11-10: `claude setup-token` "Prints the token to the terminal without saving it"; the CLI reference lists no option. So two clipboard trips per enrolment hold. W11-11: no option to name a token; whether the account lists tokens singly was not found.
- Checked W11-20: `design/runbooks/agent-account.md` line 38 says "expiration: none, on purpose". It is today's shared token and decision 99 is for tokens to come. A to-do for the runbook, not a contradiction in the design.
- Restates the design: `part-2.md` line 10 says "It costs more than today", and lines 196 and 197 list the same rounds. W10-12's wrong-profile page is the sheet's own guard (line 44).
- Numbers: "some 65 tokens a year" is arithmetic on an assumed 23-day rhythm. W10-13 (the second factor, a two-hour session) rests on a page the walker saved; not checked.

**I2 Setting a repository up (13): holds.**
- Checked W10-7: `gh api repos/uellue/energymanager/rulesets` and the same for `skills` return 0 rulesets. Checked W10-11: no `gh` in devvm's `guest/` or `cloud-init/`. Checked W10-25: pull request 1 of energymanager has author `uellue-bot` and the title "Initial development".
- Restates the design: the labels exist nowhere (`part-3.md` line 14); a checklist and a check were asked for by the principal (item 126, `part-4.md` line 29); runbooks whose steps end in a check (`part-6.md` line 18).
- Contradicts another text: W10-25 leaves open who opened pull request 1; W12-11 (F2) counts it as the principal's act; `00-cases.md` C13 says the bot opened it. See Corrections.

**I3 Names (13): holds in part.**
- Checked against the design: `part-6.md` line 134 already says the overlap "needs a second name while both exist, which touches the branch names `<vm>/…` of Part 4: for the building", and `part-4.md` line 268 has "a shared branch names both VMs". So the problem is known and left open. The walks add the concrete break (W11-1 against `part-2.md` line 76) and one alternative (W11-3). wt-11 does not weigh line 268's answer.
- Artefact of the walk: W02-14's `<vm>/<vm>/alerts` needs `devvm fetch`, which D3 takes away for agent machines (`part-1.md` line 60).
- Not checked: W11-2 (a renamed head branch closes its pull request). It carries the cluster; see the questions.
- T-14 and T-15 are measured.

### Part 3

**C1 Acts that need the principal's word (9): holds in part.**
- Checked W02-1: the activity API of `uellue-bot/energymanager` shows 14 forced pushes and 12 branch deletions on 2026-11-22, all by the bot. Holds for that day.
- Overstated: that day is the peak. Over the six days with pull requests the forced pushes were 14, 6, 4, 4, 3, 0 and the deletions 12, 2, 0, 0, 14, 5. So about 11 such acts on a mean active day, not 26.
- The statement's example is the wrong one. "Force pushes after a rebase" are what item 130 lets pass without a word (`part-4.md` line 129, to try). wt-02 says so itself (assumption As4); the merged text lost it. What 130 does not cover is history rebuilt by area before a pull request, and deletions.
- Item 118 was decided with "adjust … from experience in practical use, removing friction" (`part-3.md` line 28). The finding is that first adjustment, on paper.
- Checked W14-1 against `part-3.md` line 145: the queue is written for unattended runs only. Holds.

**C2 Starting work, tracker text and wake-ups (6): holds.**
- Checked W15-8 and W15-16: `design/kaizen.md` from line 284 has 42 notes, 3 of them routed.
- Restates the design: W01-7 is `part-3.md` line 240 ("a comment on an issue no session works on starts nothing") and decision 110. W12-17 is line 115 ("The principal says it again").
- Not checked: W01-4 (all 13 issues by the bot).

**C3 Hand-overs, briefs and the read-back (7): holds.**
- Checked: the design sheets lie only in this private record (W09-1); `../RESUME.md` is 52 kB (W15-20).
- Not checked: W01-8 (`CODING_STANDARDS.md` lines 12 to 16).
- W15-22 is for the principal.

**C4 Memory (4): holds.**
- Checked W15-14: the memory index of this VM has 8 notes. "5 are account level" is the walker's sorting; I would sort 5 or 6 so.
- Checked W15-7: both readings are in the sheets (`part-5.md` line 262, `part-3.md` line 251).

**C5 Hidden text in ordinary text (2): holds in part.**
- Restates the design. `part-5.md` line 44 (item 140) says comments from templates "are ordinary", and line 115 ranks hidden text outside the principal's own text as "listed", with nothing sent. The ranks are "tried and not settled".
- What the walks add: how often (W17-15, W07-15; counts not re-run), and that the session in the VM reports each one to the principal whatever the rank (`part-3.md` line 127). The second is the real cost and the statement does not say it.

**C6 Away from the desk (9): holds in part.**
- Restates a decision: 135 (a) was taken "for testing" knowing that it "reaches the principal only at that machine" (`part-5.md` lines 23 and 118).
- Docs, W14-20: Remote Control has "Push when actions required" and needs a full-scope login. Holds.
- W14-19 uses the channel that `part-5.md` line 13 says any VM can ring: trade-off for the separate security pass.
- Double counting: the home laptop and the second machine appear here six times (W10-14, W12-14, W14-6, W14-18, W15-1, W15-2) and again in X2's statement.

### Part 4

**M1 The merge (16): holds in part.**
- Checked W01-11's case: `uellue/skills` pull request 20 was created at 15:16:09 and merged at 15:17:28 on 2026-12-01. Not re-checked: that the `check` run ended 19 seconds later. The merge command's rules (`part-2.md` lines 85 to 90) name no check run. Holds.
- Checked W02-3 against the design: `part-4.md` line 123 (the id is pasted from the page) and line 129 (a rebased branch is compared with "the reviewed one", not tried) do leave open which id is given. Holds.
- Overstated: "about doubles the acts" is one walker's own count (5 against 9; W02-8). It includes a word for the branch deletion and comes from a day with a second VM on the fork that the walk added for cell B9. The histories show two open pull requests at once four times in 60 (`00-cases.md` line 13).
- Restates the design: the forced push after each merge is the sheet's own fourth point for people (`part-4.md` line 12) and its line 127.
- W02-4 is the most useful single finding here: line 127's "after each merge every other open branch needs a rebase" asks more than a fast-forward needs.
- W02-5 is open in the sheets too (`part-2.md` line 92 quotes the same sentence). A fork's head is the untried case.

**M2 Honest branches the merge command would refuse (6): holds.**
- Checked W02-11: the last 30 commits on `uellue/energymanager` `main` all carry the principal's display name with the bot's address (`gh api repos/uellue/energymanager/commits`).
- Checked W01-14: the principal's own commits are on `kaizen-0.6.2`. They are three, not two (Corrections).
- W09-5 follows from `part-2.md` line 87 as written.
- Not checked: W10-21 (dates after `git filter-branch`; marked memory by the walker).
- Every finding here would be met by loosening or scoping a refusal: trade-off for the separate security pass.

**M3 Small, record-only and stacked changes (9): holds.**
- Checked W02-18: energymanager's `AGENTS.md` line 15 still says the agent "puts the title and body on the clipboard".
- Restates the design in part: "a description too long for a link" is open in `part-4.md` line 296. The walks add the lengths (W02-7, W01-9; computed by them, not re-run).
- Not checked: W07-6 (`gh pr review` has no inline comments).
- W07-7 posts under the principal's login by a command: trade-off for the separate security pass.

**M4 The release as a second act (17): holds in part.**
- Checked W03-2: `git log -G'"version"'` on `plugin.json` shows `0.6.1-dev.2` (commit `b05c9ab`) as the last change and no `0.6.1`. `git tag` and `git ls-remote --tags` on `uellue/skills` show no tag.
- Docs, W03-8: both quotes are on the marketplace pages (one marketplace per name; removal uninstalls its plugins). This settles what `part-4.md` line 158 left as "not tried".
- Docs, W04-11: a marketplace `ref` may be "the full lowercase SHA of a commit", from version 2.1.324. So a commit can be given. The question is answered.
- The first sentence of the statement needs a condition. "Does not survive a rebase merge" is true of the button. The merge the design chose is the fast-forward (105), which keeps the ids (`part-4.md` line 136). W03-1 says "the button, still today's way"; the statement dropped it.
- W03-13's "$12 of evals" is 0.6.0's measure applied forward: an estimate. W03-14 undoes a ruleset: trade-off for the separate security pass.

**M5 What a machine gets (14): holds.**
- Checked W10-11 and W11-4: `grep` finds no `gh` in devvm's `guest/` or `cloud-init/`.
- T-12 is measured (trial E, row D9).
- Restates the design in part: `part-4.md` line 17 ("every new VM installs whatever is current of five things"), and `part-6.md` line 119 (tools a project needs go into its `.devvm/`). W11-5 shows what that route costs.
- Not checked: W08-5 (devvm's spec), W11-4's sandbox packages (memory).

**M6 The machine's definition from a trusted remote (11): holds.**
- Checked against the design: D2 reads "a commit on its main branch" (`part-1.md` line 59). The trial's row D2 confirms where `.devvm/` is sourced today.
- Not checked: W06-3 (the `crawler` branch's `.devvm/` against `master`'s), W10-9 (energymanager has none).
- D2 is a guard. Every way round it here is a trade-off for the separate security pass.

**M7 Code that runs on the workstation (16): holds.**
- Checked W08-6: `devvm update` is `git pull --ff-only` (script line 175). Checked T-1: `install.sh` pulls the same way (its line 25).
- Restates the design: W09-15 is `part-4.md` line 245 ("First use is the open point"). W09-23's tag against commit is resolved in `part-4.md` line 243; only `part-2.md`'s table (line 163) still says "at a tag".
- Double counting: W08-10 and W04-20 (V3) are the same habit, `-y` typed without reading.

**M8 A real device, real data, a shared server (23): holds in part.**
- Checked W05-8: energymanager's `tools/deploy.sh` fetches `refs/heads/$ref` (line 72) and reads the commit afterwards (line 75).
- Restates the design: `part-4.md` line 259 calls this row "the hardest to keep smooth and … not solved here", line 18 lists it under "Not met", and item 129 defers it to a trial in modama. The cluster shows how far from solved, with real cases.
- Overstated number: "about 7 acts a week become about 215" (W05-4) is a sum of four estimates (wt-05 line 71, marked "estimate"). The merged text gives it without that word.
- W05-7 rests on "appear to" (where energymanager's sessions run). Not checked: W05-9 (`compose.yaml`).
- This is the largest cluster of Part 4, and 19 of its 23 findings are one walk's (wt-05).

### Part 5

**F1 Flags on an honest day (11): holds in part.**
- What holds: history rebuilt by area is a forced push that changes patches, so rank 2 as written (`part-5.md` line 114). The round has no start mark and no state "not enrolled yet". Branch names today carry no VM prefix (seen in the activity list).
- "An ordinary day" is wrong. The day counted, 2026-11-22, is the busiest of six (see C1). W02-2 calls its 10 to 12 an "inferred count".
- "About ninety" (W09-9) does not follow from the sheet. Checked: 31 forced pushes and 34 deletions since 2026-11-22 on the four forks I read. But a forced push "whose earlier side L0 never fetched" is rank 3, "listed" (`part-5.md` line 115), which is every past one at a first round. No rank is stated for a VM deleting its own merged branch (W02-12 says so). The list groups by fork and rule (line 125). The 19 unsigned commits are one branch.
- W12-24 adds up other walks' counts "from the findings so far". It is a sum of estimates, not a new one.

**F2 "A VM, or you?" (7): holds in part.**
- Checked W12-15: `part-6.md` line 147 prices a false alarm at "one browser round", and line 386 lists "a new token into the old VM" among the unsafe ways. The contradiction is in the sheets. Holds.
- The statement's last sentence claims more than its finding. The three cases (W12-11) are a pull request opened under the bot's login, twice, and a merge inside the fork. The flag "a VM, or you" is about edits of a text on a tracker (`part-5.md` line 105). For those W12-11 has 1 in 22.
- One of the three is inferred (energymanager pull request 1; see I2).
- Restates the design: "from memory" is the sheet's own word (`part-5.md` line 259). W12-16's 17 acts and 45 minutes are marked "my estimate".

**F3 The recording, the transcripts and the debrief (13): holds.**
- Checked W15-10 (see L4). Docs, W15-11: transcripts are deleted after 30 days by default; "without showing a message" was not found on the page read.
- Restates a decision in part: item 141 gave up "sessions that run without your terminal" by name (`part-5.md` line 32). The walks add that for this principal it is the main case: `screen` always, and the night.
- Double counting: transcripts that die with the VM are four findings (W04-4, W11-7, W12-4, W15-11); `screen` and the recording are two (W15-4, W14-15).
- W09-24 is a question about a credential of the watcher and belongs to Part 2 and to the separate security pass.

**F4 The reader VM's first trial (7): not checkable from here.**
- All seven are from the last six steps of wt-04, on paper. The walk planned for it, wt-16, was not run (`choices.md` C16). No reader VM exists and I did not read `part-5.md` section 5.
- W04-16 rests on T-7 and T-12, which are measured.
- W04-19's reused reader token changes a guard: trade-off for the separate security pass.

### Part 6

**V1 The rotation (12): holds in part.**
- "About two minutes" is trial C: one run, 122 s, a 4 GB nested VM, no Claude login, no enrolment.
- "Half an hour to an hour per VM" is wt-11's own estimate (28 to 66 minutes, wt-11 line 112). wt-11 says the check's one to two hours "is of the right size". The statement reads as if the walk had halved it.
- Checked W13-15: `git cherry upstream/main ci-attention` marks both commits `-`. Holds: a list by commit id misreports branches merged by rebase.
- Artefact of the night: the example of "state nobody planned" in W11-6 and W13-16 is `~/devvm-trial`, which the trial made a few hours earlier. `~/sem-agent` is the real one. The finding holds on that.
- Restates the design: transcripts copied out before the destroy (`part-6.md` line 131), spread dates (line 133).

**V2 Moving today's VMs over (3): holds.**
- W13-2's first stage uses `DEVVM_SHARE_WORKSPACE=0` per VM, which trial B ran. Its warning about order follows from T-6 (checked).
- Small and well founded. No number in it.

**V3 A slip: repair or reset (4): holds in part.**
- Not checked: the anchor C05 itself. W12-2's git behaviour with `core.bare = true` is marked memory.
- Restates the design in part: the trap of a plain `reset` is in `part-6.md` line 136.
- W12-1 (nothing decides between repair and reset) holds against the three texts it cites.

**V4 A doubt that stays (5): holds in part.**
- W12-18 is half out of date. `devvm save` on a VM with a shared folder ran in the trial the same night (part A: 5.1 s, `start` 5.2 s, QEMU 10.0.13). `part-6.md` line 148 still marks it untried; nobody joined the two.
- Restates the design: that redoing needs the start of the work on record outside the VM is `part-6.md` line 149. The walk adds that for K01 no such record exists.
- W12-21's two to four hours is "my estimate".

**V5 Limits, the night, the network (13): holds.**
- Docs: W14-3 ("retries transient failures up to 10 times"), W14-4 ("After three automatic continuations, automatic continue stops"; a reset more than 24 hours away) and W14-10 (bare mode "does not read `CLAUDE_CODE_OAUTH_TOKEN`") are on the pages as quoted.
- Docs, W14-5: the pages do not say whether automatic continue works on a `setup-token` token. Only a trial can.
- Restates the design: unattended runs are "not designed" (`part-6.md` line 384); the seat's allowance is under "Not met" (line 19).
- W14-7 is filed under L5 and belongs here.

### Part 7

**P1 The size of Werkstatt and the second provider's review (8): holds in part.**
- "Not five" misreads the sheet. `part-2.md` line 170 counts Part 2's own scripts ("They are the 'identity pieces' of round 26"). `part-5.md` line 269 adds four to them and `part-7.md` line 115 lists fourteen pieces. The line that the total does put in doubt is `part-4.md` line 244 ("the scripts are few and short").
- The 38, the 2,000 to 5,500 lines and the 4 to 18 hours are one walker's count and estimates. I could not rebuild 38 from the table at wt-09 line 29.
- Checked W09-3: "per change" (`part-5.md` line 269), "once before the first reliance, and at each release" (`part-7.md` line 115), no releases until it settles (`part-4.md` line 243). Three ways. Holds.
- Checked W09-18: `part-7.md` line 110 sends a file "through Part 3's reading helper", which reads tracker text (`part-3.md` line 121). Holds.
- Part 7 has 8 findings because it was hardly walked; see "Across the walks".

### Across the parts

**X1 Other people's repositories (31): holds in part.**
- Checked: `sk1p` wrote 43 of 54 pull requests in `modama-rdm/modama`; `uellue:crawler` is 795 ahead and 36 behind; the approval of pull request 45 at 14:55:24 is stamped `e44dd4d`, forced in at 14:57:01 (W07-13); `uellue/skills#15` and `uellue-bot/skills#15` are different issues (W01-5).
- "Does not name" is too strong. The design names these people and puts them off: "Co-maintainers of other projects: a list per project, later" (`part-3.md` line 81), "Other people as principals" under "Not covered" (line 258). The finding that matters is the order: item 129 makes modama the first project for a trial, and modama is where the deferral bites.
- The cluster holds four cases with different answers: a colleague who merges (wt-06, wt-07), the principal's own long-lived fork branch (wt-06), co-maintainers and strangers (wt-17), two trackers with overlapping numbers (wt-01, wt-08). One statement for all four hides that.
- Not checked: wt-17's counts for LiberTEM. The stranger's case has no anchor in the histories (`00-cases.md` line 19); it is walked from interviews.

**X2 Machines the four layers do not name (4): holds in part.**
- The statement lists five machines; the cluster holds findings on two (the automation PC, a GPU machine). The laptop and the second workstation are C6's.
- W05-7 and W17-22 are questions only the principal can answer, and W05-7 rests on "appear to".
- W05-1 holds against `part-1.md` lines 28 and 29.

**X3 A copy of a VM, and another person's session (7): holds.**
- W04-7 quotes the sheet's own exclusion of other people's sessions (`part-5.md` section 4, as the walk cites it; I did not read that section). So that half restates the design.
- The copy is real practice (`design/research/vm-clone.md`, case K03) and Part 2's "three things of its own" (`part-2.md` line 9) has no word for it. Holds.
- W04-22 is for the principal and may dissolve the cluster: a fresh enrolled VM in place of a copy.

## Across the walks

### The two scales were not used alike

I compared the same step in several walks (the steps tables, columns Fam. and Fric.).

| Step | Ratings found (familiarity / friction) |
|---|---|
| Start a session with the starter command in place of `claude` | wt-01: 3 / 1. wt-06: 4 / 1. wt-07: 5 / 0. wt-08: 4 / 0. wt-15: 4 / 0 |
| Enrol a VM (the token page and the Claude login) | wt-10: two steps, 3 / 2 and 4 / 2. wt-11: two steps, 3 / 2 and 3 / 2. wt-13: one step, 2 / 3. wt-06: one step, 3 / 2. wt-17: 1 / 2 and 4 / 2 |
| Merge with the merge command | wt-01: one step, 3 / 3, with the last read apart at 2 / 4. wt-02: four steps, 1 + 2 + 1 + 0. wt-06: 3 / 2. wt-15: 3 / 1 |

- The same act costs friction 2, 3 or 4 depending on how a walker cut it into steps, and a new command of a known kind is rated 3, 4 or 5.
- Mean familiarity runs from 2.6 (wt-09) to 4.1 (wt-01); friction sums from 21 to 58 over 22 to 30 steps. Friction per step runs from 0.9 to 1.9. Part of that spread is the process and part is the walker; the tables cannot say which.
- Two walks say themselves that their sums mix paths that never run together (wt-12 line 164, wt-13 line 150).
- No walk rated today's way on the same scale, so no sum has a baseline.
- **Use the figures for:** finding the steps rated 1 for familiarity or 4 for friction inside one walk, and reading why. **Do not use them for:** comparing walks, ranking the design's parts, adding up a cost of the design, or a statement like "the merge doubles".

### Biases in the whole

- **Told to find.** Each walk was asked for 12 to 25 findings and delivered 18 to 28. The kinds on offer were gap, unclear, contradiction, friction, variation, alternative, idea, question. None is "this step is fine" or "this is better than today". So 380 findings say nothing about how much of the design passed. Rows without a finding exist in the tables and were not counted by anyone.
- **Restating.** By my reading, 14 of the 36 clusters have a core that the sheets already say or decided: L1, L2, C2, C5, C6, M1, M8, F2, F3, V4, V5, I1, I3, X1 (sheet and line under each). The walkers read the core sections and the persona "does not know by heart" what the sheets propose, so a known open point came back as a finding. That is a fair result of the method and should be reported as "confirmed open", not as new.
- **One persona, written by agents.** The principal's habits come from `design/walkthroughs/principal-day-managing-agents.md`. Where a finding leans on a habit (always `screen`, two machines, the home laptop, a second VM on one fork), it is as sure as that record. I did not re-read that record.
- **One model family, one night.** Sixteen agents on one model, one brief. Their findings agree with each other more than sixteen people's would. Later walks read `findings-so-far.md`, which stopped repeats and also spread earlier estimates: W12-24 adds up W02-2, W15-17 and W02-10; wt-05 cites wt-02's counts.
- **Anchors from public history.** Nine days of energymanager and eleven pull requests of skills carry most counts. The busiest day stands for "a day". The stranger's case and the second VM on a fork have no anchor at all; both were built for the walk.
- **The orchestrator's statements.** Six claim more than their findings: C1 (the example), F1 ("ordinary", "about ninety"), F2 (the last sentence), M1 ("about doubles"), P1 ("not five"), L3 ("the dev containers that exist"). M4 and X2 need a condition (see Corrections). The cut at 330 characters drops the words "estimate" and "to try" from several findings (W02-1, W05-4, W09-4).
- **Security left out, on purpose.** By my reading about 25 findings would loosen a guard if taken up: M2 and M6 as wholes, and about ten single ones named under their clusters. Only some carry the walker's mark. A report that lists them as friction to remove would decide what the principal set apart.

### What was never walked, or thinly

- **Part 7.** It has 8 findings because one walk touched it in six steps (wt-09, 24 to 29) and the walk planned for it was cut. Not walked at all: a flagged request under "ask each time" (item 157), which "stalls while away" (`part-7.md` line 216) and so meets the night mission of wt-14; the choice of tool and model; the Owner's questions; Claude Code's version and channel per machine. `grep` finds "ask each time" in one walk, in a list of things to check.
- **Cell E1** (a machine for another provider's tool) and **the reader VM**: `01-plan.md` still says every cell has a main walk. After `choices.md` C16 these two have six steps each inside other walks.
- **Thin cells:** B3 (pause and resume: one variation step in wt-14), D8 (the network down: steps in wt-14), D9 (an unattended run on a timer: found "not specified" and left), C3 (a dependency update: dependabot seen from outside in wt-07, the pins in wt-08; nobody walked "the agent wants a new package").
- **Procedures of the design nobody ran through:** the review of access every 60 days (item 148; named in four walks, walked in none); a working day inside the sandbox with root off and a grant from the workstation (D10); the check at session start; the private list and its false refusals (147); the one restore of the workstation's part.
- **Processes the histories show that no walk took:** a hallway test or a self-test of the plugin (C09), CI that cannot be tried locally (C23), the cited commit ids after a rebase merge (`rehash.py`, C03), a pull request closed unmerged (C29, C31).
- **What gets better.** No walk was asked. The sheets claim gains (one VM stops, not all; commits that keep their ids; a release apart from the merge). None was tested against a case.

### Double counting

One gap often sits in several clusters. The ones I found: a picture or file across the boundary (W04-21, W05-17, W07-19, W13-21, T-8; W09-18 and W04-4 need the same command); transcripts lost at a rebuild or reset (W04-4, W11-7, W12-4, W15-11); devvm cannot make a machine that holds nothing (T-7, W04-16, W09-16); names the merge refuses (W01-14, W02-11, W06-23); `-y` by habit (W04-20, W08-10); the laptop and the second machine (six findings in C6, again in X2); the same forced pushes counted as words (W02-1), as flags (W02-2, W12-24) and as the first round (W09-9); overlapping issue numbers (W01-5, W08-14). These eight groups alone hold about 30 findings. I did not count the rest, so the number of distinct findings is below 380 by an amount I cannot give.

## Corrections

- **1** T-1 and cluster M7 cite "`install.sh` line 270". The file has 43 lines; the pull is at line 25 (`wc -l`, `grep -n pull install.sh` at `2649ab5`). The finding itself holds.
- **2** W01-14: the principal's commits on `kaizen-0.6.2` are three, not two: `331072c` and `2d125c2` (2026-11-19), `332e3e6` (2026-11-20). Source: `git log --author upstream/main..HEAD` in this checkout.
- **3** W09-9: 34 branch deletions since 2026-11-22 on the four forks I read (energymanager 33, skills 1, devvm 0, werkstatt 0), not 35. The 31 forced pushes hold. Source: `gh api repos/uellue-bot/<repo>/activity`.
- **4** `00-cases.md` line 11, "10 on 2026-11-22 alone": 11 pull requests were created that day, 10 under the principal's login and number 1 under the bot's (`gh pr list -R uellue/energymanager --state all`).
- **5** `00-cases.md` C13 calls energymanager's pull request 1 "the one pull request the bot opened". GitHub shows the bot as author. But `part-3.md` line 84 records that the bot's token could create no pull request there, and the title is GitHub's default from the branch name, as on `skills` 20. W12-11 counts it as the principal signed in as the bot; W10-25 leaves it open. The three texts should say the same: opened under the bot's login, by whom not settled.
- **6** Cluster F1, "an ordinary day": the day is the busiest of six with pull requests (forced pushes per day 14, 6, 4, 4, 3, 0).
- **7** Cluster F1, "the watcher's first round about ninety": not flags of one rank, and not what `part-5.md` lines 115 and 125 give (see F1).
- **8** Cluster C1, "force pushes after a rebase": these are the case item 130 lets pass. Say "history rebuilt before a pull request, and deletions".
- **9** Cluster P1, "not five": the five are Part 2's (`part-2.md` line 170). Say "about 38 by one walk's count, where the sheets give no total".
- **10** Cluster M4, first sentence: add "with the button"; the fast-forward keeps the ids.
- **11** Cluster L3, "the dev containers that exist": one definition, `LiberTEM-holo`'s.
- **12** Cluster X2 lists five machines; its findings cover two.
- **13** W12-18 and `part-6.md` line 148, "`devvm save` with a shared folder: untried": tried in trial A tonight (`02-devvm-trial.md` lines 78, 79 and 131), on QEMU 10.0.13. The workstation's QEMU may differ.
- **14** W14-17: the documentation gives `/resume` and the terminal title for `-n`; the prompt bar is for `/rename` (CLI reference, read by the checking agent).
- **15** W01-1: the sentence that the trust answer is not saved was not found on the pages read. Mark "to try".
- **16** W15-11: "without showing a message" was not found; the 30 days hold.
- **17** `01-plan.md`, "Coverage": E1 no longer has a main walk; sixteen walks ran, not seventeen.
- **18** Cluster V1: "estimated at half an hour to an hour" is the walk's estimate beside the check's one to two hours, which the walk calls the right size. Give both.

## Questions that looking something up could settle

Each is written to be answered from a page. "Changes" says what the answer would move.

### Group A: GitHub's documentation

- **A1** When a branch that is the head of an open pull request is renamed, is the pull request closed? Can the head branch of an open pull request be changed? Serves W11-2, W11-3, I3. Changes: whether a successor VM needs a new pull request each period. Read first: "Renaming a branch", then the REST page "Update a pull request".
- **A2** Is a pull request whose head is on a fork marked "Merged" when the same commits reach the base branch by a direct push, and whom does it show as merging? Serves W02-5, W02-13, W09-6. Changes: whether the fast-forward leaves pull requests to close by hand. Read first: "About pull request merges", the part on indirect merges. If the page does not name forks, it goes to the trial list.
- **A3** Does creating a fine-grained personal access token ask for the second factor again, and how long does that confirmation last? Serves W10-13. Changes: the cost of two enrolments in one sitting. Read first: "Sudo mode".
- **A4** Must an invited collaborator accept before having access, and does the invitation expire? Serves W10-2. Read first: "Inviting collaborators to a personal repository".
- **A5** Is the theme under Appearance kept per account or per browser? Serves W12-12. Read first: "Managing your theme settings".
- **A6** Does `Closes owner/repo#n` in a pull request close an issue in another repository, and what right does the merging account need there? Serves W01-15, W01-5, W08-14. Read first: "Linking a pull request to an issue".
- **A7** Can a fine-grained token owned by one account open a pull request on, or comment in, a repository of another owner where it is a collaborator or an outsider? Serves W10-25, W17-13, W17-20, W10-27. Read first: "Permissions required for fine-grained personal access tokens" and "Managing your personal access tokens" (the limits listed there).
- **A8** Does a new fork hold only the default branch unless asked otherwise? Serves W06-2. Read first: "Fork a repository".
- **A9** Can a pending review with inline comments be created through the REST API by leaving out `event`, and who sees it? Does `gh pr review` take inline comments? Serves W07-6, W07-7. Read first: REST "Create a review for a pull request"; `gh pr review --help`.
- **A10** How long does the repository activity endpoint keep forced pushes and deletions? Serves W09-9, W12-9 and `part-2.md` section 12. Read first: REST "List repository activities".
- **A11** Which setting decides whether a workflow on a fork's pull request waits for approval, and who can read it? Serves W01-10. Read first: "Approving workflow runs from forks".

### Group B: Claude Code's documentation

- **B1** Is the trust given to a folder added with `--add-dir` saved between starts? Serves W01-1. Read first: the permissions page, "Working directories", then the plugins pages the walk cites (wt-01, finding W01-1, has the file name).
- **B2** What does `claude plugin eval` do when a usage limit is reached mid-run, and does it read `ANTHROPIC_API_KEY`? Is it affected by bare mode becoming the default for `-p`? Serves W03-5, W03-6, `part-7.md` section 13. Read first: the plugin eval page and `claude plugin eval --help`.
- **B3** With `autoUpdatesChannel` set to stable on a machine whose installed version is newer, does Claude Code stay or go back? Serves W08-17. Read first: the settings reference and the page on updates.
- **B4** Where does an account list the tokens made by `claude setup-token`, what does each entry show, and can one be revoked alone? Serves W11-11, W04-19, `part-6.md` line 135. Read first: the authentication page; then the vendor's help centre.
- **B5** Can an interactive session be set to deny or queue instead of prompting (`permissions.denyInsteadOfPrompting` or a flag), or is that for `-p` only? Serves W14-1, W14-21. Read first: the permissions page and the permission modes page.
- **B6** Which packages does the sandbox need on Linux? Serves W11-4. Read first: the sandboxing page, prerequisites.
- **B7** Do hooks from managed settings run under `-p` and in bare mode? Serves W14-9, W14-10. Read first: the hooks page and the headless page.
- **B8** Is there any command or file from which a Team seat's remaining window can be read? Serves W03-4, W14-16. Read first: the page on usage and costs.

### Group C: libvirt, devvm's dependencies, dev containers, git

- **C1** On Debian 13, what do `ON_SHUTDOWN=suspend` and `ON_BOOT=start` in `/etc/default/libvirt-guests` do for running guests, and is that file the place to set them? Serves W14-7. Read first: `libvirt-guests.sh.in` in libvirt's sources and Debian's packaged default file.
- **C2** From which QEMU and virtiofsd versions is a managed save of a guest with a virtiofs share supported? Serves W12-18, `part-6.md` line 148. Read first: QEMU's virtiofs documentation and virtiofsd's release notes on migration.
- **C3** Does an internal qcow2 snapshot of a running guest always hold its memory, and what do external or disk-only snapshots cost in its place? Serves T-16, W06-4. Read first: libvirt's "Snapshots" page.
- **C4** Can `virt-sysprep` or `virt-customize` remove named files and reset the machine id and host keys of a cloned disk offline? Serves W04-2. Read first: the `virt-sysprep` manual.
- **C5** In the dev container specification, is a bind mount of the workspace the default, and what does "clone in a volume" replace it with? Does the reference CLI need Node.js? Does Claude Code's dev container page advise a volume for its home? Serves W13-14, W17-2, W17-3, W17-5, W17-6. Read first: containers.dev, "devcontainer.json reference" (`workspaceMount`); the CLI's README; Claude Code's devcontainer page.
- **C6** Does `git filter-branch --env-filter` keep committer dates unless told otherwise, and by which time does `ssh-keygen -Y verify` judge `valid-after`? Serves W10-21. Read first: the `git-filter-branch` and `ssh-keygen` manuals.
- **C7** Which git commands refuse to run with `core.bare = true` in a repository that has a work tree? Serves W12-2. Read first: `git-config`, `core.bare`.
- **C8** Does Docker Compose run under rootless Podman with the features modama's stack uses (host network, device pass-through)? Serves W06-10. Read first: Podman's Compose documentation.

### Group D: other providers' tools

- **D1** For Codex CLI: is there a login without a browser on the same machine (a device code or a pasted key)? What does a stored login reach beyond model requests? Can reading `AGENTS.md` be switched off for one run? Serves W09-17, W09-25, `part-7.md` section 13. Read first: the tool's authentication and configuration pages.
- **D2** The same three questions for OpenCode and for Gemini's successor tool. Serves W09-25. Read first: each tool's own documentation.
- **D3** Does each provider offer a key for model requests with a spend limit, and can an account be made without a mailbox of its own? Serves W09-20, `part-7.md` line 106. Read first: each provider's page on API keys and limits.

### Only a trial can settle

- Whether an `@` import in a checkout's `CLAUDE.md` loads from an added folder (W01-2).
- Whether automatic continue works on a `setup-token` token (W14-5).
- A2 for a fork, if the page is silent; a ruleset on `main` against the owner's own push.
- A long prefilled link clicked inside `screen` (W02-7, W01-9), and whether `screen` takes the session's title (W14-17).
- A `tar` stream through `devvm ssh` (W13-21, W04-4).
- One rotation on the workstation with the Claude login, timed (V1).
- `devvm save` with a shared folder on the workstation's QEMU (V4).
- A recording replayed under Xvfb and read by a model (W04-15).
- The watcher's first round on the real forks, once rules and ranks are written down (F1).

### Only the principal can answer

W13-19 (which editor), W05-18 and W05-7 (energymanager as the named exception; where its sessions run), W01-17 (large changes in one piece or split), W02-17, W11-14 (away across an end date), W11-19 (20 minutes of reading per VM per period), W14-21 (what a mission does at an act on the list), W15-22 (the read-back the next morning), W06-25 and W07-9 (whose name a colleague sees), W17-13, W17-18, W17-22, W08-18 (who owns what a VM gets), W09-19, W09-20, W04-17, W04-22, W03-19, W07-20, W14-18, T-21.

## Leads for improvements

- **1** Rebase a waiting branch only at its own hand-over, and say so in `part-4.md` section 3 (M1, C1).
- **2** A lighter rule for a VM's rewrites of its own branch before a pull request exists, and for deleting its own merged branch (C1, F1). Trade-off for the separate security pass.
- **3** One name for the line of work and another for the machine of this period (I3, V1).
- **4** Build the copy command (D6) first: it serves L1, F3, M8, P1 and V3.
- **5** Make `reset` and `test` warn before any VM is unshared (L1, V2).
- **6** Name the compare page as the page of the last read for short-lived pull requests, and let the merge command take several at once (M1, M3).
- **7** A list of quiet paths per project, and debrief records carried in the next pull request (M3).
- **8** A start mark and a state "not enrolled yet" for the watcher (F1).
- **9** One enrolment mode "a Claude token only" for a reader, a copy and a reviewer's machine (F4, X3, P1).
- **10** Put `gh` and the sandbox's packages into the install step, or into a base image built from the pinned one (M5, V1).
- **11** Tag the past releases once, and compare the tag with `plugin.json` when tagging (M4).
- **12** Decide modama's place before the trial of item 129 starts there: whose merge, which fork, whose name on the commits (X1, M8).
