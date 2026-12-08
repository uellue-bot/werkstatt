# Intersection C: the FMEA's rows against 70 published practices

Not reviewed by a person. Written 2026-11-30 by the reviewer of report A1. Inputs: `fmea-review.md` (rows 1 to 48), `fmea-indep-B-practices.md` (practice IDs and sources as B gives them; I fetched nothing), `fmea-indep-A1-malice.md` (my M1 to M6, cited as A1-M), `fmea-indep-A2-honest.md` (A2-M1 to M5), `fmea-indep-A3-messaging.md`. Reading only, with read-only shell commands (`grep`, `find`, `ls`); nothing changed, no network. "Fact" is from these files or the repository; the mapping itself is my judgement.

## 1. Practices the FMEA does not cover

No row and no reviewer's item addresses these. Ranked; those that matter now first.

| Practice (B's ID and source) | Matters here | Kind |
|---|---|---|
| **D1, D2, D4** Telemetry exported to your own monitoring; a session log per run with denied actions; every tool call logged, alerts on unusual rates. CC security, Codex approvals, GitHub agent risks, CC headless, OWASP agent cheat sheet, OWASP LLM06. | Yes, now. D is 7 or 8 in most rows because nothing records what a session did; the rows ask for logs only under "what would settle it" (18, 27). Fact: no telemetry setting is named in the FMEA. Logs must leave the VM to count, since the agent is root there. | Mechanism |
| **U6** Strip hidden text, such as HTML comments, from issues before the agent reads them. GitHub agent risks. | Yes, now. Row 34 (b) covers invisible text in diffs; rows 5 and 9 do not cover it in issues, where the principal's browser hides what `gh` returns. | Mechanism |
| **P5** A documented, private way to report vulnerabilities. OpenSSF evaluation guide, CC security. | Yes, now. The plugin ships a hook to users. Fact: no `SECURITY` file in the checkout; a finder's only channel is a public issue. | Habit, plus a GitHub setting |
| **L2** Spend limits at the account or workspace, outside the agent's reach. CC costs. | Yes, now, if the plan offers it (not known). Row 41 holds only safeguards; this would be its barrier, and it bounds a stolen inference token. | Mechanism |
| **I3** Skip permission prompts only without internet; lock the mode (`permissions.disableBypassPermissionsMode`). CC permission modes, Codex approvals. | Yes, now, as a cheap lock. Row 31 names sessions that bypass permissions as targets; no row says whether they exist or locks the mode. | Mechanism |
| **X5** A hook is not the only gate: a timed-out hook does not block; hard denies go into permission rules. CC hooks. | Yes, now, small. Fact: the project's guard against in-place edits is a `PreToolUse` hook (`.claude/settings.json`); rows 39 and 43 propose more hooks. A2-M4 is the Git-hook case of the same failure. | Mechanism |
| **H6** Audit the list of allowed commands; a pattern widens by one missing space. CC security, CC headless. | Yes, where allow rules exist. Fact: none in this checkout; the VMs' user settings are not in the files. Rows 43 and 48 touch exceptions that stay, not patterns. | Habit and mechanism |
| **D3** Show blocked network requests to the reviewer. GitHub agent firewall. | Once an egress filter is built (rows 10, 11). | Mechanism |
| **C7** An MCP server accepts only tokens issued for it and passes none on. MCP security. | Once the project runs an MCP server or connector; row 19 is the one near case. | Mechanism |
| **P3** Rename or remove through the append-only `renames` map. CC marketplace hosting. | Once a plugin or skill is renamed. | Mechanism |
| **P4** No credentials in the published catalogue. CC marketplace hosting. | No: the marketplace is public and its manifest carries none (fact: `.claude-plugin/marketplace.json`). | Mechanism |

Covered only in part: **X4** asks for CI actions pinned to a full commit SHA and images to a digest. Fact: `check.yml` uses `actions/checkout@v7`; no row covers the workflow's actions or the VMs' base image.

## 2. Rows that published practice supports

"Equal" means the row's possible actions already say it.

| Rows | Practices | Is the published advice stronger? |
|---|---|---|
| 1, 18 | C3, C4, I5 | Yes: settings that keep credential files and variables from commands (`sandbox.credentials.files`, `sandbox.credentials.envVars`, `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`), and an existing push proxy instead of a wrapper still to be built. |
| 2, 17, 23 | U9, I9, X2, R5 | Equal; the FMEA goes further (no trust dialog in `-p`). |
| 3, 29, 30 | C1, C2, C5, C9, R2 | Yes: expiry and selected repositories (row 3 decides against expiry; row 29 keeps all repositories, also future ones). Rulesets are not in the rows. |
| 4 | A4, R5 | Equal. Fact: `check.yml` has `contents: read`. |
| 5, 9 | U5, U8, U3, U4, I8 | Equal on the check of who wrote (working tracker #4); stronger on the classifier (part 4). |
| 6, 7 | I9, X2, C6 | Yes: `ConfigChange` hooks that audit or block a settings change. |
| 10 | I7, I6 | Equal: I7 confirms the row; I6 adds a limit on request methods. |
| 11, 38 | U1, U2, I6, C8 | Yes: rotate a secret once it was exposed (C8); the rule per session (part 4). |
| 12, 13 | X6, X4, X7 | Equal; X6 adds hallucinated package names. |
| 15, 16, 33 | X1, X2, X4 | Yes: `strictKnownMarketplaces`; wariness of skills that fetch at run time. The FMEA is stronger on who reads the skill. |
| 20 | C2 | Equal (delete unused tokens). |
| 24 | C8 | Equal. |
| 26 | M4 | Yes: expiry and size limits for memory. |
| 27 | A1, A2, A3, A5, L1 | Yes: `--bare`, `--permission-mode dontAsk`, `--allowedTools`, `--max-budget-usd`, events only from people with write access, a failed run when protections did not load. Row 27 has the config root only. To check: row 28 says `--bare` reads no OAuth login. |
| 28 | M1, M2, L4 | Equal; `isolatePeerMachines` and the cost of sessions answering each other are not in the row. |
| 31 (a) to (c) | M3, C9, M1 | Equal. |
| 32, 46 | P1, P2, X4 | Yes: `claude plugin validate` (fact: not in `check.sh`). Channels are in both. |
| 34, 35 | R1, R2, R4, R5, H2, H3 | Stronger, but not usable as written (part 4). |
| 36, 48 | H1, H2 | Equal. |
| 39 | H5, I9 | Equal. |
| 41 | L1, L3, L4 | Yes: `--max-budget-usd`, which A2 marked "not checked". |
| 45 | H4, R4 | Equal. |
| A1-M2 | A4, I9 | Supports rebuild-not-clean (ephemeral runners). |
| A1-M5 | R3 | Yes: CI waits until a person approves the run. |
| A1-M6 | U7 | Yes: cached search or a summarising call. |
| A2-M4 | I2, A5 | Yes: fail closed (`sandbox.failIfUnavailable`). |
| A2-M5 | H4 | Equal: the agent reaches only a copy. |

## 3. Rows with no published counterpart

- **Specific to this setup or product:** 8 and 21 (ways into a session besides the terminal; B fetched no page on Remote Control or editors), 14 (public design records as a lure), 47 (several sessions on one checkout).
- **New ground:** 31 (d), the principal carrying pasted text; 37, wrong target (B: the sources are silent, one incident report only); 42, a safety step that locks out; 44, a constraint out of view; also A2-M3 (omission).
- **B's search missed a field:** 19 (account security: the mailbox that verifies a login), 25 and A1-M4 (SSH agent forwarding, terminal and remote-editor safety), 22 (untrusted source trees on a workstation: editable installs, workspace trust), 40 (backup), 43 (periodic review of access and exceptions), 34 (b) in part (invisible characters in source; the "Trojan Source" work, from memory, not checked). B lists none of these fields under "Not fetched", so the gap is in the search terms, which followed AI agents.

## 4. Where published advice disagrees with the FMEA's direction

**Human approval as a control (rows 32, 34).** What the sources say, as B reports them: OWASP and Meta keep a person's approval for high-impact or irreversible actions, bound to the exact action shown, and both add that a person can "blindly confirm" (H2). Anthropic's figures: people accept 93% of prompts (H1). The comments to NIST speak of consent fatigue. GitHub's rule: the person who asked for the change does not count as its approver (R1). Set against the FMEA (judgement):

- Merge and release are the acts the sources keep approval for, so a review there agrees with them.
- The principal is both the one who asked and the only approver. By R1 that is not an independent approval. The FMEA calls the review "a barrier in form"; by the sources it is less, so rows 32 and 34 rest on mechanisms: merging only the commit that was read (H2's "exact action"), the lint, a release step apart from the merge.
- H1 pulls against the confirmations the FMEA adds elsewhere (cover lines, restating, the second channel of row 31, read-backs in row 48): each further approval wears down the two that count. The principal's own "avoid noise and desensitation" (requirements 2.11) is on H1's side.

**Other points.**

- **Expiry.** C1 and C5 ask for an expiry and short-lived credentials; row 3 records the decision for none.
- **Classifier.** U3, U4 and H3 say a filter or automatic approver is no boundary (17% missed; "95%" is "a failing grade"). The FMEA labels auto mode's reviewer a safeguard, which agrees, but rates D 4 and 5 on it in rows 9 and 5.
- **Network.** Row 10 concludes that a list of domains fails. I1, I6 and I7 conclude: keep it narrow, limit methods, pair it with file isolation. Today the VMs have neither (row 10).
- **Rule of Two (U2).** A working session here reads trackers (untrusted), holds the bot token and the private records (sensitive) and pushes to public forks (a way out): all three (facts: `CLAUDE.md`, rows 11, 24). The FMEA gives "holds nothing" only to special readers (rows 12, 15, 35); Meta's rule asks for approval or a fresh session in the normal case, and Willison holds that two of three can still harm.
- **Root and tools.** I11 and U10 ask for the tightest profile and narrow tools; the principal wants root in the VM. I5 and C3 give the way out the FMEA already leans to: the credential stays outside.
- **Session link.** C9 and D2 link each commit to its session log. This project omits the session trailer in the public repository (this session's memory index; not in the FMEA), while row 31 wants attribution.

## 5. After the intersection

My top 5 changes in three places (judgement). "Run the planted tests" drops out: by U3 a passed test says little against an adapted attack, so the filter at intake takes its place. Logging comes in. The credential item gets cheaper, since published mechanisms exist short of the officer design.

- **1** Merge only the commit that was read; the lint for invisible characters; merge the `attention` job. Rows 34, 32, 2, 17, A1-M3. Mechanism.
- **2** A release apart from the merge: a stable channel from tags, no recommendation to auto-update from `main`, `claude plugin validate` in the check. Rows 32, 46, A2-M1. Mechanism.
- **3** Review brief: text in the diff is data; the reviewer runs nothing beside a token. Rows 35, A1-M3. Habit, until the reviewer runs where nothing is held.
- **4** The credential out of commands' reach (C4's settings, or the push proxy of C3), a token per VM with an expiry, a suspect VM rebuilt. Rows 18, 3, 11, 30, A1-M2. Mechanism; C4's settings are a safeguard while the agent is root.
- **5** A filter at intake, outside the agent: who wrote it, hidden text stripped. Rows 5, 9, 12, 15, A1-M5. Mechanism.
- **6** Logs that leave the VM: telemetry and a session log per run. Weakens D in rows 3, 7, 11, 18, 26, 27, 30. Mechanism.
- **7** The host never checks out, tests or opens a branch of the bot's fork; question 1 of report A1 answered. Rows 22, 23, A1-M4. Habit.
- **8** Before unattended runs are built, B's practices A1 to A3 and L1 go into their specification. Rows 27, 41. Mechanism.

Cheap and outside the eight: a private reporting channel (P5); `crossSessionInbound: refuse` (A3's first step, row 28); a remote for the private records (A2's first, row 40); an account-side spend limit (L2).
