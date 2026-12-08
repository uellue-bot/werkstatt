# For the plan: what it has to decide, and what it can take as given

Written by the agent in the step back on 2026-12-02. Not reviewed by a person. The plan for the building is a later step (round 77, 182: "let's not start now, but finish what we do here, then properly cook a plan"). This file gives no dates and assigns nothing.

## For people

- **The plan can take as given** the design in `whole.md`, every line marked as decided there, and the order of pieces that one walk worked out: text and the list of files that run code first, the enrolment before the merge command.
- **The security pass comes before the plan** (your answer of round 89, 222), so nothing below starts before it, the pieces that touch no guard included.
- **It has to decide** four things: where each line of work runs; who owns what a VM gets (your lean: Werkstatt); the order of the move of today's VMs; and the boundaries of what moves between the three repositories.
- **About a dozen pieces touch no guard and already have a public issue;** they are the natural first pieces of the plan (section 3).
- **Your own hands are needed** for about fifteen steps on the workstation, in the browser and on the laptop (section 4), and for nine of the twenty-odd trials still owed (section 6).

## For agents

### 1. What the plan can take as given

- **The design:** `whole.md`; for the reasons behind a line, the sheet of its part with `changes-to-sheets.md` beside it.
- **Decided ways of working from now on:**
  - smaller, self-contained steps after the Linux kernel's model, tried on the next larger change (169, 181). The rules to try are in `walkthroughs/research-kernel-process.md`, "What it could mean here": one logical change per commit; every commit passes the project's check; new code is used by the commit that adds it; about 15 commits per pull request at most; fixes apart from new development and from new tests; the description says what the tool did, how it was tested and what could not be tested. The record speaks of "five rules"; the file lists these six.
  - a rebuilt series is handed over as a new `*-clean` branch beside the `*-draft` branch it was made from, the two compared to give the same result (the principal's proposal of round 77, taken up in round 78 by the agent's reading). Once a pull request is open: append for minor fixes; withdraw, rebuild clean and resubmit for a major overhaul (184). A rebase with its forced push is normal and recorded (213); whether that holds for a rebase that changes a patch while a pull request is open is question 217.
  - `Refs` and `Closes` name the tracker in full (186); a candidate is tried before the merge upstream (189); the eval suites are a gate of a release that changes a skill's text or behaviour (188, 196).
  - a hand-over is a ready link and a draft description posted on the fork's draft (134); a long link is clicked on the tracker, not in `screen` (round 79).
- **Decided scope of the building:** "coordinated PRs against at least skills, werkstatt and devvm, and also test for real what we have been doing on paper here" (the principal, round 76, 179).
- **Measured:** one rebuild of a VM takes about two minutes of machine time on a small nested VM, without the Claude login and without an enrolment; the principal's attention is the cost, not the machine (`walkthroughs/02-devvm-trial.md`; the walks' perspective).

### 2. The order of building (from `walkthroughs/wt-09-werkstatt-builds-what-guards-it.md`, a proposal)

