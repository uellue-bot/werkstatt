## 1. Tests, written to fail first

- [x] 1.1 Tests of `werkstatt-incoming` in scratch repositories with keys made per test (D 97: 250): foreign signed, foreign unsigned, own, from upstream, no upstream, status 0 when nothing is foreign; and for an accepted tip (answer 57 P): the tip and what it reaches are accepted, a commit added after it is foreign again, a merge of the accepted integration branch is quiet, a successor's enrolment accepts nothing, an abbreviated id is refused though unique (review finding V16), a bad `--accept` writes nothing, and with upstream recorded as the bot's fork the first line says so (answer 78 P). Verified: Werkstatt's `check.sh` fails on each before the code.
- [x] 1.2 Tests of the machine half without a VM, called as row I3 has it in a scratch folder with `sudo` and the installs replaced by stubs: the steps' order and a failing step (I1-a), parameters missing, the token read from standard input and absent from arguments and output (E53), no token and no prompt (D 106: 265), a second run (E56), the remotes, no checkout yet (review finding V12), upstream is the bot's fork: recorded and said (answer 78 P). Verified: `check.sh` fails on each before the code.
- [x] 1.3 Tests of `werkstatt-done` with `git push` replaced by a stub (E55; the case before the token; upstream is the bot's fork, answer 78 P), and that its output holds the limits. Verified: as 1.2.
- [ ] 1.4 The test of the whole on the build machine, behind the lock for nested VMs (`design/plan.md`, section 3): an agent machine made with `devvm -n VM create --agent --from` the sandbox's remote (answer 76 P), `devvm setup-dev` with a token file, the GitHub token placed, `werkstatt-done` (E55), and the harmless input "egg: foreign commit" on the sandbox's fork reported by `werkstatt-incoming`. Verified: it fails before the code; its log notes the outcome of the harmless input. Written as `tests/vm/enrolment-whole.sh`; not run yet: it needs piece d7 on devvm's `build`.

## 2. Code

- [x] 2.1 The machine half, `enrolment/place.d/` with the steps of this change, `/etc/werkstatt/enrolment`, `/etc/werkstatt/own-key`. Verified: 1.2 passes; shellcheck clean.
- [x] 2.2 `werkstatt-incoming` and `werkstatt-done`. Verified: 1.1 and 1.3 pass.
- [x] 2.3 The two owed trials, before the installs step is written: a first install of Claude Code on the `stable` channel, and a plugin installed at a commit; each from the documentation first, then one run in a nested VM. Verified: the commands and their output in the pull request; `enrolment/installs` uses what was seen. If either cannot be done, stop and report. Done: `trials.md`.
- [x] 2.4 Werkstatt's README: the first enrolment, the one typed token, `werkstatt-done`, the limits, and the order for a private repository (token, clone, `setup-dev` again). Verified: the hallway test uses only it and devvm's README.

## 3. Review

- [ ] 3.1 A review on another model by an agent that did not write it, with the diff, this change, the interface's table and `CODING_STANDARDS.md` of the skills repository. Verified: the findings and what became of each, in the pull request.
- [ ] 3.2 The test of the whole (1.4) passes at the two commits named in the issue that ties the lanes. Verified: its log.

## 4. Hallway test

- [ ] 4.1 A fresh agent with the two READMEs only enrols an agent machine on the build machine and says before each step what it expects; the scenarios are its coverage. Verified: its report, filed with the change before archive.
