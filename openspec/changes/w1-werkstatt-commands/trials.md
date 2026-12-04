# Trials of the change w1-werkstatt-commands

Not reviewed by a person. Run 2026-12-04 on the build machine by the builder (Claude Code, Opus 5.5), with a scratch `HOME` and a scratch `GH_CONFIG_DIR`, never the machine's own gh login; no token appears below.

## The earlier trial 2.1: gh's login in a folder of its own (superseded)

The principal replaced gh's own login by a token file of Werkstatt's on 2026-12-04 (decision 3); trial 2.1 is now the classic token of `tasks.md` and has not run: it needs the principal at the bot's browser. What follows is kept as the reason no `gh auth` command runs for the bot.

**gh's source, v2.46.0** (the version installed: `gh version 2.46.0 (2025-01-13 Debian 2.46.0-3)`), read from `github.com/cli/cli` at the tag `v2.46.0`:

- `internal/config/config.go`: `Login` stores the token in the keyring unless `--insecure-storage`, then calls `activateUser`, which first runs `keyring.Delete("gh:github.com", "")`, the slot of the active token, whatever `GH_CONFIG_DIR` is and also with `--insecure-storage`. `Logout` deletes `("gh:github.com", "")` and `("gh:github.com", USER)`. `ActiveToken` reads `("gh:github.com", "")` from the keyring when the configuration holds no token.
- `internal/keyring/keyring.go` wraps `github.com/zalando/go-keyring` v0.2.4 (`go.mod`). Its `keyring_unix.go` (Linux and the BSDs) talks to the Secret Service over the D-Bus session bus (`secret_service.go`: `dbus.SessionBus()`); its `keyring_darwin.go` runs `/usr/bin/security` by that path.
- `github.com/godbus/dbus/v5` v5.1.0, `conn.go`: `getSessionBusAddress` takes `DBUS_SESSION_BUS_ADDRESS` when it is set and not `autolaunch:`; `getTransport` knows `unix`, `tcp` and `nonce-tcp`; any other transport is an error.

So on Linux `DBUS_SESSION_BUS_ADDRESS=disabled:` keeps a gh from the keyring; on macOS no variable does. `bin/werkstatt` gives every gh of the bot that address and refuses to run on any system but Linux.

**The browser flow with standard input closed** (a scratch `HOME` and `GH_CONFIG_DIR`, `GH_BROWSER=echo`, stopped by `timeout 30` before any login):

```
$ env -u GH_TOKEN -u GITHUB_TOKEN HOME=$S/home GH_CONFIG_DIR=$S/cfg GH_BROWSER=echo \
    timeout 30 gh auth login --hostname github.com --web --insecure-storage --git-protocol https < /dev/null
! First copy your one-time code: XXXX-XXXX
Open this URL to continue in your web browser: https://github.com/login/device
(exit 124, stopped by timeout)
```

It asked nothing (no question about git's credential helper or an SSH key) and wrote no file in either scratch folder.

**The keyring with and without the address**, in a scratch D-Bus session (`dbus-run-session`, no root; no Secret Service runs in it), `dbus-monitor --session` recording, `gh auth token` with an empty scratch `GH_CONFIG_DIR`, which makes gh look in the keyring:

| `DBUS_SESSION_BUS_ADDRESS` | gh's output | gh on the bus |
|---|---|---|
| the scratch session's | `no oauth token found for github.com`, exit 1 | `Hello`, then `org.freedesktop.Secret.Service` `Get` and `Unlock` on `/org/freedesktop/secrets/aliases/default` (answered "not provided by any .service files") |
| `disabled:` | `no oauth token found for github.com`, exit 1 | nothing |

**Still for the principal** (needs the bot's browser login on the workstation, and the principal's own gh login with its token in the keyring and in a file, one case each): that after `werkstatt init` the principal's `gh auth status`, keyring entry `gh:github.com` and `~/.gitconfig` are unchanged; where the bot's token lies and its mode; the scopes `gh auth status` reports; that the token can fork, switch Issues on, invite, set the limit and make a label; that deleting a scratch repository with it is refused. Trials 2.2 and 2.3 need a fine-grained token of the bot and were not run.
