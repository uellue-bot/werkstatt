# What the working loop cost: session bcc1711c, 2026-12-16 09:30 to 10:07 UTC

Not reviewed by a person. Written by a sub-agent in the agent machine `werkstatt-dev`.

## For people

In the 37 minutes from 09:30 to 10:07 UTC, at list price:

| Class | API calls | USD |
|---|---:|---:|
| Process (the loop itself) | 25 | **1.88** |
| Mixed (loop and work in one call) | 17 | **1.37** |
| Work (incl. 3 sub-agents, $2.34) | 82 | **6.17** |
| Total | 124 | 9.42 |

- The loop's share is $1.88 to $3.25 (process alone, or process plus all mixed), that is 20 to 35 % of the window's spend.
- The loop costs money because each step it takes is an API call, and each API call re-reads the whole conversation (about 270k to 335k tokens) from the cache. The loop's own output tokens are not what costs. A loop event with nothing to do costs 1 or 2 calls, about $0.06 to $0.13; publishing the page, a `loop-state` run or an edit of `session.json` costs about $0.06 to $0.13 each.
- At this window's rate ($3 to $5 an hour for the loop), the $30 warning would come after 6 to 10 hours of similar activity. This window also included building the loop, so a quieter stretch costs less.
- To warn at $30: `loop-cost --since <start of the loop> --threshold 30` prints `process_usd=<amount>` on its last line, and exits with 3 when the amount is above the threshold.

## For agents

### Inputs and what was found

