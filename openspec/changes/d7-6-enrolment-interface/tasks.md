## 1. Tests, written to fail first

- [ ] 1.1 The two scenarios of `enrolment-interface` as unit tests in `~/devvm/tests/`, with a stub enrolment that records its arguments, standard input, user and working directory (issue 7, acceptance). They are task 1.1 of the change `d7-devvm-agent-machine`. Verified: `tests/run.sh lint unit` fails on both before the code.
- [ ] 1.2 In Werkstatt, a test that calls the machine half exactly as row I3 has it, from a scratch folder that stands in for the unpacked tree. It is part of task 1.2 of the change `6-enrolment-machine-half`. Verified: Werkstatt's `check.sh` fails on it before the code.

## 2. Keeping the table true

- [ ] 2.1 When the specifications of d2 and d3 are on `build`: match the names of rows I1 and I3 to theirs, in this file's specification only. Verified: `openspec validate d7-6-enrolment-interface --strict`; a search for each `DEVVM_` name in the three changes finds one spelling.
- [ ] 2.2 The issue on `uellue-bot/werkstatt` that ties the lanes names the two commits (devvm, Werkstatt) at which the test of the whole passed. Verified: the issue.

## 3. Hallway test

- [ ] 3.1 A fresh agent with the table alone writes a stub enrolment and the four lines of `site.env`, and says what it expects `devvm setup-dev` to do with them; then the stub is run by the built devvm on the build machine. Verified: its report, with where it had to guess, filed with the change before archive.
