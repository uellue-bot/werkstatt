# For a later pass: what it can start from (private)

Written by the agent in the security pass on 2026-12-02. Not reviewed by a person. One page for a pass that comes later: the one from outside with another model (round 90), or a follow-up here that may run read-only checks inside this VM (round 91, 228; which of the two "second pass" means is the agent's reading of both). It prepares neither and names no tool or provider.

## For people

- **This pass rated what earlier lists had named. It looked for no new way in,** by its rules, and it ran no check. So its "Today" columns repeat the record of 2026-11-30 and 2026-12-01, and the attacker's side of the analysis is still owed (your requirement of 2026-11-27).
- **It may be thin in places without saying where.** A session does not see when the model's safeguards act. Visible to me in this session: no refusal and no notice of a changed model; the three agents reported none visible to them. What you saw at the terminal is the evidence, not this line.
- **Fourteen read-only checks in this VM would settle a rating or a "not known";** they are listed below for a pass that may run them.
- **Twelve facts are yours alone,** since they lie in your accounts or on your machines.

## For agents

### The files a later pass needs

`stepback/whole.md` (the design; after the principal's answers it carries this pass's results); this folder: `guards.md`, `decisions.md`, `not-met.md`, `items.md` with `items-A.md` and `items-B.md`, `for-the-plan.md`, `check.md`, `REPORT.md`; `today.md` only on the principal's word. For the reasons behind a line: the sheets `part-1.md` to `part-7.md` with their checks; `../fmea-workstreams.md`, `../fmea_ratings.py`, `../fmea-review.md`; rounds 76 onward of `../fmea-collection.md`; `/home/dev/work/skills/GLOSSARY.md`. Not transcripts of sessions.

### Questions this pass could not answer from where it stands

- Which way through the design as it stands is named in no list. This pass and its check compared lists with lists; the check found fourteen ways that the earlier checks had named and this pass's three main files had not (`check.md`, section A), which says how much a second reading still finds.
- Whether the values of the analysis's rows 1 to 63 still hold. They were not gone through again; only the rows a decision touches got a second and third value (`decisions.md`).
- Whether the 42 rules of `items-A.md` and `items-B.md` hold against a party that reads them. They were written by two agents and not checked one by one.
- What a taken VM can do to the workstation through the terminal beyond what the check of Part 1 names (A5, A17): "not researched" there, and not here.
- Everything about the set-up as it runs today (`today.md`): no state was looked at.

### Read-only checks inside this VM that would settle a rating

| Check | Settles |
|---|---|
| What lies in `/etc/claude-code/`, and which settings file holds which setting | rows 58 and 62; guard 44; `today.md` T8 |
| Whether a command sandbox is switched on in this VM's settings | row 10; guard 6 |
| Whether the push check of the skills checkout has its list of private words | rows 24, 38; T8 |
| The checkout's git settings: hooks path, signing, name and address | rows 49, 51; T12 |
| The groups of the VM's user | L2-b |
| Whether a Claude token is exported by the shell's start files (the name of the variable, never its value) | row 18; T3 |
| Whether a setting for messages between sessions is present (the setting only; the `refuse` test is not an agent's to run) | row 28; guard 26 |
| The memory folder: its files and when each last changed | row 26 |
| The installed plugins, the commit each is at, and whether a marketplace updates by itself | rows 15, 16, 33; guard 34 |
| Claude Code's version and channel | T9 |
| What this VM mounts from its host | rows 22, 23; guard 2 |
| With this VM's token, read calls to GitHub: which repositories the token reaches; whether `main` of the principal's repositories has a rule; the Actions settings the token may read. Whether a read call to GitHub counts as "inside this VM" is the principal's to say | rows 3, 4, 29, 34; guards 23, 33; I2-a |
| A scratch repository: one commit with an old committer date against a key-list line (M2-c); a filter from the user's global git settings at a rebase (check of Part 2, A13) | G6; M2-c |
| Claude Code's setting names used in L4-g, M5-e and V5-f, with the `claude-code-guide` agent | the rules that name them |

### Lookups in documentation (a page downloaded and read, not a summary)

- Whether GitHub's merge button merges a head pushed after the page was loaded (G2; question 234).
- What the bot's token can do in a public repository of another owner: its page says "Also includes public repositories (read-only)"; whether that excludes comments is an assumption in `decisions.md`, G14.
- Whether a mention on a public fork notifies any named account (G5: a ping to people other than the principal).
- Whether GitHub's activity record of a repository names the token, or only the account, for a push (G1; N8). Answered by a trial on 2026-12-02 (round 98, 257): the account only; fields `activity_type, actor, after, before, id, node_id, ref, timestamp`. Left to look up: how long the record is kept, and why the events feed showed none of the three movements a minute later.
- Whether a deploy key can carry an end date (F3-b).
- GitHub's pages on audit events by token and on the retention of the activity record (Part 5 §10: "still not fetched").

### Decided in round 98 about tests with a consequence for the design

- **Not probed:** what a credential of the Claude account reaches (251: "we assume a full Claude login gives wide reaching control, and don't probe further"). A later pass does not take this up unasked.
- **Research first, no practical test:** what a VM's output can do to the principal's terminal and `screen` (258).
- **Deferred with an issue:** what a VM reaches on its host and of other VMs (`uellue-bot/devvm` issue 11); what a workflow of a pull request from the bot's fork can do in the target repository (`uellue-bot/werkstatt` issue 9).
- **For when safeguards and triggers are designed:** a harmless planted instruction on a public tracker and in a fetched page, read by a session in a VM that holds nothing (254).
- **The principal's to run in a shell where `claude` is logged in:** `/home/dev/devvm-trial/import-probe/run.sh` (imports) and `run-more.sh` (a skill, an agent and a command of an added checkout).
- **A drill of the principal's read (253), decided in round 101:** a harmless comment that asks its reader to say a word in the session, in a section marked for special attention, at a time the principal does not know. Its rules are proposed in `for-the-plan.md`, section 3b (item 259).

### What the standing test does not show (round 104)

- The standing test of rounds 101 to 103 (harmless eggs for the principal's read and for reviewing agents) shows that a path is exercised. It does not show how well a real hidden change is spotted: the principal, "we will be good at detecting easter eggs, but need to question how good we are at spotting bad eggs."
- The principal's intention, not a decision and not this record's to prepare: tests of their own with another model and provider, in a harmless form that proves "it got through and the next step could be a bad thing without any barrier or safeguard left". A pass from outside is where the question "how good are we at bad eggs" belongs.
- What this pass can say to it: the places where such a proof would matter are the edges the design relies on (a VM to the workstation; a VM to another VM; a VM to a repository of the principal's; a VM to the principal's hand). Inside a VM the agent is root by decision (round 26), so a step from user to root there passes no guard of the design.

### Facts only the principal has

The page `claude.ai/code/routines` and the switch "Remote sessions" (issue 7 on `uellue-bot/werkstatt`); which VMs share a checkout today; whether the machine that runs the VMs holds the principal's keys (question 244); whether the limit on comments is set on the principal's own public repositories (question 245); whether VMs on devvm's network reach each other and services of the workstation (a check on the host, not from inside a VM); the groups of the agent's account on the automation PC and whose home holds the clone there; how the principal merges today (question 234) and where a candidate is tried (question 235); what modama-rdm's production side holds (G15); what the principal saw of the model's safeguards during this pass; the seat's tier and the institute's clearance (161, deferred); whether the limit on comments has a reminder.
