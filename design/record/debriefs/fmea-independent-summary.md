# Independent review of the workstreams FMEA: summary (private)

Written by Claude on 2026-11-30 while the principal was offline. Not reviewed by a person. Private, ignored by git.

## For people

**What was done.** Three Fable agents that did not write the FMEA reviewed it in separate parts (attacker rows; honest-error rows; the messaging row on its own). A fourth collected 70 published practices from the web without seeing the FMEA. One reviewer then compared our rows with that list. None was stopped by the safeguards. Their reports are the `fmea-indep-*.md` files next to this one.

**Your five questions, in short.**

- **Did we miss something?** Yes: 14 failure modes, now rows 49 to 62, and one cross-cutting gap, row 63. The ones that matter most:
  - Code that the project's routine runs (`check.sh`, tests, tracked Git hooks) is a way in we walked past (row 51).
  - A VM that was turned stays turned at system level, so rotating a token hands the new one over (row 50).
  - The push check for private text exists but is inactive here: its list is missing (row 58).
  - Nothing outside a VM records what a session did, which is why detection is rated poor almost everywhere (row 63).
- **Are the ratings and arguments plausible?** The order mostly, the values less.
  - Severity breaks its own scale in about 13 attacker rows, usually one step too high.
  - Detection hardly separates the rows: 22 of 33 are rated 7 or 8.
  - Several "arguments to rate lower" cite a measure that is only proposed.
  - Three facts were wrong and are corrected (rows 32, 35, 48). The reviewers' view is on a line under each row in `fmea-review.md`. Values of rows 1 to 48 are unchanged for your review.
- **Which are relevant in practice?** By the reviewers:
  - Relevant now: 2, 3, 5, 7, 9, 11, 12, 15 to 18, 24, 26, 30, 31, 32, 34, 35, and most honest-error rows.
  - Relevant only once something is built: 6, 13, 21, 22, 23, 27.
  - Theoretical today: 1, 8, 19, 25, 29.
  - Add nothing new: 10, 14, 33, 43, and 48 beyond 36.
  - Row 28 (messaging): adds stealth and authority today, and reach once sessions with different rights share a machine.
- **Against published practice.**
  - Most rows have published support.
  - For five the published advice is stronger, with named settings we did not use (rows 18, 3, 7, 27, 41).
  - Eight practices had no row; the ones that matter now became rows 60 to 63.
  - Thirteen of our rows have no published counterpart. Some are new ground: the pasted hand-over, the wrong target, a safety step that locks out, a constraint out of view.
  - The sharpest disagreement is about your review. By GitHub's own rule the person who asked for a change does not count as its approver, and people accept 93% of prompts (Anthropic's figure). So the merge should rest on mechanisms, not on reading.
- **Honest error.** 13 rows written (36 to 48), each from a slip recorded in this project, and reviewed.
  - The reviewer found five more (rows 55 to 59) and one mechanism that fails in silence (row 62).
  - Its advice: rank honest errors separately, by how often they happened times hours to recover, and list apart what cannot be undone.
  - The two rankings are separate in `fmea-review.md` now.

**What the reviewers would do first** (the list after the comparison with published practice):

1. Merge only the commit that was read; a lint for invisible characters; merge the CI job of pull request 14.
2. A release apart from the merge: a stable channel from tags, no auto-update recommendation from `main`.
3. The review brief says that text in the diff is data, and the reviewer runs nothing beside a token.
4. Credentials out of commands' reach, a token per VM, a suspect VM rebuilt and never cleaned.
5. A filter where text comes in, outside the agent: who wrote it, hidden text stripped.
6. Logs that leave the VM.
7. The host never checks out, tests or opens a branch of the bot's fork.
8. The published settings for unattended runs go into their specification before they are built.

Cheap and outside the eight: a remote for the private records (row 40), the denylist (row 58), `crossSessionInbound: refuse` (row 28), a private channel for vulnerability reports (row 61), an account-side spend limit (row 41).

**What I could not answer** is the numbered list in the hand-over message of 2026-11-30 (items 40 to 58). In short: facts only you know (what your own machine does with bot branches, GitHub settings, which clients connect into VMs, session modes), and decisions (where the private record lives, how to rank, token expiry, the review brief).

## For agents

**Files** (all in `.claude/debriefs/`):
- `fmea-workstreams.md`: the FMEA, 63 rows. Origin marks: B and W for the black-hat and white-hat turns, H for honest errors (36 to 48), R for rows from the reviewers (49 to 59) and from the comparison with published practice (60 to 63).
- `fmea_ratings.py`: values, arguments, "what would settle it", the reviewers' line per row, and the corrections after the review. `fmea_review.py` renders `fmea-review.md` from both.
- `fmea-indep-A1-malice.md`, `-A2-honest.md`, `-A3-messaging.md`: the reviews. `-B-practices.md`: 70 practices with fetched URLs. `-C-intersection.md`: rows against practices.

**Reviewer claims checked by the writing session, 2026-11-30, all confirmed:**
- `CODING_STANDARDS.md` says "Run `./check.sh`" and nowhere that text in the diff is data.
- `.githooks/pre-push` refuses a push to `main` without a version bump, so the bump is part of the branch.
- The last five commits are unsigned.
- `portfolio` is not a fork.
- `upstream/kaizen-0.6.2` exists and points at a commit of 2026-11-20.
- `.git/info/denylist` is missing.
- `.claude/settings.json` holds the in-place-edit hook and sets no failure behaviour for it.
- Ledger rows 15, 182 and archive row 44 say what was quoted.
- There is no `SECURITY` file.
- `check.sh` does not call `claude plugin validate`.
- `check.yml` pins `actions/checkout` to a tag, not a commit.

**Not checked:**
- Setting names in the practice list against the installed Claude Code version (`--max-budget-usd`, `permissions.disableBypassPermissionsMode`, `sandbox.credentials.files`, `onFailure`, `ConfigChange` hooks, `strictKnownMarketplaces`).
- The reviewers' recollections marked "from memory".
- The ledger note of 2026-11-10 that row 56 quotes through the reviewer.

**Limits of the review:**
- The practice research stopped at 45 pages. It did not reach the NIST documents, the full OWASP agentic Top 10, or practice outside AI agents (SSH, workstation, backup, account security), where rows 19, 22, 25, 40 and 43 would find their counterparts.
- The attacker-row reviewer used read-only shell commands (`grep`, `ls`, `git log`) although its brief named Read and Grep only; it reports that nothing was changed.
- Documentation quotes in the practice list are from a summarising fetch.

**Cost of the stretch** (from `usage.py`, priced at the list prices in the `claude-api` skill, cached 2026-11-03):
- The four review agents: 182,000 output tokens, 5.9 million cached input tokens read and 595,000 written.
- This session on Fable: 65,000 output tokens, 10 million read and 384,000 written.
- Together about $23 to $29, depending on the cache write price, against the ceiling of $50.
