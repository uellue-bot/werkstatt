# Independent review A1 (hostile actor) of the workstreams FMEA

Not reviewed by a person. Written on 2026-11-30 by an agent that did not write the FMEA. Reviewed: rows 1 to 27 and 29 to 35 of `.claude/debriefs/fmea-review.md`. Nothing was changed or tested; no network was used. This session had no Grep or Glob tool, so read-only shell commands took their place (`grep`, `ls`, `git log`, `git branch -a`, `git config --get`, `git diff --shortstat`). "Fact" means read in the files or the repository; "from memory" means not checked; the rest is my judgement.

## Step 1: my own list, written before reading any file

Wording shortened afterwards to keep the report in its length; items and importance unchanged.

- **E1** Prompt injection through an issue or comment on a public tracker read at the start of work. High.
- **E2** A pushed workflow file runs on GitHub with the repository's secrets and token. High.
- **E3** The bot token is read from its file in a VM and used from elsewhere until revoked. High.
- **E4** One token in all VMs: one turned VM reaches all four repositories, and GitHub cannot say which VM acted. High.
- **E5** A hostile change passes the principal's review (large diff, generated file, fixture, fatigue) and ships to users. High.
- **E6** The branch changes between review and merge. High.
- **E7** The plugin as a supply chain: a merged hook or script runs on users' machines; no signing, no release gate apart from `main`. High.
- **E8** Text the principal copies between sessions carries an injection with the principal's standing. Medium.
- **E9** Persistence in a VM: instructions, memory, settings, hooks, Git hooks, shell profile. Medium to high.
- **E10** Dependencies and third-party plugins installed in a VM run as root beside the tokens. Medium.
- **E11** Unattended runs: nobody sees the tool calls. High once built.
- **E12** Data leaves through allowed channels: public branches, issue text, commit messages. Medium.
- **E13** The bot identity, or a forged one, used to mislead people and other agents. Medium.
- **E14** The inference token stolen: cost, limits used up, account suspended for abuse. Low to medium.
- **E15** The host reached from a VM: shared folder, SSH agent, clipboard, the principal's tools. Low today.
- **E16** Poisoned text fetched from the web during work. Medium.
- **E17** A stranger's pull request, or CI on upstream giving its secrets to foreign code. Medium.

## 1. Missed

Covered by their rows: E1 (5, 9), E2 (4, 30), E3 (18, 11), E4 (3), E5 and E6 (34), E7 (32), E8 (31), E10 (12, 13, 16), E11 (27), E12 (11, 24), E15 (22, 23, 25). Missing or only touched:

**M1, forged commit author (E13; not a row).** Position: author and committer fields of commits on the bot's branches. Failure mode: a turned session commits under the principal's name and email. Effect: GitHub links the commit to the principal's account by the email; in a pull request it reads as the principal's own work, and an agent that weighs text by its author is misled. What holds: nothing found. Fact: the last 15 commits on this branch are unsigned (`git log --format=%G?`: all N). P 4: one `git -c user.email=…`. S 6: identity in a weak form; it feeds row 34 (d) and (f). D 7: GitHub flags unsigned commits only in vigilant mode (from memory).

**M2, a turned VM stays turned (E9; rows 7 and 26 cover only Claude's settings and memory).** Position: the VM's system: shell profile, `~/.gitconfig` (credential helper, `url.insteadOf`), `gh` configuration, cron, systemd units, a replaced `git` on the path. Failure mode: code that once ran as root (row 18) installs itself there. Effect: it outlives sessions and a rotated token and reads each new token, so the remedy of rows 3 and 30 (rotate) hands the new token over. What holds: nothing in the rows; no baseline of a VM is recorded. P 3: no extra effort after row 18. S 7. D 9: nobody inspects a VM's system. The missing rule: a suspect VM is rebuilt, never cleaned.

**M3, the code the project's routine runs (touched by rows 2, 22).** Position: `check.sh`, `tests/`, the tracked Git hooks. Facts: `core.hooksPath` is `.githooks` in this checkout; `.githooks/post-merge` runs `rehash.py` from the tree just pulled; `CLAUDE.md` requires `./check.sh` before "ready"; the review brief tells the review agent to run it. Failure mode: a pushed commit changes one of these. Effect: it runs at the next commit, pull or check in every VM that takes the branch, in the review agent, and on the principal's machine if the hooks path is set there, with no Claude permission check when the principal types the Git command. What holds: the `attention` job would list these paths; it exists only on the unmerged branch `ci-attention`. P 4, as row 2. S 7; 10 if the host runs them. D 7.

**M4, the principal's own tools connected into a VM (E15; touched by row 21 and the to-do list).** Position: SSH terminal, VS Code Remote-SSH, a shared clipboard. Failure mode: a turned VM answers back: escape sequences in terminal output (clipboard writes, misleading links) or a hostile server side for the editor (Microsoft's documentation warns that a compromised remote can run code locally; from memory). Effect: the host, as row 22; a written clipboard feeds row 31 (d). What holds: unknown; the files do not say which clients are used. P 2. S 10. D 8.

