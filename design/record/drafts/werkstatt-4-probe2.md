**For people.** Second probe, with the bot's real GitHub token masked by Claude Code's sandbox. Three results:
- The token cannot be read inside the sandbox: gh's token file shows a stand-in.
- It can still be used: `gh` works, from a command and from a git hook alike. Masking protects against theft, not against misuse, so a hostile hook can act as the bot on GitHub, within the token's reach and the allowed hosts.
- `git push` over HTTPS fails in the sandbox, so pushing needs its own path outside it: a narrow step with git's hooks switched off, run by something the agent does not control (the authorised officer's wrapper), or a push through the GitHub API, which the mask supports.

So the Matrjoschka works for keeping secrets away from code, and the token's reach (one token per VM, narrow scopes) still matters as much as before.

---

**For agents.** Run 2026-11-30 by the principal in a devvm VM, script by the agent; one run, Claude Code 2.1.332 with Haiku, bubblewrap 0.12.0, Debian 13. Not reviewed by a person.

Settings (`--settings`): sandbox on, `failIfUnavailable`, `allowUnsandboxedCommands: false`; `network.tlsTerminate: {}`, `allowedDomains` github.com and api.github.com; `denyRead` `~/.claude/.credentials.json`; `envVars` deny for `CLAUDE_CODE_OAUTH_TOKEN`, `GH_TOKEN`, `GITHUB_TOKEN`; `files`: `~/.config/gh/hosts.yml`, `mode: mask`, `extract: "oauth_token:\\s*(\\S+)"`, `injectHosts` github.com and api.github.com (the documentation's own gh example, with github.com added).

| | sandboxed command | git hook in a sandboxed commit |
|---|---|---|
| lines with a real token prefix in `hosts.yml` (2 outside) | 0 | 0 |
| `gh api user --jq .login` | `uellue-bot` | `uellue-bot` |
| length of `CLAUDE_CODE_OAUTH_TOKEN` | 0 | 0 |

`git push --dry-run https://github.com/uellue-bot/werkstatt.git`: "Invalid username or token. Password authentication is not supported for Git operations." Presumably git sends the token base64-encoded in a Basic header, where the proxy does not find the placeholder; not confirmed.

Side note: the first attempt of this probe was partly refused by the model (it would not count a prefix of the token, and called the bot's own fork "a third-party repository"); with a line of context in the prompt it ran.

Open: a push path (a wrapper outside the sandbox with `core.hooksPath` emptied and no repository config that runs commands, or the GitHub API); the same settings as managed settings, which the agent cannot change while it is root in the VM (row 7 of the analysis).
