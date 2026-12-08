# Plan of the walk-throughs (private)

Written by the orchestrating session on 2026-12-01 after phase 0. Not reviewed by a person. Seventeen walks, each by one agent on Opus 5.5 with `walk-brief.md` as the common brief. Cases are in `00-cases.md`; the matrix is section 5 of `../MISSION.md`.

## The matrix, with a short name per cell

- **Repository and kind of work:** A1 the kaizen plugin in `skills`; A2 `energymanager` (hardware, a test branch on the real device); A3 `modama` (Compose, services, data that must not be changed); A4 devvm itself; A5 Werkstatt itself; A6 a repository new to agent work.
- **A VM's life:** B1 create and enrol; B2 the first session of a day; B3 pause and resume; B4 root or Docker needed; B5 the token's end with unmerged work, and the rebuild; B6 a slip and a reset; B7 a rebuild on doubt; B8 moving a shared-checkout VM over; B9 two VMs on one fork.
- **The road of a change:** C1 issue to merge to release; C2 a small docs-only change; C3 a dependency or plugin update; C4 a stranger's contribution or issue; C5 review of someone else's pull request.
- **Around the work:** D1 starting from the chat; D2 a hand-over between sessions and across a rebuild; D3 a debrief; D4 away from the desk; D5 the recorded login and the list of flags as a daily habit; D6 a flag that is the principal's own act; D7 a usage limit mid-task; D8 GitHub or the network down; D9 an unattended run on a timer.
- **Tools beside Claude Code:** E1 a machine for another provider's tool; E2 a dev container in place of a VM.

## The walks

| Walk | Process, from first step to done | Anchor | Cells (main; touched) | Sheets to lean on |
|---|---|---|---|---|
| wt-01 `kaizen-change-issue-to-merge` | A change to the kaizen plugin, from an issue on the working tracker to the merge on `uellue/skills`: start from the chat, branch, fork draft, the link and draft description, the read on the principal's own pull request, the merge command | C07, C10, C12 | A1, C1, D1; B2 | 4 (core, §1 to §3), 3 (core, §5), 2 (§4), 1 (core) |
| wt-02 `energymanager-day-of-small-prs` | One day like 2026-11-22: ten small pull requests, two of them open at once, debrief and archive records as pull requests of their own, and a second VM on the same fork for a parallel feature | C21, C14, C02, the energymanager table | A2 (the flow, not the hardware), C1 (merge with a second open branch), C2, B9; D5 | 4 (core, §3), 2 (§4, §5), 5 (core, §3), 6 (145) |
| wt-03 `kaizen-release-and-users-update` | A release of the plugin as a second act (version, evals within a budget, the read since the last tag, tag, `stable`), a user's update, and a fix after a bad release; the eval run that hits the usage limit | C04, C06, C08, C03 | A1 (release, evals, the user's update), C1 (release), D7 | 4 (core, §4), 6 (§9, §12), 7 (§7, core) |
| wt-04 `field-test-with-a-colleague` | A field test of the plugin with a colleague as participant: a copy of a VM, the brief, the live view and the recording, files in and out, grading, findings filed | K03, C09 | A1 (field test); a VM copied as it is (beyond the matrix), D5 (the recording) | 1 (core), 5 (core, §4, §5), 6 (§1, §2) |
| wt-05 `energymanager-test-branch-on-the-device` | A feature that must be tried on the automation PC before review: test deploy of a fork branch, days of running, a look at the data, photos of a display, the fix after the first real run, the deploy after the merge | C15, C16, C17, C18, K09 (W5) | A2, B4; E2 (the container without agent or token), C1 (deploy as the principal's act) | 4 (core, §7, §8), 1 (core, §2), 3 (item 114; §5), 6 (§11) |
| wt-06 `modama-compose-and-private-data` | Search and crawler work in modama in a VM: the Compose test environment, Docker and root, a project that carries `.devvm/commands.sh`, a data folder that must not be changed, private user data the agent must not see, a pull request into an organisation's repository where a colleague merges | C33, C34, K09 (A15) | A3, B4; B1 (an organisation's repository, the bot without a fork there) | 1 (core, §2), 4 (§5, §8; item 129), 6 (§11), 2 (§2) |
| wt-07 `reviewing-a-colleagues-pull-request` | The principal is asked to review a colleague's pull request in modama and wants an agent's help: reading it in a VM, trying it, inline comments under the principal's name, a stacked follow-up, dependabot's weekly updates | C26, C27, C28, C32 | C5, A3; C3 (dependabot) | 3 (core, §2 to §4), 4 (§5, core), 2 (§4a) |
| wt-08 `devvm-develops-itself` | A change to devvm (one of D1 to D10) developed in a devvm VM with nested KVM, its tests, its pull request into `modama-rdm/devvm`, and then the update of devvm on the workstation; the companions `setup-dev` installs against the pins in Werkstatt | C22, C23, C24, C25; the trial's part D | A4, C3 (plugins and pins); C1 | 1 (core), 4 (§5, §7, core), 6 (§5) |
| wt-09 `werkstatt-builds-what-guards-it` | Building Werkstatt's own pieces (the enrolment, the watcher, the merge command) in a VM and bringing them to the workstation for their first use: the order of building, the first merge without the merge command, the update of L0, the review by a second provider | C35; `part-2.md` §8 | A5; C1, E1 (touched) | 2 (core, §8), 4 (§7, core), 5 (§2), 6 (§12), 7 (core) |
| wt-10 `new-repository-first-set-up` | A project that grew locally becomes a repository for agent work: the fork, the runbook's browser steps, the rules on `main`, the labels, then the first VM created and enrolled with its own token, key and Claude token | C13, K02, C35 | A6, B1 | 2 (core, §2, §3, §6, §8), 6 (§12, core), 3 (§9), 1 (§3, §4) |
| wt-11 `rotation-with-unmerged-work` | The token of a VM ends in seven days while a draft with 19 commits is open: the warning, what is not out, the hand-over across the rebuild (private record, memory routed out), the successor created and enrolled, the glance per branch, the old tokens deleted, the old VM destroyed | K01, C10; the trial's part C | B5, D2; D3 | 6 (core, §1 to §3), 2 (§10, §2), 4 (item 127), 3 (§8) |
| wt-12 `a-slip-a-doubt-and-a-flag-of-ones-own` | Three short lives: a hook damages the repository and the VM is reset to the enrolment's snapshot; a flag about an edited comment that turns out to be the principal's own act while signed in as the bot; a doubt that stays, and the rebuild on suspicion as a procedure | C05, K06, K07 | B6, B7, D6; D5 | 6 (core, §3, §4), 5 (core, §3, §9), 3 (§3) |
| wt-13 `moving-todays-vms-over` | Today's VMs become machines of the design: one that shares its checkout with the workstation and one that does not (this VM), each with unpushed work and notes; then the first working day after the move, without the glance into the shared folder | K01; the trial's parts A and B | B8, B2 | 1 (core, §3), 6 (§1 to §3, core), 2 (§10) |
| wt-14 `a-night-mission-and-a-morning-away` | The evening before: a mission for the night started from the chat; the night: a usage limit reached, GitHub unreachable for an hour, an unattended run on a timer; the morning: the check-in from the home laptop, a paused VM resumed, what waits | K04, K05 | D4, D9, D8, B3; D1, D7, B2 | 3 (core, §6, §7), 5 (core, §6), 6 (§9), 7 (§7) |
| wt-15 `hand-over-debrief-and-memory` | The end of a stretch of work in one VM: the debrief, memory notes routed out, ideas dropped and filed, the private record pulled, a fresh session started from a resume file; and the daily habit around it (the recorded login, the list of flags) | K10; energymanager's debrief pull requests (C21) | D2 (between sessions), D3, D5 | 3 (core, §6, §8), 5 (core, §4, §6), 6 (§2) |
| wt-16 `machines-that-hold-nothing` | The life of two machines that are not working VMs: one for another provider's tool (create, sign in, a brief in, a report out, the login removed) and the reader VM's first trial (a recording in, a reading out) | `part-7.md` §4; `part-5.md` §5; the trial's times | E1; B1 (a variant) | 7 (core, §4, §13), 5 (§5, §4), 1 (core) |
| wt-17 `libertem-dev-container-and-strangers` | Agent work on a large open-source project the principal co-maintains: a dev container in place of a VM (CUDA), an issue and a pull request from a stranger, conda-forge's bots, co-maintainers who merge | K08 | E2, C4, A6 (an organisation's project); B4 | 1 (core, §1, §2), 3 (core, §2 to §4), 4 (§5, §8), 6 (§3, the dev container) |

