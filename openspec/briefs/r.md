# Brief for piece r: the runbook for a new repository

## For people

Piece r is one runbook, read top to bottom, for making a project a repository an agent works on: from creating it on GitHub to the first session. It adds the steps the first runs missed: the invitation you have to accept, the end date of the limit on comments, a label, the scan before a first publication, the check of a pull request's base, and a brief for the first session. Decided by you (answer 71): the token is one per VM, for selected repositories, with an end date; and the scan before a first publication may run in a VM, with the private values handed to it. Nothing is left to decide.

## For agents

Not reviewed by a person. Piece r of `design/plan.md`, section 3. Refs uellue-bot/skills#3. Text; Sonnet 5.5 writes, another agent reviews.

### Goal

A file `design/runbooks/new-repository.md` (an agent's proposal for the name) for the principal as they work today. `design/runbooks/agent-account.md` stays the record of the first run in a VM; the new file points to it for the steps inside a VM until the enrolment exists (pieces d3 and 6), and does not repeat them.

### Sources

- uellue-bot/skills#3 and its five comments, checked against the record: points 1 to 6 (the second run), 7 to 12 (working from issues), the comment of 2026-11-22 on the wrong base. Points 13 to 20 are about several threads in one chat and a watch's lifetime; they are not steps of a repository's set-up and stay out.
- `design/record/debriefs/synthesis/walkthroughs/wt-10-new-repository-first-set-up.md`, findings W10-1 to W10-9, W10-19, W10-20 (the first half, the repository).
- `design/open-items.md`, I2-b ("the runbook lacks the invitation, the labels, a brief for the first session"), I1-e, I2-a.
- Answers 13 (R), 14 (R), and 71 (P), which settles answer 15.

### What goes in, each step with the page or command and the result to expect

1. **Create the repository,** with the licence chosen on GitHub; the local history is then rebased onto that root commit, not merged (skills#3, point 2; W10-1).
2. **The fork, as the bot:** Issues on; the principal invited with write access, **and the principal accepts the invitation**, before the limit is set (the runbook's run of 2026-11-26; W10-2).
3. **The limit on comments** on the fork, with its end date written into the dated list on the workstation (`design/plan.md`, section 7, last row; W10-3). The bot's token cannot read the setting, so the check is a look in the browser.
4. **Labels:** `idea`, the one label the first runbook names. Further names are open (W10-6) and come with the label command (piece 11).
5. **Before the first publication** (skills#3, point 3): a bundle as a way back; the commit address rewritten; the whole history, messages included, scanned for private values; stray files removed; the commits rebuilt by area. The scan runs in a VM, and the private values are handed to it: "I think we can hand these to a VM -- at some point we have to check, and better in a VM! In the end its the person's problem that put the info there in the first place." (answer 71, P). The step says:
   - **what the VM is told:** the exact values to look for (in the second run: those of `.env`, a token of a home service, coordinates, addresses, host names), as a file the principal copies in for this step, never as text in the chat or in the repository;
   - **what then holds them:** the VM's disk and every later snapshot of it, and the session's transcript wherever the session reads or prints a value; so the VM is one made for this step and removed after the publication, its snapshots with it, and a credential among the values is replaced afterwards if the principal wants it out of reach;
   - **what the session does with them:** it reports where a value was found (commit, file, line), without repeating the value in what it posts or commits.
6. **Identity:** the bot's name with the bot's address (answer 13; a change is the principal's).
7. **The token:** for one VM, the selected fork only, with an end date (`design/design.md`, section 2 [D 15; D 37: 99; D 76: 174]; `design/plan.md`, section 9; confirmed by answer 71: "Yes!"). The first runbook has all repositories and no end date, and keeps its text as the record of run 0.
8. **The checks of reach** (skills#3, point 4; the first runbook's step 6): the push address of upstream disabled in the clone, `gh repo set-default` to the fork, a dry-run push upstream refused.
9. **Pull requests:** the principal opens them from the ready link of piece s2 [D 50: 131; D 53: 134]; the hand-over names the base repository; after a merge the agent checks that the commits are on the principal's `main` before the branch goes; how a merge into the fork is undone (comment of 2026-11-22). That `uellue/energymanager` pull request 1 shows the bot as author is history (answer 14).
10. **Lists on the workstation that must name the repository** before its first VM (W10-8): none for now. devvm keeps no list of remotes by hand: at the first `create` from the repository's remote it asks whether the remote is trusted and remembers the answer for that content of `.devvm/` (answer 75, a trial; piece d3), so the runbook says to expect that question. The what-is-what list and the watcher's forks are named as later.
11. **Left to the principal, with a line for the result:** the rules on `main` [D 50: 126]; the Actions settings, read once (`design/plan.md`, section 8).
12. **A brief for the first session** (W10-19), as a short text in the runbook to paste into the chat: the history is not public yet; which name and address; rebase, not merge; which scan ran.

Left out, and said so in the runbook: a deployment host (skills#3, point 6 and the rule "only merged code runs on it"), since [D 94: 236] lets the agent test-deploy and the two do not agree; a colleague's variants (I2-g, later); `gh` from GitHub's own package source, which is the enrolment's (answer 1).

### Decided, and by whom

- **The scan runs in a VM with the values handed to it** (the principal, answer 71). The walk-through had found that every way costs a principle (W10-20); the earlier lean of this brief, a scan on the workstation, is not taken.
- **The token is one per VM with an end date** (the principal, answer 71).
- **How the values reach the VM, and that the VM is removed afterwards,** is an agent's proposal that follows from the answer: a file copied in (devvm's copy command, piece d5, once it exists; until then as the first runbook moves files), since the design keeps secrets out of a VM's window [D 106: 265, a trial] and a suspect or spent VM is rebuilt, not cleaned [D 1, 24].

No question is open.

### Accepted when

- Every step of wt-10's first half has a step here or a line "not here, because".
- Each step ends with what to look at and the result to expect.
- A fresh agent that is given only the runbook and an invented project lists the steps in order, who does each (the principal, as the bot, an agent) and where it had to guess; its guesses are fixed.
- `./check.sh` passes once piece c exists. The principal reads it: most steps are theirs.

### Not verified

- No step was run. GitHub's pages for the fork's settings were not opened; the first runbook's wording of them is from 2026-11-20 to 11-30.
