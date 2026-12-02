# Tasks: the list of files that run code (piece 1)

No example of `design/examples.md` covers this piece; the tests cite the scenarios of `specs/code-running-files/spec.md`.

## 1. Tests, written to fail first

- [ ] 1.1 A test helper that builds a scratch repository with a base and a head and clones it bare, under the test's own temporary folder. Verified by: the tests below use it and leave no file behind.
- [ ] 1.2 One failing test per scenario of the spec (fifteen), each run against the bare clone. Verified by: the test run shows fifteen failures before any code of the command exists.
- [ ] 1.3 The harmless input of the proposal as a test: a head that declares a script quiet and changes it by one comment line. Verified by: the test fails first, and later shows both files listed.
- [ ] 1.4 A test that the command leaves the bare repository unchanged (the list of its files before and after). Verified by: the test.

## 2. The command

- [ ] 2.1 `bin/werkstatt-code-files REPOSITORY BASE HEAD`, by the decisions of `design.md`. Verified by: the tests of group 1 pass.
- [ ] 2.2 Check decision 3 in a scratch repository: an attribute set in `info/attributes` and one in the user's attributes file do not make a file quiet. Verified by: a test for each.
- [ ] 2.3 `.gitattributes` at the root of Werkstatt's repository with decision 11. Verified by: the command run on this repository, base `main`, head the piece's branch, lists the new script and `.gitattributes` and counts no file of `design/record/` as code.

## 3. Use on real history

- [ ] 3.1 Run the command over the merged pull requests of `uellue/skills` and `uellue/energymanager` (public; a bare fetch needs no credential) with a trial declaration for each. Verified by: a table in the pull request's text for agents: per pull request the files listed and the files quiet.
- [ ] 3.2 Say from 3.1 how often the plugin's manifest is the only listed file, as the fact by which the left-out version-only rule is looked at again after the trial. Verified by: the count in the same table.
- [ ] 3.3 Count the lines the 200-character rule lists in `design/` of this repository. Verified by: the count; a value that lists ordinary text is raised and the change says so.

## 4. Documentation and check

- [ ] 4.1 A section in Werkstatt's `README.md`: what the command is for, how to call it, how a project declares quiet paths, and that it points and clears nothing. Verified by: the hallway test of group 6.
- [ ] 4.2 The tests run from `check.sh` (piece c). Verified by: `./check.sh` and its output.

## 5. Review

- [ ] 5.1 A review by an agent that did not write the piece, on Fable 5.2, with the diff, this change and the brief of `CODING_STANDARDS.md` of `uellue/skills`. Verified by: its report, and each finding answered.

## 6. Hallway test

- [ ] 6.1 A fresh agent that has only the README gets two public repositories and is asked which files of a named pull request to read line by line, and to declare quiet paths for a scratch repository. The scenarios of the spec are part of what it covers. Verified by: its report, with expectations written before it ran; before archive.