## Coverage

**As run (added at the end of phase 2):** sixteen walks ran, not seventeen. wt-16 was not run as a walk of its own (`choices.md` C16): the other provider's machine (cell E1) is six steps inside wt-09 and the reader VM's first trial six steps inside wt-04, both on paper, so E1 has no main walk. Thinly covered by the independent look's reading (`review.md`): B3, D8, D9, C3, and all of Part 7. The paragraph below is the plan as written before the walks.

Every cell has a main walk: A1 01, 03, 04; A2 02, 05; A3 06, 07; A4 08; A5 09; A6 10, 17; B1 10; B2 13; B3 14; B4 05, 06; B5 11; B6 12; B7 12; B8 13; B9 02; C1 01, 02, 03; C2 02; C3 08, 07; C4 17; C5 07; D1 01; D2 11, 15; D3 15; D4 14; D5 15; D6 12; D7 03; D8 14; D9 14; E1 16; E2 17, 05. Added beyond the matrix: a VM copied as it is (wt-04); an organisation's repository where someone else merges (wt-06, wt-07, wt-17); the two machines that hold nothing as one walk (wt-16).

Dropped as covering no open cell: a separate walk for the plugin loaded from its checkout (inside wt-01); a separate walk for the recorded login as a habit (inside wt-15).

## Batches

Three or four at a time; after each batch the findings so far go into `findings-so-far.md` and the cost into `cost.md`.

- **Batch 1** (needs the devvm trial least): wt-02, wt-03, wt-07, wt-15.
- **Batch 2** (a VM's life, with the trial's numbers): wt-01, wt-10, wt-11, wt-13.
- **Batch 3:** wt-05, wt-06, wt-08, wt-12.
- **Batch 4:** wt-04, wt-09, wt-14, wt-16, wt-17.

## Cost

Spent after phase 0 and with the trial under way: $9.55 (`cost.py`, 21:00). Planned: about $3 per walk, $51 for seventeen; if the first batch costs more per walk, the last batch is cut first (wt-16, then wt-04), and the cells left open are named in the report.
