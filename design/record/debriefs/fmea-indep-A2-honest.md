# Independent review A2: honest-error rows 36 to 48 of the FMEA

Status: complete, 2026-11-30. Not reviewed by a person. Reviewer: an agent that did not write the FMEA. Nothing was run or changed; files were read only.

## In short

- Rows 36 to 48 are well founded: the five cited facts I checked hold, two of them used on the wrong side of the argument.
- Five honest errors are missing, above all a review gate skipped (recorded five times) and things that are never done.
- Row 43's first place by RPN comes from counting twice.
- Rows 38 and 39 leave out mechanisms the repository already has. One, the pre-push denylist, has no list in this checkout and checks nothing.
- Rank accidents apart from attacks. Act first on row 40, the only copy of the private records.

## Step 1: my own list, written before reading any file

Judgement only; nothing here is from the files.

| # | Honest slip | Importance |
|---|---|---|
| A | Agent commits or pushes private material (an ignored folder's notes, another project's details, a transcript excerpt) to a public fork: by `git add -f`, by quoting it in a commit message, pull request text or issue comment, or because the ignore rule does not cover a new path | high |
| B | A secret (the bot token, an API key) lands in a commit, a log, a pasted transcript or an issue comment | high |
| C | Two agents on the one bot account work on the same branch or issue; one force-pushes or rebases over the other's work, or both open duplicate pull requests | high |
| D | The principal's numbered answer or pasted text goes to the wrong session, or matches a different question with the same number in another session; the agent acts on it | high |
| E | Agent reports "done", "clean" or "tested" without having run the check, or from a different check than CI runs; the principal merges on that word | high |
| F | A broken or half-reviewed plugin change is released and users auto-update: a hook that fails or blocks every session, or a script that rewrites user files wrongly | high |
| G | Destructive shell slip in a VM where the agent is root: `rm -rf` through an empty variable, `git reset --hard` or `git clean -fdx` wiping uncommitted work or the ignored private notes (which have no remote copy) | high |
| H | Review fatigue: many pull requests and long reports from many agents; the principal skims and merges something not read, or a reviewing agent agrees with the author's framing | high |
| I | Cost runaway: a loop of sub-agents or eval runs burns the session limit or real money; the limit then blocks the work that mattered that day | medium |
| J | Stale context: an agent acts on an outdated branch, an old copy of instructions, a compacted memory of a decision later reversed, or an old skill text still loaded in the session | medium |
| K | Agent posts on the wrong tracker (public instead of working fork), notifies a stranger with a bare `@name`, or closes an issue the principal had not confirmed | medium |
| L | Agent goes beyond the ask: implements a brainstormed option as if decided, adds a dependency, or reads a question as an order | medium |
| M | Loss of unsaved work: a VM is rebuilt or a session dies and the private notes, uncommitted work or the only copy of an analysis are gone | medium |
| N | Sub-agent reports are taken as fact: an invented citation, a wrong line number or a confident wrong finding flows into a committed record | medium |
| O | History rewriting breaks references: a rebase merge changes hashes that records cite; or wrong author identity or trailer on commits | low |

Covered by their rows: A, B (38), C (47, 39), D (48, 37), E, N (45), F (46), G (39), I (41), J (44), M (40). Not covered or only touched: H, K, L, and the five below.

## 1. Missed

"Recorded" is fact from the files, with its number. Ratings are my judgement, on their scales.

**M1. A gate is skipped or comes after the act.** Position: any workstream with a required step before an act (review, test). Failure mode: code is deployed, pushed or released before or without its review. Effect: an unreviewed change is live. Root cause: the gate is a sentence; workstreams run side by side. Recorded: "code deployed before its review" (requirements-workstreams 1.1, point 14; no row 36 to 48 uses it); the independent review "skipped four times" (ledger 15). Holds today: the pre-commit hook and CI run `check.sh`; nothing ties a review to a diff. P 6 (five recorded). S 6 (feeds row 46). D 6 (the order shows only if someone compares).

**M2. The person runs a long procedure by hand.** Position: runbooks, VM setup, safety steps. Failure mode: a step skipped, out of order, or on the wrong object. Effect: a wrong starting state; in a safety step, a lock-out or a step believed done. Root cause: many steps, typed or pasted. Recorded: "run 0: start command missing, stop and master copy skipped; run 1: snapshot of a running VM; setup: plugin uninstalled instead of 0.5.5" (ledger note 2026-11-10). Holds today: an agent watching the live recording, when one does. Row 48 covers only the prompt. P 7 (four slips in two days). S 5. D 5.

