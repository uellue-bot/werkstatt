# Brief for the building of Werkstatt (private)

Written by the agent on 2026-12-02 in the session the principal started for the plan (round 109 of `../fmea-collection.md`). Not reviewed by a person as a text; the principal read the nine decisions of its top in the chat and approved them in round 110 ("go with your leans! I read all of them and approve"). **Nothing is started:** each stage is started by the principal (section 11). It lies in the private record like the briefs before it and moves to Werkstatt's repository with stage 1.

## For people

**What this phase is.** From a design on paper to the first thing you try for real. Four stages:

- **Stage 1, here, with you reachable: one authoritative design in Werkstatt's repository.** Everything else becomes record or background and says so. The skills repository gives up what belongs to Werkstatt and devvm.
- **Stage 2, your hands, about an hour:** a build machine, its token, a sandbox on GitHub.
- **Stage 3, by itself: the build up to the first try-out,** in three lanes (devvm, Werkstatt, skills) and a test of the whole on a stand-in for your workstation, with a specification per piece, a review by an agent that did not write it and a hallway test.
- **Stage 4, yours: the try-out,** while the build goes on with the next pieces on the stand-in.

**What I found that differs from your picture:**

- The authoritative text nearly exists: `stepback/whole.md` in the private record. It is complete to round 104 and lacks the answers of the terminal research (rounds 105 to 108). The public copy of it on `design-record` is older (before round 90). The security pass and the terminal research are not public at all.
- The requirements document dates from 2026-11-24. Requirements you stated since (the standing test of the guards, a recording that can be reviewed, detection as an aim) are in the collection only.
- devvm's upstream is `modama-rdm/devvm`, not a repository of your own: pull requests there meet other maintainers.
- None of the three repositories has an `openspec/` folder yet. OpenSpec 2.1.1 is installed in this VM.
- "Validated so far that only real use tells more": yes for the structure. The strongest argument against: many lines of the design are proposals of a sheet or a walk and not your decisions, 257 items are listed as open, and no piece is specified at the detail it is built from. Those decisions surface when each piece gets its specification. So the build can run by itself against specifications; whether it runs by itself through them is item 283.