| Piece | What | Needs first | Stands in until it exists |
|---|---|---|---|
| 0 | the review brief for a second provider: what each identity piece must hold against; text | nothing | — |
| 1 | the list of files that run code | git on a bare repository | reading the whole diff |
| 2 | the update command for the workstation, to a named commit | a first install by hand | `git fetch` and `git checkout <commit>` by hand |
| 3 | settings templates, instruction text, the starter command | the checks of Claude Code's setting names | plain `claude` in the checkout |
| 4 | the reading helper and its hook | piece 3 | energymanager's guard, copied by hand, or nothing |
| 5 | the principal's signing on the workstation, the officer's private repository, the key list's format | the principal's own acts (decided in round 89, 218: a private repository for the record) | — |
| 6 | the enrolment, machine half | piece 3; devvm's hook for a site's enrolment (issue 7) | the runbook's steps by hand |
| 7 | the enrolment, host half, with the trial of each guard | pieces 5 and 6; the key-adding token (100) | the same |
| 8 | the recorder's wrapper and the fetch of the private record | `record.sh`; `~/werkstatt/records/` | `record.sh` by hand |
| 9 | the watcher (the round's first group) | piece 5 with one enrolled VM; a read token; a system timer | looking at the fork by eye |
| 10 | the merge command | pieces 1 and 9; a branch from a VM enrolled by piece 7 | the button, with `gh pr merge --rebase --match-head-commit` |
| 11 | the rest: rescue, warner, the round's other groups, list and notification, comment helper, label command, the reset to the enrolment's snapshot, the pause | the pieces above | — |

What the walk found about this order: a VM enrolled by hand can never pass the merge command, so the enrolment comes before it and the building VM is rotated once (M2-a); the first pull requests to Werkstatt are text only (W09-21); the pieces that guard the way in are merged by the button until they exist (M7-h); the watcher needs a start mark, or its first round meets weeks of honest history (F1-c). By one walk's count the sheets name about 38 pieces of code where they give no total (P1-a).

Not in that table and due early, by the walks: the warning in `devvm reset` and `devvm test` before any VM is unshared (devvm 6); the copy command (devvm 5), which closes the same gap in five places.

### 3. Pieces that touch no guard and whose issue is public

| Piece | Issue | Note |
|---|---|---|
| `reset` and `test` say what is unpushed and ask | devvm 6 | measured in the trial; first in the order of the move |
| the trial's seven defects of a first use | devvm 10 | — |
| a host setting so that a reboot saves and restores VMs | proposed: devvm | `libvirt-guests`; `research-vm-containers-git.md` C1 |
| the pull request as one link with the draft filled in | werkstatt 6; skills 15 | decided (134) |
| a terminal set-up in which long links and copied text survive | werkstatt 8 | apart from the design (round 79) |
| the runbook for a new repository, with the missing steps | skills 3 | the invitation, the labels, a brief for the first session |
| `Refs owner/repo#n` in the standing instructions and in the skills repository's `CLAUDE.md` | proposed: skills | decided (186) |
| the release's four small checks; tags for the past releases | proposed: skills | P10; the tag name for 0.6.1 is the principal's |
| the review brief with its two passes in `CODING_STANDARDS.md` | proposed: skills | decided (54) |
| a setting for the plugin's private folder; `transcript.py locate` for sessions started from Claude's home; a template for the resume file and for a mission brief | proposed: skills | P13, P8 |
| the eval gate in the release procedure | proposed: skills | decided (188, 196) |
| memory routed to version-controlled places | skills 12 | — |
| a glossary and the "what is what" list | proposed: werkstatt | R19, R3 |

With a side for the security pass, so not in the table: the copy command (devvm 5: where copies land on the workstation); a base image (what runs when it is built); the watcher's start mark.

### 4. What needs the workstation and the principal's hands

- **In the browser, as the principal:** rulesets on `main`, `stable` and release tags per repository (126); the officer's private repository; the key uploaded as a signing key; the look of `uellue-bot/werkstatt` issue 7.
- **In the browser, as the bot:** a token per VM and period, the key-adding token, old tokens deleted; the interaction limit renewed (lapses about 2027-05-26).
- **On the workstation:** Werkstatt installed and moved by the update command; the principal's commit signing; the watcher's system timer (a root act); the `libvirt-guests` setting; `~/werkstatt/` made and backed up (the principal's to-do of round 61); each enrolment's host half; the first rotation, timed; the rehearsal of the steps after a flag; the move of today's shared-checkout VMs.
- **On the laptop:** devvm on WSL for the energymanager work, otherwise a dev container (215).
- **In a shell where `claude` is logged in:** the import probe (L4-a).
- **A fact only the principal has:** whether the host that runs the VMs holds the principal's keys (R21); the seat's tier and the clearance (161, deferred).

### 5. Where each line of work would run

Not started now (round 77, 182). The principal's statement is the scope above. The agent's lean of round 76 (item 182, not answered in substance): one fresh VM per repository (skills, werkstatt, devvm); the VM of this record keeps the design record and the kaizen work; the first real tests of the enrolment happen on the workstation by the principal's hand. Open with it:

- whether the building VMs are made the new way from the start (unshared, created from the principal's repository) although the enrolment does not exist yet (the first stage of the move, P2);
- how a change to devvm or to the watcher is tried before its merge (M7-d: a stand-in workstation, a scratch pair of repositories);
- the design record's own home while the building runs: public in Werkstatt's repository, with the private rest in this VM's record.

### 6. Trials still owed

| Trial | Whose | Item |
|---|---|---|
| an `@` import in a checkout's `CLAUDE.md` with the checkout added | the principal (the probe is ready) | L4-a |
| a pull request with its head on a fork, merged by a fast-forward push: marked merged, by whom | the principal | M1-h |
| one rotation on the workstation with the Claude login, timed | the principal, with the first draft of the system | R6 |
| the token period of 30 days: how it feels | the principal | R2 |
| devvm on WSL | the principal's laptop | R43 |
| the rehearsal of the steps after a flag, on a throwaway VM | the principal | V4-a |
| one restore of the workstation's part on a second machine | the principal | R40 |
| the kernel's rules on the next larger change: `kaizen-0.6.2` rebuilt as a clean series | the agent, the principal says how it felt | R36 |
| `screen` on the workstation with one recorded window per VM | the principal | F3-e |
| a recording replayed and read by a model; the reader VM's first trial | the agent, when the principal asks | F4-a, R13 |
| automatic continue on a VM's token | observe, do not provoke | V5-d |
| the switch of a user to `#stable` on a fresh install | the agent | M4-e |
| Claude Code's first install, channel and a pinned marketplace reference | the agent | M5-d |
| whether one Claude token can be told from another and revoked alone | the principal's account | I1-c |
| a ruleset exported and imported | the principal's repository | I2-h |
| a change to the watcher or devvm tried on a stand-in before its merge | the agent | M7-d |
| rootless Podman for a test deployment; a reset of a dev container | the agent | L2-e, L3-c |
| a theme for the bot's account; how often "a VM, or you" arises | the principal | F2-b, F2-d |
| the session's title as the `screen` window's name | the agent | L4-f |
| a line-by-line read per fix in the first weeks | the principal | P1-b |

Done since the walk-throughs' report listed its seven: a folder through `devvm ssh` as a tar stream works both ways (round 79). Settled without a trial: a long link breaks in `screen` (the principal's experience, round 79).

### 7. What moves between repositories (209, 210)

- **To Werkstatt, decided (209):** the thirteen files of the skills repository's `design/` that concern Werkstatt (`requirements-workstreams.md`, `architecture-workstreams.md`, `workstreams-notes.md`, five files in `research/`, five in `walkthroughs/`). They are on the public branch `design-record` already; deleting them in the skills repository is part of the plan.
- **To Werkstatt, as a to-do (210):** `design/runbooks/agent-account.md`, to which the skills repository's `CLAUDE.md` points; the Werkstatt parts of `requirements.md` (the agent's own account), `examples.md` (E58 to E66) and `stakeholders.md`; the walks' examples in `for-the-project.md`.
- **To devvm (210: "same with devvm"):** not listed yet. Candidates seen in this step: the enrolment of an agent account as `devvm setup-bot` in the skills repository's draft pull request 2 and the walk `colleague-enroll-agent-account.md`; the ten changes D1 to D10, which are devvm's issues already. The plan lists what else.
- **Stays with the kaizen plugin:** the review brief, the standing instructions, the release procedure, the ledger.
- **The boundaries** "will probably take some adjustment and rework" (round 87). One boundary is open in substance: who owns what a VM gets, devvm's `setup-dev` or Werkstatt's enrolment (the principal's lean: the template moves to Werkstatt; M5-a).
- **The skills branch:** `kaizen-0.6.2` is 23 commits ahead of `main`, 14 of them the workstreams design. Rebuilding it clean is the trial of the kernel's rules (R36) and the moment the thirteen files leave it.

### 8. What the plan has to decide

- **Decided in round 89 (222):** the security pass comes first, then one plan. Also from round 89: the officer's code lies in Werkstatt for now and its record in a private repository (218); a bot closes an issue once its `Closes` line is merged, with a comment that refers to the merged commit (220), which needs a wording in the standing instructions; a consolidated text per part to build from is the agent's proposal for after the pass (219).
- **The order of the move of today's VMs:** one stage, or unshared first and enrolled at the first rotation (V2-a, P2).
- **Who owns what a VM gets,** and whether a base image holds the pins (M5-a, L5-h, P4).
- **Names:** how `<vm>/…`, `*-draft`, `*-clean` and a successor VM fit one scheme (I3; partly for the security pass).
- **Who keeps the list of open items** once the plan takes items up (R28).
- **The specification of unattended runs** and what pays for them (R24, V5).
- **The first project outside the principal's own:** modama-rdm counts as the principal's (214) and has the first trial of the hardware split (129); LiberTEM is the first case with other maintainers (X1).
