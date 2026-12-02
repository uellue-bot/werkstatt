# Design: the interface between devvm and a site's enrolment

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change.

## Context

devvm at `2649ab5` sends its own script into a VM with `vm_run` (script line 496): the script's text travels over SSH and runs as the VM's user, with arguments and, for the Claude token, standard input (lines 1457, 1458). The interface keeps that shape and replaces the fixed script by what a site names. The specification of piece d3 is written at the same time by another agent; row I3 reads from it the checkout's path and the remote a machine was created from, and row I2 can use its bare repository in the pool. Their names have to be matched once both are read. d3 has no list of trusted remotes any more (answer 75 P, a trial: a question about the content of one remote's `.devvm/`), so no row rests on one.

## Decisions

| # | Decision, with the row it gives | Who decided | Reversible |
|---|---|---|---|
| 1 | I2: the tree reaches the machine as `git archive` of the named commit, made on the workstation and unpacked over SSH; the machine does not fetch it. The workstation chooses what runs ("what runs or allows comes from Werkstatt upstream", D 27, 31, 34). devvm runs nothing of the tree on the workstation. | the principal, answer 53 P: "As long as it is smooth, I don't mind!" | yes |
| 2 | I1: a named commit is a full id; a signed tag once Werkstatt settles. | 29 R (a sheet's proposal, made consistent by the step back) | yes |
| 3 | I1: the settings are the site's alone: from `site.env` only, neither a project's `config.env` nor the environment, the same rule as for `DEVVM_AGENT_DEFAULT` and `DEVVM_SSH_FORWARD_AGENT` (change `d7-devvm-agent-machine`, decision 8c, which also says what that rule does not hold against). | D 27, 31, 34; issue 7 ("that the site names"); the environment: the directing session, 2026-12-02, after the review's V2 | no |
| 3a | I1: nothing is asked about `DEVVM_ENROL_REMOTE`. It is the site's own line, and the commit is a full id, so the content that runs is fixed by the id wherever it is fetched from. The earlier "a remote the workstation trusts" meant nothing once d3's list was gone. | the review's V6, taken as proposed | yes |
| 4 | I3, I1: parameters travel as one file the site names, with lines `name=value`, copied unread. It is one site's own file on the workstation, set per user of Werkstatt, and never part of Werkstatt's repository: the bot's name, address and login, and the principal's GitHub account (`<principal-id>`, `<principal-login>`) for piece 4. It holds no secret ("My GitHub account is no secret"), and it is not the site file of the design, which the host half places. | 26 E for "a parameter"; the principal, 2026-12-02: "If it is a config value, it should of course be set per user, not global"; the file is a proposal | yes |
| 5 | I4: the Claude token is the only secret that crosses, on standard input, as today. | 2 E, 31 E; devvm's spec, "setup-dev and the Claude Code token" | yes |
| 6 | I6: the enrolment's exit status is `setup-dev`'s. | issue 7, acceptance | no |
| 7 | I5: the enrolment says what comes next; devvm does not know the starter command's name. | issue 7 ("the lines devvm prints … name what the enrolment installed"); round 27 (devvm general) | yes |
| 8 | I7: a second call is allowed. | E56 | yes |
| 9 | The interface applies to a VM that carries the mark of an agent machine, set at `devvm -n VM create --agent --from REMOTE` and defined in the change `d7-devvm-agent-machine`. The `DEVVM_ENROL_*` lines stay in `site.env`: they belong to the workstation, not to one VM. On an ordinary VM they have no effect. | the principal, answer 76 P ("The enrolment's own values stay in `site.env`") | yes |

| 10 | I3: `--upstream` is today the remote named with `--from` at `create`, read from the definition stored for the VM. Nothing checks that it is the principal's repository. With d3's list gone, "A VM is created from the principal's repository, never the bot's fork" (D 27, 31, 34) is no longer enforced, and a fork typed as `--from` reaches pieces 3 and 6 as upstream. **Not solved here; it is open with the principal** (question d7-e). | as it stands: follows from d3; the question: the review's V4 | yes |
| 11 | I3: `--checkout` is always given, as the path where `create` clones, also when that clone failed (a private work remote, d3's decision 9). What the machine half does without a checkout is the change `6-enrolment-machine-half`. | the review's V12 | yes |

## Checked, and not

- Checked in a scratch repository on 2026-12-02 (git 2.47): `git fetch --depth 1 <url> <full id>` from GitHub succeeds and an abbreviated id fails; `git archive <commit> | tar` gives the tree.
- Read, not tried: `sudo` without a password for the VM's user (`cloud-init/user-data.tmpl`, lines 17 to 19), which row I8 gives.

## What piece 7 will change

The host half is to send the bot's GitHub token "into the VM over SSH's standard input" (`part-2.md`, section 2; `wt-10`, step 16: "with standard input free for what the host half sends"). Row I4 gives standard input to the Claude token alone, so piece 7 changes row I4 first; nothing is built for it now.

## Questions for the principal

- **d7-e** (from the review's V4; it is put to the principal with the change `d3-create-from-remote`) May the remote a machine is created from be a fork? Today it then becomes the enrolment's upstream: its default branch supplies the session's `CLAUDE.md` (piece 3), and `werkstatt-incoming` passes its commits as "from upstream" (piece 6). The review's choices: accept it as part of the trial; or d3's question says in words when the remote's owner is new to the workstation; or the enrolment's upstream is given apart from `--from`. No lean is taken here; the third would change row I3.

Answered on 2026-12-02 (`openspec/stage-3-answers.md`, 53): the tree is sent from the workstation (decision 1), with the condition that it is smooth: `setup-dev` sends it without a further step of the principal's. Answer 76: how a machine is marked (decision 9).

## Who builds, who reviews

Nothing is built from this change alone. Its scenarios are tests of the change `d7-devvm-agent-machine`. A change to a row after either side is built is a change to this table first, read by the reviewers of both sides (Fable 5.2, `design/plan.md`, section 5).
