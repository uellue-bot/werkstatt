# A fast check before each push, the whole check in CI

## For people

`./check.sh` took about 2 min 20 s, and agents queued for it before each commit and push. This change specifies what `uellue-bot/werkstatt#84` built and its review asked to pin down:

- `./check.sh --fast` before each commit and push, about 5 s on 16 processors: everything but the tests of `bin/werkstatt` and `bin/werkstatt-update`, which run on the workstation, and of the test runner itself. Its parts are chosen by what they check: private data, the design text, compiling, `shellcheck`, and the tests of what runs in an agent machine.
- A private-data check (`tools/check_private_data.py`): tokens, private keys, private IPv4 addresses and the lines of a local denylist that is never committed. It checks the tracked files in `check.sh`, and the commits a push would publish in a `pre-push` hook (`.githooks/pre-push`), which then runs `./check.sh --fast`.
- `./check.sh` before calling a change ready, and in GitHub's CI on every push and pull request.
- A compile check of every tracked Python file, also scripts without `.py`.
- The tests run in parallel (`tools/run_tests.py`). Any failure fails the check: a failing or erring test, a module that does not import, an unexpected success, a worker process that dies, a test that hangs past a deadline (600 s), and a module that ends the run while it is imported.

What changes for you: a draft branch can carry a change to `bin/werkstatt` or `bin/werkstatt-update` whose own tests have not run yet; CI runs them right after the push. To put your own names or host names on the denylist, write them into `.git/info/denylist` of your checkout. Nothing to decide: you asked to keep `--fast` ("6 vs 12 is significant, and more tests will come"), to choose its parts by what they check with a private-data check before every push, for a quick form of that check now, and for the hook.

## For agents

Not reviewed by a person. `Refs uellue-bot/werkstatt#84`. A change to piece c of `design/plan.md`, section 3 (`check.sh`), and to the step "the repository's `check.sh`" of section 5.

### Why

The check ran the tests one after another; each starts real subprocesses. Agents ran it under one lock before each commit and push, so they waited for each other. The review of the first build of the fast check found that a test module ending the process at import, a test that hangs, a worker that dies and a second argument to `check.sh` each let the check pass or hang.

### What changes

- `check.sh` takes `--fast`, refuses any other or a second argument, and runs `tools/check_private_data.py`, `tools/check_compile.py` and `tools/run_tests.py`.
- `tools/check_private_data.py` and `.githooks/pre-push`, the quick form of the private-data check; the general tool of `uellue-bot/skills#11`, for every project of an agent machine, comes later and in Werkstatt too.
- `tools/run_tests.py` runs the tests in parallel and states its outcome positively (an end marker) so that `check.sh` cannot take an early exit for a pass.
- `.github/workflows/check.yml` runs the whole `./check.sh` on every push and pull request.
- `CLAUDE.md`, `README.md` and `design/plan.md`, section 5, say which check runs when.

### Persona and need

The manager (`design/stakeholders.md`), whose agents should not wait for each other, and who reads a failing check rather than a diff. The request was "the check is too slow"; a fast subset plus CI is one solution. The principal chose to keep `--fast` over only running the whole check in parallel ("6 vs 12 is significant, and more tests will come").

### Premises nobody confirmed

- That the three modules left out are the right ones: alone they take 110 s (`test_werkstatt`), 64 s (`test_run_tests`) and 21 s (`test_update`) of processor time, the other twelve 33 s together; and they test code that no agent machine runs, or the runner, which changes rarely (agent's reading).
- That private IPv4 addresses are private data for this repository; the default networks of libvirt and QEMU are exempt because devvm and the skills repository name them.
- That a deadline of 600 s for the whole run is long enough on GitHub's runner, which has fewer processors than the build machine (the whole run of the tests takes about 13 s on its 16; on GitHub's runner, with 4, it took 57 s in the first run of CI, and 72 s after the second review's longer tests of the deadline).

### Behaviour towards the user

None at the workstation. Agents and the principal see the output of `check.sh` and of the CI job.

### Examples

No example of `design/examples.md` concerns this piece. Every scenario is marked "(assumed)"; most come from the review of the first build, each with a test that plants the fault on a synthetic folder of tests.

### What it guards, and what it does not

`check.sh` reports; it stops nothing, and the session whose change it checks runs it. The hook stops a push, but only in a checkout where it was activated, and `--no-verify` passes it; it is a safety net against slips, not a barrier against an agent that means to push. The private-data check knows only the listed token shapes and the denylist: a secret without a known shape, or a name not on the denylist, passes; so does text in a compressed or otherwise encoded file. A push to a remote this clone has no branches of checks the whole history it publishes. Harmless input the real flow must refuse: a commit that adds a GitHub token at its real length and removes it in the next commit; `tests/test_check_private_data.py` plants it at every run. A harmless input the real flow must report: a test module that calls `os._exit(0)` while it is imported. `tests/test_run_tests.py` plants it at every run of `check.sh`, and the outcome is noted in the output of `check.sh` that each hand-over quotes, and in the CI job's log.

### Capabilities

- Modified: `repository-check`.
