# Design: checks on each commit with pre-commit

Not reviewed by a person. Every decision below is an agent's proposal until the principal answers the questions.

## Questions for the principal (blocking)

- **Q1 Does `check.sh` require pre-commit?**
  - (a) Yes: `check.sh` runs `pre-commit run --all-files` as its first part, so the commit hook, the local check and CI check the same. Every checkout and CI needs pre-commit. *Proposed.*
  - (b) No: pre-commit is optional at commit time; `check.sh` keeps its own standard-library parts and calls ruff and gitleaks only if installed. Two places define checks.
- **Q2 How does gitleaks get installed?**
  - (a) The `gitleaks` hook (`language: golang`): pre-commit builds it from source and downloads a Go toolchain from go.dev when none is installed.
  - (b) The `gitleaks-system` hook: the release binary (v8.30.1, linux x64) is installed by `enrolment/installs` with its checksum checked, and by CI. *Proposed:* no compiler download at commit time, and one binary to look at.
- **Q3 Which ruff rules?** ruff's defaults (pyflakes and a subset of pycodestyle) first, more only for a concrete case. *Proposed.*
- **Q4 The formatter.** `ruff format` rewrites every Python file once (one commit of its own) and then keeps them in one style. Wanted, or lint only? *No proposal:* task 1.1 measures how much it would change.
- **Q5 What stays of `tools/check_private_data.py`?** gitleaks covers token shapes; it does not know your denylist or private IPv4 addresses, and the `pre-push` hook checks the push range, which a commit hook does not see. *Proposed:* keep the denylist, the addresses and the push range there; drop its token patterns once gitleaks runs in every place that runs `check.sh`. Whether gitleaks can also take the denylist (a local, untracked rules file) belongs to #86.

- **Q6 Who switches the hooks on?** A hook is a safeguard only where it is switched on, and an agent should not have to remember it. *Proposed:* in an agent machine, the enrolment switches on the hooks of each checkout it clones (`pre-commit install --hook-type pre-commit --hook-type pre-push`, or `git config core.hooksPath .githooks` while there is no pre-commit); `CLAUDE.md` keeps the line for checkouts and worktrees made later. On the workstation and the host, never automatically: there a hook runs the checked-out branch's code (README, "Check.").

## The safeguard on a pull request

The principal counts the whole check on an upstream pull request as the strongest safeguard. It holds as far as:

- CI on a pull request runs the workflow from the pull request's merge commit, so a branch could change or skip it. The bot's token cannot push changes to `.github/workflows/` (a push was refused on 2026-12-09); a change there comes from a person.
- A red check stops a merge only if the branch protection of `uellue/werkstatt` makes the job `check` required. The bot cannot read that setting (HTTP 403); the principal can set it under Settings, Branches.
- GitHub may hold a workflow run of a pull request from a fork until a maintainer approves it, depending on the repository's setting for outside contributors.

## Decisions (proposed, reversible)

- **1 Pinned to commits.** Each `rev:` in `.pre-commit-config.yaml` is a commit with the tag as comment (`pre-commit autoupdate --freeze`), so a moved tag cannot change the code that runs. Who: agent's proposal.
- **2 What runs at commit:** `check-ast`, `check-merge-conflict`, `trailing-whitespace`, `end-of-file-fixer` (pre-commit-hooks v6.0.0); ruff; gitleaks on the staged changes; `shellcheck` from the system, as `check.sh` uses today (no shellcheck-py). The tests stay in `check.sh` and the `pre-push` hook. Who: agent's proposal.
- **3 `tools/check_compile.py`** goes only if `check-ast` also covers the tracked Python scripts without `.py` (pre-commit's `identify` classifies an executable file by its shebang; task 1.2 checks every such script). Who: agent's proposal.
- **4 Installation:** `enrolment/installs` gains pre-commit (from PyPI, at a pinned release, into the user's `~/.local`) and, with Q2 (b), gitleaks; CI installs the same. Who: agent's proposal.

## Assumptions the build may start on

None: the build waits for Q1, Q2 and Q4. Task 1 (measurements) may start now; it changes nothing in the repository.

## Models

Built by a Sonnet-class model, reviewed by an Opus-class model that did not write it (`design/plan.md`, section 5).
