# Tasks

## 1. Measure (may start before the answers; changes nothing in the repository)

- [ ] 1.1 In a scratch clone, run ruff 0.17.6 (lint with defaults, and `ruff format --diff`) and gitleaks v8.30.1 (`gitleaks git`, whole history) on Werkstatt; report the number of findings and changed lines (Q3, Q4, Q5)
- [ ] 1.2 List the tracked Python scripts without `.py` and check that `identify` classifies each as `python` (decision 3)
- [ ] 1.3 Time `pre-commit run --all-files` on the build machine and on GitHub's runner

## 2. After the principal's answers

- [ ] 2.1 Spec delta for `repository-check`: what runs at commit, and `check.sh`'s new part (Q1)
- [ ] 2.2 Tests first: a staged token is refused, a syntax error is refused, `check.sh` fails when pre-commit is missing (Q1 a)
- [ ] 2.3 `.pre-commit-config.yaml`, pinned to commits; `check.sh`; `enrolment/installs` (Q2, Q6)
- [ ] 2.4 README "Check.", `CLAUDE.md` "Check"
- [ ] 2.5 Review by an agent that did not write it; hallway test
