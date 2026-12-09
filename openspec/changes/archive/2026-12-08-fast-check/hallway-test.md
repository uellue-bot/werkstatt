# Hallway test of the fast check (task 5.1), 2026-12-08

A fresh agent with only `README.md` and `CLAUDE.md` of commit `64947cf`, in a scratch clone whose `origin` was a local bare repository, changed one message of `bin/werkstatt` on a branch `hallway-draft`, pushed it and decided whether it was ready.

**Outcome: passed.** It found the hook off in the fresh clone and activated it (`git config core.hooksPath .githooks`). It ran `./check.sh --fast` (519 tests, 5.2 s) and `./check.sh` (787 tests, 25.6 s, `check.sh: all parts passed`). The push ran the hook, and the agent called the change ready with that output. It understood that CI runs the whole check after the push, and that the fast check leaves out `test_werkstatt`, `test_update` and `test_run_tests`: the tests of the workstation's commands and of the runner itself.

**What it found unclear, and what became of it:**
- The hook gave no sign that the private-data check had run. It now prints a line when the check passes.
- With the hook active, running `./check.sh --fast` by hand before a push repeats it. `CLAUDE.md` now asks for the hook once and `--fast` before each commit.
- Whether `./check.sh` belongs before the push or only before calling a change ready: left as it is. The docs ask for it before "ready", and CI runs it after the push.
- The docs do not say how to name a branch or write a commit message: out of this change's scope.