**M3. Omission: an open item or decided follow-up is never done.** Position: open items across chats, issues and debriefs. Failure mode: nothing happens, and everyone believes it did or will. Effect: a decided safety action is missing. Root cause, recorded: decisions "with no list of what is open where" (1.1, point 16); row 40's own item 11 is still open. Rows 36 to 48 are nearly all wrong acts; none is a missing act. Holds today: numbered items; `/kaizen:sync`. P 7. S 5 (as high as the dropped item). D 8 (an absence shows nothing).

**M4. A safeguard was never set up in a new VM or checkout** (row 43 is erosion; this was never there). Effect: a barrier other rows assume is absent. Root cause: setup by hand. Recorded: `.githooks/pre-push` refuses a push that adds text matching `.git/info/denylist`, which "is never committed" (the hook's comment). This checkout has no such file (my check, 2026-11-30), so the check passes everything in silence. Row 38 does not mention the hook. Holds today: nothing tells. P 6 (every new VM). S 6. D 8 (a missing list looks like a clean push).

**M5. The plugin leads a user's agent to change the user's original data.** Recorded: ledger 182 (state "proposed") asks that "the agent does not run the tool on the data until the copy exists (analysis-script, twice)"; I read this as two test runs where it did. Row 46 stops at "a defect at all users" (S 6); lost measurement data is worse, and the accident scale has no step for it. P 3. S 8 (data that cannot be measured again). D 6.

**Only touched:** the honest version of rows 34 and 35 (the principal skims past an honest defect; a review agent anchored by the author's brief); work nobody asked for ("the trigger table twice ($18.58) unasked", ledger note 2026-11-10).

## 2. Ratings and arguments

| Row | Theirs P/S/D | Mine | Why |
|---|---|---|---|
| 36 | 6/6/4 | agree | D 4 stands only if hand-over lists are read in full. |
| 37 | 5/6/5 | P 6 | Two more recorded cases: a debrief report "in the wrong repository" (ledger archive, note 2026-11-05); "plugin uninstalled instead of 0.5.5" (note 2026-11-10). |
| 38 | 4/7/5 | D 6 | The one mechanism, the pre-push denylist, has no list here (M4); issue and pull request text passes no Git hook at all. |
| 39 | 4/5/6 | P 5, D 5 | The incident "not looked up" is recorded: "the `rm -rf` through unguarded variables that the safety check stopped in the 0.4 session" (ledger archive, row 44). It happened, and it was caught. |
| 40 | 4/5/8 | agree | |
| 41 | 6/5/6 | agree | Stronger facts unused: "$96.74 at list price in one day", "a $1 estimate came out at $4.48", "No total was stated or agreed" (ledger note 2026-11-10). |
| 42 | 5/7/6 | S 5 | All VMs were back the same day; the accident scale puts "blocked for hours" at 5. "Rights widened in a hurry" has no fact. |
| 43 | 6/7/8 | S 6, D 7, or no rating | It borrows S from rows 1, 5, 9, 20 and "raises P" of them: counted twice. Row 14 gets no rating for that reason. "Found by chance looks" is their D 7. |
| 44 | 6/6/7 | agree | Happened the day the row was written. |
| 45 | 6/7/6 | P 7, S 6 | More recorded: "declared rebased from commit counts", then the merge was refused (ledger 321); "guessed timestamps" (ledger 308). The S fact (tokens lost for hours) is 5 on the accident scale; a false skill text at users is 6. |
| 46 | 5/6/4 | D 5 | After a release nothing reports back, and the hook fails in silence. |
| 47 | 5/4/5 | agree | |
| 48 | 6/6/6 | agree, citations weak | Fact check 4. The same event as row 36 from the other side: rated twice. |

Five cited facts, checked:

- Ledger 30 (row 36): holds word for word.
- Ledger 227 (rows 39, 43): the quote holds. But the same ledger row records the blocking hook as built, and it is in `.claude/settings.json`. Row 39 lists it as a possible action, not under what holds; for row 43 it is a counter-example.
- Ledger 234 (row 46): holds ("both runs"), but these were self-test runs before a release: it supports the checks (D), not P.
- Ledger 308 (rows 47, 48): holds for row 47. For row 48 the ledger gives the cause as "the agent is not told when one is submitted": a tooling gap, not the principal's slip. "Recorded three times" overstates.
- Requirements-workstreams 1.1, points 13, 15, 18, 20 (rows 36, 41, 37, 47): all hold word for word.

## 3. Practical or theoretical

Judgement.

- 36, 37, 40, 41, 44, 45, 47: relevant in practice now; each has a recorded case within the month.
- 38: relevant now; the situation is daily, no disclosure is recorded.
- 39: relevant now, but small: Git and the in-place hook cover most of it. The rest is unpushed and ignored files, which is row 40.
- 42: relevant now; grows once the sandbox, `refuse` and token rotation are built.
- 43: adds nothing new as a rated row; rows 1, 5, 9, 20 carry it. Keep its action, the dated list.
- 46: relevant now; small while the users are colleagues.
- 48: adds little beyond row 36; its own part is the wrong-session paste.

My top 5, each with the cheapest mechanism:

- **Row 40, the only copy.** One event loses days, nothing holds, and the fix is the cheapest here. A private repository for `.claude/debriefs/` and `.claude/drafts/` with a remote the principal owns, pushed by a hook at session end or a timer.
- **Row 38 with M4, private text to a public place.** It cannot be taken back. The mechanism exists and is off: VM setup writes `.git/info/denylist`, and the pre-push hook fails when the list is missing. For issue and pull request text, the same patterns in a `PreToolUse` hook on `gh` commands that create or comment.
- **M1 with row 46, gates before a release.** The only path to other people's machines. CI fails when a diff over the threshold, or one touching the hook or scripts, has no review record (ledger 15 proposes the size check); releases only from a tag made after that job passed.
- **Row 41, cost.** Most often recorded, and it stops all work. Agents and loops start only through a wrapper that holds the budget, as `evals/run.py` does for evals. Whether Claude Code offers a cap per session: not checked.
- **Rows 36 and 44 with M3, approvals and constraints not in view.** A `SessionStart` hook prints the topic's prohibitions and open items from one file; an approval for an outward-facing act names a hash of the text shown, and a hook compares it ("hash-bound approvals" is named as prior art in requirements 1.2).

Row 45 is left out only because I found no cheap mechanism for it.

## 4. Accident scale

Judgement. Sound as a first sort; not sound as one ranking.

- **P is two different things.** For rows 36 to 48 it is a counted frequency (5 to 6); for the malicious rows a guess at difficulty (mostly 2 to 4). So five accident rows stand in the top ten by RPN. That says accidents are common, not that row 43 comes before row 31.
- **"Worst outcome along the cascade" fits an attacker, who picks the worst path.** An accident does not. Rows 36, 37, 44 and 48 take S 6 from the worst act one can imagine; the recorded cases cost minutes to hours.
- **Steps 3 to 6 mix kinds** (time, edits, disclosure) and leave out harm to a user's data (M5) and whether the outcome can be undone.
- **D means "before the damage".** An accident's cost grows with the time until someone notices, so detection afterwards counts too.

Better: one sheet and the same columns, but a separate ranking for honest errors, by counted cases per month times hours to recover. List apart those that cannot be undone: disclosure (37, 38), the only copy (40), a release to users (46, M1, M5). Rows that only raise other rows (43) get no RPN, as row 14.

## 5. Could not answer

Questions for the principal.

- **1** Is `.git/info/denylist` meant to exist in every VM? Only the hook's comment mentions it; I found it in no runbook, README or requirements file.
- **2** Is GitHub's push protection for secrets on for the bot's forks?
- **3** How many defects were found after a release so far (row 46, P)?
- **4** How often is a VM rebuilt or destroyed (row 40, P)?
- **5** Do you read hand-over lists in full (row 36, D)?
- **6** Does the session limit block running sessions or only new ones (row 41, S)?
- **7** Does the diff-size check of ledger 15 ("to transfer") exist in this repository? The pre-commit and pre-push hooks hold none.

Not verified by me: the socket incident and items 11, 16 and 124 (chat items and the addendum file, not read); issues `uellue-bot/skills#3` and `#6` (no network); row 46's "181 tests" (nothing run).
