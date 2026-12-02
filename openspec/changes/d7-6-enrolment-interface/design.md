# Design: the interface between devvm and a site's enrolment

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change.

## Context

devvm at `2649ab5` sends its own script into a VM with `vm_run` (script line 496): the script's text travels over SSH and runs as the VM's user, with arguments and, for the Claude token, standard input (lines 1457, 1458). The interface keeps that shape and replaces the fixed script by what a site names. The specifications of pieces d2 and d3 are written at the same time by another agent; rows I1 and I3 read from them the lock that keeps a project from overriding a site setting, which remotes the workstation trusts (answer 75 P, a trial, replaces a list by a question at first use), devvm's clone of a remote in its pool, the checkout's path and the remote a machine was created from. Their names have to be matched once both are read.

## Decisions

| # | Decision, with the row it gives | Who decided | Reversible |
|---|---|---|---|
| 1 | I2: the tree reaches the machine as `git archive` of the named commit, made on the workstation and unpacked over SSH; the machine does not fetch it. The workstation chooses what runs ("what runs or allows comes from Werkstatt upstream", D 27, 31, 34). devvm runs nothing of the tree on the workstation. | the principal, answer 53 P: "As long as it is smooth, I don't mind!" | yes |
| 2 | I1: a named commit is a full id; a signed tag once Werkstatt settles. | 29 R (a sheet's proposal, made consistent by the step back) | yes |
| 3 | I1: the settings are the site's alone. | D 27, 31, 34; issue 7 ("that the site names") | no |
| 4 | I3, I1: parameters travel as one file the site names, with lines `name=value`, copied unread. It is one site's own file on the workstation, set per user of Werkstatt, and never part of Werkstatt's repository: the bot's name, address and login, and the principal's GitHub account (`<principal-id>`, `<principal-login>`) for piece 4. It holds no secret ("My GitHub account is no secret"), and it is not the site file of the design, which the host half places. | 26 E for "a parameter"; the principal, 2026-12-02: "If it is a config value, it should of course be set per user, not global"; the file is a proposal | yes |
| 5 | I4: the Claude token is the only secret that crosses, on standard input, as today. | 2 E, 31 E; devvm's spec, "setup-dev and the Claude Code token" | yes |
| 6 | I6: the enrolment's exit status is `setup-dev`'s. | issue 7, acceptance | no |
| 7 | I5: the enrolment says what comes next; devvm does not know the starter command's name. | issue 7 ("the lines devvm prints … name what the enrolment installed"); round 27 (devvm general) | yes |
| 8 | I7: a second call is allowed. | E56 | yes |
| 9 | The interface applies to a VM that carries the mark of an agent machine, set at `devvm create --agent` and defined in the change `d7-devvm-agent-machine`. The `DEVVM_ENROL_*` lines stay in `site.env`: they belong to the workstation, not to one VM. On an ordinary VM they have no effect. | the principal, answer 76 P ("The enrolment's own values stay in `site.env`") | yes |

## Checked, and not

- Checked in a scratch repository on 2026-12-02 (git 2.47): `git fetch --depth 1 <url> <full id>` from GitHub succeeds and an abbreviated id fails; `git archive <commit> | tar` gives the tree.
- Read, not tried: `sudo` without a password for the VM's user (`cloud-init/user-data.tmpl`, lines 17 to 19), which row I8 gives.

## What piece 7 will change

The host half is to send the bot's GitHub token "into the VM over SSH's standard input" (`part-2.md`, section 2; `wt-10`, step 16: "with standard input free for what the host half sends"). Row I4 gives standard input to the Claude token alone, so piece 7 changes row I4 first; nothing is built for it now.

## Questions for the principal

None is open. Answered on 2026-12-02 (`openspec/stage-3-answers.md`, 53): the tree is sent from the workstation (decision 1), with the condition that it is smooth: `setup-dev` sends it without a further step of the principal's. Answer 76: how a machine is marked (decision 9).

## Who builds, who reviews

Nothing is built from this change alone. Its two scenarios are tests of the change `d7-devvm-agent-machine`. A change to a row after either side is built is a change to this table first, read by the reviewers of both sides (Fable 5.2, `design/plan.md`, section 5).
