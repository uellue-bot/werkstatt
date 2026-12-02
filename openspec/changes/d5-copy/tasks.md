# Tasks: d5

Work in a worktree of `~/devvm`, on a `*-draft` branch. Read `~/devvm/CLAUDE.md` first and follow it. d5 does not wait for d4; when d4 is merged first, `cp` carries its options through `vm_ssh` without a change.

## 1. Tests, written to fail first

- [ ] 1.1 A new file `tests/unit/cp.sh` (ending with `run_tests`): the arguments (one side a VM, `:PATH`, `NAME:PATH`, a local path with a colon, too many paths, a NAME against another `-n`), and a VM that is shut off, saved or paused. Verified by: every test fails before the code exists (`Unknown command: cp`).
- [ ] 1.2 In the same file, with `ssh` stubbed by a function that runs the far side's script in a scratch folder: one test per row of docker's rules, for each direction; and the three scenarios of "a copy out of a VM cannot write outside its destination", the stub answering with the archives of the design's "what was run". Verified by: fail first.
- [ ] 1.3 In `tests/e2e/lifecycle.sh`: a file and a folder (a name with a space, an executable, a link, an empty folder) in and out, compared; and the harmless input of the proposal. Verified by: `DEVVM_E2E_REQUIRED=1 tests/run.sh e2e` fails at this step first.

## 2. Code

- [ ] 2.1 `cmd_cp` and its dispatch line; the restart with `-n NAME` (design, decision 6). Verified by: 1.1.
- [ ] 2.2 Into a VM: the local `tar`, the script on the VM's side with docker's rules. Verified by: 1.2, 1.3.
- [ ] 2.3 Out of a VM: the new empty folder beside the destination, the check of its one entry, the rename, the refusals; every removal through a path that cannot be empty (`"${dir:?}"`), as devvm's `CLAUDE.md` asks. Verified by: 1.2, 1.3.
- [ ] 2.4 `usage`, and a README section "Copying files" with the table of what differs from `docker cp` and the sentence of decision 8. Verified by: `tests/unit/cli.sh` (the usage lists every command); a read as a first user.

## 3. devvm's own documents, in the same commit as the code

- [ ] 3.1 `design/requirements.md`: a new functional requirement after the last F item (copy a file or folder into and out of a VM; sources uellue-bot/devvm#5 and the owner's "follow docker here, as far as practical / applicable", 2026-12-02); alter N7 (`tar` on the host and in the VM).
- [ ] 3.2 `design/spec.md`: a new section "cp" after "push and fetch" with the rules, the departure and its reason (the four runs of tar); alter "CLI conventions" if `cp` adds a convention. Record question d5-a and the left-out `sshfs` note under "Open questions".

## 4. Check and review

- [ ] 4.1 `tests/run.sh lint unit` and `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e`, with the output and the number of skipped tests.
- [ ] 4.2 Review on Fable 5.2 by an agent that did not write it. It writes archives by hand (a hard link to a file outside, a device, a second top entry, a name with control characters) and reports what `cp` did with each.

## 5. Hallway test

- [ ] 5.1 A fresh agent with devvm's README only, and the habits of `docker cp`: a file in, a folder out, a folder's contents with `/.`, the same folder out a second time. It says what it expected before each. The scenarios are part of what it covers. Verified by: its report, recorded before archive.
