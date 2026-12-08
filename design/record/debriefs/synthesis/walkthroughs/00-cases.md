# Anchor cases for the walk-throughs (private)

Written by the orchestrating session on 2026-12-01. Not reviewed by a person. Two sources: the public histories, collected by an agent on Sonnet 5.5 into `00-histories.md` (tables of all pull requests and issues, cases C01 to C35, patterns, what was not found), and the project's own records in `/home/dev/work/skills/design/` and this folder's `../RESUME.md` (cases K01 to K10 below). A walk takes its anchor from here and reads the full case in `00-histories.md` (search for `### C<nn>`).

## What the histories show that every walk should know

Each line is from `00-histories.md`, "Patterns across the histories" and the tables; counts as of 2026-12-01.

- **The merge is a click within a minute.** Time from opening a pull request to its merge: median under 1 minute in `uellue/energymanager` (32 of 32 under 21 minutes), 2.4 minutes in `uellue/skills`, 12 minutes in `modama-rdm/devvm`. All 110 merged pull requests look like rebase merges by the button (inferred from the commits' shape).
- **No review is visible on GitHub where the principal decides alone:** 0 inline review comments and 4 conversation comments in 60 pull requests (skills, energymanager, devvm). The reading happens somewhere else (the chat, the link and draft, a second agent's review named in the description, formerly the shared folder); where exactly is not visible. `uellue/skills` pull request 20 was merged 19 seconds before its own `check` run finished.
- **Many small pull requests per day.** energymanager: 32 in 9 days, 11 created on 2026-11-22 alone (10 under the principal's login, number 1 under the bot's; that day is the busiest of the six days with pull requests, corrected after the independent look); debrief records and OpenSpec archives are pull requests of their own, opened and merged within 2 minutes.
- **Who opens the pull request.** energymanager: the principal opens it from the fork's branch (31 of 32; the link and draft flow). skills: 10 of 11 had their head on `uellue/skills` itself; only pull request 20 came from the fork, and it shows the bot as author. devvm: all 17 from branches on `modama-rdm/devvm` itself, by the principal; the bot's fork of devvm has issues only.
- **Two open pull requests at once is the most that occurred** (four times), with no conflict visible. Force pushes on open pull requests: 3 of 32 in energymanager (all by the bot), 1 of 11 in skills. History is rebuilt "by area" before a pull request is opened.
- **Nothing is signed, nothing is tagged.** No commit by the principal or the bot is signed; no repository has a tag or a release. The kaizen "release" is a version string in `plugin.json` on `main`.
- **Issues live on the bot's forks.** `uellue/energymanager` has none; the 21 on `uellue-bot/energymanager` include 7 the principal wrote. No label is in use except `enhancement` twice.
- **modama is someone else's house.** In `modama-rdm/modama` a colleague (`sk1p`) wrote 43 of 54 pull requests and merges; a second colleague and dependabot wrote the rest; the principal wrote none, reviewed three and merged two; the bot does not appear. Real review exists only there (0.5 to 4 days). The principal's own search and crawler work is not in that repository's pull requests; it is public on the principal's fork, `uellue/modama`, branch `crawler`: 795 commits ahead of `modama-rdm/modama` `master` and 36 behind, last commit 2026-11-20, no pull request (found by walk wt-07, checked with `gh api repos/uellue/modama/compare/modama-rdm:master...uellue:crawler`; the histories agent had listed the fork as "no work visible", which is corrected here).
- **Fixes follow the first real run.** energymanager pull requests 10 and 16 fix what the first runs on the automation PC showed; skills pull request 12 fixes a hook that had damaged the local repository; kaizen 0.6.0-dev.3 followed the first real field test.
- **CI:** skills `check` (80 runs, none failed); energymanager none; devvm `tests` (lint and unit, and an e2e job on a runner with KVM); modama a large `CI` with visual tests.
- **Not found in the histories:** a contribution or an issue from a stranger; a review by the bot of someone else's pull request; a revert; a tag; a long-lived pull request outside modama (the longest elsewhere is 2.1 hours), except the bot's draft `uellue-bot/skills#2`, open 11 days with 19 commits.

## Cases from the histories (full text in `00-histories.md`)

| Case | Repository | What it anchors |
|---|---|---|
| C01, C04, C06 | skills | large changes and the releases 0.4, 0.6.0, 0.6.1: 59 to 91 commits merged within minutes; version in `plugin.json`; README tells users to switch on auto-update and run `/kaizen:update` |
| C02 | skills | two tiny follow-up pull requests on one reused branch, merged 35 seconds after opening |
| C03 | skills | tooling pull request; rebase merges move the commit ids the records cite (`rehash.py`, the `Ledger:` trailer) |
| C05 | skills | a slip: the pre-commit hook, run from a worktree, changed `core.bare` and `core.hooksPath`, moved local `main` and created a branch; "all of it local and repaired" |
| C07 | skills | the one pull request from the fork's branch (`ci-attention`, pull request 20): fork draft for 22 hours, upstream pull request opened under the bot's login with a default title, merged after 1.3 minutes |
| C08 | skills | eval runs: 325 runs cost $96.74 and hit the session limit, "which held up the person's other work"; `run.py` with a budget per stretch |
| C09 | skills, devvm | a colleague's hallway and field tests; the first real field test in another project (2026-11-10) |
| C10, C11 | skills | the bot's long-lived draft on the fork (`kaizen-0.6.2`, 19 commits, 11 days); where branches lived |
| C12 | skills, werkstatt | the pull request handed over as a ready link (issues 15 and 6); werkstatt issue 3: in one day with five pull requests the history was rebuilt by area twice on request |
| C13 | energymanager | first publication of a project developed locally: history rewritten, the one pull request that stands under the bot's login (who opened it is not settled: GitHub shows the bot as author with GitHub's default title, and the records disagree; W10-25, W12-11, `review.md` correction 5), two force pushes in four minutes |
| C14, C21 | energymanager | a force push by the bot on an open pull request; two branches open at once (6 and 7; 26 and 27) |
| C15, C16, C17 | energymanager | `tools/deploy.sh --test BRANCH REASON`: a fork branch ran four days on the automation PC before review; the rule in `AGENTS.md` (the principal's OK in the chat per branch; device-writing code reviewed first); fixes found only on the real host |
| C18, C19 | energymanager | a backup script that copies data from the host; a data bug found in real use |
| C20 | energymanager | the principal's own text on top of the agent's draft in a pull request description |
| C22, C23, C24 | devvm | devvm develops itself in its own VM (nested KVM); CI with an e2e job that could not be tried locally; hallway-test fixes that changed defaults; a colleague's first-use notes |
| C25 | devvm (fork) | the changes D1 to D10 as issues 1 to 8, on the bot's fork only |
| C26, C27, C28, C30 | modama | the principal reviews a colleague's pull requests (changes requested, 14 inline comments, 4 days); a stacked pair that GitHub does not support across forks; a second colleague's pull requests waiting 3.5 to 4 days; a work-in-progress pull request open 22 days |
| C29, C31 | modama | closed unmerged; CI failures and visual tests |
| C32 | modama | dependabot's weekly updates, merged by the colleague |
| C33, C34 | modama | a project that carries `.devvm/commands.sh` and a desktop VM for GUI tests; the Compose test environment (`just integration-tests`), images, the registry move |
| C35 | werkstatt | a new repository with one commit and a README line; seven issues on the fork |

## Cases from the project's own records

| Case | Source | What it anchors |
|---|---|---|
| K01 This VM | `../RESUME.md`, "Part 6: where it stands", last lines; `part-6.md` lines 5 to 10 | a real agent VM on 2026-12-01: 11 days old, no end date, no folder shared with its host (seen tonight: `mount` shows no virtiofs; the checkout lies on the VM's own disk), four commits not on the fork, a private record whose work tree is `.claude` inside the checkout and whose only other copy is what the principal pulled by hand, a memory folder outside that record, 115 MB of transcripts |
| K02 The agent account, run 0 | `/home/dev/work/skills/design/runbooks/agent-account.md`; `uellue-bot/skills#3` | setting a repository up for the bot by hand; a runbook whose steps end in a check; "run 0 missed a step" (`part-6.md`, steps table) |
| K03 The field test of kaizen in devvm | `design/field-tests/devvm-runbook.md`, `devvm-brief.md`, `brief-lessons.md`; `design/research/vm-clone.md`; `design/walkthroughs/maintainer-field-test-devvm.md` and `developer-field-test-own-tool.md` | a copy of a VM "warts and all" with `virt-clone` (five hand steps, the network fix), a shared folder moved, `record.sh`, a colleague as participant |
| K04 The principal's day, and tonight | `design/walkthroughs/principal-day-managing-agents.md` (A1 to A17, W1 to W6); `design/requirements-workstreams.md` section 2.1 (U1 to U5); `../MISSION.md` | the morning check-in from the home laptop with `screen -x`; a mission for the night; tonight's own run (a brief in a file, a fresh session, a ceiling of $130 measured by a script, "ok to resume if session limit is exhausted") |
| K05 Remote Control tried | `design/architecture-workstreams.md` section 6 | Remote Control worked from a VM and needs a full login there; paste of pictures; `gh event listen`; a comment read seven hours late |
| K06 The comment trials | `../RESUME.md`, Parts 2, 3 and 5 (items 106, 116, 139); `../test-116-before.json` | a comment of the principal's edited and deleted with a VM's token as a test; a review request and an assigned issue reaching the phone within a minute |
| K07 Signed in as the wrong account | C07 (pull request 20 shows the bot as author); C17 (`uellue-bot/energymanager#9`, a pull request the principal opened and merged inside the fork) | honest acts that land under another login or in another repository than meant |
| K08 LiberTEM | `design/walkthroughs/libertem-maintainer-release.md`, `libertem-maintainer-maintenance.md`; requirements-workstreams U6, U7; `LiberTEM/LiberTEM` on GitHub | a large open-source project with co-maintainers, outside contributors, conda-forge's bots, CUDA in a dev container, a release with a checklist |
| K09 A tool on a shared test machine, private data | `design/stakeholders.md` ("A developer field-testing their own tool"); the as-is walk, A15 and W5 | services reached through forwarded ports; private user data the agent must not see; in the home automation project the agent runs production with an SSH key, "which was a blessing" |
| K11 The crawler branch | `uellue/modama`, branch `crawler` (public; `git log`, the files changed against `master`) | long-lived work of the principal's on their own fork of an organisation's repository: 795 commits, never a pull request, 36 commits behind upstream; Compose, services and the crawler; no bot fork involved |
| K10 The debrief of 2026-12-01 and the resume files | `/home/dev/work/skills/design/kaizen.md` rows 327 to 331; `../RESUME.md` as a hand-over; `uellue-bot/skills#12` (memory routing) | a debrief at the end of a stretch; a fresh session started from a resume file; memory notes routed to tracked places |
