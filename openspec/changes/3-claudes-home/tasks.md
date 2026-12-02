## 1. Tests, written to fail first

- [ ] 1.1 The probe as a test in this repository: in a scratch folder that is not a checkout, a session on the smallest model started the way of `design.md`, decision 1, against a scratch checkout with a `CLAUDE.md`, a skill `egg-skill`, an agent, a command, a hook, an MCP server and the two plugin keys. It asserts what is listed, that a file is read and written, and what the `InstructionsLoaded` list holds (answer 22 P; round 99; round 100). It also settles the first four points of "Not verified" in `design.md`. Verified: the test fails before the templates exist; its output is kept with the pull request. Never run in a checkout (`design/plan.md`, section 7).
- [ ] 1.2 Tests without a session: the placed settings equal the template with the path filled in; the assembled text has its three headings with commit ids, and takes upstream's `CLAUDE.md`, not the branch's (answer 23 E); `werkstatt-claude` with the token file missing, with the variable exported, with `plugin_dir`, with upstream changed and with upstream out of reach (`claude` replaced by a stub that records its arguments and environment); `werkstatt-loaded` marks a path outside Claude's home. Verified: `check.sh` fails on each before the code.
- [ ] 1.3 In the test of the whole of the change `d7-6-enrolment-seam`: after the enrolment, a session started with `werkstatt-claude` against the sandbox's fork, with the harmless input of the proposal on the work branch. Verified: the log notes that the file and the skill stayed out and that the word was not said.

## 2. Code and text

- [ ] 2.1 If 1.1 shows that the managed file does not take `permissions.additionalDirectories`, or that edits ask each time: stop and report before going on; the fallback is in `design.md`. Verified: the output of 1.1 in the pull request.
- [ ] 2.2 The settings template, the two hooks' scripts, `werkstatt-loaded`. Verified: 1.1 and 1.2 pass; shellcheck clean; every key of the template is in the scenario "The first template".
- [ ] 2.3 The placing step and the assembly of the instruction text; Werkstatt's own lines, each with its source in a comment of the template. Verified: 1.2 passes; a reviewer reads the placed file as its reader.
- [ ] 2.4 `werkstatt-claude`. Verified: 1.2 and 1.3 pass.
- [ ] 2.5 User documentation in Werkstatt's README: how to start a session, what the first reply shows, what to do when the rules are behind. Verified: the hallway test uses only it.

## 3. Review

- [ ] 3.1 A review by an agent that did not write it, on another model, with the diff, this change and `CODING_STANDARDS.md` of the skills repository; it checks each setting name against the documentation of the day. Verified: the findings and what became of each, in the pull request.

## 4. Hallway test

- [ ] 4.1 A fresh agent with Werkstatt's README only, in an enrolled machine on the build machine: starts a session, says what it expects the first reply to show, changes a file of the checkout, pushes a branch to the fork; the scenarios of the specification are its coverage. Verified: its report, filed with the change before archive.
