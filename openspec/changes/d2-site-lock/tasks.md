# Tasks: d2

Work in a worktree of `~/devvm`, on a `*-draft` branch. Read `~/devvm/CLAUDE.md` first and follow it.

## 1. Tests, written to fail first

- [ ] 1.1 In `tests/unit/settings.sh`: one test per scenario of the requirements "a site can keep settings for itself", "create says which value it did not apply" and "one flag lifts a lock for one command"; the existing `test_environment_can_override_the_site_limits` stays and passes (decision 3). Verified by: the new tests fail before the code changes, the old ones pass before and after.
- [ ] 1.2 In `tests/unit/mounts.sh`: the three scenarios of "host folders can be read-only unless stated", a mount with both words, and the lines `create` prints before it creates. Verified by: fail first.
- [ ] 1.3 In `tests/e2e/lifecycle.sh`: a read-only mount, and `sudo touch` in it inside the VM fails; and the harmless input of the proposal (a locked `DEVVM_SHARE_WORKSPACE=0` against a project's 1: the message appears and `status` shows no shared workspace). Verified by: `DEVVM_E2E_REQUIRED=1 tests/run.sh e2e` fails at these steps first.

## 2. Code

- [ ] 2.1 `--unlock NAME` in the option loop (lines 159 to 166); `DEVVM_SITE_LOCKED` saved after `site.env` and restored after line 220; the error for a name without `DEVVM_`. Verified by: 1.1.
- [ ] 2.2 What `create` prints for a value not applied, with its origin (`setting_origin`, line 648, already tells the three sources apart). Verified by: 1.1.
- [ ] 2.3 `DEVVM_MOUNTS_READONLY` in `defaults.env`; `readwrite` in `plan_mounts`. Verified by: 1.2.
- [ ] 2.4 `create` prints the shares after the size line (line 847) and no longer after the VM exists (lines 914 to 919). Verified by: 1.2.
- [ ] 2.5 `cmd_setup` writes the new settings as commented lines into a new `site.env`; `usage` names `--unlock`. Verified by: a unit test of the written file; `tests/unit/cli.sh`.
- [ ] 2.6 `README.md`, "Configuration" and "Shared folders": the list, the flag, the mount word, and one paragraph on what the lock does not hold against (design, "The limit of this guard"). Verified by: a read as a first user.

## 3. devvm's own documents, in the same commit as the code

- [ ] 3.1 `design/requirements.md`: alter F10 (the exception is now "the site's limits, and the settings the site lists"; with the source uellue-bot/devvm#2) and F4 (`readwrite`, `DEVVM_MOUNTS_READONLY`); alter the row "Host owner" of the users table (also decides what a VM may share).
- [ ] 3.2 `design/spec.md`: alter "Settings" (the order paragraph, "Implementation", "Main settings"), "Shared folders and mounts" (the syntax item) and "create" (steps 1 and 2: what is printed, and when). For the size limits, add the owner's words of 2026-12-02 ("we let people do what they want to do") as the source that they stay as they are.

## 4. Check and review

- [ ] 4.1 `tests/run.sh lint unit` and `DEVVM_E2E_REQUIRED=1 tests/run.sh unit e2e`, with the output and the number of skipped tests.
- [ ] 4.2 Review on Fable 5.2 by an agent that did not write it. It tries one `config.env` that sets a locked value and one that runs code, and reports both outcomes; the second is expected to get through (design, "The limit of this guard").

## 5. Hallway test

- [ ] 5.1 A fresh agent with devvm's README only sets up a site that shares nothing, makes a VM of a project that asks for a shared checkout, and then makes one VM with a shared checkout on purpose. The scenarios are part of what it covers. Verified by: its report, recorded before archive.
