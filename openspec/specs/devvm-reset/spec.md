# devvm-reset Specification

## Purpose

`devvm reset` and `devvm test` first look into the VM: if a repository in the VM user's home folder has changed files or commits that are on no remote, they list them and ask before reverting. This holds for every user of devvm, so that a revert does not drop unpushed work without a word.

Specified in the change d6-reset-asks, archived 2026-12-07.

## Requirements

### Requirement: reset reverts a VM to a snapshot
`devvm reset [SNAP]` SHALL revert the VM to the snapshot SNAP (default `clean`), leave it running and set its clock from the host. This is the behaviour at `2649ab5` (`~/devvm/design/spec.md`, "Snapshots and reset"), stated here because no spec existed.

#### Scenario: Nothing to lose (assumed)
- **WHEN** `devvm reset` runs on a running VM in which no repository has changed files or commits on no remote
- **THEN** the VM is reverted without a question, as at `2649ab5`

### Requirement: reset looks into the VM before it reverts
Before the revert, `devvm reset` SHALL look into the running VM over SSH at every git repository directly in the VM user's home folder and at the linked worktrees of each. It SHALL count per working tree the changed and untracked files, and per branch the commits that no remote-tracking ref of that repository contains.

#### Scenario: An unpushed commit (assumed; acceptance of uellue-bot/devvm#6)
- **WHEN** a repository in the VM has a remote and one commit on a branch that no remote-tracking ref contains
- **THEN** `reset` prints the repository's path, the branch and "1 commit on no remote" before anything is reverted

#### Scenario: Changed files in a linked worktree (assumed)
- **WHEN** a linked worktree of such a repository has two changed or untracked files
- **THEN** `reset` prints the worktree's path and "2 changed files"

#### Scenario: A repository without a remote (assumed; the case measured on uellue-bot/devvm#6)
- **WHEN** the VM's repository has no remote, devvm runs in a host repository, and a branch head in the VM is a commit that the host repository does not have
- **THEN** `reset` prints that branch as not fetched to the host
- **WHEN** devvm runs outside a host repository
- **THEN** `reset` prints every branch of that repository as "cannot be compared"

#### Scenario: A branch head that is no commit id (assumed; review of 2026-12-02, finding V15)
- **WHEN** the VM reports as a branch head a string that is not 40 hexadecimal digits, such as one that begins with `-`
- **THEN** the string is given to no git command on the workstation, the branch is listed as "could not be read", and `reset` asks

### Requirement: reset asks before it deletes work
If the look finds anything, `devvm reset` SHALL print the list, one line that everything else changed in the VM since the snapshot is lost as well, and ask for confirmation. Without the answer `y` it SHALL revert nothing and exit with a status other than 0. With `-y` it SHALL print the list and revert without asking.

#### Scenario: The answer is no (assumed; acceptance of uellue-bot/devvm#6)
- **WHEN** the list is not empty and the person answers anything but `y`
- **THEN** the VM is not reverted, the saved state is not discarded, and the exit status is 1

#### Scenario: No terminal (assumed)
- **WHEN** the list is not empty and standard input is no terminal
- **THEN** `reset` fails, reverts nothing, and says that `reset -y` skips the question

#### Scenario: A script (assumed)
- **WHEN** `devvm reset -y` runs and the list is not empty
- **THEN** the list is printed and the VM is reverted

### Requirement: reset asks when it cannot look
If the VM is shut off, saved or paused, the SSH connection fails, or git fails in a repository of the VM, `devvm reset` SHALL say what it could not look at and ask as if it had found work.

#### Scenario: The VM is shut off (assumed)
- **WHEN** `devvm reset` runs on a VM that is shut off
- **THEN** it prints that it cannot look into a VM that is shut off, and asks before reverting

#### Scenario: A broken repository (assumed; open item V3-b)
- **WHEN** git reports an error for a repository in the VM
- **THEN** that repository is listed as "could not be read" and `reset` asks

### Requirement: what the VM reports is printed as data
Text that comes from the VM (paths, branch names) SHALL be printed with control characters removed, and at most 20 lines of it, followed by the number of lines left out.

#### Scenario: A branch name with an escape sequence (assumed)
- **WHEN** a path or branch name reported by the VM contains an escape character
- **THEN** the character does not reach the terminal

### Requirement: test asks like reset
`devvm test` SHALL do the same look and ask the same question before its reset, with `-y` among its own options. `devvm test --no-reset` SHALL NOT look or ask.

#### Scenario: test on a VM with unpushed work (assumed; measured on uellue-bot/devvm#6)
- **WHEN** `devvm test` runs without a terminal on a VM with an unpushed commit
- **THEN** it fails before the reset, the tests do not run, and the commit is still there

#### Scenario: test without a reset (assumed)
- **WHEN** `devvm test --no-reset` runs
- **THEN** no question is asked
