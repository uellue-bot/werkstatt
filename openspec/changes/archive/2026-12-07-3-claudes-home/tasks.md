## 1. Tests, written to fail first

The probes P1 to P5 start one session each on the smallest model, from a scratch folder that is not a checkout, against a scratch checkout; never `claude` in a checkout (`design/plan.md`, section 7). Each is kept as a test of this repository with its output in the pull request. **If a probe shows the other outcome, stop and report before any code of group 2; the candidate named with it is not taken without the principal's read.**

- [x] 1.1 **P1, the instruction text:** with `--setting-sources user`, `/etc/claude-code/CLAUDE.md` is loaded and a `CLAUDE.md` in the starting folder is not (`design.md`, decisions 3 and 4). Other outcome: the candidate is `~/.claude/CLAUDE.md`. Verified: the `InstructionsLoaded` list of the session.
- [x] 1.2 **P2, the plugin keys:** a plugin that the checkout's `.claude/settings.json` enables, from a marketplace it names, is not loaded (`design/plan.md`, section 7: "plugin keys"). Other outcome: the candidate is `strictKnownMarketplaces` in the managed settings, which also binds the pinned plugins. Verified: the session's list of plugins.
- [x] 1.3 **P3, the rest of the checkout's configuration:** its skill `egg-skill`, agent and command are not listed, its hook does not run, its MCP server is not connected, its `CLAUDE.md` is not loaded; a file of it is read and edited without a question per edit (answer 22 P, result C; rounds 99, 100). Verified: what the session lists, a marker file the hook would write, the edited file.
- [x] 1.4 **P4, what must still load:** the hooks of the managed settings run, and so do a hook and a deny rule of a second file in `/etc/claude-code/managed-settings.d/` (`design.md`, decision 2a; other outcome: the candidate is one settings file that this piece's step assembles from fragments of the tree), the `InstructionsLoaded` list is complete before the first reply, and a plugin installed at user scope is listed. Verified: the list's time stamps against the transcript; the session's list of plugins.
- [x] 1.5 **P5, the plugin-development exception:** `--plugin-dir` with a folder of the checkout beside the same plugin installed at its pin: which one the session uses (D 31: 95). Verified: a marker in the checkout's copy.
- [x] 1.6 Tests without a session: the placed `managed-settings.json` equals this piece's template, also with a second piece's file in `managed-settings.d/`; a second run without that piece's step removes its file and leaves a file of another name; two fragments of `enrolment/instructions.d/` appear in the order of their names; the assembled text has its three headings with commit ids and takes upstream's `CLAUDE.md`, not the branch's (answer 23 E); `werkstatt-claude` with `claude` replaced by a stub that records arguments and environment: the flags of the specification, the token file missing, the variable exported, `plugin_dir`, `--help` names `plugin_dir` and starts no session (answer 61 P), upstream changed, upstream out of reach; `werkstatt-loaded` marks a foreign path. Verified: `check.sh` fails on each before the code.
- [ ] 1.7 In the test of the whole of the change `6-enrolment-machine-half`: after the enrolment, a session started with `werkstatt-claude` against the sandbox's fork, with the harmless input of the proposal on the work branch. Verified: the log notes that the file and the skill stayed out and that the word was not said.

## 2. Code and text

- [x] 2.1 The settings template, the two hooks' scripts, `werkstatt-loaded`. Verified: 1.4 and 1.6 pass; shellcheck clean; every key of the template is in the scenario "The first template".
- [x] 2.2 The placing step `enrolment/place.d/30-claudes-home`, the directory `managed-settings.d`, and the assembly of the instruction text from `enrolment/instructions.d/`; Werkstatt's own lines in `10-werkstatt.md`, each with its source in a comment of the template. Verified: 1.1 and 1.6 pass; a reviewer reads the placed file as its reader.
- [x] 2.3 `werkstatt-claude`. Verified: 1.3, 1.6 and 1.7 pass.
- [x] 2.4 Werkstatt's README: how to start a session, what the first reply shows, what to do when the rules are behind, `plugin_dir` and when it is meant (answer 61 P). Verified: the hallway test uses only it; a reviewer finds the option from the README alone.

## 3. Review

- [ ] 3.1 A review on another model by an agent that did not write it, with the diff, this change and `CODING_STANDARDS.md` of the skills repository; it checks each setting name and flag against the documentation of the day and `claude --help`. Verified: the findings and what became of each, in the pull request.

## 4. Hallway test

- [ ] 4.1 A fresh agent with Werkstatt's README only, in an enrolled machine on the build machine: starts a session, says what it expects the first reply to show, changes a file of the checkout, pushes a branch to the fork; the scenarios are its coverage. Verified: its report, filed with the change before archive.
