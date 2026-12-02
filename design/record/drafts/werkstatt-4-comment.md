**For people.** Claude Code's own sandbox for shell commands could be the inner layer of the Matrjoschka, built from configuration rather than code of our own. According to the documentation, it can hide credential files and token variables from the commands Claude runs (tests, builds, installs), block the escape hatch, and stop commands from writing new git hooks. It does not cover Claude Code's own hooks, MCP servers or typed `!` commands, and whether existing git hooks run inside it is not documented. Its settings are only a barrier if the agent cannot change them, which means managed settings placed from outside and an agent user without root.

The Matrjoschka removes the code-borne paths to the credentials, not the text-borne ones: a session that reads hostile text can still be steered to misuse what it holds itself.

Next step: a probe of the git hook question. It cannot run in the current VM yet: bubblewrap, which the sandbox needs on Linux, is not installed there.

---

**For agents.** Written by the agent from the documentation (sandboxing.md, sandbox-environments.md, read 2026-11-30 through the `claude-code-guide` agent); nothing tried yet; not reviewed by a person. Details and quotes: `design/research/claude-code-features.md`, section 12 (g), in the skills repository (not yet committed, 2026-11-30).

- Files: `sandbox.filesystem.denyRead` for `~/.claude/.credentials.json` and gh's `hosts.yml`; readable by default ("This default still allows reading credential files"). `denyRead` does not stop the Read tool, which needs a permission rule.
- Variables: `sandbox.credentials.envVars` with `{"name": "GH_TOKEN", "mode": "deny"}` per variable; "There is no built-in credential deny list", so `CLAUDE_CODE_OAUTH_TOKEN` and `GH_TOKEN` are named. `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` strips credentials from all subprocesses.
- Escape hatch: `"allowUnsandboxedCommands": false` "holds even when a project's settings set `true`"; with `sandbox.failIfUnavailable`, a missing sandbox is an error rather than a silent fallback.
- Hooks: `.git/hooks` and `.git/config` are write-protected for sandboxed commands. Not documented: whether hooks fired by a sandboxed `git commit` run inside the sandbox.
- Outside the sandbox: Claude Code's built-in file tools, its hooks, MCP servers, plugin monitors, typed `!` commands. `srt claude` (the sandbox runtime around the whole of Claude Code) also covers hooks and MCP servers; on Linux its deny list is built once at launch.
- Probe planned: a throwaway repository, an existing `pre-commit` hook that tries to read a dummy secret file covered by `denyRead` and a dummy variable covered by `envVars`, a `git commit` run in the sandbox, and a control run of the same reads as plain sandboxed commands.
