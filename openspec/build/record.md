# The build of the first try-out: where each piece stands

## For people

This file is the record of the build, kept so that the work can be picked up from the repositories alone if the build session is lost. It says per piece where the code is, what its review and hallway test found, and what is not done. It is written by the directing session and updated when a piece changes state. Last updated 2026-12-03, about 12:00 UTC.

Nothing here is proposed upstream. Every branch named lies on the bot's forks (`uellue-bot/werkstatt`, `uellue-bot/devvm`, `uellue-bot/skills`).

| Piece | State | Where |
|---|---|---|
| c, `check.sh` | merged | `uellue-bot/werkstatt` `build` |
| 1, files that run code | merged | `uellue-bot/werkstatt` `build` |
| 3, Claude's home | merged | `uellue-bot/werkstatt` `build` |
| 2, `werkstatt-update` | second review's fixes in work | `2-update-command-draft` at `e956088` |
| 4, reading helper | first review's fixes in work | `4-reading-helper-draft` at `df1adac` |
| 6, the enrolment in the machine | not started | |
| d6, d10, d4, d3, d5 | merged | `uellue-bot/devvm` `build` at `7e38e19` |
| d7, agent machine | fixes done, second look by the reviewer running | `d7-agent-machine-draft` at `d6dbe2d` |
| s1, s2 | merged | `uellue-bot/skills` `build` at `2d0911e` |
| s3, the clean branch | not started | |
| 0, r (texts) | not started | |
| g, the list of words | written; cleaned up after the try-out | `GLOSSARY.md` |

## For agents

Not reviewed by a person.

### How a piece is built here

- One builder per piece in a worktree under `/home/dev/wt/<piece>`, branch `<piece>-draft` on the fork, from the fork's `build`. The builders' brief is `openspec/build/brief-build.md`; each builder's own prompt named the specification, the base and what to try for real.
- Then a review by an agent that did not write it (on Fable 5.2; the builders of pieces that guard ran on Opus 5.5, the others on Sonnet 5.5), with the review brief of `CODING_STANDARDS.md` in the skills repository, read as the piece's opponent. Then a hallway test by a fresh agent on Sonnet 5.5 that has only the user documentation. Findings go back to the builder, each fix with a test that fails first; the reviewer looks again where the first verdict was not a plain approval.
- A merge into `build` on the fork is a way to orchestrate the work and says nothing about a review [D 115: 294].
- The reviewers' test repositories, attack scripts and mutation scripts lie in the session's scratch folder and are not kept; what they found is below and in the commits that fixed it.

### Per piece

**c, `check.sh`.** Branch `c-check-script-draft`. Review: approve after six fixes (a mark with parentheses or without a space was not checked; a crash on `[D 13 to 15, 20]`; two tests that could not fail; a committed `.pyc`). Hallway test: readable; untracked files skipped silently. All fixed. Not done: a second look at the fixes; clean series; archive of the change.

**d6, `reset` and `test` ask.** Branch `d6-reset-asks-draft`. Review: approve after fixes (C1 controls and bidirectional overrides reached the terminal; no bound on size or time; `test --snapshot -y` reverted without asking; a fresh `git init` was a false alarm). Hallway test with a VM: the main cases work; a detached `HEAD`'s commits and stashes were lost unlisted (fixed); loose files outside a repository are lost without a question (documented only, the principal's decision). Not done: a second look; a saved or paused VM; nested repositories.

**d10, seven defects.** Branch `d10-first-use-draft`. First hallway test: `create` failed on every run (`virsh | grep -q` under `pipefail`; a stubbed `virsh` had hidden it). Review: a failed `create` could delete a file named by an inherited `NEW_DISK`; the disk of an existing VM removed on interrupt; a locale-dependent check. All fixed; second hallway test went through install to push and fetch. Left unfixed, listed on `uellue-bot/devvm` issue 10: the pool folder is not checked before the base image is downloaded; host key files stay after a failed `create`; `setup` without a terminal gives no hint; `--help` fails outside a repository.

**d4, SSH options.** Branch `d4-ssh-options-draft`. Review, first verdict "not yet": a `ForwardAgent` line naming a socket beat devvm's "no" on unprobed connections; the site's line could be faked through a shell variable. Second look: a project's `config.env` could name its own `SITE_ENV`. All fixed (`SITE_ENV` read-only; site-only values read in a subshell; every connection probed). Hallway test: no agent socket in the VM in any form tried. Decided by the principal: a Unix-socket forward is documented, not refused; a person's own `ssh` to the VM's address is theirs. Not done: a third look.

**d3, `create --from`.** Branch `d3-create-from-remote-draft`. Review: no way to run a remote's code without a yes; two ways to get a yes for content not shown (a NUL byte made the difference read "Binary files differ"; a difference cut at 262,144 bytes without a word); the agent account's login settable from the environment. All fixed; second look: approve. Hallway test with VMs: a path on the workstation cannot work as the work repository (now refused before anything is made). New program used: `iconv`.

