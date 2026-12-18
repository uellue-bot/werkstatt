# loop-state and loop-watch (prototype)

Two tools that collect what the page "what waits for the principal" needs. The session
writes the page itself. Both read GitHub only: metadata through `gh`, titles through
`werkstatt-read`. Neither prints tracker text other than the title lines that
`werkstatt-read` marks (`[principal]`, `[data]`) and werkstatt-read's own line on text
not visible in the browser (counts and kinds only).

## Files
- `config.json`: principal, bot, the three forks with their upstreams and base branches;
  `search_overlap_seconds` (120), `upstream_pr_limit` (50, closed PRs only),
  `batch_seconds` (600, see loop-watch).
- `session.json`: kept by the session (schema below); `session.example.json` shows every field.
- `state.json`: written by `loop-state`: items, sections, what was reported, counts and all
  inputs (config, session, gh outputs, the previous state's parts, the time), so a run can
  be recomputed with `decide(config, session, since, data, prev, now)`.
- `cache/`: titles by `owner/repo#n` and `updatedAt`; upstream PR lists (open and closed
  apart) with their fetch time.
- `interval`: seconds between polls of `loop-watch` (missing or `auto`: 120 while a bot PR
  is open upstream or a hand-over waits, else 600).
- `touched`: kept by the session, read by `loop-watch` (see there).
- Written by `loop-watch`: `watch-state.json` (where the last run stopped: since, seen,
  held lines, CI printed, an event type GitHub refused), `listeners.json` (pids of its
  `gh event listen` children), `subscriptions.json` (event subscriptions seen).

## session.json
    {"last_sync": "2026-12-16T08:00:00Z",
     "items": [{"n": 7, "gist": "short text", "asked_at": "ISO time",
                "where": "chat | owner/repo#n | https://github.com/owner/repo/issues/n"}],
     "principal_steps": [{"gist": "Sync the fork", "url": "https://..."}],
     "handovers": [{"issue": "uellue-bot/devvm#46", "branch": "extra-keys",
                    "covers": ["uellue-bot/devvm#41", "modama-rdm/devvm#24"]}],
     "waiting": {"modama-rdm/devvm#36": "sk1p (the principal, 2026-12-16 10:00)"},
     "on_hold": {"uellue-bot/werkstatt#128": "goes with the implementation"},
     "routines": {"close-after-merge": "always"}}
`branch: null` marks a hand-over that is a post for the principal, not a pull request.
`waiting` maps a green upstream PR to whom it waits for before the principal merges it
(shown as `waits for ...` instead of `to merge`). `on_hold` maps a hand-over issue to the
reason it is parked: shown as `on hold`, never as `to open` or `drop`.
Remove an item when it is answered, a hand-over when `loop-state` says `drop`.
A missing session.json, or a link to a missing file, stops `loop-state` (exit 2): an
empty session would say that nothing waits. `--init-session` creates an empty one.

## loop-state
    python3 -I loop-state                      # since last_sync
    python3 -I loop-state --update-last-sync   # then set last_sync to this run's start
    python3 -I loop-state --since 2026-12-15T12:00:00Z
Four `gh search` calls in parallel (open and updated issues and PRs on all six
repositories). Per upstream, `gh pr list --state open` (all open PRs, with CI) while it has
open PRs or after an update since the cached list, and `gh pr list --state closed` (the
last 50, without CI) only after a PR closed since the cached list. `gh api .../branches` for
a fork only when a bot PR merged in the window. Titles are read (4 in parallel) only for
items it shows and only when `updatedAt` changed. Each call times out after 120 s. Exit
status 1 when a title could not be read; a failing `gh` stops the run and leaves
state.json and last_sync as they were. `--update-last-sync` sets only `last_sync`, on
session.json as it is when the run ends, so the session's edits meanwhile stay.

Sections of the summary:
- CHANGED since last sync: new, closed, merged, reopened, updated, `CI a->b` (against the
  previous state.json).
- WAITS FOR THE PRINCIPAL, in this order: `to merge` (bot PR green, mergeable), `conflict`,
  `no CI` (no check 10 minutes after the head was first seen: a workflow run to approve?),
  `to open` (hand-over branch without upstream PR; the compare link), `close upstream`
  (an upstream issue covered by a merged PR), `post` (hand-over without branch), `item n`
  (with `CHECK: ...` when its issue or PR closed or changed), `step`, `assigned` (an open
  issue or PR assigned to the principal that no hand-over, item, `waiting` or `on_hold`
  covers), `waits for ...`, then `red` (the session should fix it), `pending` (CI running,
  or no check yet within the 10 minutes), `draft`, `on hold`.
- AFTER MERGE, for the session: covered issues on the bot forks to close (ask first unless
  the principal opted into the routine).
- FOR THE SESSION: `watch` (new upstream PR from a bot branch), `delete branch`,
  `close hand-over`, `drop` (hand-over issue closed: remove it from session.json),
  `closed unmerged`, `check` (a hand-over not on a bot fork of config.json), `read` (the
  principal wrote since the window's start, from werkstatt-read's headers: read the item
  with `werkstatt-read`), `report hidden` (werkstatt-read found text not visible in the
  browser: report it to the principal), and the routines opted into.
- Last line: gh calls, werkstatt-read calls, wall time.

A hand-over that is in no search result (written right before the run: the search index
lags) is kept with "state unknown" and is not dropped; its last known state from
state.json is used when there is one.

The search window starts `search_overlap_seconds` (120) before `since`, against the lag
of GitHub's search index. What earlier runs reported (CHANGED, read) is kept in state.json
while it is in the window and not reported again; a rerun with the same `since` repeats.

## loop-watch
Run under the Monitor tool; stdout lines wake the session:
    python3 -I loop-watch                      # up to 1700 s; start it again after
    CHANGED owner/repo#n issue|pr opener updatedAt   -> run loop-state, update the page
    EVENT owner/repo#n state.changed -               -> merged or closed: run loop-state
    CI owner/repo#n success|failure|pending|none     -> report CI; fix it when red
Urgent lines are printed at once: EVENT lines; CI turning success or failure; CHANGED for
a new PR on an upstream, for an item the principal opened, or for a key session.json names
(hand-overs, what they cover, items' issues, `waiting`, `on_hold`). Other lines are held
and printed together in one burst (one notification) with the next urgent line, or when
the oldest has waited `batch_seconds`. Held lines are printed before the watch exits and
kept in `watch-state.json` across a kill.

`touched`: after each of its own posts, pushes or closes on a tracker, the session appends
one line `owner/repo#n ISO-time`, for example
`echo "uellue-bot/devvm#46 $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> touched`. A CHANGED for
that item updated at most 120 s after that time is its echo: held, never urgent (not
dropped). Lines older than an hour are ignored; the file may be emptied at any time.

Polls the six repositories every `interval` seconds (2 calls); a poll whose search failed
does not move the window, and the next run starts where the last one stopped
(`watch-state.json`; `--since` overrides). For each open upstream PR from a bot branch it
keeps one `gh event listen --follow`, restarted after any exit (at most 5 times a run,
with backoff); after each attach it reads the state (a poll and CI). A PR whose listener
gives up stays covered by the poll. GitHub refused the check-suite event type on
2026-12-16 (HTTP 422); the watch remembers a refusal for a day and polls CI instead (one
`gh pr list` per upstream with a watched PR, every 30 s while CI is pending; no check 10
minutes after a head was first seen is final). Children are killed on exit; listeners
left by a watcher killed with SIGKILL are killed at the next start (`listeners.json`).
Subscriptions are never deleted; their ids go to `subscriptions.json`.
`--listen owner/repo#n=https://github.com/owner/repo/pull/n` adds a PR, for trying the
listener.

## Publishing the page
Every publish of the page, also after a change to one row, in this order:
1. `python3 -I loop-state` (writes state.json).
2. Rebuild from its WAITS FOR THE PRINCIPAL the rows of "Pull requests and hand-overs" (one
   visible row per `to merge`, `red`, `conflict`, `no CI`, `to open`, `pending`,
   `waits for ...`, `close upstream`, `post`; none for what it no longer lists) and set the
   header's "rebuilt from the trackers at HH:MM UTC on YYYY-MM-DD" to its collection time;
   the "Your word" rows from session.json's open items.
3. `python3 -I page-check PAGE`: exit 0, else fix what it names.
4. Publish.

page-check fails when state.json is older than `--max-age` minutes (15) or than the last
event loop-watch recorded (watch-state.json), when the header's time is more than that from
state.json's, when an entry above has no visible row or a row whose tag lacks its state word
(`TAG_WORDS` in page-check: `to merge` needs "merge", `red` "red" or "fix", and so on), when a
visible row there names nothing state.json lists, and on the items as before (both
directions). Rows with `hidden` are ignored. `sync-hook stop` runs the same checks.

## Known gaps
- Identical EVENT lines within 60 s collapse into one (a close and a reopen in a minute).
- `statusCheckRollup` brings check names and the head branch names of other people's PRs
  into state.json, the cache and the fixtures.
- A PR opened before its hand-over issue was written is shown as `to open`.
- A hand-over whose PR merged more than 50 closed PRs ago is shown as `to open`.

## Tests
    python3 -I test_loop_state.py   # gh and werkstatt-read replaced: fixtures/since-1215
                                    # (recorded, metadata only) and fakes; no network
    python3 -I test_page_check.py   # page-check and sync-hook stop on synthetic pages and states
Record new fixtures with `loop-state --record DIR` (author display names are dropped).
