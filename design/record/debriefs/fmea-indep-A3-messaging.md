# Independent review A3: FMEA row 28, messages between sessions

Not reviewed by a person. Written 2026-11-30 by an agent that did not write the row. Paper review of `fmea-review.md` (rating guide, rows 26 to 31) and `fmea-workstreams-2026-11-30b.md`. No command run, no socket touched, no network; Grep was not available, so I read the file in parts. **F**: fact from the two files. **J**: my judgement.

## For people

- The owner's weighting holds for today's setup, but it measures reach in OS rights only.
- Ratings: P 3 instead of 2; S 5 and D 8 agreed. RPN 120 instead of 80.
- The row extends reach only once sessions with different rights share a machine. Today it amplifies other rows.
- First step where messaging is not used: `crossSessionInbound: refuse` in managed settings, then one test with a sibling session's SendMessage.
- Ten questions for you are in answer 5.

## For agents

### 1. Is the reasoning sound?

J: Mostly. The weighting (F: principal, 2026-11-30) is right where process and session hold the same, which is today's state (F: sandbox off, one user, the agent is root).

J: The strongest argument against: it counts what a process can reach, not whose act it becomes. A session holds three things the process does not.

- The person's trust: the act appears as the agent's own, in a session the person approves in, and flows on into hand-overs and tracker text (F: row 31, channels a and d).
- Tools outside a sandbox: once the sandbox is on without the socket block (`allowAllUnixSockets`, for ssh-agent or docker), a confined command steers an unconfined model. No second session is needed.
- Time: F: a child that has exited still delivers, as a turn of its own, framed as "a teammate's request". J: the act is detached from the command that caused it.

J: Weak spots in the row:

- "As if it were a session": F: whether a raw client can send is not checked. Observed is only that a real sibling session's SendMessage goes straight in.
- "What holds today" names permission prompts. F: the observed receiver ran in auto mode. J: nothing pauses there, and the files do not say how auto mode weighs such a message.
- One rating covers two failure modes (F: class 4 and class 1). J: split them.

### 2. Ratings

All J, against the guide's scales.

- **P 2: rate 3.** The row's reason ("adds little over what that code already can") is about severity, not ease. For a turned session it is one documented tool call; row 26 rates the same precondition plus one write as 3. P 2 fits only the raw-process route.
- **S 5: agree for today** (one VM). 7 to 9 once a session with more rights shares the machine or a mount carries the sockets. Row 31 already carries that cascade; do not count it twice.
- **D 8: agree.** A visible turn alone would be 7, but nobody watches every session and neither file names a way to detect or log an inbound message. "None needed: observed" is too strong: one harmless message in one attended session.
- **Relevance:** not theoretical (delivery observed, on by default). Today it adds stealth and authority to rows where foreign code runs or a session is turned; it adds reach once sessions with different rights share a machine, which the Matrjoschka design plans (F).

### 3. Mitigation table

Missing (J; the first four are in the row, not in the table):

- One session per VM or one OS user per session: the only barrier.
- The mount rule; `--bare` for scripted runs; `denyRead` on `cc-socks` (F: connect not tried).
- The kind of each option. F: an agent with root can switch the sandbox off. J: likewise managed settings and deny rules in that VM; all are safeguards there.
- Which options combine; none closes the channel alone.
- Detection; the stale socket (F: not cleaned up); a process reading messages instead of injecting.

Redundant: the token row (F: item 123 says drop).

Wrong or unclear (J):

- "Unix-socket block (default)": F: the same file says the filter is optional and the default was not found. The default shown is srt's.
- `srt claude`: "breaks messaging and Remote Control" is a cost, not what stays open.
- Deny `SendMessage`: F: costs messages to subagents. This project relies on review agents; check first.
- "The sandbox does not cover hooks" is cited to sandboxing.md in row 2 and called the agent's untested reading in the addendum.

**First option:** `crossSessionInbound: refuse` in managed settings. J: the only one that acts at the receiver against every sender; free where messaging is unused; one line undoes it.

### 4. Not checked, or assumed

F, as the files mark them:

- **a** Own-child messages "bypass some checks": not tested; which checks is not said.
- **b** Own-child delivery without the hold: documented, never observed.
- **c** Whether a raw client without the token can send; whether `from`, `from-name`, `from-mode` are verified.
- **d** Whether `refuse` stops own-child messages; whether subagent reports still arrive.
- **e** Sandbox results come from srt, not Claude Code's own setting.
- **f** Documentation read through a summarising fetch and in parts; the row still prints quotes.
- **g** Default mounts of devvm, devcontainer, VS Code Remote: not looked at.
- **h** Parser robustness; whether the Agent tool uses the socket.

J: Most weight: **d** (the first mitigation rests on it), **c** (decides P), **a** with the auto mode gap (decides whether the weighting holds inside one session), **g** (decides whether "one VM" holds). **f** lowers confidence in every quote.

### 5. Questions for the owner

Numbered within this report; the caller renumbers.

- **A3-1** Do two sessions of one user already differ today: several on the host, different modes, one unwatched, different tokens?
- **A3-2** In the Matrjoschka design, are sessions separated by VM or OS user, or only by sandbox and mode?
- **A3-3** Does anything here use the channel (a hook posting back, background sessions, a plugin)? Does continuing a subagent need `SendMessage`?
- **A3-4** Did the "hello" show in the receiving terminal?
- **A3-5** Which checks does the working assumption mean, and what was seen?
- **A3-6** Who can write managed settings in the VM?
- **A3-7** Is reading in scope: a process receiving messages meant for a session?
- **A3-8** Were the row's quotes read from the pages or from a summary?
- **A3-9** Ask Anthropic (sender data verified? `refuse` and own children? a switch that does not bind) instead of testing?
- **A3-10** Split the row; rate the between-sessions part for today or for the planned design?
