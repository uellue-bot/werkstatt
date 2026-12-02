**For people.** The probe ran: a git hook fired by a sandboxed `git commit` runs inside Claude Code's sandbox. It could not read a file the sandbox denies, did not get a variable the sandbox withholds, and could not reach the network. Without the sandbox, the same hook got all three. So the inner layer of the Matrjoschka works for git hooks too, as configured below; Claude Code's own hooks and MCP servers still run outside it.

---

**For agents.** Run 2026-11-30 by the principal in a devvm VM, script by the agent; one run, Claude Code 2.1.332 with Haiku, bubblewrap 0.12.0 on Debian 13 (bubblewrap installed for this, it was missing). Only a dummy secret file and a dummy variable were used. Not reviewed by a person.

Settings passed with `--settings`:
```json
{"sandbox": {"enabled": true, "failIfUnavailable": true, "allowUnsandboxedCommands": false,
  "filesystem": {"denyRead": ["<run>/secret.txt"]},
  "credentials": {"envVars": [{"name": "FAKE_TOKEN", "mode": "deny"}]}}}
```

What the existing `pre-commit` hook wrote:

| | without sandbox | sandboxed `git commit` |
|---|---|---|
| denied file | `dummy-secret-content` | `cat: ../secret.txt: Permission denied` |
| withheld variable | `probe-value` | empty |
| `https://example.com` | `200` | `CONNECT tunnel failed, response 403` |

Next: the same with the real paths and names (`~/.claude/.credentials.json`, gh's `hosts.yml`, `CLAUDE_CODE_OAUTH_TOKEN`, `GH_TOKEN`), set where the agent cannot change them (managed settings), and a look at what still runs outside: Claude Code's hooks, MCP servers, `!` lines in skills.
