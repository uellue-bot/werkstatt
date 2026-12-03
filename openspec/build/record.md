# The build of the first try-out: where each piece stands

## For people

This file is the record of the build, kept so that the work can be picked up from the repositories alone if the build session is lost. It says per piece where the code is, what its review and hallway test found, and what is not done. It is written by the directing session and updated when a piece changes state. Last updated 2026-12-03, about 15:30 UTC, by the second directing session.

Nothing here is proposed upstream. Every branch named lies on the bot's forks (`uellue-bot/werkstatt`, `uellue-bot/devvm`, `uellue-bot/skills`).

| Piece | State | Where |
|---|---|---|
| c, `check.sh` | merged | `uellue-bot/werkstatt` `build` |
| 1, files that run code | merged | `uellue-bot/werkstatt` `build` |
| 3, Claude's home | merged | `uellue-bot/werkstatt` `build` |
| 2, `werkstatt-update` | merged | `uellue-bot/werkstatt` `build` (`b253602`) |
| 4, reading helper | merged | `uellue-bot/werkstatt` `build` (`24d2f46`) |
| 6, the enrolment in the machine | in work | `6-enrolment-draft` |
| d6, d10, d4, d3, d5 | merged | `uellue-bot/devvm` `build` at `7e38e19` |
| d7, agent machine | second look stopped by a defect in `devvm cp` (d5); its fix in work, then the second look | `d7-agent-machine-draft`, fix from `c70000f` on |
| s1, s2 | merged | `uellue-bot/skills` `build` at `2d0911e` |
| s3, the clean branch | built and reviewed; waits for the principal's read | `uellue-bot/skills` `kaizen-0.6.2-clean` at `912a739`, draft pull request 19 |
| 0, the review brief for a second provider | written, both acceptance reads done; waits for the principal's read | `0-review-brief-draft` at `4871288` |
| r, the runbook for a new repository | written, acceptance read done; waits for the principal's read | `r-runbook-draft` at `6df289b` |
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

**d5 and d7, the copy of the root folder (2026-12-03, second session).** The reviewer of d7's second look ran `tests/run.sh lint unit` with `TMPDIR=/home/dev/wt/tmp` on an unchanged clone of `d6dbe2d`; `test_a_source_without_a_name` in `tests/unit/cp.sh` started `tar -C / -cf - -- /` and copied the build machine's root folder into the test's folder, 110 GB in nine minutes, holding the lock for test runs. Cause as read by the directing session: `cp_source_name` refuses `:/` with `exit 1` inside `name=$(…)`, which ends only the command substitution; where errexit is off (the test helper `assert_fails`) `cmd_cp` goes on. The directing session's `kill` was refused by the permission check; it stopped the reviewer agent, which ended the copy; the test's clean-up removed the files. The defect is also on devvm's `build` (d5 is merged there). Fix in work on `d7-agent-machine-draft` (`c70000f`, `0152473` and following). Until it is merged: do not run `tests/unit/cp.sh` of devvm's `build`. Whether this is how `/tmp` filled before the first stop is not checked.

**d7, the agent machine.** Branch `d7-agent-machine-draft` at `d6dbe2d`, merged with devvm's `build`. Review: no way for a correctly marked VM to get a folder, the agent, the identity or the shared token; but a VM left without its mark counted as ordinary (now only `status` and `destroy` work, and the intent is recorded before `virt-install`); one line of a stored definition undid the mark (values now read-only); a second `create` of a name destroyed the first one's VM (lock per name); text from the VM unfiltered in two steps. Fixes done, second look running. Not done: hallway test (with piece 6); the run outside the `libvirt` group.

