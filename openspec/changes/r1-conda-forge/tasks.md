## 1. Stage 1: v0.0.1 (the principal, 2026-12-07)

- [ ] 1.1 Werkstatt's `LICENSE`: MIT, crediting "Dieter Weber (Forschungszentrum Jülich)", with the energymanager notice under its own heading; the headers of `werkstatt-reading-guard` and `werkstatt-read` name it. Verified: `check.sh`; the principal reads the file in the pull request.
- [ ] 1.2 A `/simplify` pass on the code of `build` in Werkstatt and devvm. Verified: each repository's check (`check.sh`; `tests/run.sh lint unit`) passes after it, the number of skipped tests given.
- [ ] 1.3 One pull request per repository from `build` to `uellue/werkstatt` and `modama-rdm/devvm`, its description grouped by piece from the branch's log and diff, the summary on top left to the principal. Verified: every commit of the log is under a heading.
- [ ] 1.4 The principal's acts: merge, tag `v0.0.1`, GitHub release with notes drafted by an agent, `stable` at the tag's commit, in both repositories. Verified: `git ls-remote --tags --heads` shows `refs/tags/v0.0.1^{}` and `refs/heads/stable` at one commit in each.
- [ ] 1.5 Scenario "A plain update reaches v0.0.1" on a fresh VM following the README. Verified: the output of `werkstatt-update` and `--status`.

## 2. Stage 2: tests, written to fail first

- [ ] 2.1 `--version` installed and from a checkout, for both commands (#34, devvm#16); `devvm update` from a package. Verified: `check.sh` and devvm's `tests/run.sh unit` fail on each before the code.
- [ ] 2.2 The enrolment's default: no `WERKSTATT_ENROL_SOURCE` gives the installed version's tag; a typed value or `--werkstatt` wins; `init` writes no value for the default; `add` against an older enrolment prints both and goes on. With `git ls-remote` and devvm replaced by stubs, as `tests/test_werkstatt.py` does. Verified: `check.sh` fails on each before the code.
- [ ] 2.3 The README's comparison of installed files with the tag finds one changed byte. Verified: as 2.2.

## 3. Stage 2: code and recipes

- [ ] 3.1 `VERSION` read by both commands; `devvm update` from a package; the default enrol source and the line for differing versions. Verified: 2.1 and 2.2 pass; devvm's `design/requirements.md` and `design/spec.md` updated in the same commit (devvm's `CLAUDE.md`).
- [ ] 3.2 `recipe/recipe.yaml` in each repository (v1, `noarch: generic`, `__linux`, the layout of design decision 8, tests `--version` and `--help`, `about.license_file`). Verified: `rattler-build build` (v0.81.0, a new developer tool, flagged) makes both packages; installed into a fresh environment, every scenario of "Stage 2" and "Installed files" passes.
- [ ] 3.3 The guard's harmless input: the build with one digit of `sha256` changed fails. Verified: its output in the pull request.
- [ ] 3.4 `werkstatt-update`, its tests and the README's sections "A release", "First install, once, by hand" and `werkstatt-update` replaced by install, update, pinning, the apt line for the virtualisation stack, who can change what is installed and the comparison (#33 for the rest of the README). Verified: `check.sh`; the hallway test uses only the README.
- [ ] 3.5 The staged-recipes pull request prepared on a fork, for the principal to open; after the merge, the principal tags `v0.1.0` in both repositories. Verified: the feedstocks' recipes equal the repositories' (decision 15).

## 4. Review

- [ ] 4.1 A review by an agent that did not write the code, on Fable 5.2 for the security part (decisions 11, 12, 16, the user's check), with the diff, this change and `CODING_STANDARDS.md` of the skills repository. Verified: the findings and what became of each, in the pull request.

## 5. Hallway test and field test

- [ ] 5.1 A fresh agent with only the two READMEs installs from the locally built packages into a fresh environment on a fresh VM, runs `werkstatt init` and `create` against the sandbox, and says before each step what it expects; the scenarios are its coverage. Verified: its report, filed with the change before archive.
- [ ] 5.2 The principal's field test: install 0.1.0 from conda-forge on their workstation, `create` a machine, `conda update` to a later release. Verified: the field test's record (kaizen field-test).