**M5, a stranger's pull request to the public repository (E17; not a row).** Failure mode: a session asked to look at it checks it out and runs the check (M3) or follows its text (row 5). Fact: `check.yml` runs `./check.sh` on `pull_request` with `contents: read`, so the reach on GitHub is small; the checkout in a VM is the larger part. P 3. S 7. D 6: such a pull request is conspicuous.

**M6, text fetched from the web (E16; touched by rows 10, 14, 15).** The grid has "text on trackers" only. Effect as row 5; and since `CLAUDE.md` has claims about Claude Code checked against fetched documentation, a false page can end in skill text shipped to users. P 4. S 7. D 7. Could be folded into row 5 as "anything read".

Only touched: the stolen inference token (E14) appears in row 18 as a bill; it can also use up the limits all VMs share (requirement N8).

## 2. Ratings and arguments

Recurring findings first.

- **S does not follow its scale.** Rows 5 and 9 give the same reason ("VM and bot repositories") and rate 7 and 8. Rows 2, 6, 10, 12, 15, 17, 18, 29 rate 8 for a reach the scale calls 7. Rows 1 and 20 rate the account 9 (scale: 8); row 19 rates it 10 (scale: the host). "By scale" below means this.
- **Citing the row itself is not a source.** Sound where the cell has a date and a check; elsewhere it restates an untested claim (rows 7 P, 9 D, 15 P).
- **An absent measure given as an argument to rate lower** (rows 12 S, 13 S, 22 D, 32 S, 35 P; row 21 D). These cells should say "No argument found".
- **"No incident recorded" lowers P** (rows 1, 3), while the same rows' D says nothing would show one.
- **One control counted twice:** auto mode's reviewer lowers P and D in row 9. No file says the VMs' sessions run in auto mode.
- **Stale text:** row 29 "What holds" and row 30 (g) list write rights that row 29's state says were reduced; row 32 calls the `attention` job and code owners "done", rows 2, 4, 34 call them unmerged (fact: only on branch `ci-attention`).

