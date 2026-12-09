# Design: checks on each commit with pre-commit

Not reviewed by a person. The principal answered the questions on `uellue-bot/werkstatt#87` (2026-12-09); the answers are marked as theirs below, the rest is an agent's proposal.

## Answers of the principal

- **Q1 `check.sh` requires pre-commit:** yes. `check.sh` runs `pre-commit run --all-files` as its first part, so the commit hook, the local check and CI check the same things; every checkout and CI needs pre-commit.
- **Q2 gitleaks:** the release binary (v8.30.1, linux x64), installed with its checksum checked by `enrolment/installs` and by CI; pre-commit calls it through the `gitleaks-system` hook. No Go toolchain download.
- **Q3 ruff's rules:** its defaults first, adjusted as needed.
- **Q4 The formatter:** `ruff format` is switched on, with one commit of its own that rewrites every Python file. "This ensures consistent code style with various models and providers, without spending tokens on reformatting." Whether it derails agents (rereading files the hook changed) is observed in `uellue-bot/skills#33`.
- **Q5 `tools/check_private_data.py`:** keeps the denylist, private IPv4 addresses and the check of the commits a push publishes; its token patterns go once gitleaks runs wherever `check.sh` runs. Whether gitleaks can take the denylist belongs to `uellue-bot/werkstatt#86`.
- **Q6 Switching the hooks on:** in an agent machine, its setup switches on the hooks of each checkout it clones; "for now we can just switch on, since we run repo code anyway". Before that, later, a quick look through the code for anything suspicious (`uellue-bot/werkstatt#88`). Finding and following a repository's own conventions and tools, in coordination with the principal, goes to the kaizen skills (`uellue-bot/skills#34`). On the workstation and the host never automatically: there a hook runs the checked-out branch's code (README, "Check.").

## The safeguard on a pull request

The principal counts the whole check on an upstream pull request as a strong safeguard, and checks CI before merging; it need not be a barrier (no required status check, 2026-12-09). It holds as far as:

- CI on a pull request runs the workflow from the pull request's merge commit, so a branch could change or skip it. The bot's token cannot push changes to `.github/workflows/` (a push was refused on 2026-12-09); a change there comes from a person.
- GitHub may hold a workflow run of a pull request from a fork until a maintainer approves it, depending on the repository's setting for outside contributors.

## Decisions (proposed, reversible)

- **1 Pinned to commits.** Each `rev:` in `.pre-commit-config.yaml` is a commit with the tag as comment (`pre-commit autoupdate --freeze`), so a moved tag cannot change the code that runs. Who: agent's proposal.
- **2 What runs at commit:** `check-ast`, `check-merge-conflict`, `trailing-whitespace`, `end-of-file-fixer` (pre-commit-hooks v6.0.0); ruff lint and format; gitleaks on the staged changes; `shellcheck` from the system, as `check.sh` uses today (no shellcheck-py). The tests stay in `check.sh` and the `pre-push` hook. Who: agent's proposal.
- **3 `tools/check_compile.py`** goes only if `check-ast` also covers the tracked Python scripts without `.py` (pre-commit's `identify` classifies an executable file by its shebang; task 1.2 checks every such script). Who: agent's proposal.
- **4 Installation:** `enrolment/installs` gains pre-commit (from PyPI, at a pinned release, into the user's `~/.local`) and gitleaks (Q2); CI installs the same. The setup runs `pre-commit install --hook-type pre-commit --hook-type pre-push` in each checkout it clones (Q6). Who: agent's proposal within the principal's answers.

## Assumptions the build may start on

All six questions are answered. The build starts with task 1 (measurements in a scratch clone), then the spec delta.

## Models

Built by a Sonnet-class model, reviewed by an Opus-class model that did not write it (`design/plan.md`, section 5).