**Decided in round 110** (each was put as (a) or (b) with the agent's lean (a); the principal: "go with your leans! I read all of them and approve"):

- **276** One authoritative text, `design/design.md` in Werkstatt, made from `whole.md` and brought up to round 108, with `design/requirements.md` beside it and OpenSpec specifications for what gets built; the sheets, the architecture of 2026-11-24 and the notes go to `design/record/`. Not taken: a consolidated text per part.
- **277** The security pass and the terminal research join the public record after the usual scan, without `security-pass/today.md` and `terminal-research/for-this-set-up.md`; the build machine starts from public material only.
- **278** The build runs in one new VM that holds the three checkouts and plays the workstation for the tests; this VM keeps the record and the kaizen work. Not taken: this VM; one VM per repository.
- **279** The build machine: 16 CPUs, 32 GB, 160 GB disk, nested virtualization, no shared checkout. Whether the shared host can give that is still a fact only the principal has; it works smaller (devvm's default of 8, 16 GB, 80 GB carried the trial here), with fewer agents and tests at once.
- **280** The sandbox on GitHub is an organisation owned by the bot with a scratch repository, forked by the bot, so that tests play both sides without the principal.
- **281** A reviewed change may be merged by the build into an integration branch on the bot's fork, never into `main` and never upstream. This narrows "the agent never merges" (round 50, 131) to the principal's repositories and the forks' `main`.
- **282** The first thing the principal tries is a VM made the new way (from their repository, nothing shared, instructions placed in Claude's home, the starter command) for a real piece of work.
- **283** Before agents build, the principal reads the short top of each specification of a stage, in one message per stage.
- **284** Ceilings at list price: stage 1 $60; stage 3 up to the first try-out $300. **At a ceiling the work does not break off:** "we shouldn't "crash" but perhaps look how it is going -- are we wasting money or is it the cost of doing business?" How that is done is section 8.

**Still open:** 285 (the agent's reading of the ceiling rule), 286 (the acts approved in advance for the unattended run, section 5), 287 (how stage 1 is started).

**Yours in any case, independent of the build** (the security pass put them first; minutes each, no code): a token per VM by hand; rules on `main` and `stable` of your repositories; the merge with the commit named; the dated reminder for the limit on comments (2027-05-26). And two moves: the energymanager session off the laptop, today's VMs off a shared checkout.

## For agents

### 1. The principal's words (round 109)

> I think it is now a good time to make a plan on implementing Werkstatt. […] Let's develop a brief for the next phase in a file, and not get started right away just yet.

> My feeling is that we now need to identify the authoritative system design that will not get frazzled again, move previous iterations to sth like "older versions" and also background research to its place. Also, it whould go to its right place in Werkstatt, not skills.

> The work will include synchronized steps in skills, devvm and werkstatt, and we'll want to run tests for the whole ensemble. I'd also like to parallelize some work across multiple agents, worktrees etc, and also use the uellue-bot account with its forks and issue trackers effectively. Also, I'd like guidance on which models to use. OpenSpec should also be used appropriately, I liked it so far!

> If possible, I'd like the implementation to run "by itself" until I can try sth out. […] Until then, we should be able to cover everything with tests and hallway tests run by agents, with all the usual review steps etc that we have been using.

The whole message is in round 109. Earlier words that bind this phase: "coordinated PRs against at least skills, werkstatt and devvm, and also test for real what we have been doing on paper here" (round 76); the security pass first, then one plan (round 89, 222); what belongs to Werkstatt moves there, "same with devvm" (rounds 86, 87); the terminal set-up is apart from the plan (round 107, 272).

### 2. Where things stand (checked on 2026-12-02 in this session)

| What | Where | State |
|---|---|---|
| The design as it stands | private `synthesis/stepback/whole.md` | through round 104; lacks rounds 105 to 108 |
| Its public copy | `uellue-bot/werkstatt`, branch `design-record`, `103fec6` | state before round 90; differs from the private text |
| The collection (the principal's words) | private `../fmea-collection.md`, 108 rounds | public copy ends with round 89 |
| Security pass, terminal research, their briefs | private `synthesis/security-pass/`, `terminal-research/` | not public; two files never without the principal's word |
| Requirements | `design/requirements-workstreams.md` in both repositories | of 2026-11-24; later requirements only in the collection |
| Architecture of 2026-11-24, notes | `design/architecture-workstreams.md`, `workstreams-notes.md` in both | overtaken by the sheets; marked so in the public copy |
| Open items | private `synthesis/stepback/open-items.md` | 257 rows with where each goes |
| What the plan gets | `stepback/for-the-plan.md`, `security-pass/for-the-plan.md`, `terminal-research/REPORT.md` ("For the plan") | the order of pieces, 19 requirements on pieces, the trials owed |
| Thirteen Werkstatt files | skills `design/` and Werkstatt `design/` | in both; deleting them in skills is part of the plan (209) |
| The skills branch | `kaizen-0.6.2` | 24 commits ahead of `main`, 2 behind `upstream/main`; draft pull request 2 on the fork |
| Trackers | `uellue-bot/werkstatt` 10 open, `uellue-bot/devvm` 12, `uellue-bot/skills` 12 | no open pull request but skills 2 |
| Upstreams | `uellue/werkstatt` (a README), `uellue/skills`, `modama-rdm/devvm` | forks' `main` level with upstream for werkstatt and devvm |
| This VM | 8 CPUs, 15 GB, 79 GB disk, `/dev/kvm`, nothing mounted from the host | carried devvm's trial on nested VMs; holds the private record and the bot's login |

### 3. Stage 1: one authoritative design (here, the principal reachable)

**The layout in Werkstatt's repository** (276 decides the one text, the requirements beside it, the specifications and the record; the other rows are the agent's proposal):

| Path | What | Rule |
|---|---|---|
| `design/README.md` | what is authoritative, what is background, what is record | short; the first file an agent reads |
| `design/design.md` | the system design: `whole.md` brought up to round 108, its marks kept ([D round: item], [L], [P], [S], [W], [O]) | the only text that says how the system is; edited in place |
| `design/requirements.md` | `requirements-workstreams.md` with the requirements stated since (259, 267, 243 among them), and the Werkstatt parts of the skills repository's `requirements.md`, `examples.md`, `stakeholders.md` (210) | needs and examples with IDs |
| `design/open-items.md` | the one list, from `stepback/open-items.md`, closed rows dropped | each row names where it goes; kept by the orchestrating session (R28, a lean) |
| `design/plan.md` | the order of pieces and the stages, from the two "for the plan" files and this brief | changes as pieces land |
| `design/runbooks/` | `agent-account.md` from the skills repository (210) | |
| `design/research/` | background: the five research files, the walks' `research-*.md`, the terminal research's public files | not edited; each says its date and what it was for |
| `design/walkthroughs/` | the five early walk-throughs; a pointer to the sixteen in the record | not edited |
| `design/record/` | the development record as published, plus the architecture of 2026-11-24 and the notes | frozen; the README says nothing in it is the design |
| `GLOSSARY.md` | Werkstatt's own terms; "record" and "flag" as a proposal (round 96) | |
| `openspec/` | `config.yaml` from the plugin's `references/openspec-config.yaml`; `specs/` per built capability; `changes/` | section 6 |

**So that it does not fray again:**

- A statement lives in one place. `design.md` says how the system is built and why; `requirements.md` what is needed; `openspec/specs/` what a built piece does. The others point, and do not restate.
- A pass, a research or a walk-through writes its report into `research/` or the record and proposes edits to `design.md`. It never writes a second "design as it stands".
- A decision of the principal's is recorded as a round with their words, and `design.md` is edited in the same commit, with the round in the mark. Until the principal says otherwise the rounds stay in the private collection as now.
- A check in Werkstatt's `check.sh` (to be written with the first code): every [D] mark in `design.md` names a round; no file outside `design.md` carries the heading of a design part.

**The work:**

- Bring `whole.md` up to round 108 (the tmux layer as a recommendation, the rule for secrets, the mark from the host's side, the recording for review; the terminal set-up apart from the plan). Marks only from the principal's words; a doubtful one is read back (the step back's lesson).
- Fold the later requirements into the requirements document, each with its round.
- Move and mark the files by the table. If 277 is (a): the scan and the cuts as for the first publication (`../public-staging/RULES.md`), `today.md` and `for-this-set-up.md` on the list of what never goes.
- In the skills repository: the thirteen files and the Werkstatt parts leave; `kaizen-0.6.2` is rebuilt as a clean series beside the old branch, which is the owed trial of the kernel's rules (R36); `CLAUDE.md` points to Werkstatt for the runbook.
- For devvm: list what moves there (210 left it open; candidates in `stepback/for-the-plan.md`, section 7).
- An independent check of `design.md` against `whole.md`, rounds 90 to 108 and the security pass's requirements: what was dropped, what became a decision without the principal's words.
- Everything goes to the fork's branches. A pull request to `uellue/werkstatt` only on the principal's word ("no upstream PR yet", round 86).

### 4. Stage 2: the place (the principal's hands)

**Verdict on "new VM, or continue here": a new one (278 a).** For it: this VM holds the private record with the list of today's gaps and a login that reaches every fork, and a long unattended run with several agents does not belong beside them; this VM loads the kaizen plugin from its checkout, so a build that changes the plugin would change the instructions of the session that directs it; and a machine made from the public repository shows at once what the public design lacks. The strongest argument against: the set-up here is proven (devvm installed, nested VMs ran, logins, memory), and a new machine costs the principal an hour and the Claude login. Against one VM per repository (the lean of round 76): three sessions would need a channel the design switched off, or the principal as their relay, and a test of the whole needs the three checkouts at known commits in one place. One VM per piece of work is what Werkstatt is for once it exists.

- **The build machine:** made with devvm from Werkstatt's repository, sharing switched off; size by 279; `openspec`, `gh`, docker and libvirt as here; tmux in addition. It plays the workstation: devvm inside it makes small nested VMs (2 CPUs, 4 GB, 20 GB) that play agent machines. devvm's end-to-end tests took 268 s in the trial; a rebuild about two minutes.
- **Its token:** fine-grained, of the bot, for `uellue-bot/skills`, `uellue-bot/werkstatt`, `uellue-bot/devvm` and the sandbox only, ending after 30 days (the trial period of 174). It is the first token per VM made by hand from the runbook.
- **The sandbox (280):** a scratch "upstream" and the bot's fork of it. Used for what a bare repository cannot show: rules on a branch, a ready link, a merge that names the commit, a fork's activity record, a `Closes` line. With (a) the tests are less faithful in one respect: both sides are the same account.
- **What the build machine does not get:** the private record; a login of the principal's; rights on `uellue/*` or `modama-rdm/*`.
- **The principal's steps, as an outline;** stage 1 ends with the checked list, each step with its command or page:
  - In the browser, as the bot: a free organisation for the sandbox with one scratch repository; the bot's fork of it.
  - In the browser, as the bot: the build machine's token (the three forks and the sandbox's fork; contents, issues and pull requests to write; 30 days). A second token for the organisation's scratch repository, with its administration, plays the principal in tests and reaches nothing else. Two tokens because a fine-grained token has one owner of its resources (from memory; checked at the act).
  - On the workstation: a clone of `uellue/werkstatt`, the size in `.devvm/config.env` (`DEVVM_VCPUS`, `DEVVM_RAM_MB`, `DEVVM_DISK_GB`), `DEVVM_SHARE_WORKSPACE=0 devvm create`, `devvm setup-dev`. The VM is made from the principal's repository; the fork's branches are fetched inside it. `setup-dev` copies the host's git identity (the trial's T-7): the build machine gets the bot's instead, by hand.
  - In the VM: the Claude login, the token, the three forks cloned with their upstreams, tmux.
- **This VM** keeps the private record, the kaizen work and stage 1. It is not rebuilt during the phase.

### 5. Stage 3: the build, by itself, to the first try-out

**Lanes.** One orchestrating session; at most four agents at work at a time; one agent per issue (187); each change in a git worktree of its own.

| Lane | Repository | First pieces (from the two "for the plan" files) |
|---|---|---|
| devvm | `uellue-bot/devvm` | issue 6 (`reset` and `test` say what is unpushed), 10 (the trial's seven defects), 2 (no shared checkout as a site setting), 3 (create from a remote), 4 (SSH options), 7 (what goes into a machine; the hook for a site's enrolment), 5 (copy command), 12 (the window's name) |
| Werkstatt | `uellue-bot/werkstatt` | piece 1 (the list of files that run code), 2 (the update command), 3 (settings templates, instruction text, the starter command), 4 (the reading helper), 6 (the enrolment's machine half); then 5, 7, 8, 9, 10 |
| skills | `uellue-bot/skills` | `Refs owner/repo#n` in the standing instructions; the review brief's two passes; the release's checks and the eval gate; issue 15 (the ready link), 3 (the runbook), 12 (memory) |
| The whole | the build machine and the sandbox | the scenarios of the walks as tests that fail first: a new repository's first set-up (wt-10), a change from issue to merge (wt-01), a rotation with unmerged work (wt-11) |

- **What ties the lanes:** devvm issue 7 is the seam between devvm and the enrolment; its interface is specified first, by both lanes' agents under one change. The nested VMs and libvirt's network are one shared resource: tests of the whole run one at a time, behind a lock.
- **A step across repositories** is one issue on `uellue-bot/werkstatt` that lists the linked issues and branches and the three commits at which the whole was tested.
- **Branches:** per change a `*-draft` branch; for the hand-over a `*-clean` series with the same tree (184), at most about fifteen commits, each passing the repository's check (181). With 281 (a) a reviewed change is merged into the fork's integration branch.
- **Trackers:** the working trackers are the backlog. A change says `Refs uellue-bot/<repo>#n`; `Closes` only after the principal confirmed. Nothing is written to `uellue/*` or `modama-rdm/*`. A hand-over is a ready link with the draft description, posted on the fork's draft (134).

**The steps of one piece** (the usual ones, in order): the need and its examples exist, or a walk-through first; an OpenSpec change; with 283 (a) the principal's read of the tops; tests first, then the code; `./check.sh` of the repository; a review by an agent that did not write it, with the diff, the requirements and the brief of `CODING_STANDARDS.md`; a hallway test by a fresh agent that has only the user documentation; the clean series; the ready link.

**What "done" means for the first try-out (282 a):**

- On the build machine, from the README alone, a fresh agent makes a VM from a repository's remote with nothing shared, enrols it (machine half), starts a session with the starter command, and pushes a branch to the fork. The session's instruction files are the ones the enrolment placed (round 99).
- `reset` and `test` in devvm no longer drop unpushed work without a word.
- Each piece has its tests, its review and its hallway test recorded; what could not be tested is named.
- For the principal: one page "try this" with the commands for the real workstation, the acts that are theirs (the Claude login, the token), what to watch for, and how to hand findings back.
- The second try-out is the flow: key list, host half, watcher, merge command, one change from issue to merge, the first rotation timed (R6). Its pieces are built on the stand-in while the principal tries the first.

**Pre-approved acts of the unattended run** (round 76, 172; the list is the agent's proposal and open as item 286, since it stood in this file and not in the message the principal read): install packages inside the build machine; make and destroy nested VMs there; push branches to the three forks and the sandbox; open and update draft pull requests on the forks; file, comment and label issues on the working trackers; with 281 (a), merge into the integration branch. **Not approved:** anything on `uellue/*` or `modama-rdm/*`; a forced push to a branch another agent works on; anything on the real workstation; Claude Code's messaging socket; e-mail. At an act this list does not name: reversible, reasonably safe and of a kind approved, then note it and go ahead; otherwise skip, do the rest, report. A note of a stretched approval is posted on the fork's tracker when the act is done. A ping to the principal carries where to look, never what to do (239).

**What stops the run:** a vulnerability found while testing (reported first); a piece whose specification needs a decision of the principal's that changes the approach (the other lanes go on); a request declined by the model's safeguards twice (below, for that piece). A ceiling does not stop it dead: section 8.

### 6. OpenSpec

- **Where:** one `openspec/` in Werkstatt's repository for the system, since most pieces cross repositories. A change whose code lies in devvm or skills is still specified there; the pull request in the other repository cites it. Version 2.1.1 has stores and worksets for work across repositories: read their documentation before the first cross-repository change, and say which is used and why.
- **What gets a change:** a piece with behaviour to specify (a command, a hook, a check). Not: moving files, a fix with an issue and a test, text.
- **By the plugin's rules** (`plugins/kaizen/references/companions.md`): requirements stay in `design/requirements.md`, and the specifications are the behaviour contract; the proposal names the persona and the premises nobody confirmed; the decision record is the change's `design.md`; each must-example becomes a scenario that cites its ID; the hallway test comes after apply and before archive; archive is the last commit on the branch after the review approves. Clarify a need with `requirements` and `walkthrough`, not with `/opsx:explore`.
- **The 19 requirements on pieces** of `security-pass/for-the-plan.md`, section 2, become scenarios of the piece they name. **The standing test** (259): each guard's change names one harmless input that the real flow must refuse or report, and where the outcome is noted.

### 7. Models

List prices per million tokens, from the `claude-api` skill's table (cached 2026-11-03): Fable 5.2 $8 in, $40 out; Opus 5.5 $4, $20; Sonnet 5.5 $2, $10; Haiku 5.5 $0.10, $0.50. The split below is a lean from these prices and from what the earlier passes used; it is adjusted after the first three changes by the cost of a finished change and by what its review found.

| Work | Model | Why |
|---|---|---|
| The orchestrating session; `design.md`; a change's proposal and design; the check of a guard | Fable 5.2, effort high | judgement across the whole; a wrong specification costs every later step |
| Code of a piece that guards (enrolment, key list, watcher, merge command, reading helper) | Opus 5.5 | half the price; reviewed by Fable, so writer and reviewer differ |
| Code and text without a guard (devvm's small fixes, file moves, runbooks, test scaffolding); the hallway tester; reading in bulk | Sonnet 5.5 | as in the publication's reading and the walks |
| Documentation lookups, scans, mechanical checks | Haiku 5.5 | as in Part 6's lookup |
| The identity pieces, once more | another provider, from outside | wanted since round 26; its brief is piece 0 |

- A review is never by the model instance that wrote the piece; for a guard, not by the same model.
- An agent whose request is declined by the model's safeguards says so and stops; the piece is tried once on another model of the table, then parked for the principal. Nothing is reworded to get past a refusal.

### 8. Budget

- **Estimates, from the earlier passes at list price:** a sheet with its check cost $10 to $25; the night of sixteen walks $95 with 49 agents; the step back $29; the security pass $27. A built piece has a proposal, code, a review and a hallway test: assumed $15 to $30, not measured. Stage 1 is about the size of the step back plus a publication: $40 to $60. The first try-out is about twelve pieces: $180 to $360.
- **Ceilings (decided, round 110: 284):** stage 1 $60; stage 3 to the first try-out $300. Measured with `walkthroughs/cost.py` or `plugins/kaizen/scripts/usage.py` at each finished piece, and reported in the hand-over.
- **At a ceiling** (the principal, round 110): "we shouldn't "crash" but perhaps look how it is going -- are we wasting money or is it the cost of doing business?" The agent's reading, open as item 285:
  - At three quarters a review is written, and the last quarter pays for bringing the work in flight to a state that can be picked up. No new agent is started meanwhile.
  - The review says: spent per piece and per kind of work (specification, code, review, hallway test, directing); what is finished and what a finished piece cost against the estimate; what was waste (a run repeated without a change, an agent redoing another's work, a file read by many agents, a review that found nothing on text) and what was the cost of the work; and a proposal: go on with a named figure, change the way, or stop.
  - With the principal at the desk it goes into the chat. In an unattended run it is posted on the fork's tracker, with a ping that says where to look.
  - Spending beyond the ceiling needs the principal's word; no figure is raised by the session itself.
- Eval suites of the plugin run only through `plugins/kaizen/evals/run.py`, within their own agreed stretch; they are a gate of a release, not of a piece (188, 196).

### 9. What this brief leaves out

- The terminal set-up (apart, 272); a second round of walk-throughs (after the principal's own testing, 223); a pass with another model; the look at today's states (233).
- The principal's own acts of section 4 of `stepback/for-the-plan.md` and the two moves; they are listed at the top because they do not wait for the build.
- The order of the move of today's VMs, who owns what a VM gets, the names of branches and successors, the specification of unattended runs: each is decided in the change of the piece that needs it, and put to the principal there.

### 10. Not checked

- Nothing here was read by an agent that did not write it.
- The estimates for building are assumptions.
- OpenSpec's stores and worksets were seen in `openspec --help` only.
- The host's capacity, and where OpenSpec was used before, are not known to this session.
- `stepback/open-items.md` was not gone through row by row for this draft; stage 1 does that.

### 11. To start it

- **Stage 1,** in this VM, in a new window, as one command (single quotes, so that the shell leaves `$60` alone). Read first: this file, `RESUME.md` ("Waiting on the principal" and the sections from "The step back: where it stands" on), `stepback/whole.md`, rounds 90 to 110 of `../fmea-collection.md`. Questions in batches, numbered on from the next free item number in `RESUME.md`. Before anything is pushed to `design-record`: the scan, and the principal's word in that session.

```
cd /home/dev/work/skills && claude 'Read .claude/debriefs/synthesis/BUILD.md and carry out its stage 1 as it describes. The ceiling is $60 at list price. I am at the desk: put your questions in batches.'
```

- **Stage 2** is the principal's, from the checked list stage 1 ends with.
- **Stage 3** is started on the build machine with a command that stage 1 writes, since the brief lies in Werkstatt's repository by then. Before it runs unattended: items 285 and 286 answered, and the tops of the first stage's specifications read (283).
