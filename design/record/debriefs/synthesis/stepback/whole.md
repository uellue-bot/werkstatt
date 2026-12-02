# Werkstatt: the design as it stands on 2026-12-02

Written by the agent in the step back over the seven sheets, corrected after an independent check (`check.md`), with the principal's answers of rounds 88 and 89. Not reviewed by a person. Where this text and a sheet disagree, a later round decided (`changes-to-sheets.md`). Security is judged in a separate pass, not here.

**Marks.** **[D 76: 170]** decided by the principal in round 76, item 170; rounds without an item are joined by commas ([D 15, 26]). **[L …]** the principal's lean, wish or proposal. **[P …]** the principal's practice or a fact they stated. **[S]** proposed by a sheet, **[W]** by the walk-throughs: both the agent's. **[O]** open, in `open-items.md`.

## 0. Premises

- One person, the principal, directs several AI coding agents. Each is root in a VM of its own, made by devvm, and acts on GitHub as the machine account `uellue-bot`. [D 15, 26]
- **Aims:** acceptable risk, detection, limited reach, recovery. **Constraint:** as smooth as today or better; the unsafe way needs a specific action. [D 8]
- **Whom it protects against:** "For productive work I have to choose agents I trust". The guards are against outside influence that turns or tricks an agent or a person, "not the agent in itself being hostile". [D 76: 170]
- **The principal's own access is not defended against for now:** "if I can log in as me, that's me." [D 76: 173]
- **Roles** are separated by input, reach and agency: the officer and the Polier are scripts first, readers hold nothing. Messaging between sessions is switched off in both layers. [D 13 to 15] The officer's code lies in Werkstatt for now, its record (key list, enrolments, verdicts) in a private repository of the principal's [D 89: 218]; a repository of its own maybe later. [L 89]
- **Principles:** a barrier is out of reach of the session it restricts, a safeguard is not (`GLOSSARY.md`); authority comes from the channel and the person, not from the text [D 42, 44, 46]; a flag only raises attention; try, then adjust.
- **Nothing of Werkstatt's own pieces is built,** and nothing is built now: "let's not start now, but finish what we do here, then properly cook a plan." [D 77: 182]

## 1. Layers and boundaries

- **Four layers:** the workstation with the principal's keys and devvm; a machine per piece of work; Claude's home in it; the checkout, added with `--add-dir`. [D 15, 16]
- **No shared repository, worktree or host folder** between an agent's machine and the workstation, as a trial. [D 15, 26] The exceptions (named data, read-only; files copied on request) and "work leaves a VM only by a push to the bot's fork" are the sheet's. [S] devvm's changes for it are its issues 2 to 8; none is met today.
- **Root in the VM stays.** [D 26] Leaving a command sandbox on request, and root given and taken from the workstation, are two ideas of the principal's. [L 31, 33] A VM that develops a plugin loads it from its checkout, a named exception; private notes leave the repository tree. [D 31: 95, 96]
- **Ways in:** terminal and GitHub; no remote editor; no `ssh -A` "if possible". [D 15, 18] Code is read on GitHub and with command line tools for now (`uellue-bot/devvm` issue 9 seeks a better tool). [D 76: 167]
- **A VM is created from the principal's repository, never the bot's fork;** what runs or allows comes from Werkstatt upstream. [D 27, 31, 34]
- **A copy of a VM is deferred** "unless we identify that we need it for what we do here"; the lean is to re-create a VM and keep good track of what it needs. [D 76: 177 for the deferral; L for the rest]
- **Who owns what a VM gets:** the `setup-dev` template "may" move to Werkstatt. [L 76: 175] One base image as the list of pins. [W] [O]
- **energymanager moves into a VM.** Today Claude runs on the principal's laptop in WSL, outside any VM, and steers the automation PC, where the agent has its own account (rounds 76, 77). The work moves into a VM, "we'd want to make that easy"; to try: devvm on WSL, otherwise a dev container. [D 88: 215] At stake, in the principal's words: "not protecting the PC, but the devices in the home", for which a VM or the host "doesn't make a difference". [P 76: 170] How this sits with deploy by hand (114): [O]
- **Machines the layers do not name.** [O] LiberTEM's GPU workstations are shared, and the principal is one of their admins. [P 79: 192] A staging server and dev containers are not worked out. A hand-over from a development VM to a staging or production environment, and a deployment an agent can diagnose without seeing private content. [L 76: 170]