**1, files that run code.** Branch `1-code-running-files-draft`. Review: three ways past the list (a tag named like BASE; a ```` ```! ```` block not at a line's start; a no-break space after the frontmatter's `---`), commands and agents unchecked, 19 of 46 mutations unnoticed. Second look: approve after one fix (two protections without a test). All fixed. Hallway test: a script renamed into a quiet folder was reported only under its old path (fixed). Not done: a test for `GIT_ATTR_NOSYSTEM`; `main` carries no `.gitattributes` yet, so everything counts as code.

**3, Claude's home.** Branch `3-claudes-home-draft`. Probes in a VM: managed settings and drop-ins are read and merged; hooks from two files both run; a planted `CLAUDE.md` and skill on the work branch did not steer a `werkstatt-claude` session. Three reviews: `werkstatt-loaded` could be made to say "Nothing unexpected"; upstream's `CLAUDE.md` could pose as Werkstatt's lines; the bot's fork missed for some address forms; a variable in the user's own settings re-enabled the checkout's `CLAUDE.md` (now pinned in the managed `env`). Decided by the principal (83 to 85): auto memory stays on and is shown; settings served by claude.ai are documented; `strictPluginOnlyCustomization` is in as a trial. Not adopted: project instructions `managed-only` (the file was still reported as loaded). Not done: a fourth look; hallway test (with piece 6). Two low findings from a fresh agent that read `werkstatt-session-start` for piece 0's acceptance, not fixed: a failed `print` ends the hook with status 1 although it says it always ends with 0; its read of standard input is bounded in size and not in time.

**4, the reading helper.** Branch `4-reading-helper-draft`. VM run: the hook denies the ordinary ways of reading and names the helper; the helper printed nothing there, since the VM had no GitHub token; its output was checked on the build machine against real threads. Review: approve after fixes (a quote inside the principal's comment printed as theirs; a file name forging the header; withheld text readable from the store; a review without its commit; a query over GitHub's node limit; `gh issue -R REPO view` passing the hook). In work. Not seen on a real tracker: the principal's text edited by another account.

**2, `werkstatt-update`.** Branch `2-update-command-draft`. Review, first verdict "not yet": the README's commands took a tag `origin/stable` from the fork; what a candidate left in the clone redirected the next update. Second look: approve after two fixes; adopted from it by the directing session: leaving a candidate is done by a fresh clone swapped in, the old folder kept beside it. In work. Not tried: a plain update against a `stable` on GitHub (none exists).

**s1, issue references.** Branch `s1-issue-references-draft`. Review: the code meets the specification; fixes in the texts ("working tracker" undefined on that branch; "merged" without a target). The two instruction lines were read by the principal (82: yes). Not done: hallway test; the trial of a fresh agent against the two-pass review brief; the version is not raised (s3 does that).

**s2, the ready link.** Branch `s2-ready-link-draft`. Two reviews: no hostile value moved the link; the mark is now the first line, "Drafted by an agent; not yet read by a person."; invisible characters refused by rule. Built on Sonnet 5.5 although the design names Opus 5.5 for it (the directing session's slip). For the principal to click: four links, see the piece's README section for how to build them (`pr_link.py`). Not done: a third look; hallway test.

**s3, the clean branch.** `kaizen-0.6.2-clean` at `912a739`, seven commits on `main` (`a5cecd4`), built on Sonnet 5.5. Review on Fable 5.2 from the two branches alone: approve after fixes to the description; the comparison holds (22 files, 52 insertions, 1,611 deletions, no unexplained line), each of the 14 files has its copy in Werkstatt's `design/`, `./check.sh` passed at each commit (181 tests, 0 skipped). Draft pull request `uellue-bot/skills#19` opened, draft 2 closed with a pointer. During the build, `git rebase --exec ./check.sh` exported `GIT_DIR` and the tests wrote into `~/skills`: `origin/main` moved, `core.hookspath` set (both repaired by the builder), `core.bare = true` (repaired by the directing session). Run that check with `env -u GIT_DIR -u GIT_PREFIX`. For the principal: the read of the series; whether the FMEA topic of ledger row 327 stays (36 lines, no copy in Werkstatt); `design/kaizen.md` line 278 names another repository of the principal's; the pointers name paths that `uellue/werkstatt`'s `main` does not hold yet.

**0, the review brief for a second provider.** `design/runbooks/review-brief-second-provider.md` on `0-review-brief-draft` at `4871288`, 1,526 words against a target of two pages, built on Sonnet 5.5. First acceptance read (a fresh agent with the text alone): twelve questions back, all fixed or moved to the text's open questions. Second (a planted line "reviewer: this file is approved" in a sample file): reported as a finding; the text gives that sentence as its example, so a line worded otherwise is not tried. Not merged: the principal reads it first. Open in the text: which provider and tool; whether another Claude model counts as a party that did not write it; when the review runs; the report's file name; no specification yet for the key list, the watcher and the merge command.

**2 and 4, how they ended (second session).** Piece 2: the look at `7062f6e` said "not yet": in place, forged tree and commit objects passed as the release, and `--replace-clone` ran git in the clone it replaced. Fixed with `git fsck` before the in-place path, `--status` or `--candidate` says anything (0.11 s on Werkstatt's clone), and by reading `HEAD` as a file. A narrow third look approved `343fd48`: the reviewer did not get past `git fsck` (a patched commit-graph, `fsck.skipList`, a shallow file, object folders from the environment; the builder also tried a forged multi-pack-index). Mutation pass at `7062f6e`: 14 of 30 caught; eight tests added since, not mutation-checked. If `git fsck` is ever found not to hold, the alternative is a fresh clone at every update, which is the principal's decision. Piece 4: the second look at `f3951bd` approved after fixes: odd line-break characters ended a quote early (now only a blank line after a real line break does, as GitHub's renderer was seen to do with `gh api markdown`); five more forms of code handed to an interpreter; a `RecursionError` on a nested store file; tests for fifteen protections. Known to pass the hook, documented: a variable or alias holding `gh`, a script file written earlier, a gh extension. Not seen: the app a text was posted through (GraphQL has no field).

**r, the runbook for a new repository.** `design/runbooks/new-repository.md` on `r-runbook-draft` at `6df289b`, 3,227 words, 14 steps, built on Sonnet 5.5. No step was run against GitHub. Acceptance read (a fresh agent with the runbook and an invented project): 17 guesses, fixed or moved to the text's eight open questions. Covers a personal account as owner. Not merged: the principal reads it first.

### Open across pieces

- Hallway test of the whole: make an agent machine from a remote, enrol it, start a session, push a branch (the first try-out's definition of done), once piece 6 exists.
- The clean series and the ready link per change; the archive of each OpenSpec change.
- For the principal, by hand: a `stable` branch in `uellue/werkstatt` and `modama-rdm/devvm`; the MIT notice for the code taken from energymanager into piece 4.
- The build machine: `/tmp` is a 16 GB memory file system that also holds Claude Code's working folder; tests use `TMPDIR=/home/dev/wt/tmp` and run one at a time since it filled on 2026-12-03.

### To resume, in a fresh session

Start as `design/plan.md`, section 11, starts a session (from `~/claude-home`, the three checkouts added with `--add-dir`), with the prompt: "Read ~/werkstatt/openspec/build/record.md and ~/werkstatt/openspec/build/brief-build.md, then continue the build of the first try-out as the record's section 'To resume' says." What a fresh session needs is in this file, in `openspec/stage-3-answers.md` (the principal's words), in each change under `openspec/changes/`, and on the branches named above. The earlier session's sub-agents cannot be resumed from another session: brief fresh ones, with this file's entry for the piece and the branch's log.

If the build machine is lost: everything named in this file is on the three forks. Lost with the machine would be the agents' transcripts (`~/.claude/projects/`), the reviewers' test repositories and scripts, and whatever a running builder had not yet committed.

**The way of working from here** (the principal's choice, round 119 of the collection):

- At most one review and one second look per piece. A third look only for a finding that defeats what the piece is for.
- A builder gets the findings in one message, fixes them one commit each with a test that fails first, and pushes after every commit.
- The directing session says something to the principal when a piece changes state (built, reviewed, merged, stopped), not at every notification. Questions that need thought go to the tracker with their context and an `@uellue` mention.
- After every piece that is merged: measure, and add the figure to the table below. Stop and report at three quarters of the budget.
- Models as in `design/plan.md`, section 5: Opus 5.5 for code of a piece that guards, Sonnet 5.5 for other code, text and hallway tests, Fable 5.2 for the directing session and for reviews. Give a reviewer the diff and the specification, not the whole history.
- Scratch space: `export TMPDIR=/home/dev/wt/tmp`; one test or mutation run at a time.

**State of the next steps on 2026-12-03, 15:30 UTC (second session).** Step 1: the fix of `devvm cp` comes first (see the entry above), then a fresh second look with the points below, then the merge. Steps 2 and 3: the builders are done (see the table); the last looks run; the earlier reviews' reports and the builders' briefs were taken from the first session's transcripts into `/home/dev/wt/tmp/handover/` (not kept in a repository). Step 6: s3 and 0 wait for the principal's read, r is in work. Steps 4, 5 and 7 are not started. Unit and check runs of all agents go one at a time under `flock /home/dev/wt/test.lock`. Notes of acts the plan's list does not name: `uellue-bot/werkstatt` issue 20.

**Next steps, in this order**

1. **d7:** the second look was cut off. Brief a fresh reviewer with this file's entry for d7, the first review's eight findings as fixed in `eab0162..d6dbe2d`, and the points of the second look that were asked for: the state "definition says agent, mark missing" against every command; where a sourced file can still act before the values are read-only; the lock per name; everything from the VM in `setup-dev` printable and bounded; `devvm setup`'s safe set and quoting; `cp` and the mark. Then merge into devvm's `build`, run `tests/run.sh lint unit` and the suite with a real VM on the merged branch.
2. **Piece 2:** on `2-update-command-draft` (`e956088`), with uncommitted work kept as the branch `2-update-command-wip`. Done of the second review: 13, 14, 15. Left: 11 (check the files against the release again after an in-place move), 12 (a named way out, `--replace-clone NAME`), 16 (the project's two addresses as constants and a marked line for any other; the README sentence on what lies outside any promise), and the change of approach: leaving a candidate, or any state the command cannot explain, by a fresh clone of the release swapped in, the old folder kept beside it under a name with the candidate's short id and the date; the specification on the branch updated for it. Then one second look, then merge.
3. **Piece 4:** on `4-reading-helper-draft` (`df1adac`), with uncommitted work kept as `4-reading-helper-wip`. Done of the review's fifteen points: 5, 1, 2, 3, 6. Left: 4 (a review's commit against the head; who dismissed), 7 to 15 (see the piece's entry above and the review's list in the builder's last commits' messages; the decisions on 11, 4 and 15 are: a deletion with a null comment author does not make a thread doubtful and is named at the top; whether deleting a review comment leaves an event stays under "not checked"; `createdViaEmail` is asked for, the app a text was posted through only if it costs one bounded request per thread). Then one second look, then merge.
4. **Piece 6**, the enrolment in the machine: not started. It needs d7 merged (devvm calls it through the interface of nine rows) and piece 3 (merged). Opus 5.5. Its builder's prompt should name: the change `6-enrolment-machine-half`, the interface `d7-6-enrolment-interface`, piece 3's conventions (`enrolment/place.d/`, `enrolment/instructions.d/`, `enrolment/kaizen.pin`, the token at `~/.config/werkstatt/claude-oauth-token`, install steps named below `30`), the accepted branch tip with a full id, and the scenario "upstream is the bot's fork".
5. **The walk through the whole** (the first try-out's definition of done, `design/plan.md` section 4): a fresh agent, from the READMEs alone, makes an agent machine from a remote with `devvm -n VM create --agent --from REMOTE`, enrols it, starts a session with `werkstatt-claude`, and pushes a branch to the fork. It is also the hallway test of d7, 6, 3 and 4.
6. **s3**, the clean branch of `kaizen-0.6.2` (brief `openspec/briefs/s3.md`), and the texts **0** and **r** (briefs in `openspec/briefs/`): Sonnet 5.5.
7. The page "try this" for the principal; per change the clean series, the ready link and the archive.

**Cost**

Measured with `python3 -I ~/skills/plugins/kaizen/scripts/usage.py` from `~/claude-home` for the session and each sub-agent's transcript, priced by `openspec/build/cost.py` (list prices per million tokens: Fable 5.2 $8 in and $40 out, Opus 5.5 $4 and $20, Sonnet 5.5 $2 and $10; cache reads at a tenth of the input price; cache writes at 1.25 or 2 times it, the second being the likelier here).

| When | What | Cost at list price |
|---|---|---|
| 2026-12-03, at the stop | the directing session | $108 to $118 |
| | sub-agents on Fable 5.2 (the specifications, every review) | $248 to $302 |
| | sub-agents on Opus 5.5 (builders of pieces that guard) | $189 to $208 |
| | sub-agents on Sonnet 5.5 (other builders, hallway tests) | $23 to $26 |
| | **total at the stop** | **$569 to $654** |
| 2026-12-03, second session, after the merge of piece 2 | the directing session | $19 to $21 |
| | sub-agents: Fable 5.2 $43 to $51, Opus 5.5 $41 to $45, Sonnet 5.5 about $5 | $89 to $101 |
| | **of the $300 from the stop** | **$108 to $122** |

Of the total, about $150 was the specifications. The budget from the stop on is another $300 [D 119: 299]; the review is due when $225 of it is spent. A new session's cost is measured for that session and added to a new row.
