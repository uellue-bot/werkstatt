## 1. Tests, written to fail first

- [ ] 1.1 Unit tests in `~/devvm/tests/unit/`, with `virsh` and SSH replaced by functions as its tests do: every scenario of `devvm-agent-machine` (issue 7; E54) and both of `enrolment-interface`, the stub enrolment recording arguments, standard input and user; the two harmless inputs of the proposal; for the mark (answer 76 P): written by `create --agent --from`, refused without `--from`, read by `ssh`, `cp`, `setup-dev`, `reset` and `destroy` with the settings changed afterwards, read before a current folder's `.devvm/` and that folder never sourced, a failed write (nothing left behind), a failed read (the command stops), the default line, both options together, a VM without a mark; the three kinds of lines from `site.env` only, with the environment and a stored `config.env` set otherwise; for `devvm setup` with its answers on standard input and no terminal: a first run with yes and with an empty answer, a second run that keeps a `DEVVM_ENROL_REMOTE` line and changes only the answered value, and a second run that changes nothing and leaves the file identical. Verified: `tests/run.sh lint unit` fails on each new test before the code; none is skipped; `run_tests` is the last line of each file.
- [ ] 1.2 The e2e test (`tests/e2e/lifecycle.sh`) gains one agent machine: created with `-n VM create --agent --from` a local bare repository under devvm's default for sharing and found to share nothing (answer 74 P; the harmless input), still marked after `reset`, `setup-dev` with a stub enrolment from a local bare repository and a token file, destroyed and created again (issue 7: the host key). Verified: it fails before the code.

## 2. Code

- [ ] 2.1 The mark (`create --agent --from`, `--no-agent`, `DEVVM_AGENT_DEFAULT`, one function that reads it, called before any project file and stopping on a failed read; `create` removing what it made when the write fails); `setup` with its third question, an existing `site.env` kept and no question about overwriting; then `create`, `ssh`, `setup-dev`, `destroy` and the hints, for agent machines only; `--help` and the README ("Development with Claude Code") say what differs. Verified: 1.1 passes; shellcheck clean.
- [ ] 2.2 `design/requirements.md` (F11, N1, N2) and `design/spec.md` of devvm in the same commit, each new item with its source. Verified: the reviewer finds a source for every new option.
- [ ] 2.3 The existing behaviour stays. Verified: `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e` passes, with the number of skipped tests given; the existing `setup-dev` e2e test for a machine that is not an agent machine is unchanged and passes.

## 3. Review

- [ ] 3.1 A review on Fable 5.2 by an agent that did not write it (a piece that guards, `design/plan.md`, section 5), with the diff, this change, the interface's table and `CODING_STANDARDS.md` of the skills repository. Verified: the findings and what became of each, in the pull request.

## 4. Hallway test

- [ ] 4.1 A fresh agent with devvm's README only makes an agent machine on the build machine with a stub enrolment, and says before each command what it expects; the scenarios are its coverage. Verified: its report, filed with the change before archive.
