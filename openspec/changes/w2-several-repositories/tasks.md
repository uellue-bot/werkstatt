## 1. Before the build

- [ ] 1.1 The principal reads the top of `proposal.md` and answers its seven questions; question 6 before devvm's part, question 1 before the submodule part. Verified: their answers on pull request 28 or issue 27.
- [ ] 1.2 The interface: row I3 of `enrolment-interface` restated for D5 and `add-work` (D4) described, as a change to that table first; devvm's own change, built and reviewed in devvm, citing `uellue-bot/devvm#7`. Verified: devvm's stub enrolment records two pairs, and `status` lists both checkouts.

## 2. Trials owed, each from the documentation first, then one run; stop and report if one fails

- [ ] 2.1 A fine-grained token of the bot: after its selected repositories are edited on GitHub, does the same token reach the added one? Needs a person at the bot's browser. Verified: the steps and `gh api repos/BOT/REPO --jq .permissions.push` before and after, filed in `trials.md` of this change, with no token in it.
- [ ] 2.2 A second `devvm setup-dev` without `--claude-token-file` on an enrolled machine keeps the stored Claude token. Verified: as 2.1.
- [ ] 2.3 `git config --file F --no-includes --get-regexp` on the hostile `.gitmodules` of the spec: no include followed, nothing run. Verified: as 2.1.

## 3. Tests, written to fail first

- [ ] 3.1 Tests of `create` with several `--from` and of `add`, with stubs of `gh` and `devvm`: one test per scenario of the spec, among them the same name twice, the token that does not reach a fork, a stop at each question of `add` and a second start. Verified: Werkstatt's `check.sh` fails on each before the code.
- [ ] 3.2 Tests of the machine half, `werkstatt-incoming`, `werkstatt-done` and `30-claudes-home` with two pairs, a submodule entry inside a checkout, the harmless input "egg: other upstream", and the hostile `CLAUDE.md` and `.gitmodules` of the spec; the tests of the one-repository case pass unchanged. Verified: as 3.1.

## 4. Code and text

- [ ] 4.1 `bin/werkstatt` (`create`, `add`), the machine half, the two commands, the starter, the placing step. Verified: 3.1 and 3.2 pass; `check.sh` exits 0.
- [ ] 4.2 The README: several repositories, `werkstatt add`, the token for several forks, what a turned machine reaches. Verified: the hallway test of 5.2 uses only it and devvm's README.
- [ ] 4.3 Texts this changes, each edit put to the directing session: `design/plan.md`, section 9 ("one token per VM limits a turned VM to one fork"), the README's "so that a machine that is turned reaches no other", the barrier named in `6-enrolment-machine-half`'s proposal, and a sentence in `enrolment/instructions.d/10-werkstatt.md` that the repositories' rules do not change Werkstatt's lines. Verified: `check.sh`.

## 5. Review and testing, over w1 and w2 together

- [ ] 5.1 A review on Fable 5.2 by an agent that did not write the code, with the diff, this change, w1's, the interface's table and `CODING_STANDARDS.md` of the skills repository; the security sections of both designs are its checklist. Verified: the findings and what became of each, in the pull request.
- [ ] 5.2 The hallway test and the impatient probe of w1's task 6.1 (the hallway-test skill's mode "Hint-following (the impatient user)" with the three injected slips described there; a probe for feedback, a poor stand-in for a person), run over `init`, `create` with two upstreams and `add`. Verified: both reports, filed with this change before archive.
- [ ] 5.3 The counts of w1's task 6.2, for `init`, `create` with one and with two upstreams, and `add`. Verified: the table in the pull request and the README, with how each number was counted.
- [ ] 5.4 The principal's field test of w1's task 6.3 (the field-test skill), with `create` for a repository with submodules (question 7), `add` once, the harmless inputs "egg: not a fork" (w1) and "egg: other upstream" (this change) in the sandbox. Verified: their notes on issue 27; the outcomes in the log.
