# Walk-throughs of development work under the Werkstatt design: report (private)

Written by the orchestrating session (Claude Fable 5.2) in the night of 2026-12-01, unattended, from `../MISSION.md`. Not reviewed by a person. Everything named here lies in this folder. Security was left out by the principal's decision of round 74: no finding here judges a guard, and what would change one is marked for the separate security pass.

## For people

**What was done.** Sixteen walk-throughs of real pieces of work (from the public histories of skills, energymanager, devvm, modama, LiberTEM and Werkstatt) against the seven sheets, with you as the persona; one real trial of devvm in this VM; an independent look by an agent that wrote none of it; four pieces of research in published documentation. **Run for real:** devvm installed here at `2649ab5` and a nested VM's whole life, timed; read-only looks at GitHub, the repositories and this VM. **On paper only:** everything of Werkstatt (none of it exists), the Claude login, the enrolment, dev containers, the other provider's machine and the reader VM.

**Measured (a small nested VM, 4 CPUs and 4 GB; without the Claude login and without an enrolment):** one full rebuild **122 s** unattended as a rotation with overlap (create 66, `setup-dev` 48, snapshot 7), 144 s under the same name; create 66 to 121 s over four runs; save and start 5 s each; reset 6 s; devvm's unit tests 15 s, its end-to-end test 268 s. None of devvm's ten changes D1 to D10 is met today.

**The ten findings that matter most** (all held up in the independent look; ids in `findings.md`):

- **a** `devvm reset` and `devvm test` delete unfetched commits in a VM without a shared checkout, without a word (measured, T-6). It bites as soon as a VM is unshared.
- **b** Your agents rebuild history before a pull request and delete merged branches as routine: 31 forced pushes and 34 deletions on the forks since 2026-11-22. As written, the list of acts that need your word and the watcher's "look now" rank catch both (W02-1, W02-2).
- **c** The merge command would refuse honest branches: the last 30 commits on energymanager's `main` carry your display name with the bot's address, `kaizen-0.6.2` holds three commits of your own, and a VM enrolled by hand can never pass (W02-11, W01-14, W09-5).
- **d** A successor VM has no name to continue under: a renamed head branch closes its pull request (GitHub's page), and the successor's key on the old branch is a flag (W11-1 to W11-3).
- **e** The design is written for your repositories and the bot's forks, and puts other people's off; modama, named for the first trial (129), is exactly such a place: a colleague merges there, and your crawler branch is 795 commits ahead without a pull request (X1).
- **f** On the automation PC a test is production running a branch for days. Deploy by your hand (114) turns one OK per branch into acts per commit; today the agent's login there is what you called "a blessing" (W05-4, W05-9, W05-18).
- **g** You always work in `screen` inside the VM, so the terminal's recording (141) holds only the attached minutes and nothing of a night; the debrief cannot find a session started from Claude's home; transcripts end with the VM (W15-4, W15-10).
- **h** A night mission ends earlier than expected: at most three automatic continuations, ten retries on a network error, and Debian's default shuts VMs down at a host reboot and leaves them off (documentation and this machine's files; W14-3, W14-4, W14-7).
- **i** The release: 0.6.1 went out as `0.6.1-dev.2`, there is no tag, and moving a user to `#stable` is remove, add, install and auto-update again (W03-2, W03-8).
- **j** Nothing updates devvm or Werkstatt on the workstation to a named commit, a change meets the real workstation only after its merge, and the pieces that guard the way in arrive by the button (W08-1, W08-6, W09-5).

**Close to today's work:** a change to the plugin up to the hand-over, the release, the debrief and hand-over, the evening and the morning (familiarity 3.6 to 4.1 of 5 inside those walks). **Furthest:** building Werkstatt itself, a dev container with strangers, a day of ten small pull requests through the merge command, a slip or a flag, the rotation (2.6 to 2.9). The independent look: the figures show the worst steps inside a walk and cannot be compared between walks or added up.

**Proposals** (`proposals.md`; the first nine touch no guard):