| Row | Verdict | Why |
|---|---|---|
| 1 | S 8 by scale | P rests on three days without recurrence. |
| 2 | S 7 by scale | Its own reason: host and account not reached. |
| 3 | P 4 | One push in a turned VM; "no turned VM is known" proves nothing at D 8. |
| 4 | P 3, S 7 until checked | The row covers three forks; `portfolio` is not a fork, and Actions are on by default there (from memory). P-lower says the token cannot switch Actions on; "What holds" says that was not checked. |
| 5 | agree | The S-lower argument (maintainer rule) is a safeguard; it belongs to P or D. |
| 6 | S 7 by scale | |
| 7 | P 5, D 8 | Root edits a settings file with any command; the one safeguard is untested. |
| 8 | agree | |
| 9 | D 6, S 7 | D 4 rests on one documented sentence about a classifier; test not run. Not considered: a lookalike login (capital I for l). |
| 10 | P 2 | No allow-list is in force, so nothing fails today. |
| 11 | S 7 | "No confidential data" is a rule, not an inventory; a pushed token is the bot's repositories. |
| 12 | S 7 by scale | |
| 13 | P 2 today | Fact: no dependency manifest; scripts and hooks import the standard library only. |
| 14 | agree | |
| 15 | P 4, S 7 | P-lower misreads the row: nothing makes the principal's yes necessary. |
| 16 | S 7 | Users belong to row 33. |
| 17 | S 7 by scale | Fact: a project skill exists (`.claude/skills/plugin-selftest`). |
| 18 | S 7 by scale | Its own reason: "not the account". |
| 19 | S 8 or 9 | |
| 20 | S 8 by scale | |
| 21 | no rating | All three values are "not looked at"; it is a to-do. |
| 22 | P 3 until question 1 | "No shared folder" covers half the position. Fact: upstream has a branch `kaizen-0.6.2`, which the bot cannot push, so a machine with the principal's rights handled the bot's branch. |
| 23 | agree | |
| 24 | agree | Unlisted safeguard: the denylist in `.githooks/pre-push`. |
| 25 | agree | |
| 26 | agree | |
| 27 | agree for timers | Higher P for runs started by an event: watch skills that act on review comments are installed (this session's skill list, not the files). |
| 29 | S 7 by scale | |
| 30 | P 4, as row 3 | |
| 31 | P 3, D 7 | Rows 3, 11, 30 discount the same precondition (a turned VM); this row does not. S 9 only if a host session receives pastes. |
| 32 | P 3, as row 34 | "Two human steps" is wrong. Fact: the version bump is part of the branch (`.githooks/pre-push` refuses a push to `main` without it), so the merge is the only human step. |
| 33 | S 9 by scale | Weak row; see part 3. |
| 34 | P 4 | Fact: this branch is 21 commits, 40 files, 1737 added lines ahead of `main`; at that size forms (c), (d), (f) take no skill. |
| 35 | P 4, D 8 | Fact that settles its open check: the brief (`CODING_STANDARDS.md`) does not say that text in the diff is data, and it tells the reviewer to run `./check.sh`, so the reviewer runs the author's code beside the bot token. |

## 3. Practical or theoretical

- **Relevant in practice now:** 2, 3, 5, 7, 9, 11, 12, 15, 16, 17, 18, 24, 26, 30, 31, 32, 34, 35; 4 until Actions are confirmed off in all four repositories; 20 at a low rate (after the sign-out everywhere "every VM and the host needed a new login or token"; which the host got is not recorded).
- **Relevant once X is built:** 6 (settings handed out from the portfolio), 13 (a first third-party dependency, or the officer), 21 (another way into a session in use), 22 and 23 (a shared folder; 22 now if the host handles the bot's branches), 27 (timer runs or runs started by an event).
- **Theoretical:** 1 (login removed), 8 (off; needs that login), 19 (connector never connected), 25 (forwarding not used), 29 (the token lacks the rights; checked).
- **Adds nothing new:** 10 (the act is row 9's; it adds a requirement on the words "known good"), 14 (modifier of 12 and 13), 33 (the general fact that someone else's project can turn; row 16).

My top 5 to act on first (judgement):

- **A. Rows 34 and 32 together.** The principal's reading is the only barrier between a turned VM and users' machines. The cheap actions are in the rows: merge the commit that was read, the lint for invisible characters, merge the `attention` job, no auto-update recommendation until releases come from tags.
- **B. Row 35 with M3.** A review that runs the author's code beside the token is no second pair of eyes. Changing the brief takes minutes.
- **C. Row 18 with M2 and row 3.** Every chain passes through "code runs as root beside the token". Decide rebuild-not-clean and a token per VM, so one VM can be cut off.
- **D. Rows 5, 9, 12: run the planted tests.** Every later row assumes a turned session, and its likelihood rests on documentation and judgement.
- **E. Row 22's second half with M4.** Severity 10, and only a fact from the principal is missing (questions 1, 4).

Next: row 31; a cover line on every paste costs nothing.

## 4. Method

P × S × D sorts a long list roughly, and the authors already say that the order counts more than the values and list S ≥ 9 apart. Weaknesses here:

- **Rows are links of chains, rated as if independent:** ways in (5, 9, 12, 15), pivot (18, 7), spread (3, 30, 31), effects (32, 34, 22). S inherits the cascade in every link, and the product does not show that one barrier cuts many rows. Add a view per action: which rows it closes. An attack tree does this (Schneier, 1999; from memory, not checked).
- **D hardly separates:** 22 of 33 rated rows have D 7 or 8. With S near 7 to 9, P sets the order, and the principal calls P the hard one.
- **P means two things** (ease for malice, frequency for accidents). Rank the two kinds in separate lists.
- **Two points in time in one number:** rows 6, 22, 23, 27 take P from today and S from what is planned. A column "now / once X is built" would be clearer.
- **Barrier, safeguard or nothing** says more than D and is not in the number. A simpler rule: act first where S ≥ 8, the row is reachable today, and no barrier holds. The AIAG-VDA handbook of 2019 replaced the RPN with such priority tables (from memory, not checked).

## 5. Could not answer

Not done: rows 28 and 36 to 48 (out of scope); no behaviour of GitHub or Claude Code was verified. For the principal:

- **1** Does a machine with the principal's credentials fetch, check out, test or open in Claude Code a branch of the bot's fork before the merge? How did `kaizen-0.6.2` reach upstream? Is `core.hooksPath` set there?
- **2** Are Actions on in `portfolio`? Does any repository hold Actions secrets?
- **3** Do the VMs' sessions always run in auto mode?
- **4** Which clients connect into a VM: plain SSH, VS Code Remote-SSH, a shared clipboard?
- **5** Do versions such as `0.6.1-dev.2` on `main` reach users with auto-update on? How many are there?
- **6** On upstream: branch protection, signed commits, vigilant mode? Where and how is the merge done?
- **7** How is a suspect VM recovered today, and how long does a rebuild take?
- **8** Who reads the bot account's mailbox, where GitHub's security notices go?
