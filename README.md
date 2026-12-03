# werkstatt
Tools and infrastructure to coordinate agentic workflows

## Check

Run `./check.sh` before calling any change ready: it fails when a `[D …]` mark in `design/design.md` names a round that `design/record/debriefs/fmea-collection.md` has no heading for, or when another tracked Markdown file carries the heading of a design part, and it runs the tests in `tests/` and `shellcheck` on the tracked shell scripts. On a failure it prints the file, the line and what to do; it needs `python3` and `shellcheck`, and no hook or CI runs it for you.
