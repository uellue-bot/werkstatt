# werkstatt
Tools and infrastructure to coordinate agentic workflows

## Check

Run `./check.sh` before calling any change ready. It checks that every `[D …]` mark in `design/design.md` names a round that `design/record/debriefs/fmea-collection.md` has a heading for (only the round numbers, not the item numbers after the colon), that no other tracked Markdown file carries the heading of a design part, and it runs the tests in `tests/` and `shellcheck` on the tracked shell scripts.

On a failure it prints the file, the line and a "What to do" line, and exits non-zero. A passing run ends with `check.sh: all parts passed` and exit status 0. Only files git tracks are checked: untracked `.md` and `.sh` files are not, and the output says how many were left out (`git add` includes them). It needs `python3` and `shellcheck`; no hook or CI runs it for you.