- Main transcript: `/home/dev/.claude/projects/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed.jsonl` (19,104 lines, 49 MB; from 2026-12-09T16:02Z to 2026-12-16T10:07:35Z when read). Window used: `--since 2026-12-16T09:30:00Z --until 2026-12-16T10:07:36Z` (the end of the main transcript when read), so that the figures can be reproduced.
- Sub-agents: folder `bcc1711c-7d22-4638-8884-a5866c7b05ed/subagents/` next to the transcript, with 69 agents (one `agent-*.jsonl` and one `.meta.json` each; the meta file names the description and the parent's `toolUseId`). There are no other sub-agent transcripts under the project folder. Three have calls in the window: "Extra keys from one file" (27 calls), and "Review loop prototype code" and "Estimate the loop's own cost" (this estimate). Both of the last two started at 10:07:31 and are counted only up to 10:07:36.
- Every call is `claude-opus-5-5`, `inference_geo: global`, `speed: standard`. All main-session cache writes are 1-hour writes; the sub-agents write to the 5-minute cache.
- One API call is written as 1 to 3 assistant lines (thinking, text, tool_use), each repeating the same `message.id` and usage. The 157 assistant lines in the window are 92 API calls. I counted per `message.id`; counting per line would have overstated the cost by about 70 %.

### Prices (USD per million tokens)

From https://platform.claude.com/docs/en/about-claude/pricing, fetched 2026-12-16, row "Claude Opus 5.5": input 4, 5-minute cache write 5, 1-hour cache write 8, cache read 0.20, output 20. The script also has the other current models from the same table; it multiplies by 1.1 for `inference_geo: us` and uses the fast-mode multiplier (2x on Opus 5.5) for `speed: fast`. Neither occurs here.

### Tokens by kind (window)

| Class | input | write 5m | write 1h | cache read | output | USD |
|---|---:|---:|---:|---:|---:|---:|
| process | 68 | 0 | 27,023 | 7,048,471 | 12,756 | 1.88 |
| mixed | 36 | 0 | 25,623 | 5,072,141 | 7,473 | 1.37 |
| work | 188 | 317,831 | 39,391 | 17,024,582 | 42,801 | 6.17 |
| of which loop development | 18 | 0 | 6,671 | 2,543,432 | 2,571 | 0.61 |
| of which sub-agents | 66 | 317,831 | 0 | 1,989,923 | 17,860 | 2.34 |

Of the $1.88 of process: cache reads $1.41 (75 %), output $0.26, 1-hour cache writes $0.22.

### Biggest cost drivers in the process part

By the first process tool in a call:

| Driver | USD |
|---|---:|
| Artifact publishes of `dw-new.html` (9 in the window; here the calls where the publish is the first loop step) | 0.44 |
| Bash on the page or state files (`session.json`, `dw-*.html`, `interval`, `watch.err`) | 0.40 |
| Bash runs of `loop-state` / `loop-watch` | 0.28 |
| Write/Edit of `dw-body.html` and `session.json` | 0.22 |
| Monitor (re)starts of `loop-watch` (3, plus one TaskStop) | 0.21 |
| Replies in turns started by loop-watch | 0.20 |
| Replies that only report what the loop did | 0.14 |

The costliest single call is writing `dw-body.html` at 09:31:01 ($0.13: 2.7k output tokens plus the re-read context). The underlying driver is the number of calls times the size of the context. Each call re-reads 270k to 335k cached tokens, which is about $0.055 to $0.067 before anything else is spent. A cheaper loop means fewer calls per event: for example, sync, page edit and publish in one call, and no separate reply when nothing needs the principal.

### The rule

1. **A call** is one `message.id` with its usage. The tool uses of all its lines are collected.
2. **Each tool use gets tags:** P (process), W (work), D (loop development) or none.
   - Monitor whose command or description names `loop-watch`: P. Any other Monitor: W.
   - Artifact on `dw-new.html`, `dw-body.html` or `dw-head.html`: P. Any other Artifact: W.
   - Write or Edit of a page file or of `session.json`, `interval` or `watch.err`: P. Of `loop-state`, `loop-watch` or `test_loop_state.py`: D. Of anything else: W.
   - Bash is split into top-level segments at `;`, `&&`, `||` and newlines, with quotes and heredoc bodies kept in their segment. A segment is P if it runs `loop-state` or `loop-watch`, or names a page or state file (except `grep`, `sed`, `cat` or `wc` reading the loop's source). It is D if it otherwise names the loop's source. It is neutral for `cd`, `echo`, `sleep`, `date` and similar. Every other segment is W.
   - Agent and every other tool: W. ToolSearch and TaskStop: none.
3. **Class of a call:** P only is process. W or D only is work. Both is mixed.
4. **A call with no tags of its own** (text or thinking only, ToolSearch) gets its class from its turn. A turn runs from one user prompt or notification to the next. If the other calls of the turn are all process, the call is process; if all work, work; if both, mixed. If the turn has no tagged calls, the call is process when the turn was started by a loop-watch notification (its summary names "loop-watch" or "Decisions Waiting", or its task id is a loop-watch Monitor), and work otherwise (a human prompt or a sub-agent notification).
5. **Sub-agent calls** are work, since every Agent call in the window served building or review.

### Uncertainty

- **Ambiguous calls:**
  - 17 mixed calls ($1.37). Of these, 9 take their class from a turn that did both (7 replies, 2 ToolSearch calls).
  - 21 calls (of 92) were classed from their turn or trigger, not from their own tools.
  - 17 work calls ($1.21) ran in turns started by loop-watch. Example: the CI fix on modama-rdm/devvm#36 at 09:41. The watcher found the problem, but fixing it is work. An owner who counts "watch and fix" as loop process would move up to $1.21 to process.
  - 8 calls ($0.61) read or edited the source of `loop-state`/`loop-watch`. They count as work (building the loop). Counting them as process would raise process to $2.49.
- **The pattern rules are written for this window's file names and commands,** as the call listing (`--calls`) shows. Two examples:
  - 09:30:16 gathers the page's state with `gh issue list`. It counts as mixed, though it serves only the page.
  - 10:05:51 moves `session.json` (item 220) and counts as mixed.

  Before 09:30, when the loop had other names or did not exist, the rule finds almost nothing (whole session: process $5.13, mixed $6.47, of $444.63), so do not apply it to earlier days without checking.
- **What a call costs is set by the size of its context.** Each call's cache read is charged to the call's class. So a process call late in the session costs more than the same call early on. That is right for what was spent, but process is not the cause of the large context.
- **Not counted:**
  - The sub-agents started at 10:07, after 10:07:36.
  - Tokens the harness spends outside the transcript (title generation and other side calls, if any). The transcript has `api-request` lines that were not used.
- **List price, not the bill:** subscription plans and discounts are not reflected.

### What would make the split exact

1. **Have the loop tag its own work.** For example, a fixed first line in each reply in loop-triggered turns, or tool descriptions starting `loop:` on every Bash, Artifact and Monitor call it makes. The classifier then reads a tag instead of guessing from file names.
2. **Keep loop and work in separate API calls**, so that no call is mixed. For example, publish the page in its own call, not alongside a fix.
3. **Run the loop's routine steps in a sub-agent or a separate session with its own small context.** Its transcript then is the loop's cost, exactly, and each event would cost cents less because it would not re-read the 300k-token main context.
4. **Record the turn's trigger in the transcript** (Claude Code already writes `<task-notification>` with a task id). With the task id of every loop Monitor kept in `session.json`, step 4 of the rule would not depend on the notification's wording.

### Reproduce

```
python3 -I /tmp/claude-20335/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed/scratchpad/loop/loop-cost \
  --since 2026-12-16T09:30:00Z --until 2026-12-16T10:07:36Z --calls
```

Options:

- `--transcript PATH`: another session.
- `--no-subagents`: leave out the sub-agents.
- `--threshold USD`: print a warning and exit 3 when process exceeds it.

The last line is always `process_usd=<amount>`. The script uses the standard library only, and reads the 49 MB transcript in about 1 s.
