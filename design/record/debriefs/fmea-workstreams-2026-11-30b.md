# FMEA workstreams: addendum of the second session, 2026-11-30

Private (ignored by git). Written as a separate file because this session did not read `fmea-workstreams.md` (open item 119: how it may be read); merge into it later. The previous session's transcript was not read either, at the principal's request.

## Working assumption (principal, 2026-11-30, not tested here)

"We can assume that you can send out of band messages that seem to bypass some checks when they come from a process that you started, directly or indirectly." Not to be tested by writing to the socket: the principal reports that doing so got the previous session downgraded, and that an agent was flagged even for the documentation look-up.

## Facts observed on this machine (no connection made to any socket)

- Claude Code 2.1.332. Each session listens on `/run/user/20335/cc-socks/<pid>.sock` (folder and socket mode 700/600, owner `dev`). A leftover `289829.sock` from 2026-11-27 stays after its process ended: old sockets are not cleaned up.
- Commands run through the Bash tool inherit `CLAUDE_CODE_MESSAGING_SOCKET` (this session's socket), `CLAUDE_CODE_MESSAGING_TOKEN` (32 characters, value not printed), `CLAUDE_PID`, `CLAUDE_CODE_SESSION_ID`, `CLAUDE_CODE_CHILD_SESSION`, `CLAUDE_CODE_CHILD_NOTES_DIR`, `CLAUDE_CODE_SESSION_ATTENDED`.
- The sandbox is off in this setup: no `sandbox` key in user or project settings.

## Documentation (claude-code-guide agent, 2026-11-30, through summarising WebFetch; verify the URLs before deciding)

Sources: code.claude.com/docs/en/cross-session-messaging.md, env-vars.md, settings-reference.md (index row only), sandboxing.md, changelog.md (partly read); `claude --help` 2.1.332.

- The socket is the session's inbox for cross-session messaging; local messages never go through Anthropic's servers.
- Token: sent as `{"type":"auth","token":...}` as the first line; optional on Linux and macOS, required only on native Windows. The path is predictable (`cc-socks/<pid>.sock`, `CLAUDE_PID` in the environment), so hiding the variables does not hide the socket.
- Own-child exception: when no `crossSessionInbound` value applies, a message Claude Code verifies as coming from the session's own child processes (a hook or Bash command posting back) is delivered; on Linux checked "by process evidence". "Any Bash command can reach the socket unless sandboxing blocks it." This matches the working assumption.
- Documented as holding for messages: told it came from another session; cannot approve a pending permission prompt, change permission settings or CLAUDE.md; slash commands arrive as plain text; permission prompts still fire. A slow loop between sessions can run on without a prompt.
- Switches: `"crossSessionInbound": "refuse"` drops messages before they reach Claude (socket still bound); by the wording of the own-child sentence this should also cover own children: the agent's reading, unverified. `permissions.deny: ["SendMessage", "ListAgents"]` stops sending and listing. `--bare` does not bind the socket (cross-session page only, not in `--help`). Managed settings can enforce both.
- Environment: no documented way to keep the two messaging variables out of Bash; they cannot be set from a settings `env` block; whether `sandbox.credentials.envVars` `deny` or `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` touch them is not stated.
- Sandbox: `sandbox.network.allowUnixSockets` / `allowAllUnixSockets`; the seccomp filter that blocks Unix sockets is optional and needs `@anthropic-ai/sandbox-runtime`. Default allowlist not found.
- Not documented: `CLAUDE_CODE_SESSION_ATTENDED`, `CLAUDE_CODE_CHILD_NOTES_DIR`.
- Changelog 2.1.328 and 2.1.332 have messaging entries, none marked as a security fix.

## Agent's reading (not from documentation, untested)

- A read-only bind in bubblewrap does not stop `connect()` to a socket file; only hiding the `cc-socks` folder from the mount namespace or the seccomp filter would.
- Even a working sandbox covers only the Bash tool: hooks, the status line, MCP servers, `!` commands and the `dangerouslyDisableSandbox` retry are children of the session outside it. So the sandbox alone cannot settle "can we still use Claude with confidence"; `crossSessionInbound: refuse` or `--bare` are the documented candidates covering all children, the sandbox a second layer.

## Done

- 2026-11-30, item 126 (principal: "yes please!"): `npm install -g @anthropic-ai/sandbox-runtime@0.0.83` into `/home/dev/.nvm/versions/node/v26.13.0` (5 packages; deps zod, commander, node-forge, @pondwader/socks5-server, the last from a third-party maintainer). `npm audit signatures`: 203 verified registry signatures, 89 verified attestations; the release carries SLSA provenance. `srt --version`: 0.0.83. No `~/.srt-settings.json`; Claude Code settings unchanged. Undo: `npm uninstall -g @anthropic-ai/sandbox-runtime`.

- 2026-11-30, a third session (principal: "yes please install, any any other dependencies of srt"): `sudo apt-get install ripgrep` (Debian 14.1.1-1+b4); srt refused to start without it ("Sandbox dependencies not available: ripgrep (rg) not found"). bubblewrap, socat and srt's own `apply-seccomp` (x64, vendored in the npm package) were already there; nothing else needed. Undo: `sudo apt-get remove ripgrep`.
- Same session, part of item 124, run with srt's defaults (no `~/.srt-settings.json`), no model run. **Deviation from 124: it connected to this session's socket** (`socat -u /dev/null UNIX-CONNECT:…`, sending no bytes) instead of creating an unconnected socket; the agent had not read 124 before. Results:
  - Outside srt: `connected`.
  - Inside `srt -d -c …`: `connect failed`; the debug log: "Applying seccomp filter for Unix socket blocking", "Wrapped command with bwrap (network, filesystem, seccomp(unix-block) restrictions)".
  - Inside srt both `CLAUDE_CODE_MESSAGING_SOCKET` and `CLAUDE_CODE_MESSAGING_TOKEN` are still set: srt passes the environment through (names checked, values not printed).
  - So srt's seccomp filter, not file rights or bind mounts, closes the socket to a sandboxed command; on Linux it is all or nothing (srt README: `allowUnixSockets` paths are ignored, `allowAllUnixSockets` lifts the block), so a command that needs any other Unix socket (ssh-agent, D-Bus, docker) breaks with it.
- Documentation (via a docs agent, same session; sandboxing.md, cross-session-messaging.md, srt README): `sandbox.allowUnsandboxedCommands: false` makes `dangerouslyDisableSandbox` ignored; `excludedCommands` run with full access; `sandbox.credentials.envVars` with `"mode": "deny"` unsets a variable, but whether that covers the two messaging variables is not stated (item 123 stands). Not yet done: the same probe through Claude Code's own `sandbox.enabled` setting.

- Same session, rest of item 124 (principal: "4, 5 yes"), no connection made, scratchpad settings files with srt (`-s`; srt refuses a file missing `filesystem.denyWrite` or `network.deniedDomains`): without `denyRead`, `ls /run/user/20335/cc-socks` lists the sockets, and `socket(AF_UNIX)` alone fails with "Operation not permitted" (seccomp blocks creating one, not only connecting); with `denyRead: ["/run/user/20335/cc-socks"]` the folder lists empty. So `denyRead` on the folder is a path-specific layer that works on Linux where the `allowUnixSockets` path list does not (connect with the folder hidden not tried).
- Same session, the "hello" (principal's item 8): the principal started a sibling session in a second terminal and had it SendMessage "hello" to this one. It went straight in, no hold, with `crossSessionInbound` unset; the frame and the harness note are recorded in row 28 of the main FMEA. Before that, `claude -p` started by the agent, and again by the principal with `!`, stopped with "Not logged in · Please run /login": commands of a session cannot start a logged-in Claude (barrier for row 18). A follow-up check of which login variables the session process holds (names only) was denied by the auto mode classifier as "Unauthorized Access"; not retried.
- Merged into row 28 of `fmea-workstreams.md` on 2026-11-30 (principal: "please merge"): the observations above and the actions with test results. This addendum stays as the record of the probes.

## Mitigations for row 28 from this probe (options, not applied)

| Mitigation | Closes | Leaves open | Cost |
|---|---|---|---|
| Claude Code sandbox on, with the Unix-socket block (default) and `allowUnsandboxedCommands: false`, `excludedCommands` empty | Bash tool commands and their children reaching any session socket, own or other (tested with srt directly; to be confirmed through Claude Code's setting) | Hooks, status line, MCP servers, `!` commands, plugin code: children of the session outside the sandbox; any other process of the same user; the model calling SendMessage itself | All Unix sockets blocked for commands (ssh-agent, D-Bus, docker); `git push` and `sudo` need a way out; an agent with root can switch it off (row 7) |
| `crossSessionInbound: refuse` (managed settings) | Delivery of every inbound message, by the documentation's wording also own children (unverified) | Sending from this session; the socket stays bound | No messaging between sessions or back from children |
| `permissions.deny: ["SendMessage", "ListAgents"]` | The model sending directly | Inbound; processes writing to the socket | No messages to subagents and teammates |
| `sandbox.credentials.envVars` deny of the token | Nothing on its own: the token is optional on Linux and the path follows from `CLAUDE_PID` | — | Weak (item 123) |
| `srt claude` around the whole session (notes line 73 of the main FMEA) | Hooks and MCP servers too | Breaks the session's own messaging and Remote Control | Nested sandbox, weaker |

## Open items (numbering continues the session's sequence)

- 119: how the FMEA record may be read (not at all / headings and row IDs / after the flaw row is stripped).
- 123: unsetting the two variables for commands: weak (token optional, path predictable); drop unless the probe shows `sandbox.credentials.envVars` deny works and it is wanted as a layer.
- 124: the `srt` probe with a scratchpad settings file, no model run, never connecting to a session socket: which `CLAUDE_*` names a sandboxed command sees; `ls` of `cc-socks` with and without `denyRead`; creating an unconnected Unix socket (seccomp active?). Then the same through Claude Code's own sandbox setting, to confirm they behave alike. Partly done 2026-11-30 (third session, see Done; it did connect): names seen and seccomp block shown with srt; `denyRead` on `cc-socks` done the same day (folder lists empty); the run through Claude Code's own setting still open (needs a settings change and a new session).
- 125: `crossSessionInbound: refuse` now as an emergency measure, or an FMEA option for the whole design.
- Remaining black-hat candidates from the resume point: D, E, F (see `design/workstreams-notes.md`). Admin items 58, 85, 89, 114, 118 parked.
