# Published good practice for running AI coding agents safely

Collected 2026-11-30 from pages fetched in this run. Not reviewed by a person. Written without sight of the risk analysis it is to be compared with.

Each line: **ID** practice. Source (fetched in this run). Guards against **H** a hostile party, **S** an honest slip, **B** both. **M** mechanism (setting named where the page gives one), **R** habit or rule. CC = Claude Code documentation. Check setting names against the installed version.

## 1. Credentials and identity

- **C1** Fine-grained token for the agent: selected repositories, minimal permissions, expiry. [GitHub tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens). B. M.
- **C2** For long-lived automation use an app identity or the workflow's built-in token, not a personal token; delete unused tokens. [GitHub tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens). B. M.
- **C3** Keep the real git credential outside the agent's environment; a proxy checks each push (configured branch only) and attaches it. [Anthropic sandboxing post](https://www.anthropic.com/engineering/claude-code-sandboxing); [CC security](https://code.claude.com/docs/en/security). H. M.
- **C4** Name the credential files and variables commands must not read: no built-in list exists, and the default sandbox allows reading them. [CC sandboxing](https://code.claude.com/docs/en/sandboxing); [CC settings](https://code.claude.com/docs/en/settings). B. M (`sandbox.credentials.files`, `sandbox.credentials.envVars`, `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`, `permissions.deny` with `Read(./.env)`).
- **C5** Short-lived, narrowly scoped credentials instead of one long-lived one; OIDC in CI instead of stored cloud secrets. [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use); [CC security](https://code.claude.com/docs/en/security). B. M.
- **C6** The downstream system decides whether an action is allowed, not the model; tools run with minimum scope. [OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). B. M.
- **C7** An MCP server accepts no token that was not issued for it and passes none on; scopes start minimal. [MCP security](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices). H. M.
- **C8** No secrets in code or agent output; if one reaches a log, delete the log and rotate the secret. [OpenSSF AI guide](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions); [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use). S. R.
- **C9** Each agent has its own verifiable identity, not the person's or a shared account; commits name agent and requester, are signed, and link to the session log. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations); [NIST comment summary](https://pages.nist.gov/nccoe-ai-identity/summary-of-comments.html) (comments, not guidance). B. M.

## 2. Isolation and sandboxing

- **I1** Enforce filesystem and network isolation together; with one alone an injected agent can leak files or escape. [Anthropic sandboxing post](https://www.anthropic.com/engineering/claude-code-sandboxing). H. M (`sandbox.enabled`).
- **I2** Make the sandbox fail closed: by default the agent runs unsandboxed when the sandbox is unavailable and may retry a failed command outside it. [CC sandboxing](https://code.claude.com/docs/en/sandboxing). B. M (`sandbox.failIfUnavailable`, `sandbox.allowUnsandboxedCommands: false`).
- **I3** Skip permission prompts only in containers or VMs without internet; that mode gives "no protection against prompt injection or unintended actions". [CC permission modes](https://code.claude.com/docs/en/permission-modes); [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security). B. R, and M (`permissions.disableBypassPermissionsMode`).
- **I4** Run the whole agent process in a VM, dev container or sandbox runtime, above all when it talks to external services. [CC security](https://code.claude.com/docs/en/security). B. M.
- **I5** A container does not protect what is inside it: with the sandbox bypassed, a malicious project can take its contents, the agent's credentials included. [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security). H. R.
- **I6** Network off by default; where needed, allow named domains and only GET, HEAD and OPTIONS. [Codex internet access](https://learn.chatgpt.com/docs/cloud/internet-access). H. M.
- **I7** Keep the domain allowlist narrow: the proxy checks hostnames only, does not inspect TLS by default, and an entry without a port allows every port. [CC sandboxing](https://code.claude.com/docs/en/sandboxing). H. M (`sandbox.network.allowedDomains`, `sandbox.network.strictAllowlist`).
- **I8** Do not rely on deny rules that match command text; enforce network and file limits at operating-system level. [CC security](https://code.claude.com/docs/en/security). H. M.
- **I9** Protect the agent's configuration and version-control internals from its own writes (`.git`, settings, MCP configuration, shell start-up files); keep sandbox exceptions narrow. [CC sandboxing](https://code.claude.com/docs/en/sandboxing); [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security). B. M (protected paths, `sandbox.excludedCommands`).
- **I10** Treat a firewall as one layer: GitHub's covers only processes started through the agent's shell tool, not MCP servers or setup steps. [GitHub agent firewall](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/customize-the-agent-firewall). H. M with a stated gap.
- **I11** Use the most restrictive sandbox profile that lets the work run; sandboxing "reduces but doesn't eliminate all risks". [Gemini CLI sandbox](https://google-gemini.github.io/gemini-cli/docs/cli/sandbox.html). B. M (`--sandbox`, `GEMINI_SANDBOX`, `SEATBELT_PROFILE`).

## 3. Untrusted input and prompt injection

- **U1** No single agent gets all three: private data, untrusted content, a way to send data out. [Willison, lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). H. R (design).
- **U2** Rule of Two: per session at most two of untrusted input, sensitive systems or data, state change or external communication; all three need human approval or a fresh session. [Meta](https://ai.meta.com/blog/practical-ai-agent-security/). H. R (design).
- **U3** Plan for injection succeeding: vendors call it unsolved, and repeated or adapted attacks succeed far more often (11% to 81% after red teaming). [Anthropic injection research](https://www.anthropic.com/research/prompt-injection-defenses); [NIST hijacking evaluations](https://www.nist.gov/news-events/news/2025/01/technical-blog-strengthening-ai-agent-hijacking-evaluations). H. R.
- **U4** Do not rely on filters that catch most attacks; "95%" is "a failing grade". [Willison, lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). H. R.
- **U5** Only people with write access can start the agent; comments from others never reach it. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations). H. M.
- **U6** Strip hidden text, such as HTML comments, from issues before the agent reads them. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations). H. M.
- **U7** Treat web results as untrusted: cached search, or a summary by a separate model call, instead of raw pages. [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security) (`web_search = "cached"`); [CC security](https://code.claude.com/docs/en/security). H. M.
- **U8** Do not pipe untrusted content straight into the agent; review suggested commands and changes to critical files. [CC security](https://code.claude.com/docs/en/security). H. R.
- **U9** Ask before a folder's own configuration loads (settings, hooks, MCP servers, `.env`, extensions). [Gemini CLI trusted folders](https://google-gemini.github.io/gemini-cli/docs/cli/trusted-folders.html) (`security.folderTrust.enabled`); [CC security](https://code.claude.com/docs/en/security) (trust dialog). H. M.
- **U10** Give the agent only the tools the task needs; prefer narrow tools to open-ended ones such as a shell. [OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). B. R (design).

## 4. Extensions and supply chain

- **X1** Install skills, plugins and MCP servers only from trusted sources and read every bundled file first; be wary of ones that fetch content at run time. A directory listing is no security audit. [Anthropic Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview); [CC security](https://code.claude.com/docs/en/security). H. R.
- **X2** Restrict by policy which hooks, MCP servers and marketplaces load; audit or block settings changes during a session. [CC hooks](https://code.claude.com/docs/en/hooks) (`allowManagedHooksOnly`); [CC marketplace hosting](https://code.claude.com/docs/en/plugins/host-marketplace.md) (`strictKnownMarketplaces`); [CC security](https://code.claude.com/docs/en/security) (`ConfigChange` hooks). B. M.
- **X3** Show the exact start command of a local MCP server and get consent before running it; sandbox it; use stdio or require a token. [MCP security](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices). H. M.
- **X4** Pin what you install: plugins to a commit, archives to a hash, CI actions to a full commit SHA, images to a digest; auto-update stays off unless decided. [CC marketplace hosting](https://code.claude.com/docs/en/plugins/host-marketplace.md) (`sha`, `sha256`, `autoUpdate`); [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use); [OpenSSF AI guide](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions). B. M.
- **X5** A hook is not the only gate: a timed-out hook does not block and its filter is best-effort; hard denies go into permission rules. [CC hooks](https://code.claude.com/docs/en/hooks). B. M (`onFailure: "block"`, `permissions.deny`).
- **X6** Before adding a dependency check it is needed, authentic (no look-alike or hallucinated name), maintained, free of suspicious install scripts; try it in a sandbox. [OpenSSF evaluation guide](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software); [OpenSSF AI guide](https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions). B. R.
- **X7** Verify provenance: built from the expected source by the expected builder, hash matching. [SLSA v1.0 threats](https://slsa.dev/spec/v1.0/threats). H. M.

## 5. Review and merge

- **R1** The agent cannot approve or merge its own pull request, and the person who asked for it does not count as approver. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations). B. M (required approvals).
- **R2** The agent pushes only to its own branch, under branch protection; check that its access cannot bypass a rule. A classifier mode may still allow a push to the default branch. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations); [CC security](https://code.claude.com/docs/en/security); [CC permission modes](https://code.claude.com/docs/en/permission-modes). B. M (rulesets, `permissions.ask`).
- **R3** CI on an agent's pull request waits until a person with write access approves the run. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations). H. M.
- **R4** Review and test agent output like any pull request; logs "do not replace your own review and testing". [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security); [GitHub agent overview](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent). S. R.
- **R5** Require owner review for workflow files and other critical paths. [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use). B. M (CODEOWNERS).

## 6. Unattended and scheduled runs

- **A1** In CI, start the agent without the host's and the repository's hooks, plugins, MCP servers and memory: a non-interactive run shows no trust prompt and would run them. [CC headless](https://code.claude.com/docs/en/headless). H. M (`--bare`).
- **A2** When nobody can answer, deny instead of prompting and pre-approve only narrow tool patterns; read-only jobs get a read-only sandbox. [CC headless](https://code.claude.com/docs/en/headless) (`--permission-mode dontAsk`, `--permission-prompts none`, `--allowedTools`); [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security) (`--sandbox read-only`). B. M.
- **A3** Event-triggered runs ignore events from people without write access, use a chosen tool list, and write only to the triggering item. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations). H. M.
- **A4** Workflows: read-only default token raised per job, no untrusted values interpolated into scripts, no checkout of untrusted code under privileged triggers, ephemeral runners. [GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use). H. M and R.
- **A5** Fail the run when protections did not load: a non-interactive run skips a broken settings file, with its hooks, permission and sandbox rules, and continues. [CC settings](https://code.claude.com/docs/en/settings); [CC headless](https://code.claude.com/docs/en/headless) (`plugin_errors`, `mcp_server_errors`). S. R.

## 7. Communication between agents and memory

- **M1** A message from another agent is data, not the person's consent: it cannot approve a permission, change configuration or run commands; an agent does not ask another session for what was denied in its own. [CC cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging). B. M and R.
- **M2** Hold or refuse inbound messages where they are not needed; require approval before messages leave the machine. [CC cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging). B. M (`crossSessionInbound`, `isolatePeerMachines`, deny `SendMessage`).
- **M3** Authenticate the sender and enforce its permissions at the receiver; sanitise what passes between agents; circuit breakers against cascading failures. [OWASP agent cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). H. M.
- **M4** Validate content before it enters agent memory; isolate memory between users and sessions; expiry, size limits, integrity checks. [OWASP agent cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); memory poisoning is ASI06 in the [OWASP agentic Top 10](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/). B. M and R.

## 8. Publishing to others

- **P1** Validate, then install from your own marketplace on your own machine, before sharing. [CC marketplace creation](https://code.claude.com/docs/en/plugin-marketplaces). S. M (`claude plugin validate`).
- **P2** Decide how updates reach users: change `version` on every release or omit it; offer stable and latest channels; never move a ref without a version change. [CC marketplace hosting](https://code.claude.com/docs/en/plugins/host-marketplace.md). S. R.
- **P3** Rename or remove through an append-only `renames` map; each user must accept a changed install command again. [CC marketplace hosting](https://code.claude.com/docs/en/plugins/host-marketplace.md). B. M.
- **P4** No credentials in the published catalogue; helpers read them from a store on the user's machine. [CC marketplace hosting](https://code.claude.com/docs/en/plugins/host-marketplace.md). B. M (`headersHelper`).
- **P5** Offer a documented, private way to report vulnerabilities; users look for it when judging a project. [OpenSSF evaluation guide](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software); [CC security](https://code.claude.com/docs/en/security). H. R.

## 9. Human factors and honest error

- **H1** Cut approval prompts instead of adding them: people accept 93% of prompts, and sandboxing removed 84% of them. [Anthropic auto mode post](https://www.anthropic.com/engineering/claude-code-auto-mode); [Anthropic sandboxing post](https://www.anthropic.com/engineering/claude-code-sandboxing). S. M.
- **H2** Keep human approval for high-impact or irreversible actions, bound to the exact action shown; a person can still "blindly confirm". [OWASP agent cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [Meta](https://ai.meta.com/blog/practical-ai-agent-security/). B. R and M.
- **H3** An automatic approver or allowlist is no boundary: the vendor's classifier misses 17% of real overeager actions; allowlists are "best-effort guardrails". [Anthropic auto mode post](https://www.anthropic.com/engineering/claude-code-auto-mode); [Cursor agent security](https://cursor.com/docs/agent/security). S. R.
- **H4** Separate development from production so the agent reaches only a copy; do not trust its own account of what it did or what can be undone. [Fortune, deleted production database](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/). S. M and R.
- **H5** Plan first and keep a way back: planning-only mode, feature branch, clean status, frequent commits, checkpoints. [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security); [CC permission modes](https://code.claude.com/docs/en/permission-modes) (`--permission-mode plan`); [CC costs](https://code.claude.com/docs/en/costs) (`/rewind`). S. M and R.
- **H6** Allowlist frequent safe commands and audit the list; one missing space widens a pattern (`Bash(git diff*)` also matches `git diff-index`). [CC security](https://code.claude.com/docs/en/security) (`/permissions`); [CC headless](https://code.claude.com/docs/en/headless). S. M and R.

## 10. Cost and resource limits

- **L1** Cap each unattended run in money, retries and tool calls. [CC headless](https://code.claude.com/docs/en/headless) (`--max-budget-usd`); [OWASP agent cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). B. M.
- **L2** Set spend limits at the account or workspace, outside the agent's reach. [CC costs](https://code.claude.com/docs/en/costs). B. M (workspace and per-member limits).
- **L3** Limit rate, run time and queued actions against "denial of wallet". [OWASP LLM10](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/); [GitHub agent overview](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) (59-minute session limit). B. M.
- **L4** Know what spends unwatched: scheduled tasks, messages from other sessions and teammates resend the whole context; two sessions answering each other can loop for thousands of messages. [CC costs](https://code.claude.com/docs/en/costs); [CC cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging). S. R, and M (`crossSessionInbound: "hold"`).

## 11. Logging, detection and recovery

- **D1** Export telemetry (tokens, cost, tool activity) to your own monitoring; keep prompts out unless policy allows. [CC security](https://code.claude.com/docs/en/security) (OpenTelemetry); [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security) (`[otel]`, `log_user_prompt = false`). B. M.
- **D2** Keep a session log per run, link each commit to it, record denied actions. [GitHub agent risks](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations); [CC headless](https://code.claude.com/docs/en/headless) (`permission_denials`). B. M.
- **D3** Show blocked network requests to the reviewer, in the pull request. [GitHub agent firewall](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/customize-the-agent-firewall). H. M.
- **D4** Log every tool call and decision, redact secrets, alert on unusual rates; rate limits buy time to react. [OWASP agent cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). B. M.

Total: 70 practices.

## Where sources disagree or are silent

**Disagree**

- **Is a person's approval a control?** Claude Code, Codex and Cursor prompt by default, and OWASP asks for approval of risky actions. Anthropic's figures (H1), Meta (H2) and the comments to NIST ("consent fatigue") say it wears out.
- **Detect or design?** Vendors ship classifiers and injection probes with published miss rates. Willison holds that no filter is reliable and reports a paper in which adaptive attacks beat 12 published defences more than 90% of the time ([Willison, November 2025](https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/); paper not fetched).
- **Is "two of three" safe?** Meta allows untrusted input plus state change when no sensitive data is in reach; Willison objects that this can still do harm. Meta says its rule does not cover agent mistakes.
- **Containers.** Claude Code points to containers for running without prompts; Codex warns that credentials inside one can still be taken (I5).
- **Default branch.** GitHub's agent is held to its own branch; Claude Code's auto mode allows a push to any branch of the working repository (R2).
- **Defaults.** Codex: sandbox on, network off. GitHub's agent: firewall on. Claude Code: sandbox off, failing open. Gemini CLI and Cursor: folder trust off.

**Silent, in the pages fetched**

- A bot account for a single developer: GitHub's token page speaks of apps and tokens, not machine users.
- Memory files shared between agents: only OWASP's general advice (M4).
- Signing or provenance for published plugins: the marketplace pages offer pinning only. SLSA v1.0 leaves compromised dependencies and typosquatting largely out of scope.
- Wrong-target actions (wrong repository, branch, environment): only the incident report (H4); no mechanism named.
- A money cap for interactive sessions: `--max-budget-usd` appeared for non-interactive runs only.
- Finished NIST guidance for agents: none fetched; the identity work is at concept stage.

## Recent changes

Only the first item is dated within the last six months; the rest are undated on current pages, or older.

- **MCP, protocol version 2026-07-28:** Dynamic Client Registration is deprecated and the protocol is described as stateless; a state handle is never authentication. [MCP security](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices).
- **Claude Code, by version, undated:** auto mode is the starting mode of interactive sessions; non-interactive runs start in manual mode from v2.1.302; `bypassPermissions` no longer takes effect from project settings from v2.1.257; `--bare` is announced as the future default for `-p`. Advice that assumes a prompt for every action no longer describes the default. [CC security](https://code.claude.com/docs/en/security); [CC settings](https://code.claude.com/docs/en/settings); [CC headless](https://code.claude.com/docs/en/headless).
- **Codex, undated:** the `untrusted` approval policy is retired and can prevent start-up. [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security).
- **SLSA, undated:** the v1.0 page used here is marked retired; v1.2 is current and was not fetched.
- **Older:** auto mode presented as the replacement for skipping permissions (March 2026); OWASP's first agentic Top 10 and NIST's update of its hijacking post (December 2025).

## Not fetched

45 page requests, the agreed stop; 40 returned usable content. Four web searches with generic terms.

- **Read in part:** CC permissions (reply too large; not cited), CC hooks (first third; security section not reached), CC sandboxing and permission modes (end not read).
- **Unusable:** `learn.chatgpt.com/docs/security` (index for another product); a Tom's Hardware article on a database deletion in April 2026 (body cut off; incident not used).
- **No budget left for:** full OWASP agentic Top 10 and LLM01; NIST AI 600-1, SP 800-218A and the agent identity concept paper; Gemini CLI extensions; Codex managed configuration; Devin; the paper Willison reports; the design-patterns paper beyond its [abstract](https://arxiv.org/abs/2506.08837) (not used); SLSA v1.2; OpenSSF Scorecard; CC pages on managed settings, GitHub Actions, memory and scheduled tasks; first-hand incident post-mortems.
