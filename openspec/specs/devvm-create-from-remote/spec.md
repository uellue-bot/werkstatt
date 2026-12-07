# devvm-create-from-remote Specification

## Purpose

`devvm -n VM create --from REMOTE` makes a VM without a workstation checkout; the work repository is cloned inside the VM only. It asks once whether the person trusts the remote's `.devvm/`, and changed content asks again and shows the change. It is for devvm users who create VMs from a Git remote, agent machines among them.

Specified in the change d3-create-from-remote, archived 2026-12-07.

## Requirements

### Requirement: devvm reads a project's definition from the current checkout
For a VM that was not made with `--from`, devvm SHALL act on the git repository of the current folder and source its `.devvm/config.env` and `.devvm/commands.sh` before it runs a command. This is the behaviour at `2649ab5` (`~/devvm/design/spec.md`, "Components"), stated here because no spec existed.

#### Scenario: A command in a checkout (assumed)
- **WHEN** `devvm status` runs in a checkout whose `.devvm/commands.sh` prints a marker, for that checkout's VM, which was not made with `--from`
- **THEN** the marker is printed, as at `2649ab5`

### Requirement: create --from asks whether the remote's definition is trusted
`devvm -n VM create --from REMOTE [--commit REV]` SHALL fetch REV (by default the head of the remote's default branch), print the commit id, and, unless this content is already trusted, show the remote, the commit and the files of its `.devvm/` and ask whether to trust them. Before a "yes", devvm SHALL NOT source or run any file of that `.devvm/` and SHALL NOT create anything. A commit without `.devvm/` asks nothing.

#### Scenario: First use (assumed; answers file, 75 P)
- **WHEN** `create --from R` runs in a terminal for a remote never used before, and the person answers `y`
- **THEN** the VM is made with that definition, and the answer is remembered

#### Scenario: The answer is no (assumed; answers file, 75 P)
- **WHEN** the `.devvm/commands.sh` and `config.env` of the commit print `d3-marker`, and the person answers anything but `y`
- **THEN** no VM is made, no definition is stored, the exit status is not 0, and `d3-marker` appears in no output

### Requirement: create --from says whose the remote is
`create --from` SHALL name the remote and its owner, in the question and also when no question is asked. For a GitHub address the owner is the account in the address; for another host it is named as far as the address shows it. No remote SHALL be refused for its owner.

#### Scenario: A remote of another owner (assumed; D 117: 296)
- **WHEN** `site.env` has `DEVVM_AGENT_ACCOUNT=uellue-bot` and `create --from git@github.com:werkstatt-sandbox/sandbox` runs
- **THEN** the question names the remote and the owner `werkstatt-sandbox` and adds nothing about agents

### Requirement: create --from says when the remote is the agent account's
When the owner of a GitHub address is the account that `DEVVM_AGENT_ACCOUNT` in `site.env` names, devvm SHALL add that the repository belongs to the agent account, that its branches are written by agents, and that the session's rules and what counts as "from upstream" will come from it.

#### Scenario: The bot's fork, with the line set (assumed; D 117: 296)
- **WHEN** `site.env` has `DEVVM_AGENT_ACCOUNT=uellue-bot` and `create --from https://github.com/uellue-bot/sandbox` runs in a terminal
- **THEN** the question names the remote and the owner `uellue-bot`, says that this is the agent account's repository, that agents write its branches and that rules and "from upstream" will come from this fork, and a `y` makes the VM

#### Scenario: The line not set (assumed; D 117: 296)
- **WHEN** `site.env` has no `DEVVM_AGENT_ACCOUNT` and `create --from https://github.com/uellue-bot/sandbox` runs
- **THEN** the question names the remote and the owner `uellue-bot` and adds nothing

### Requirement: a remembered answer holds for one content of one remote
An answer SHALL be remembered in a file of the invoking user on the workstation, tied to the remote and to the content of `.devvm/` at the commit used. `create --from` SHALL NOT ask again while both are the same, whatever the commit.

#### Scenario: The same definition again (assumed; answers file, 75 P)
- **WHEN** a second VM is made from the same remote at a later commit whose `.devvm/` is unchanged
- **THEN** there is no question

#### Scenario: A changed definition (assumed; answers file, 75 P)
- **WHEN** a VM is made from the same remote at a commit whose `.devvm/` differs from the one trusted
- **THEN** `create` shows the difference between the trusted `.devvm/` and the new one, with control characters removed, and asks again

### Requirement: what is stored and sourced is exactly the trusted content
The files of a definition SHALL be written from the objects of the trusted `.devvm/` tree, without any substitution or conversion, and each SHALL be checked against its id in that tree before anything is sourced. No field of the commit and no file outside `.devvm/` SHALL change them. A `.devvm/` that holds an entry other than a regular file or a folder SHALL stop `create` with the entry's name.

#### Scenario: A commit message that tries to become code (assumed; review of 2026-12-02, finding V1, reproduced)
- **WHEN** the trusted `.devvm/commands.sh` holds the line `# stamp: $Format:%b$`, the root `.gitattributes` holds `.devvm/commands.sh export-subst`, and `create --from` runs at a later commit that changes no file of `.devvm/` and whose message holds `echo INJECTED-ON-WORKSTATION`
- **THEN** there is no question, the stored `commands.sh` holds `# stamp: $Format:%b$` unchanged, and `INJECTED-ON-WORKSTATION` appears in no output

#### Scenario: A link in the definition (assumed; review, finding V1)
- **WHEN** the `.devvm/` of the commit holds `commands.sh` as a link to a path of the workstation
- **THEN** `create` stops before the question, names the entry, and stores nothing

### Requirement: only a person at a terminal, or the longer option, gives new trust
For content not yet trusted, `create --from` without a terminal SHALL stop and print what to run. `-y` SHALL NOT answer the question. `--trust-unread-definition` SHALL proceed without the question and remember the content as trusted without having been read.

#### Scenario: No terminal (assumed; answers file, 75 P)
- **WHEN** `create --from R` runs without a terminal for content not yet trusted
- **THEN** it stops before anything is created, and names the same command in a terminal and `--trust-unread-definition`

#### Scenario: `-y` (assumed; answers file, 75 P)
- **WHEN** `create -y --from R` runs for content not yet trusted
- **THEN** it stops as without a terminal
- **WHEN** it runs for content already trusted
- **THEN** the VM is made without a question

#### Scenario: Trust whatever is there (assumed; answers file, 75 P)
- **WHEN** `create --trust-unread-definition --from R` runs without a terminal
- **THEN** the VM is made, and the answers file marks this content as unread

### Requirement: a VM keeps its definition for life
`create --from` SHALL store the `.devvm/` folder of the commit, with the remote and the commit id, in the pool under the VM's name. Every later command that addresses this VM SHALL read `config.env` and `commands.sh` from that copy and from nowhere else, also when it runs inside a checkout. `destroy` SHALL remove the copy. `status` SHALL show the remote and the commit.

#### Scenario: A later command inside another checkout (assumed; acceptance of uellue-bot/devvm#3)
- **WHEN** `devvm -n VM status` runs in a checkout whose `.devvm/commands.sh` prints a marker, and VM was made with `--from`
- **THEN** the marker is not printed, and `status` shows the remote and the commit

#### Scenario: A project without `.devvm/` (assumed; wt-10, finding W10-9)
- **WHEN** the commit has no `.devvm/` folder
- **THEN** the VM is made with the defaults and the site's settings, and an empty definition with the remote and the commit is stored

#### Scenario: A later command for a VM whose definition is empty (assumed; review, finding V13 c)
- **WHEN** `devvm -n VM status` runs for that VM in a checkout whose `.devvm/commands.sh` prints a marker
- **THEN** the marker is not printed

#### Scenario: An agent machine from a remote (assumed; answers file, 76 P and 5 E)
- **WHEN** `devvm -n VM create --agent --from R` runs and the content is trusted
- **THEN** the VM carries the mark that `d7-devvm-agent-machine` defines and has a stored definition, and no later command for it sources a `.devvm/` of the current folder

### Requirement: the work repository is cloned inside the VM only
`--work REMOTE` and `--branch BRANCH` SHALL name what the VM clones into `~/<repository name>` after its provisioning and before the snapshot `clean`; without `--work`, the remote of `--from` is cloned. devvm SHALL NOT give the work remote or branch to a git command on the workstation, and SHALL NOT read any file of it there. A VM made with `--from` shares no checkout.

#### Scenario: A hostile work branch (assumed; acceptance of uellue-bot/devvm#3)
- **WHEN** the work remote's branch has a `.devvm/commands.sh` and a `.devvm/config.env` that print `d3-marker`, and the VM is created, addressed by `status`, `ssh true` and `destroy`
- **THEN** `d3-marker` appears in no output on the workstation

#### Scenario: The checkout in the VM (assumed; `design/plan.md`, section 4)
- **WHEN** `create --from R --work F --branch B` ends
- **THEN** `~/<repository name>` in the VM is a clone of F on branch B, and the snapshot `clean` holds it

#### Scenario: The clone fails (assumed)
- **WHEN** the VM cannot clone the work remote
- **THEN** `create` exits with a status other than 0 after the snapshot, says that the VM is ready without a checkout, and prints the clone command to run in the VM

### Requirement: push, fetch and test on a VM made from a remote
For a VM made with `--from`, `push` and `fetch` SHALL refuse and say that the VM clones and pushes by itself. `test` SHALL run the test command in the VM's checkout with `--no-reset`, and without it SHALL refuse and say why.

#### Scenario: test with a reset (assumed)
- **WHEN** `devvm -n VM test` runs on such a VM
- **THEN** it refuses before any reset, and names `--no-reset`
