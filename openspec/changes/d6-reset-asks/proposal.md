# d6: `reset` and `test` say what is unpushed and ask

## For people

`devvm reset` and `devvm test` first look into the VM. If a repository in the VM user's home folder has changed files, or commits that are on no remote, they list them and ask before reverting; `-y` skips the question. If nothing is found, they revert as today. If devvm cannot look (the VM is off), it says so and asks.

Decided by the principal (answer 48): this holds for every user of devvm, not only where a site switches it on. Harmless input for the standing test: a VM with one unpushed commit; `devvm reset </dev/null` must fail and keep the commit.

## For agents

Not reviewed by a person. Serves piece d6 of `design/plan.md`, section 3. Refs uellue-bot/devvm#6 (only its first proposal; answers file, 9 R).

### Why

In a VM that shares nothing, `reset` reverts without a word and `test` resets first: a commit made in the VM and not fetched is gone, exit status 0, in about 6 seconds (measured, comment on uellue-bot/devvm#6, 2026-12-02). The first try-out is done only when "`reset` and `test` in devvm no longer drop unpushed work without a word" (`design/plan.md`, section 4), and today's VMs move off the shared checkout only after this piece (`design/plan.md`, section 9; security pass, `for-the-plan.md`, section 1).

### What changes

- `reset [-y] [SNAP]` and `test [-y] ...` look into the running VM before the revert and ask when they find work that the revert would delete (uellue-bot/devvm#6; design sheet `part-1.md`, D7).
- Not in this change (answers file, 9 R): a throwaway test VM, and the list of files that run code before a test run. They stay open on issue 6.

### Persona, request, premises

- **Persona:** the manager (`design/stakeholders.md`), at the workstation with VMs that share nothing.
- **What the request named:** the issue named `reset` and `test`. I read that as the whole ask: `destroy` already asks.
- **Premises nobody confirmed (each an agent's proposal):** where devvm looks (repositories directly in the VM user's home folder, with their linked worktrees); that a repository without any remote is compared with the host repository; that devvm asks when it cannot look; `-y` as the word for `test` as well.

### Behaviour towards the user

Changes for every user of devvm: `reset` and `test` can now ask a question, and fail without a terminal unless `-y` is given. With nothing to lose in the VM, nothing changes except one SSH connection before the revert.

### Examples

`design/examples.md` has no example for this piece. The scenarios come from the acceptance line of uellue-bot/devvm#6 and its measured comment, and are marked "(assumed)".

### The guard

- **Kind:** it reports; it guards against the person's own slip, not against a turned VM. The list is the VM's own word: a VM that hides its work loses it, which harms nobody else.
- **Harmless input:** a VM with one unpushed commit, `devvm reset </dev/null`: exit status not 0, the commit still there. Noted in the log of `tests/e2e/lifecycle.sh` (CI runs it on each change), and as one command on the try-out's page "try this".
- **What holds when the look misses:** nothing that was pushed is lost. No read by a person is part of this guard.

### Capabilities

- New: `devvm-reset` (what `reset` and `test` do before they revert a VM).

### Impact

`~/devvm/devvm` (`cmd_reset`, lines 1089 to 1104; `cmd_test`, line 1427; `usage`), `README.md`, `design/requirements.md`, `design/spec.md`, `tests/unit/`, `tests/e2e/lifecycle.sh`. No new dependency.
