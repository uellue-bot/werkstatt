# Checks on each commit with pre-commit: style, compiling, secrets

## For people

Proposal only; nothing is built. The principal asked whether pre-commit should run checks such as style and compiling. This change proposes:

- **pre-commit** as the tool that runs checks on each commit, on the files the commit changes. Its configuration, `.pre-commit-config.yaml`, is committed; each checkout switches it on with `pre-commit install`, as with the `pre-push` hook today.
- **ruff** for style and common mistakes in Python (lint, and possibly the formatter), which Werkstatt does not check yet.
- **gitleaks** for secrets with a known shape, an established scanner with far more rules than the handful of token patterns in `tools/check_private_data.py`.
- `pre-commit-hooks` for small checks (Python syntax, trailing whitespace, merge conflict markers), and `shellcheck` as today.

What you must decide is in `design.md`, "Questions for the principal": above all whether `check.sh` requires pre-commit (Q1), how gitleaks is installed (Q2), and whether the formatter's one-time rewrite of every Python file is wanted (Q4).

What changes for you: a commit can be refused for style or a secret, and the agent machine needs pre-commit and its tools, downloaded from PyPI and GitHub.

## For agents

Not reviewed by a person. `Refs uellue-bot/werkstatt#87`. Stacked on `uellue-bot/werkstatt#84` (the fast check), which it extends. Piece c of `design/plan.md`, section 3 (`check.sh`), and the step "the repository's `check.sh`" of section 5.

### Why

Werkstatt checks no Python style, and its compile and secret checks are written by hand. The principal's requirements ask for "repo setups that come with good defaults -- .gitignore, pre-commit hooks, ..." (`design/requirements.md`, 3.2.7, round 1) and name "add e.g. a ruff check to pre-commit" as common and benign work (`design/requirements.md`, line of 2026-11-26 on a folder shared with the host). The kaizen standing instructions ask to look for a library before writing a mechanism it implements; `tools/check_private_data.py` was written without that look (`uellue-bot/werkstatt#86`).

### What changes

- `.pre-commit-config.yaml` (new), every hook repository pinned to a commit, not a tag (`pre-commit autoupdate --freeze`).
- `check.sh` runs `pre-commit run --all-files` as a part, or not (Q1).
- `tools/check_compile.py` is replaced by `check-ast`, if that covers scripts without `.py` (task 1.2).
- `tools/check_private_data.py` keeps what gitleaks does not do: the local denylist, private IPv4 addresses and the push range of the `pre-push` hook (Q5).
- `enrolment/installs` gains pre-commit, so that agent machines have it.
- README "Check.", `CLAUDE.md` "Check".

### Releases, looked up on 2026-12-09

| Tool | Release | Date | License | Source |
|---|---|---|---|---|
| pre-commit | 4.7.0 | 2026-10-12 | MIT | PyPI; needs Python 3.11 or later |
| ruff, ruff-pre-commit | 0.17.6 | 2026-11-19 | MIT | PyPI; `astral-sh/ruff-pre-commit` |
| gitleaks | v8.30.1 | 2026-03-21 | MIT | `gitleaks/gitleaks` releases; a binary for linux x64 is published |
| pre-commit-hooks | v6.0.0 | 2025-08-09 | MIT | `pre-commit/pre-commit-hooks` |
| shellcheck-py | 0.11.0.1 | 2025-08-09 | MIT | PyPI (only if shellcheck should come through pre-commit) |

All five are new third-party software for this project: none is used yet, and the principal's rule is "no unknown new third party software that we didn't look at yet" (`design/requirements.md`, round 74).

### Persona and need

The manager (`design/stakeholders.md`), whose agents should catch slips before a push, with tools other projects know. The request named pre-commit; the need is checks on each commit with established tools. pre-commit is one solution: lefthook, or ruff and gitleaks called from `check.sh`, would meet it too.

### Premises nobody confirmed

- That a commit-time check is wanted at all: agents commit often, and today they run `./check.sh --fast` before each commit by instruction (agent's reading).
- That ruff's default rules fit this code; nobody has run it on Werkstatt yet (task 1.1 measures it).
- That agent machines may reach PyPI, GitHub and, for the `golang` hook of gitleaks, go.dev: pre-commit 4.7.0 downloads a Go toolchain from go.dev when none is installed (`pre_commit/languages/golang.py`, `_infer_go_version`).

### Behaviour towards the user

None at the workstation. Agents and the principal see refused commits in their own checkouts once they ran `pre-commit install`.

### Examples

No example of `design/examples.md` concerns this piece; the scenarios will be marked "(assumed)".

### What it guards, and what it does not

Like the `pre-push` hook: a safety net against slips in a checkout where it is switched on, not a barrier; `git commit --no-verify` passes it. The configuration is committed, so a branch can change what runs on the next commit in a checkout that has it switched on (README, "Check."). Pinning hook repositories to commits keeps a moved tag from changing the code. Harmless input the real flow must refuse: a staged file with a GitHub token at its real length, generated by the test; noted in the output of `pre-commit run` and of `check.sh`.

### Capabilities

- Modified: `repository-check`.