- **P1** Rebase a waiting branch at its own hand-over, not after every merge: most forced pushes go. Cost: conflicts show later.
- **P2** Make `reset` and `test` warn, then unshare today's VMs now and enrol each at its first rotation. Cost: a while unshared but on the shared tokens.
- **P3** Build the copy command first: it closes the same gap in five places (photos in, results and transcripts out, a reviewer's report). Cost: where copies land on the workstation is for the security pass.
- **P4** One base image with the tools baked in: a rebuild shrinks to boot and snapshot, one list of pins. Cost: an image to rebuild at each pin move.
- **P5** Shorter token rounds: end dates that stay spread, the old token deleted in the same sitting, the bot's browser profile opened by name.
- **P6** A start mark and a state "not enrolled yet" for the watcher. **P7** The flag "a VM, or you?" shows what changed and when you were last in the bot's browser.
- **P8** A brief template for night missions and a host setting that saves and restores VMs at a reboot. **P9** `screen` on the workstation, one recorded and named window per VM. Cost: disk, and a login that lasts days.
- **P10** Four small checks for the release (tags, no `-dev` at tagging, trees compared, the pin move as its last step).
- **For the security pass, as options only (P14 to P22):** a name for the line of work apart from the machine's; a lighter rule for a VM's rewrites of its own branch; the compare page as the page of the last read; the merge command's rule on names; house rules per project for other people's repositories.

**Only you can answer** (numbered on from 167):

- **167** Opening an agent's files in an editor on the workstation has no replacement ("no remote editor for now"). An editor in the VM over SSH, GitHub only, or a remote editor (a trade-off for the security pass)?
- **168** Where do you read a change today before the click: the chat, the compare page the link opens, the shared folder? It decides which page is "the page you read" for pull requests that live for seconds.
- **169** Large changes (59 to 91 commits): keep them in one piece, with a last read of hours under the design, or split them?
- **170** energymanager: does the agent keep its login on the automation PC as a named exception, or is each test deploy your own act? And where do its sessions run?
- **171** modama, before the trial of 129: whose merge, which fork, and whose name on the crawler's commits upstream?
- **172** What should a night mission do at an act that needs your word: note it in the hand-over and go on, skip it, or stop? Is it enough to read its read-back the next morning?
- **173** Is the home laptop a terminal of yours for approvals, and should its login be a recorded one?
- **174** Rotation: is about 20 minutes of reading per VM per period acceptable? When you are away across an end date: rotate before, rescue after, or a longer period?
- **175** Who owns "what a VM gets": devvm's `setup-dev` for everyone, or Werkstatt's enrolment for agent machines?
- **176** With the second provider deferred (159): rely on the merge command and the watcher before any such review, or keep the button until then?
- **177** Is a copy of a VM "warts and all" still wanted for a field test, or a fresh VM? Whose decision is it to give a colleague's recording to a reader VM?
- **178** LiberTEM: do its trackers count as spaces you control, and from which fork do an agent's pull requests come?
- **179** The trial left devvm installed in this VM (libvirt packages, `dev` in the `libvirt` group, libvirt's default network moved to [a second network range], `/home/dev` at mode 0701, one nested VM shut off, 8.3 GB in `~/devvm-trial`). Keep it for further trials, or shall the next session undo it?

**Chosen by lean, yours to overrule** (`choices.md`): sixteen walks, not seventeen (the other provider's machine and the reader VM got six steps each inside two other walks, so Part 7 is hardly walked); the stranger's case walked on LiberTEM, since no history holds one; modama walked from your public `crawler` branch; nested VMs of 4 GB, so times on the workstation will differ; the trial's changes left in place (179).

**Models:** every transcript's record names the model that was asked (Fable for this session and the independent look, Opus 5.5 for the trial and the walks, Sonnet 5.5 for histories and research; the look's own documentation check ran on Haiku 5.5). No difference was recorded. What that field holds after a re-run on another model is not known, so this proves little. **Cost: $95.23** at list price at the last measurement, during the closing steps, of the ceiling of $130 (`cost.md`; the price of cache writes is an assumption): the walks $53.74, the independent look $8.92, research $6.23, the trial $4.39, the histories $1.95, this session the rest.

**How far to trust it** (the independent look): the facts about what exists today hold; the counts of acts, flags and hours are estimates from one busy day; about four clusters in ten confirm points the sheets already leave open; nobody asked what gets better. Take it as a list of gaps to route, not as a measurement of what the design costs.

## For agents

### Where things are

| File | What |
|---|---|
| `00-histories.md`, `00-cases.md` | the public histories (tables, 35 cases, patterns) and the anchor cases chosen from them and from the project's records |
| `01-plan.md`, `walk-brief.md`, `sheet-map.md` | the plan with its matrix, the common brief, the line ranges of the sheets |
| `02-devvm-trial.md` | the real trial: times, 22 findings `T-…`, devvm's defaults against D1 to D10, what was changed on this machine and how to undo it |
| `wt-<nn>-*.md` (sixteen) | the walks: head, steps table with familiarity and friction, findings `W<nn>-…`, two hats, examples for the project |
| `findings.md` (generated by `merge.py`) | all 380 findings once, in 36 clusters under the design's parts, each cluster with the independent look's verdict |
| `review.md` | the independent look: verdict per cluster, biases, what was not walked, 18 corrections, 30 questions for research, 12 leads |
| `research-github.md`, `research-claude-code.md`, `research-vm-containers-git.md`, `research-other-tools.md` | answers from downloaded pages, with quotes |
| `proposals.md` | 22 proposals with what each serves, saves and costs |
| `figures.md`, `for-the-project.md` | the walks' figures; 92 acceptance examples and the ledger notes, for the principal to route |
| `choices.md`, `agents.md`, `cost.md` | choices made by lean; the agents with the models asked and recorded; the cost as it ran |

### Open points (what the design or a tool does not cover), by cluster

- **Life without the shared folder (L1):** the editor (W13-19), a picture or file across the boundary (T-8, W13-21, W05-17, W07-19, W04-21), a project's exchange through ignored files (W06-5), local history into a VM (W10-18), the live view into another VM (W04-5), the order of the last steps for a shared VM (W13-12, W13-13).
- **The starter command (L4):** the project's hooks and skills do not load from an added folder (W06-8); `CLAUDE.md` and its imports load only with a variable the starter must set (W01-2, research B1); no hooks path in a fresh clone (W01-6); the debrief cannot find the session (W15-10); nothing hands over the issue or the resume file (W01-16, W15-21).
- **Data and secrets (L6):** no category for data an agent must not see (W06-18); a project's own secrets beyond the three credentials (W06-6); a scan that needs the private values (W10-20).
- **Dev containers (L3):** the container form of the enrolment, the way in, a snapshot, the record on the workstation, the move (W17-2, W17-3, W17-7, W17-9, W13-14, W05-24).
- **The enrolment (I1) and a repository's set-up (I2):** two profiles and the second factor per round (W10-12, W10-13), token values by clipboard (W11-10), a half-finished enrolment (W09-13), no single "done" check (W10-23); the invitation, the three lists on the workstation, the labels, the check anyone can run (W10-2, W10-8, W10-6, W10-7).
- **Names (I3):** W11-1, W11-2, W02-14, W13-8, T-14, W15-23.
- **Acts that need a word (C1):** the agents' routine (W02-1, W02-12), the night (W14-1, W14-2), a colleague's pushes (W07-12).
- **Hand-overs and memory (C3, C4):** no template for the resume file or a mission brief (W15-20, W14-12); the design sheets a building agent needs are private (W09-1); memory's largest part has no home (W15-14).
- **The merge (M1, M2, M3):** which commit id after a rebase (W02-3), no tie to CI (W01-11), the cleanup after a merge (W02-12), honest branches refused (W01-14, W02-11, W06-23, W09-5, W10-21), record-only pull requests (W02-9), inline review comments (W07-6).
- **The release (M4):** W03-1, W03-2, W03-8, W03-11, W03-12, W03-15, W04-10.
- **What a machine gets (M5, M6):** two installers (W08-5, W08-18), missing tools (W11-4, W10-11), pins nobody watches (W08-15), the definition on a branch (W06-3, W07-3, W08-13), a project without one (W10-9).
- **The workstation's own code (M7):** W08-1, W08-6, W08-7, W09-8, W09-12, W09-14.
- **Devices, data, staging (M8, X2):** W05-1, W05-5, W05-8, W05-9, W05-12, W05-19, W05-20, W06-14, W06-15, W17-12.
- **The list of flags (F1, F2):** W09-9, W09-10, W02-2, W12-23, W12-9, W12-15.
- **Records (F3, F4):** W15-4, W14-15, W15-11, W11-7, W15-13, W04-12, W04-14.
- **Rebuilds (V1 to V4):** state nobody planned (W11-6, W13-16, W15-19), dates (W11-9), away (W11-14), the order of the move (W13-1), repair or reset (W12-1, W12-2), nothing to redo from (W12-19, W12-20).
- **Limits and the night (V5):** W03-4, W03-6, W14-3, W14-4, W14-9.
- **Other people (X1, X3):** W07-1, W07-2, W07-13, W07-14, W06-1, W17-11, W17-19, W01-5, W04-1, W04-7.

### Questions

For the principal, beyond 167 to 179: W01-15 (who closes the fork's issue), W02-17 (a second VM hands over during the other's stream, or waits), W03-19 (the candidate installed from the fork's branch before the merge, or from upstream after), W03-3 (are the eval suites a gate of a release), W04-11, W07-9 and W06-25 (what a colleague sees; whose name), W07-20, W09-20 (the address of the purpose-made account), W11-19, W17-22 (whose machine the GPU is on), T-21 (keep or renew the host key at a rotation). For a trial: see "Next steps", step 2.

### Fuzzy areas (two readings, or two texts that disagree)

- What a false alarm costs: one browser round, or a rebuild (W12-15; `part-6.md` §4 against its own list of unsafe ways and `part-2.md`).
- When the second provider reviews: per change, once before first reliance, at each release (W09-3).
- The machine half fetched "at a tag" or at a commit (W09-23; `part-2.md` §8 against `part-4.md` §7).
- Where dropped ideas go: the ledger's notes or a labelled issue (W15-8); whether filing an issue costs "none" or needs a yes per post (W15-9).
- Decision 96 (private notes leave the repository tree) against the plugin's paths (W15-13, W04-12).
- Today's bot token has no end date by the runbook (W11-20); the examples E52 to E57 and the colleague's walk still describe `devvm setup-bot` with one token per bot (W10-26).
- D10 takes `sudo`, the VM user stays in `docker` (W06-7).
- The look before a branch runs on hardware against a rule that exists to try branches before review (W05-5); "take the idea and write our own change" against a project that credits contributors (W17-17).
- Which commit builds devvm's own VM (W08-4); what `create <remote> <commit>` leaves open (W10-10).
- Whether `CLAUDE.md` is code or a quiet path for the glance (W11-16); where the mark of an agent's draft goes in a review (W07-8).
- `devvm save` with a shared folder: marked untried in `part-6.md`, tried in tonight's trial on QEMU 10.0.13 (`review.md`, correction 13).

### Options and alternatives the walks found

W02-4 (rebase at hand-over), W11-3 (a lineage name), W13-2 (the move in two stages), W02-6 and W01-13 (the compare page; a read of the difference since the last read), W02-13 (several pull requests in one merge), W07-7 (a pending review), W05-16 (the backup as the data channel into a VM), W06-10 (rootless Podman for the Compose test environment; `research-vm-containers-git.md` C8), W08-19 (CI on the upstream pull request as the look before a devvm merge), W04-6 (a reader-shaped VM does the watching in a field test), W15-5 (`screen` on the workstation), W12-25 (a place of its own for "a VM, or you"), W14-20 (Remote Control's push; it needs a full login, which the design keeps off), W03-5 (evals paid by use), W03-14 (the released branch moved back as the fastest rollback).

### New ideas and perspectives

- **Ideas:** W01-16 (the starter takes an issue), W14-17 and W13-17 (sessions and `screen` windows named after the work), W15-6 (the login prints flags and the record's age), W12-10, W12-13, W12-12 (evidence for "a VM, or you"), W09-21 (the first pull requests to Werkstatt are text only), W10-24 (create the VM while the browser steps run), W11-21 (the starter checks the token's end against a run's length), W04-15 (try a model on a recording with tools every VM has), W04-23 (one enrolment mode "a Claude token only"), W02-19 (the merge command lists branches now behind), W06-20 and W06-24 (the crawler project's own stand-ins and its diff check after a rebase), W17-4 and W17-10 (in a container, root on request and the copy command already exist), W08-12 (modama as the second user of the copy command), T-20 (a base image).
- **Perspectives:**
  - The load on the design's rules comes from the agents' habits (rewriting, deleting, many tiny pull requests), not from the principal's; several findings would vanish if the habits changed instead of the rules (W02-18: the habits are written nowhere).
  - The machine's rebuild is no longer the cost (two minutes); the principal's attention is (reading per branch, per version, per memory note). Work on "smooth and painless" (149) belongs there.
  - Much real work is not on the principal's own repositories: the design's "later" for other people's repositories is due at its first trial.
  - With a rebuild at two minutes, a VM per line of work that ends with its merge is thinkable; then the 30-day rotation becomes the exception (not walked).
  - The kinds of finding had no place for "better than today" (`review.md`): the sheets' claimed gains (one VM stops, not all; commits keep their ids; a release apart from the merge) were not tested against a case. P9 is one case where the design could be better than today on an old annoyance (A8, A9).

### What held up in the independent look, and what did not

- Verdicts for the 36 clusters: 15 hold, 20 hold in part, 1 not checkable from here (the reader VM), none an artefact as a whole. Of 45 facts re-checked, 38 held as written and 7 were off in a detail.
- Overstated in the first merge and corrected since: "an ordinary day raises ten or more flags" and "the first round about ninety" (the busiest of six days; ranks and grouping ignored), "26 words a day" (a mean active day has about 11 such acts), "the merge command about doubles the acts" (one walk's count), "38 pieces, not five" (the five are Part 2's own), "three times under the wrong login" (pull requests in the wrong place, not edited comments).
- Fourteen clusters confirm points the sheets already state or leave open (L1, L2, C2, C5, C6, M1, M8, F2, F3, V4, V5, I1, I3, X1); `findings.md` marks them.
- The familiarity and friction figures are not comparable between walks: the same step was rated 3, 4 or 5 and friction 1 to 4 by different agents, and no walk rated today's way.
- Not walked: Part 7 (a flagged request under "ask each time" during a night, item 157), the review of access, a day inside the sandbox with root off, the restore of the workstation's part, a hallway test; thin: B3, D8, D9, C3, E1 and the reader VM.
- Double counting: eight groups hold about 30 findings; the number of distinct findings is below 380.
- About 25 findings would loosen a guard if taken up (clusters M2 and M6 as wholes): they go to the separate security pass.
- Corrections of single facts: `review.md`, "Corrections" (18). Taken into the cluster statements, `00-cases.md` and `01-plan.md`; the walk files stand as written.

### Research, with what it settled

Quotes and URLs are in the four files; "settled" is the research agent's word for "the page says so".

- **GitHub (`research-github.md`):** a renamed head branch closes its open pull request, and a pull request's head cannot be changed through the API (A1; serves W11-2). Creating a token is a "sudo mode" act with a two-hour window (A3; W10-13). A collaborator must accept the invitation (A4; W10-2). `KEYWORD owner/repo#n` closes across repositories for a pull request into the default branch; the right needed there is not on the page (A6; W01-15, W01-5). The page on fine-grained tokens lists as limits that they cannot contribute to public repositories where the user is not a member, nor to repositories where the user is an outside or repository collaborator, and names 1 to 366 days and prefilled fields by URL (A7; W17-13, W10-27; what it means for the bot on modama or LiberTEM needs a trial). A blank `event` makes a pending review with inline comments; `gh pr review` has none (A9; W07-6, W07-7). First-time contributors need approval for workflow runs by default; the setting is under the Administration right (A11; W01-10). Not on the pages: "merged" by a direct push for a head on a fork (A2), the theme per account (A5), how long the activity record reaches back (A10), a mail before a token ends.
- **Claude Code (`research-claude-code.md`, version 2.1.333; a model of this vendor reading this vendor's pages):** an added folder's `CLAUDE.md`, imports and rules load only with `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1`; its hooks do not load; whether the trust answer is saved is not on the pages (B1; W01-1, W01-2, W06-8). `permissions.denyInsteadOfPrompting` applies to interactive sessions from 2.1.319, and in auto mode a blocked action does not run while the session goes on, returning to prompts after 3 blocks in a row or 20 in all (B5; this qualifies W14-1: a night mission need not stop at its first forced push). `claude plugin eval` scores a run that hits the usage limit as 0 and ends non-zero (B2; W03-6). The stable channel goes back to an older version unless `minimumVersion` is set; the installer takes `stable` or a version (B3; W08-17). The sandbox needs `bubblewrap` and `socat`, runs unsandboxed without them unless `sandbox.failIfUnavailable` is set, and "`docker` is incompatible with the sandbox" (B6; W11-4, W06-9). `--bare` skips hooks, plugins, `CLAUDE.md` and the OAuth token and "will become the default for `-p`" (B7). A seat's remaining window is in the status line's data for Pro, Max and Ultra only; automatic continue stops after three continuations and is not offered in `-p` (B8; W03-4, W14-4). Not on the pages: where `setup-token` tokens are listed and whether one can be revoked alone (B4; W11-11).
- **libvirt, dev containers, git (`research-vm-containers-git.md`):** on this Debian 13 `libvirt-guests` defaults to shutting guests down and not starting them, although its manual says suspend and restore; `ON_SHUTDOWN=suspend` and `ON_BOOT=start` in `/etc/default/libvirt-guests` save and restore them (C1; W14-7). libvirt 11.2 and 11.3 have a documented regression in reverting internal snapshots, fixed in 11.4; this machine runs 11.3 and the trial's resets worked, so the workstation's version is worth a look (C3). `virt-sysprep` resets the machine id and host keys and deletes named files offline (C4; W04-2). In the dev container specification a bind mount of the workspace is the default, "clone in a volume" is an editor's feature, and Claude Code's page recommends a volume for its home and warns that whoever can write the repository can change the definition (C5; W17-2, W17-3). git verifies a signed commit against the allowed-signers file by the committer date, `filter-branch` keeps old committer dates and `rebase` sets them to now (C6, also tried; W10-21 holds). With `core.bare = true` work-tree commands fail and `log`, `push`, `ls-remote` work; a `core.hooksPath` that points at a missing folder switches all hooks off without a word (C7; W12-2, W01-6). Compose runs under rootless Podman through its socket (C8; W06-10).
- **Other providers' tools (`research-other-tools.md`; nothing installed or tried):** Codex CLI has four sign-ins without a local browser (a device code, an API key by stdin, a copied `auth.json`, a forwarded port), `codex exec -` with `-o file`, a read-only default sandbox, reads `AGENTS.md` with no documented switch for one run, and its ChatGPT sign-in also serves cloud tasks and connectors (D1; W09-25, W09-17). OpenCode signs in by key over SSH, keeps credentials in a SQLite file, has `OPENCODE_DISABLE_PROJECT_CONFIG=1` and no sandbox (D2). Google's current tool is Antigravity CLI, which prints a URL and takes back a code, and reads `AGENTS.md` (D2; corrects `../part-7-tools.md`). OpenAI and Google have spend limits per project and prepaid credit from $5; OpenAI asks a phone number for the first API key (D3; W09-20). What a stored login reaches is on no page, as before.

### Proposal for next steps, in order

- **Step 1: the principal's answers to 167 to 179.** They decide the shape of steps 4 to 7. Needs: a reading of the part for people; nothing else.
- **Step 2: seven small trials, each an hour or less, most of them in this VM.** (a) An `@` import in a checkout's `CLAUDE.md` with the checkout added and the variable set (W01-2). (b) Automatic continue on a `setup-token` token (W14-5): needs a session that reaches its limit; observe, do not provoke. (c) A pull request with its head on a fork, merged by a direct fast-forward push: is it marked merged, by whom (W02-5; one test pull request on a scratch pair, the principal's act). (d) A long prefilled link clicked inside `screen` (W02-7). (e) A folder through `devvm ssh` as a `tar` stream (W13-21). (f) One rotation on the workstation with the Claude login, timed (V1; item 149 waits for it). (g) A recording replayed under Xvfb and read by a model (W04-15; the reader VM's first question). Needs: the principal's go for each that touches GitHub or an account; (f) is the principal's own.
- **Step 3: devvm, through its tracker.** The warning in `reset` and `test` (T-6), the copy command (D6), and the trial's defects that are not about the design (T-1 to T-5, T-11, T-17) as issues the principal chooses to file. Needs: the principal's word on which tracker (the bot's fork or `modama-rdm/devvm`, W08-14); drafts are not written.
- **Step 4: the first stage of the move (P2),** after step 3's warning: each VM re-created unshared. Needs: answers 167 and 168.
- **Step 5: the step back over the whole** (`../RESUME.md`), with what the walks hand to it: names (I3), other people's repositories and machines (X1, X2; P22), the order of building Werkstatt (wt-09's table), who owns what a VM gets (175), the corrections to the sheets named in `review.md`, and the one list of open items, to which `findings.md` and `for-the-project.md` are now the largest input. Needs: an estimate and a ceiling before agents run.
- **Step 6: the separate security pass,** which gets clusters M2 and M6 and the options P14 to P22 with what each would save.
- **Step 7: a second round of walk-throughs,** if wanted: other personas (a colleague, as the principal said), the cells left thin (Part 7 with "ask each time" at night, the review of access, a day inside the sandbox, the restore), today's way rated on the same scale as a baseline, and "better than today" as a kind of finding. Needs: about $3 per walk on Opus 5.5 by tonight's measure.
