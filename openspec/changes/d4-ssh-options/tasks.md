# Tasks: d4

Work in a worktree of `~/devvm`, on a `*-draft` branch. Read `~/devvm/CLAUDE.md` first and follow it.

## 1. Tests, written to fail first

- [ ] 1.1 In `tests/unit/ssh_probe.sh` or a new `tests/unit/ssh_options.sh` (ending with `run_tests`): with the real `ssh`, `ssh -F FILE $SSH_OPTS -G x` for a FILE that sets the three options to `yes` gives three times `no`. `-F` is needed because `ssh` does not read `$HOME/.ssh/config` of the test's fresh `HOME` (design, table). Verified by: fails before line 296 changes.
- [ ] 1.2 In `tests/unit/hints.sh`: `devvm ssh -A`, `-tA true`, `-X`, `-Y` are refused before the stubbed connection is made, with the message; `devvm ssh -L 8080:localhost:8080` still reaches it (the existing `test_ssh_options_go_to_ssh_unchanged` is altered to say which options pass). `--forward-agent` prints the warning and connects; with `DEVVM_SSH_FORWARD_AGENT=0` in `site.env` it is refused, also against the environment and `config.env`. Verified by: fail first.
- [ ] 1.3 A unit test that `vm_git` hands git an `ssh` command with the three options first. Verified by: fails first.
- [ ] 1.4 In `tests/e2e/lifecycle.sh`, the harmless inputs: with an agent started for the test (`ssh-agent`) and `devvm ssh --forward-agent 'test -n "$SSH_AUTH_SOCK"'` passing, `devvm ssh 'echo ${SSH_AUTH_SOCK:-none}'` prints `none` and `devvm ssh -A true` fails. Verified by: `DEVVM_E2E_REQUIRED=1 tests/run.sh e2e` fails at this step first.

## 2. Code

- [ ] 2.1 `SSH_OPTS` (line 296). Verified by: 1.1, 1.3.
- [ ] 2.2 `cmd_ssh`: `--forward-agent`, the check with `ssh -G`, the messages. Verified by: 1.2.
- [ ] 2.3 `DEVVM_SSH_FORWARD_AGENT` in `defaults.env` (1) and as a commented line in the `site.env` that `cmd_setup` writes; read from `site.env` only. Verified by: 1.2.
- [ ] 2.4 `usage` and `README.md`: the paragraph "Why not SSH agent forwarding" now says what devvm enforces, names the flag and the site's setting, and says what stays open (port forwardings from the user's configuration). Verified by: a read as a first user.

## 3. devvm's own documents, in the same commit as the code

- [ ] 3.1 `design/requirements.md`: alter N1 ("no SSH agent forwarding" becomes enforced, with the flag as the named exception; source uellue-bot/devvm#4) and the limitation "`devvm ssh CMD` is plain `ssh`" (arguments are checked first).
- [ ] 3.2 `design/spec.md`: alter "SSH and remote execution" (the first item: six options; the last item: enforced, with the table of what was checked about `-A` and `-o`), and the sentence "Arguments that begin with `-` go to ssh unchanged" under "setup.sh". Record question d4-a under "Open questions" until answered.

## 4. Check and review

- [ ] 4.1 `tests/run.sh lint unit` and `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e`, with the output and the number of skipped tests.
- [ ] 4.2 Review on Fable 5.2 by an agent that did not write it. It tries to get an agent socket into a VM without `--forward-agent` (flags, `-o`, a configuration file) and reports each attempt.

## 5. Hallway test

- [ ] 5.1 A fresh agent with devvm's README only, on a machine whose `~/.ssh/config` forwards the agent for all hosts: log in, look for the socket, forward a port, then forward the agent on purpose. The scenarios are part of what it covers. Verified by: its report, recorded before archive.
