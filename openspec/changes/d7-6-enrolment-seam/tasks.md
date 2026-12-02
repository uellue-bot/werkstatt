## 1. Tests, written to fail first

- [ ] 1.1 devvm unit tests (`~/devvm/tests/`, with a stub for SSH as its tests have): each scenario of `devvm-agent-machine` and both of `enrolment-interface`, the stub enrolment recording arguments, standard input and user. Verified: `tests/run.sh lint unit` fails on each new test before the code, and none is skipped.
- [ ] 1.2 Tests of the machine half in Werkstatt that run without a VM, in a scratch folder with scratch repositories: `werkstatt-incoming` (D 97: 250: foreign, own, upstream, accepted, no upstream), the placing steps' order and failure (I1-a), the token read from standard input (E53), the second run (E56). Verified: Werkstatt's `check.sh` fails on each before the code.
- [ ] 1.3 The test of the whole on the build machine, behind the lock for nested VMs (`design/plan.md`, section 3): create an agent machine from the sandbox's remote, `setup-dev` with a token file, `werkstatt-done` (E55), and the harmless input "egg: foreign commit" pushed to the sandbox's fork and reported by `werkstatt-incoming`. Verified: the test fails before the code; its log notes the outcome of the harmless input.

## 2. Code

- [ ] 2.1 devvm: the agent-machine setting, no identity, `--claude-token-file`, the call of rows I1 to I6, the hints, the host key at `destroy`; `design/requirements.md` and `design/spec.md` of devvm in the same commit. Verified: 1.1 passes; `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e` passes with the number of skipped tests given; the existing `setup-dev` e2e test for a machine that is not an agent machine still passes.
- [ ] 2.2 Werkstatt: the machine half, `enrolment/place.d/` with the steps of this change, `/etc/werkstatt/enrolment`. Verified: 1.2 passes.
- [ ] 2.3 Werkstatt: `werkstatt-incoming` and `werkstatt-done`. Verified: 1.2 passes; shellcheck clean.
- [ ] 2.4 The two owed trials, before the installs step is written: a first install of Claude Code on the `stable` channel, and a plugin installed at a commit; each from the documentation first, then one run in a nested VM. Verified: the commands and their output in the pull request; `enrolment/installs` uses what was seen.
- [ ] 2.5 User documentation: devvm's README (agent machines, the token file, the enrolment settings) and Werkstatt's README (the first enrolment, the one typed token, the limits). Verified: the hallway test of group 4 uses only these.

## 3. Review

- [ ] 3.1 A review of each pull request by an agent that did not write it, the machine half on another model (`design.md`, "Who builds"); the reviewer gets the diff, this change and `CODING_STANDARDS.md` of the skills repository. Verified: the review's findings and what became of each, in the pull request.
- [ ] 3.2 The test of the whole (1.3) passes at the two commits named in the issue that ties the lanes. Verified: its log.

## 4. Hallway test

- [ ] 4.1 A fresh agent with the two READMEs only makes an agent machine on the build machine, enrols it, and says before each step what it expects; the scenarios of the three specifications are its coverage. It notes where it had to guess. Verified: its report, filed with the change before archive.
