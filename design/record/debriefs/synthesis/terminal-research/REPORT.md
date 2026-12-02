# The terminal as a crossing: report of the research (private)

Written by the agent on 2026-12-02, in the session the principal started with `TERMINAL-RESEARCH.md` and a ceiling of $20. Not reviewed by a person. Research from published sources only: nothing was tried, no sequence was written or sent anywhere, no setting of any machine was looked at; nothing was written to GitHub, nothing in the skills checkout was changed, the public copy was not touched.

## For people

43 published pages were downloaded and read at the passages used. An agent that wrote none of it checked about 35 quotes, found all standing, and found 30 points in what was built on them; all are taken in.

**What is well understood**

- A terminal obeys the text it shows. Sixteen classes of effect are published (`classes.md`), the first in 2003, most of them documented features and not errors. The paper of 2023 names this very case: whoever is root on the machine one logged into can reach back, given a terminal with a weakness.
- Defaults differ from program to program: what one terminal has switched off, another has on. Nothing can be said about a terminal that is not named.
- `screen` separates nothing: its manual documents a string that goes "directly to the host terminal without interpretation" and names no switch. tmux from version 3.3 does not pass through by default; the paper's word is "some protection". By the sources that covers pass-through, clipboard writes and titles; not links; and tmux has had an error of its own in reading output.
- No setting stops a faked prompt or a faked "connection closed". The sources offer a mark that the far side cannot draw (PuTTY's idea) and the habit of expecting no prompt.
- The same channel has other doors: `cat` on a VM's file, git and GitHub CLI printing what came from elsewhere (GitHub CLI cleans all of it only since 2.97.0, of this year), a recording that is replayed.

**What applies here**

- Whether anything stands between a VM and your laptop's terminal depends on where `screen` runs (263). On the workstation it is the kind that passes through; only inside the VM, there is no layer at all.
- Not known for lack of facts: what your laptop's terminal does with the clipboard, with queries, with a paste and with links (262).
- Open either way: a faked prompt (A17 of Part 1's check), and a recording shown again once recordings exist (A9 of Part 5's check).
- A line of Part 1 lists a tmux setting among today's terminal habits; by the record you use `screen`, which has no such setting.

**Facts only you have**

- **262** Which terminal program runs on the laptop, and on the second machine that attaches, in which version?
- **263** Where does `screen` run (workstation, inside the VM, or both), which version on the workstation, is there a `.screenrc`? Is tmux installed there, in which version?

**Decisions**

- **264** The layer on the workstation. (a) tmux 3.3 or later there, five options set explicitly, `devvm ssh` inside it, tried together with the two tests of issue 8; (b) `screen` stays as it is. Lean: (a). Strongest argument against: a tool used daily changes, and tmux then reads every VM's output on the machine that holds tokens and logins, with "some protection" as the most the sources say.
- **265** A rule for secrets. (a) into the design: a VM's session never has a reason to ask for a passphrase or password of yours, such a request is a flag, and yours are typed only in a window that has shown no VM's output; (b) no rule. Lean: (a). Against: nothing enforces a habit, and it may be read as a guard.
- **266** A mark the VM cannot draw. (a) a new issue on devvm: `devvm ssh` names its tmux window from the host's side; (b) none. Lean: (a), and only with 264 (a). Against: PuTTY's own page says a mark helps the one who looks, and it is built for a case nobody has hit.
- **267** Recordings. (a) a line for Part 5's building: a recording is read as a file with control characters shown, or replayed inside the layer of 264, never into a bare terminal; (b) left to the building. Lean: (a). Against: a full-screen session is unreadable as a file, so in practice this hangs on 264.
- **268** Filing, as worded in `proposed-issues.md`. (a) the comment on `uellue-bot/werkstatt` issue 8 now, and the devvm issue if 266 is (a); (b) both wait for the plan. Lean: (a) for the comment. Against: you took issue 8 apart from the design (round 79) and this ties it back; both trackers can be read by others.
- **269** What did you see of the model's safeguards in this session? Visible to me: no refusal and no denied call; the cost script lists this session under Fable 5.2 and the check under Sonnet 5.5.

**Where it goes**

- To the plan: the answers to 264 to 267; the laptop's terminal checked against `defences.md` D1 once 262 is answered; the correction of Part 1's line.
- To the round that looks at today's states (233): the read-only checks listed in `for-this-set-up.md` (versions of `screen`, tmux, git and GitHub CLI; how `screen` is installed).
- Not done: how Claude Code treats control characters in what it draws; terminals other than xterm, PuTTY, kitty and Windows Terminal; GitHub's web view; a search for a filter made for live sessions. The long pages were searched, not read through.

## For agents

### Where things are

All in `terminal-research/`:

- `classes.md`: the sixteen classes, each with its effect, the components that take part, and sources.
- `defences.md`: the nine measures D1 to D9 with kind, reach, cost and what they break; at its end, what was taken in from the check.
- `for-this-set-up.md`: private; the chain by the record, the state per class, the missing facts, the checks for a later pass, the proposals P1 to P5.
- `sources.md`: every source with its address, the date and how far it was read; what was only found; what was not looked for.
- `pages/`: a text copy of each source without control characters, named by its id. `check_quotes.py` looks the files' quotes up in them (99 found; the rest are quotes of the record or passages the script cuts wrongly, checked by hand).
- `check-brief.md` and `check.md`: the independent check and its report. `proposed-issues.md`: the two texts for the trackers, not filed.

### How the leans of the brief were followed

- Research only, classes and not recipes: as agreed. The files name features by the names their manuals use and give no sequence; the copies in `pages/` hold the sources' own examples as text.
- Sources read, not remembered: as agreed, with one limit stated in `sources.md`: long pages were read at the passages found by search. Thirteen advisory numbers came from memory and were then read in the database's record.
- Nothing private in a request to outside: as agreed; the searches and downloads carry general terms and public addresses only.
- The check on Sonnet 5.5, in stages, no further agents: as agreed. Deviation: the session gave the check a script that looks quotes up, to keep it within budget; the brief told the check not to trust it and to verify a sample, which it did.
- Budget: see below.

### What the check changed

The quotes held. What changed is the reach claimed for measures: tmux was credited with six classes and keeps three by the sources (two more are marked as derived, links are taken out); "off by default in many programs" became a statement per program, with "not found" for Windows Terminal; paste protection and current versions are no longer called barriers; a pager's default was said to show hidden text and does not in the case the 2023 paper names; the files said in places that `screen` runs on the workstation, which the record does not say in the principal's words. One effect was missing and is added: output that runs `screen`'s own commands where multi-user support is compiled in.

### Cost

Measured with `walkthroughs/cost.py` at list price: $3.68 after finding and reading the sources, $5.62 after the files, $7.69 after the check (the check itself $1.23). The figure at the end of the session is in `RESUME.md`.
