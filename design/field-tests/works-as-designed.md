# Works as designed

Cases where the grade of a field-test run called something a finding and the principal corrected it. Each in a sentence; the principal's own words stay in the run's private evidence.

- Run 1 of `try-this-nested-runbook.md` (2026-12-07): the Claude token file arrived in the workstation VM readable by others, which the grade read as `devvm cp` not keeping mode 600; the principal had made the file with an editor in another shell, so `devvm cp` was not involved.
- Run 1: "Not logged in" in the machine's session came after resuming with Claude Code's own resume line, not from the token; `werkstatt-claude --resume` worked (kept as evidence on #47).
- Run 1: `devvm setup` asking to create the pool folder with `sudo install -d -o dev …` was handled well, in the principal's words, and is not a finding.