## 2. Identity and credentials

- **Per VM:** a GitHub token for selected repositories with an end date, a signing key, a Claude token. A token by default, a full login only when warranted; never an e-mail connector; the principal's keys and mail stay off agent machines. [D 15; D 37: 99]
- **The period is 30 days, as a trial.** [D 76: 174] A VM is re-created when its token ends, to be made "smooth and painless", else the period grows. [D 59: 149] The first rotation is timed when the first draft of the system is tested. [D 79] Before a longer absence, a check across all VMs for unfinished business. [L 77] An end date that passes while the principal is away. [O]
- **Proof of origin:** a key list that only the workstation writes, signed by the principal; a token there that only adds signing keys; a watcher that checks commits and branch movements on the bot's forks against the list. [D 37: 100; D 39: 107; the watcher's rules S]
- **Between VMs on one fork: detection only.** [D 37: 102] One VM per branch and parallel work on one fork are normal, given a structure that avoids conflicts and no two instances on one issue. [D 59: 145; D 79: 187]
- **Names:** a branch carries its VM's name [S]; what a successor continues under [O; security pass]. Deferred: the Workflows right (103).

## 3. Channels and authority

- **The terminal sets the scope;** what the principal sends there counts, typed or pasted. Work starts from the chat. [D 44: 110; D 46: 122]
- **The principal's text on a tracker** counts only if they wrote it and every edit is theirs; anything else is flagged and never allows or widens; a stop or narrowing in it is honoured. All other text informs; hidden text is shown and is a finding. [D 42: 108, 109; D 44: 111, 117]
- **Acts that need the principal's word:** Part 3's list stands, adjusted from practice. [D 46: 118] Since then rebuilding history is allowed "as part of usual development with agents", and dropping branches no longer used is "just sth to be recorded". [D 77: 169] That both mean a VM's own branches is the agent's reading. [S]
- **A rebase** of a VM's own branch "is also normal, just keep a record". [D 88: 213] More such acts will probably be allowed by list over time; the separate bot account and fork keep the "crater" small. [L 88] It holds also while a pull request is open and when a patch changes. [D 89: 217] "These parts are easy to adjust as we go". [L 89]
- **Handing over:** once a pull request is open, append for minor fixes; withdraw, rebuild clean, resubmit for a major overhaul. [D 78: 184] A `*-draft` branch for the work and a new `*-clean` branch compared with it. [L 77; taken up in round 78 by the agent's reading]
- **An unattended run:** ideally walked through dry beforehand, with plausible acts approved in advance. At a new act the intent of the approval counts: reversible, reasonably safe and of a kind approved, then note it and go ahead; otherwise skip, do the rest, report. Pinging the principal by a mention or an assignment is fine. [D 76: 172]
- **Release, deploy and publishing** are the principal's, by hand for now; some may later be the officer's. [D 44: 114]
- **No portfolio in use;** a "what is what" list in the template and site file; the principal's own text goes Werkstatt, template, site file. [D 46: 120, 121; D 48: 123; 120 confirmed D 88: 216]
- **`Refs` and `Closes` name their tracker,** the working one apart from upstream; once a `Closes` line is merged, a bot closes what its permissions allow, with a comment that refers to the closing commit merged upstream. [D 79: 186; D 89: 220]
- **Upstream** the agent is "a support and helper, a bot and not a human, and not a maintainer"; its part of a review is recognisable as AI. [D 79: 190, 191] The principal would "look very closely" before such a workflow is deployed, and quotes the AI's parts in their own reply until `uellue-bot` posts for itself. [L 79] Such a project may be forked as `uellue-bot`, with a link for the principal to open the pull request upstream, as a draft if they want, "once it went through our internal QA process". [L 76: 178] Whose merge, which fork, a colleague's standing, per project such as LiberTEM. [O; security pass]
- Remote Control is off by default; memory is not put back after a rebuild. [D 44: 117]

## 4. The flow of code

- **The agent never merges.** A pull request on the principal's repository has its head on the fork; the principal opens it from a ready link that carries the agent's draft, marked as such and posted on the fork's draft. [D 50: 131; D 53: 134]
- **The read:** so far best on GitHub when the pull request is created, and possibly again before the merge. [P 76: 168] The last read is on the principal's own pull request; the merge command takes the commit id from that page. [D 50: 124]
- **The merge:** a local fast-forward to try, the button as fallback; a rebase that changes no patch passes mechanically, to try. [D 39: 105; D 50: 130]
- **Reliance:** the merge command with the watcher, or the button: "we can do both". No bot merges "before proper review and test". [D 89: 224, replacing the reading of 176; "that" read as the merge, read back as item 225] A second provider's review of the identity pieces stays wanted (round 26).
- **Size:** smaller, self-contained steps after the Linux kernel's model, "see how that feels" [L 76: 169]; tried on the next larger change. [D 77: 181] A candidate is tried and tested before the merge upstream. [D 79: 189]
- **The plugin's release** is a branch `stable` that only a release moves. [D 50: 32] The eval suites are its gate when a skill's text or behaviour changes; the release notes say whether they ran. [D 80: 188; D 87: 196]
- **What comes in:** plugins pinned by commit in Werkstatt, Claude Code on the `stable` channel, OpenSpec at its latest; a look before a foreign branch, at each rotation, after suspicion. [D 50: 127, 128; D 51: 132]
- **Rules on `main`:** a to-do for the roll-out, with a checklist and a check. [D 50: 126]
- **Tests on hardware:** the split is tried in the crawler work in modama-rdm once Werkstatt is up. [D 50: 129; D 88: 214] modama-rdm counts as the principal's own for now: "we make the rules there". [D 88: 214] Three maintainers merge there in turn, by the four-eye principle where they can [P 76: 171]; what part the merge command has there is open. [O]
- **Honest branches the merge command would refuse;** a machine's definition on a branch that changes it. [O; security pass]

## 5. Watch and record

- **One round on a timer, without a model,** on the host where the VMs run "for starters"; flags as a list and a notification there, no phone for now. [D 55: 135, 138; 135 confirmed D 88: 216; groups and ranks S]
- **A session's record,** to start with, is the recording of the principal's terminal on the host, output only, kept 90 days. [D 57: 141; D 59: 146] The principal works in `screen` inside the VM, so it misses every detached hour. [O]
- **Readers:** a reader VM that holds nothing; a recording the principal holds is theirs to give to it. [D 57: 142; D 76: 177] Required: "one needs to make sure that credentials don't go through" (round 55); not met. [O; security pass]

## 6. Recovery and care

- **After a flag that may be real:** pause the VM and delete its token at once; redoing its unmerged work is the default. [D 59: 144; D 60: 152] A suspect VM is rebuilt, never cleaned. [D 1, 24] "Our workflows should allow recreation of whatever happened." [D 59]
- **Copies:** `~/werkstatt/` on the machine that runs the VMs holds the private records the host pulls; its backup is the principal's to-do. [D 34: 97; D 62: 154; 97 confirmed D 88: 216]
- **Care:** a review of access in two parts, to start with; a private list of what each VM is told anyway. [D 59: 147, 148]
- **Cloud sessions and scheduled tasks** are outside the initial design. [D 62: 153] What is left of 150 is `uellue-bot/werkstatt` issue 7. [O]
- The spend of unattended runs (round 25): not met. [O]

## 7. Tools and providers

- Other providers for auditing the Claude setup and for the attacker's side; open-weight models as a fallback. [D 4, 5] Which tool first, the verification programme and the facts of 161 are deferred (round 71). [O]
- "Ask each time" at a flagged request, in the template for agent machines. [D 70: 157]

## 8. Where it lives, and what comes next

- **The record is public** on the branch `design-record` of `uellue-bot/werkstatt`; "no upstream PR yet". [D 81, 86]
- **What belongs to Werkstatt moves there, the same for devvm;** "the exact boundaries will probably take some adjustment and rework". Deleting it in the skills repository is part of the plan. [D 86: 209; D 87: 210]
- **The building:** "coordinated PRs against at least skills, werkstatt and devvm", tested for real (round 76). The security pass comes first, then the plan. [D 77: 182; D 89: 222] A second round of walk-throughs comes after the principal's own real testing. [D 89: 223]
- **This text is the consolidated view to work from;** the sheets are kept as the record and for context. [D 89: 219, an intent without a specific instruction] A consolidated text per part, at the detail a piece is built from, is the agent's proposal for after the security pass. [S]
- **Not met as it stands** (a selection; the sheets' own lists are longer, and which points matter is for the security pass): one turned VM against another on the same fork; what a VM sends over the network; a full login left in a VM; the spend of unattended runs; other people's repositories; machines the layers do not name; a smooth test on hardware. [O]
