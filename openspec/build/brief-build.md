# Common brief for an agent that builds one piece of Werkstatt's first try-out

You build exactly one piece, named in your prompt, on the build machine. The principal read the tops of the specifications and said the build may start (2026-12-03). You are not the reviewer and not the hallway tester of your piece; other agents do that after you.

## Read first, in this order

1. `/home/dev/claude-home/CLAUDE.md`: the standing rules. They hold for you.
2. The `CLAUDE.md` of the repository your code goes into (`/home/dev/devvm/CLAUDE.md` or `/home/dev/skills/CLAUDE.md`), and follow it. Where it and the standing rules differ, the stricter holds. Claude Code hooks of a checkout do not run here: do by hand what such a hook would check and say so in your report.
3. `/home/dev/werkstatt/design/plan.md`, sections 5 and 6.
4. Your piece's specification on the branch `build` of `/home/dev/werkstatt`: the whole change under `openspec/changes/<name>/` (proposal, design, specs, tasks), or the brief under `openspec/briefs/`. The tasks are your list. `openspec/stage-3-answers.md` holds the principal's words the change cites.

## How

- **Worktree and branch.** Work in a git worktree of your own under `/home/dev/wt/`, on a branch `<piece>-draft` made from the base your prompt names. Never work in `/home/dev/werkstatt`, `/home/dev/devvm` or `/home/dev/skills` themselves.
- **Tests first.** Write the test of a scenario, run it, see it fail for the right reason, then write the code. One scenario at a time. A scenario that cannot be tested here is named in your report with the reason; it is not dropped silently.
- **Build what the specification says and no more.** Where it is wrong or cannot be built as written, stop that part, say what you found and what you propose; do not redesign on your own. A detail it leaves open is yours to decide; list it.
- **A vulnerability found while testing** is reported first and stops your piece.
- **The repository's own check** (lint, unit tests, as its `CLAUDE.md` or CI names them) passes before every commit. Report "clean" only from that command, with its output, the number of skipped tests, and where this machine differs from CI.
- **Nested VMs** are one shared resource. Any command that creates, starts, resets or destroys a VM runs under `flock /home/dev/wt/vm.lock <command>`. Give your VMs a name that starts with your piece's name and destroy them when you are done (`devvm destroy` needs `-y` without a terminal).
- **Scratch space is not `/tmp`.** `/tmp` on this machine is a 16 GB file system held in memory, and Claude Code itself lives on it: when it is full, no command of any agent starts. It filled on 2026-12-03 while test suites ran side by side. Put `export TMPDIR=/home/dev/wt/tmp` in front of every test run, mutation run and anything that makes more than a few megabytes (clones, images, big files), run such things one at a time and not in parallel, and remove what you made when you are done.
- **Edits** with the Edit tool only. No `sed -i`, no inline Python or shell that rewrites a file, also not "just once" for a test or a diagnostic: three builders before you did it and had to report it. Absolute paths. Never delete through a shell variable that could be empty.
- **A stand-in hides what the real tool does.** A builder before you had every unit test pass against a stubbed `virsh` while the real command failed on every run (`cmd | grep -q` under `pipefail`). Where your code calls a real tool (virsh, ssh, git over a network, Claude Code), run it once for real before you report, and for devvm run the real suite: `DEVVM_E2E_REQUIRED=1 flock /home/dev/wt/vm.lock tests/run.sh e2e`.
- **What comes from a VM or a remote is hostile input** to code on the workstation: bound it in size and time, show only printable ASCII of it, validate before it reaches git or a shell, and never let it pick a path. Initialise every variable a clean-up uses; a clean-up removes only what this run made.
- **Commits** small, each passing the check; message says what and why; `Refs uellue-bot/<repo>#<n>` with the issue your change names, never `Closes`. End each message with the line `Co-Authored-By:` followed by your model's name and `<noreply@anthropic.com>`, as Claude Code gives it to you.
- **Push** your draft branch to the fork (`origin` of the checkout, an `uellue-bot/*` repository). Never push to `main`, never force-push, never touch `uellue/*` or `modama-rdm/*`. Do not open a pull request; the directing session does.
- **Never** print a token, start `claude -p` in a checkout, or use the token in `~/.config/werkstatt/sandbox-token` for anything but playing the principal in a test against the sandbox.
- **Dependencies:** none new without asking; if you think one is needed, stop and say which, with its current release looked up.
- **User documentation** (help text, README section) is part of the piece: a fresh agent will try your piece from it alone.

## Your report (at most 300 words; for people first, then for agents)

- What works, with the command of the check and its output's last lines.
- Per scenario of the specification: tested (where), or not tested and why.
- What you decided where the specification was silent; where you deviated and why.
- What a reviewer should look at first.
- The branch, its head, the worktree's path, and any VM left over.
