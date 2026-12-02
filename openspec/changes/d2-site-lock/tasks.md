# Tasks: d2

Work in a worktree of `~/devvm`, on a `*-draft` branch. Read `~/devvm/CLAUDE.md` first and follow it.

## 1. Tests, written to fail first

- [ ] 1.1 In `tests/unit/mounts.sh`, with `virsh` and `virt-install` stubbed: the two scenarios of the spec, and that the lines come before the stub of `virt-install` is called. Verified by: the tests fail before the code changes.

## 2. Code

- [ ] 2.1 `cmd_create` prints the shares after `plan_mounts` (line 848), each with "read-only" or "writable", or the line that nothing is shared; the lines after the VM exists (914 to 919) go. Verified by: 1.1.
- [ ] 2.2 `README.md`, "Shared folders": one sentence that `create` says what it shares before it creates. Verified by: a read as a first user.

## 3. devvm's own documents, in the same commit as the code

- [ ] 3.1 `design/spec.md`: alter "create", steps 1 and 2 (what is printed, and when; source uellue-bot/devvm#2). Under "Settings", add the owner's words of 2026-12-02 ("we let people do what they want to do") as the source that the size limits stay as they are. `design/requirements.md`: no item changes.

## 4. Check and review

- [ ] 4.1 `tests/run.sh lint unit`, with the output and the number of skipped tests.
- [ ] 4.2 Review by an agent that did not write it.

## 5. Hallway test

- [ ] 5.1 With d7's hallway test, not alone: the fresh agent that makes an agent machine and an ordinary VM says for each what it expected `create` to print about shared folders. The scenarios are part of what it covers. Verified by: its report, recorded before archive.
