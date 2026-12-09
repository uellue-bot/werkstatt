#!/bin/sh
# The repository's one check; it stops at the first failing part.
#   ./check.sh          everything: before calling anything ready, and in CI (.github/workflows/check.yml)
#   ./check.sh --fast   before each commit and push: everything but the tests of what runs on the principal's
#                       workstation and of the test runner itself (a few seconds)
# The parts:
#   1. no private data in the files git tracks (tools/check_private_data.py)
#   2. the design text: every D mark names a round of the collection, and no file but design.md carries
#      the heading of a design part (tools/check_text.py)
#   3. every tracked Python file compiles (tools/check_compile.py)
#   4. shellcheck on the shell scripts git tracks
#   5. the tests in tests/, in parallel (tools/run_tests.py). --fast leaves out the three slowest modules:
#      test_werkstatt and test_update, the tests of bin/werkstatt and werkstatt-update, which run on the
#      principal's workstation, not in an agent machine; and test_run_tests, the tests of the runner itself,
#      whose deadline tests wait for the deadline. ./check.sh runs them before a hand-over.
# The hook .githooks/pre-push runs the private-data check on the commits of a push, then ./check.sh --fast;
# it is active after git config core.hooksPath .githooks. CI runs the whole check on pull requests.
cd "$(dirname "$0")" || exit 1
# Run from a git hook, git's own variables (GIT_DIR, GIT_INDEX_FILE and others) would reach the tests, whose
# git commands in scratch folders would then change this repository.
# shellcheck disable=SC2046  # one variable name per word
unset $(git rev-parse --local-env-vars)

if [ "$#" -gt 1 ]; then
    echo "check.sh: one argument at most. Usage: ./check.sh [--fast]" >&2
    exit 2
fi
leave_out=
case "${1-}" in
    "") ;;
    --fast) leave_out="--leave-out test_werkstatt test_update test_run_tests" ;;
    *) echo "check.sh: unknown argument '$1'. Usage: ./check.sh [--fast]" >&2; exit 2 ;;
esac

if ! command -v python3 >/dev/null 2>&1; then
    echo "check.sh: FAILED: python3 is not installed. Install it (Debian: apt install python3) and run again." >&2
    exit 1
fi

echo "check.sh: private data"
python3 -I tools/check_private_data.py || {
    echo "check.sh: FAILED in the private-data check. Remove what it names; never weaken the check to make it pass." >&2
    exit 1
}

echo "check.sh: design text"
python3 -I tools/check_text.py || {
    echo "check.sh: FAILED in the design text. Do what the 'What to do' line above says; do not change the check to make it pass." >&2
    exit 1
}

echo "check.sh: Python syntax"
python3 -I tools/check_compile.py || {
    echo "check.sh: FAILED in the Python syntax. Fix the line named above." >&2
    exit 1
}

echo "check.sh: shellcheck"
if ! command -v shellcheck >/dev/null 2>&1; then
    echo "check.sh: FAILED: shellcheck is not installed. Install it (Debian: apt install shellcheck) and run again." >&2
    exit 1
fi
git ls-files -z -- '*.sh' | xargs -0 -r shellcheck || {
    echo "check.sh: FAILED in shellcheck. Fix the findings above in the script they name." >&2
    exit 1
}

echo "check.sh: tests"
# After a run that passed, run_tests.py writes "passed" to descriptor 3 as its last act; $( ) captures
# only that, its other output goes to standard error. A test module that ends the process while it is
# imported can end it with status 0, but without the word.
# shellcheck disable=SC2086  # leave_out is empty or a list of words
if ! result=$(python3 -I tools/run_tests.py $leave_out --done-fd 3 3>&1 >&2) || [ "$result" != passed ]; then
    echo "check.sh: FAILED in the tests. Read the first failure above. If none is shown, the tests ended without tools/run_tests.py saying that they passed: look for a test module that exits while it is imported." >&2
    exit 1
fi

if [ -n "$leave_out" ]; then
    echo "check.sh: the fast parts passed; test_werkstatt, test_update and test_run_tests were left out (./check.sh runs them; run it before handing the branch over)"
else
    echo "check.sh: all parts passed"
fi
