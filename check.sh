#!/bin/sh
# The repository's one check. Run it before calling anything ready; it stops at the first failing part.
#   1. the design text: every D mark names a round of the collection, and no file but design.md carries
#      the heading of a design part (tools/check_text.py)
#   2. the tests in tests/ (they test that check on synthetic trees)
#   3. shellcheck on the shell scripts git tracks
# No git hook and no CI runs it; whoever changes the repository runs it.
cd "$(dirname "$0")" || exit 1

if ! command -v python3 >/dev/null 2>&1; then
    echo "check.sh: FAILED: python3 is not installed. Install it (Debian: apt install python3) and run again." >&2
    exit 1
fi

echo "check.sh: design text"
python3 -I tools/check_text.py || {
    echo "check.sh: FAILED in the design text. Do what the 'What to do' line above says; do not change the check to make it pass." >&2
    exit 1
}

echo "check.sh: tests"
python3 -m unittest discover -s tests || {
    echo "check.sh: FAILED in the tests. Read the first failure above." >&2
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

echo "check.sh: all parts passed"
