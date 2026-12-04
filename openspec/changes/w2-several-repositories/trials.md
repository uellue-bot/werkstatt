# Trials of the change w2-several-repositories

Not reviewed by a person. Run 2026-12-04 on the build machine by the builder (Claude Code, Opus 5.5); no token appears below.

## Trial 2.1: a token whose repositories are edited

Not run: it needs a person at the bot's browser. Until it has run, `werkstatt add` does not rely on it: when the machine's token does not reach a new fork, `add` asks for a new token for all the machine's forks (decision 5).

## Trial 2.2: a second setup-dev without --claude-token-file

Not run by the builder: it needs an enrolled machine with a Claude token. What the code says: devvm's `setup-dev` sends standard input only with `--claude-token-file` (`/dev/null` otherwise), and `enrolment/enrol` reads and replaces the stored token only with `--claude-token-stdin`; without it, `~/.config/werkstatt/claude-oauth-token` is not touched. `werkstatt add` runs `setup-dev` without the option.

## Not run for real: step 50-submodules as root through runuser

The builder's report of 2026-12-04 said the unit tests cover the `runuser` path of `enrolment/place.d/50-submodules`; they did not: every test of the step replaced `as_user_prefix` (review of w2, finding 6). Since then one test reads the commands the step would start and checks that each git runs as `/usr/sbin/runuser -u USER -- /usr/bin/env -i HOME=…`; `runuser` itself needs root and was not run. The step has not run in an agent machine.

## Trial 2.3: submodules fetched over HTTPS only

**From the documentation** (`git help config`, git 2.47.3, the version installed): "protocol.allow: If set, provide a user defined default policy for all protocols which don't explicitly have a policy (protocol.<name>.allow). By default, if unset, known-safe protocols (http, https, git, ssh) have a default policy of always, known-dangerous protocols (ext) have a default policy of never, and all other protocols (including file) have a default policy of user." So `-c protocol.allow=never -c protocol.https.allow=always` leaves HTTPS alone allowed; `-c` reaches the git processes the submodule command starts.

**One run**, in a scratch folder `$T` with git's global and system configuration off: an outer repository whose `.gitmodules` names five submodules, `ext::sh -c touch% $T/x`, `file://$T/local-target`, `git@github.com:me/x`, the path `$T/local-target`, and `https://github.com/octocat/Hello-World` (public, at its commit `7fd1a60b01f91b314f59955a4e4d4e80d8edf11d`); cloned with `--no-local`, then in the clone:

```
$ git -c protocol.allow=never -c protocol.https.allow=always submodule update --init --recursive
fatal: transport 'ext' not allowed
...
fatal: transport 'file' not allowed          (file:// and the plain path both)
...
fatal: transport 'ssh' not allowed
Cloning into '$T/clone/https'...
...
Failed to clone 'ext' a second time, aborting
(exit 1)
$ ls $T/x
ls: cannot access '$T/x': No such file or directory
$ git submodule status
-93ef9cc0... ext
-93ef9cc0... file
 7fd1a60b01f91b314f59955a4e4d4e80d8edf11d https (heads/master)
-93ef9cc0... localpath
-93ef9cc0... ssh
```

Only the HTTPS submodule was fetched; the four others stayed uninitialised (`-`), and nothing ran. git tries every submodule once before it retries the failed ones and gives up, so a hostile address does not keep a later HTTPS one from being fetched; the command then ends with status 1, which the enrolment reports. The scratch folder was removed afterwards.