**d5, `devvm cp`.** Branch `d5-copy-draft`. Trials: scripts get GNU find 4.10.0 (bfs is only a function of Claude Code's shell); `docker cp` 26.1.5 run for the six rules. Review: a write outside the destination through `x/d//`; modes and owners kept when run as root; an existing folder made more readable; links leading outside kept (now refused, as docker does). Second look: the new link check passed through a linked destination (fixed). Hallway test: no wrong placement. No bound on the size of a copy: documented.

**d7, the agent machine.** Branch `d7-agent-machine-draft` at `d6dbe2d`, merged with devvm's `build`. Review: no way for a correctly marked VM to get a folder, the agent, the identity or the shared token; but a VM left without its mark counted as ordinary (now only `status` and `destroy` work, and the intent is recorded before `virt-install`); one line of a stored definition undid the mark (values now read-only); a second `create` of a name destroyed the first one's VM (lock per name); text from the VM unfiltered in two steps. Fixes done, second look running. Not done: hallway test (with piece 6); the run outside the `libvirt` group.

**1, files that run code.** Branch `1-code-running-files-draft`. Review: three ways past the list (a tag named like BASE; a ```` ```! ```` block not at a line's start; a no-break space after the frontmatter's `---`), commands and agents unchecked, 19 of 46 mutations unnoticed. Second look: approve after one fix (two protections without a test). All fixed. Hallway test: a script renamed into a quiet folder was reported only under its old path (fixed). Not done: a test for `GIT_ATTR_NOSYSTEM`; `main` carries no `.gitattributes` yet, so everything counts as code.

**3, Claude's home.** Branch `3-claudes-home-draft`. Probes in a VM: managed settings and drop-ins are read and merged; hooks from two files both run; a planted `CLAUDE.md` and skill on the work branch did not steer a `werkstatt-claude` session. Three reviews: `werkstatt-loaded` could be made to say "Nothing unexpected"; upstream's `CLAUDE.md` could pose as Werkstatt's lines; the bot's fork missed for some address forms; a variable in the user's own settings re-enabled the checkout's `CLAUDE.md` (now pinned in the managed `env`). Decided by the principal (83 to 85): auto memory stays on and is shown; settings served by claude.ai are documented; `strictPluginOnlyCustomization` is in as a trial. Not adopted: project instructions `managed-only` (the file was still reported as loaded). Not done: a fourth look; hallway test (with piece 6).

**4, the reading helper.** Branch `4-reading-helper-draft`. VM run: the hook denies the ordinary ways of reading and names the helper; the helper printed nothing there, since the VM had no GitHub token; its output was checked on the build machine against real threads. Review: approve after fixes (a quote inside the principal's comment printed as theirs; a file name forging the header; withheld text readable from the store; a review without its commit; a query over GitHub's node limit; `gh issue -R REPO view` passing the hook). In work. Not seen on a real tracker: the principal's text edited by another account.

**2, `werkstatt-update`.** Branch `2-update-command-draft`. Review, first verdict "not yet": the README's commands took a tag `origin/stable` from the fork; what a candidate left in the clone redirected the next update. Second look: approve after two fixes; adopted from it by the directing session: leaving a candidate is done by a fresh clone swapped in, the old folder kept beside it. In work. Not tried: a plain update against a `stable` on GitHub (none exists).

**s1, issue references.** Branch `s1-issue-references-draft`. Review: the code meets the specification; fixes in the texts ("working tracker" undefined on that branch; "merged" without a target). The two instruction lines were read by the principal (82: yes). Not done: hallway test; the trial of a fresh agent against the two-pass review brief; the version is not raised (s3 does that).

**s2, the ready link.** Branch `s2-ready-link-draft`. Two reviews: no hostile value moved the link; the mark is now the first line, "Drafted by an agent; not yet read by a person."; invisible characters refused by rule. Built on Sonnet 5.5 although the design names Opus 5.5 for it (the directing session's slip). For the principal to click: four links, see the piece's README section for how to build them (`pr_link.py`). Not done: a third look; hallway test.

### Open across pieces

- Hallway test of the whole: make an agent machine from a remote, enrol it, start a session, push a branch (the first try-out's definition of done), once piece 6 exists.
- The clean series and the ready link per change; the archive of each OpenSpec change.
- For the principal, by hand: a `stable` branch in `uellue/werkstatt` and `modama-rdm/devvm`; the MIT notice for the code taken from energymanager into piece 4.
- The build machine: `/tmp` is a 16 GB memory file system that also holds Claude Code's working folder; tests use `TMPDIR=/home/dev/wt/tmp` and run one at a time since it filled on 2026-12-03.
