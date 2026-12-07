# devvm-agent-machine Specification

## Purpose

`devvm -n VM create --agent --from REMOTE` makes an agent machine: it gets no shared folder, forwarded SSH agent, git identity of the person or shared Claude token, and `devvm setup-dev` runs the site's enrolment there. For the person who sets up VMs for agents; for every VM, `create` also says what it shares before it creates.

Specified in the change d7-devvm-agent-machine, archived 2026-12-07.

## Requirements

### Requirement: A VM is marked as an agent machine when it is created

`devvm -n VM create --agent --from REMOTE` SHALL make an agent machine, and `--no-agent` an ordinary VM. `create` SHALL store the mark in the VM's libvirt metadata under devvm's namespace; every later command SHALL read it from there and take no option or setting in its place. `DEVVM_AGENT_DEFAULT=1`, read from `site.env` only, SHALL make `--agent` the default of `create`; without it the default is an ordinary VM (answer 76 P: "sounds good!"; its `NAME` is the VM's name, given with `-n`).

#### Scenario: An agent machine from a remote (answer 76 P; change `d3-create-from-remote`)

- **WHEN** `devvm -n w1 create --agent --from https://example.org/project.git` runs
- **THEN** the VM `w1` is made from that remote as `d3-create-from-remote` has it, and it carries the mark

#### Scenario: Not from a checkout (answer 5 E; decided by the directing session, 2026-12-02)

- **WHEN** `devvm -n w1 create --agent` runs without `--from`, or `devvm -n w1 create` runs without `--from` on a workstation whose `site.env` holds `DEVVM_AGENT_DEFAULT=1`
- **THEN** `create` stops before anything is made and names `--from REMOTE` and `--no-agent`

#### Scenario: The mark lasts for the VM's life (answer 76 P)

- **WHEN** a VM was created with `--agent`, and later `site.env`, the current folder or the environment change
- **THEN** `ssh`, `cp`, `setup-dev`, `reset` and `destroy` treat it as an agent machine; no command changes the mark, and it goes when `destroy` removes the VM

#### Scenario: The mark is still there after a reset (assumed)

- **WHEN** an agent machine is reset to the snapshot "clean" that `create` took
- **THEN** it is an agent machine; `create` wrote the mark before it took that snapshot

#### Scenario: The default of a workstation (answer 76 P)

- **WHEN** `site.env` holds `DEVVM_AGENT_DEFAULT=1`
- **THEN** `devvm -n w1 create --from REMOTE` makes an agent machine and `devvm -n w2 create --no-agent` an ordinary VM; without the line, `devvm -n w2 create` makes an ordinary VM as today

#### Scenario: Both options, or the default from elsewhere (assumed)

- **WHEN** `create` is given `--agent` and `--no-agent`, or `DEVVM_AGENT_DEFAULT` is set in the environment or in a project's `config.env` and not in `site.env`
- **THEN** in the first case `create` stops and makes nothing; in the second the value of `site.env` holds, since the kind is decided from `site.env` and the options before any project file is read

#### Scenario: A VM made before the mark existed (assumed)

- **WHEN** the metadata of a VM is read and holds no mark
- **THEN** it is an ordinary VM

### Requirement: The mark is read first and fails closed

Every command SHALL read the mark right after the VM's name is known and before it reads any project file. For a marked VM devvm SHALL NOT source the current folder's `.devvm/`, only the definition that `create --from` stored for that VM. If `create` cannot write the mark, it SHALL remove what it made and fail. If a command cannot read the metadata of an existing VM, it SHALL stop.

#### Scenario: A checkout's files do not reach an agent machine (the harmless input; decided by the directing session, 2026-12-02)

- **WHEN** the current folder's `.devvm/commands.sh` holds `virsh() { echo egg; }` and a line that writes a marker file, its `config.env` holds `DEVVM_SSH_FORWARD_AGENT=1`, and `devvm -n w1 ssh -A true` runs there for the agent machine `w1`
- **THEN** no marker file is written, `w1` is found to be an agent machine, and the connection is refused

#### Scenario: The mark cannot be written (assumed)

- **WHEN** `create --agent` has defined the VM and the write of the mark fails, or `create` is interrupted before it
- **THEN** `create` removes the VM, its disk and its host key, ends with a status that is not 0, and says that no VM was left behind

#### Scenario: The mark cannot be read (assumed)

- **WHEN** a command names an existing VM and the read of its metadata fails
- **THEN** the command stops with a status that is not 0 and says so; it does not go on as for an ordinary VM

### Requirement: The workstation's lines for agent machines come from site.env only

devvm SHALL take `DEVVM_AGENT_DEFAULT`, `DEVVM_AGENT_ACCOUNT`, every `DEVVM_ENROL_*` line and `DEVVM_SSH_FORWARD_AGENT` from `site.env` only: a value in the environment or in a project's `config.env` SHALL NOT replace the one of `site.env` (D 27, 31, 34; the same rule as in the change `d4-ssh-options`).

#### Scenario: The environment or a definition names the enrolment (D 27, 31, 34)

- **WHEN** `DEVVM_ENROL_SCRIPT=egg.sh` is set in the environment, or as a line of the `config.env` stored for the VM, and `setup-dev` runs on that agent machine
- **THEN** the script that `site.env` names is run, and devvm says that the other line was ignored

### Requirement: The workstation names the bot's account in one line

The line `DEVVM_AGENT_ACCOUNT=<login>` in `site.env` SHALL name the account that agent machines work as. devvm SHALL use it for one thing: the question of the change `d3-create-from-remote` compares the owner of the remote with it and says in plain words when the remote belongs to that account. No command SHALL refuse a remote because of it (answer 78 P: "Warn, say what is what, but no refusal."; D 117: 296).

#### Scenario: The line is there (answer 78 P)

- **WHEN** `site.env` holds `DEVVM_AGENT_ACCOUNT=egg-bot` and `devvm -n w1 create --agent --from https://github.com/egg-bot/project` runs
- **THEN** d3's question says that the remote belongs to the bot's account `egg-bot`, and `create` goes on after a "yes"

#### Scenario: The line is missing (decided by the directing session, 2026-12-03)

- **WHEN** `site.env` holds no `DEVVM_AGENT_ACCOUNT`
- **THEN** d3's question names the remote's owner and says no more about it; nothing is refused

### Requirement: create says what it shares before it creates

After the line with the VM's size and before anything is created, `create` SHALL print, for every VM, one line per shared folder with its host path, its path in the VM and "read-only" or "writable", or one line that nothing is shared (uellue-bot/devvm#2, third proposal; answer 79 P: this change takes the one requirement of the withdrawn piece d2). At `2649ab5` the folders are printed after the VM exists, and only read-only ones are marked.

#### Scenario: A shared checkout and a read-only mount (assumed; uellue-bot/devvm#2, third proposal)

- **WHEN** `create` runs for an ordinary VM with the default `DEVVM_SHARE_WORKSPACE=1` and one mount with the word `readonly`
- **THEN** before the base image is fetched or a disk is made, it prints the checkout as "writable" and the mount as "read-only"

#### Scenario: Nothing shared (assumed; uellue-bot/devvm#2)

- **WHEN** `create` runs for a VM that shares no checkout and has no bind mount
- **THEN** it prints that the VM shares no folder with the host

#### Scenario: An agent machine, and why (uellue-bot/devvm#2, acceptance: "does not get one, and `create` says why")

- **WHEN** `devvm -n w1 create --agent --from REMOTE` runs with `DEVVM_SHARE_WORKSPACE=1`
- **THEN** before anything is created it prints that the VM shares no folder with the host because it is an agent machine

### Requirement: devvm setup settles the default kind of VM with the user

`devvm setup` SHALL ask, after the pool directory and the public key, whether VMs on this workstation are agent machines by default, with "no" as the default answer, and SHALL write `DEVVM_AGENT_DEFAULT` with a comment line to `site.env`. When `site.env` exists, `setup` SHALL NOT ask whether to overwrite it: it SHALL offer its values as the defaults of its questions, keep every line it does not ask about, write once at the end, and say which lines changed.

#### Scenario: A first run (the principal, in the chat on 2026-12-02: "`devvm setup` would be a good place to settle the defaults with the user, no?")

- **WHEN** no `site.env` exists and the user answers the three questions, the third with "yes"
- **THEN** `site.env` holds `DEVVM_AGENT_DEFAULT=1` under a comment line that says what it does and names `--no-agent`; with "no" or an empty answer it holds `DEVVM_AGENT_DEFAULT=0`

#### Scenario: The bot's account is asked when agent machines are the default (decided by the directing session, 2026-12-03, after answer 78 P)

- **WHEN** the user answered "yes" to agent machines by default
- **THEN** `setup` asks for the login of the account the agent machines work as; with `egg-bot` it writes `DEVVM_AGENT_ACCOUNT=egg-bot` under a comment line, and with an empty answer it writes no such line; after a "no" the question is not asked and a line that is there is kept

#### Scenario: A second run keeps the lines it does not ask about (the directing session's proposal)

- **WHEN** `site.env` holds `DEVVM_ENROL_REMOTE=https://example.org/site.git` and `DEVVM_AGENT_DEFAULT=0`, and the user runs `devvm setup`, accepts the offered pool directory and key, and answers the third question with "yes"
- **THEN** the pool directory and the key were offered as they stood, `site.env` holds `DEVVM_AGENT_DEFAULT=1`, the `DEVVM_ENROL_REMOTE` line and every other line are as before, and `setup` names `DEVVM_AGENT_DEFAULT` as the one line it changed

#### Scenario: A second run that changes nothing (decided by the directing session, 2026-12-02, after the review's V10)

- **WHEN** `site.env` exists and the user accepts every offered value, with the answers on standard input and no terminal
- **THEN** `setup` asks no question about overwriting, the file is identical byte for byte, and `setup` says that nothing changed

#### Scenario: Agent forwarding is not asked (the directing session's proposal)

- **WHEN** `devvm setup` runs
- **THEN** it asks nothing about `DEVVM_SSH_FORWARD_AGENT` and writes no such line; a line that is there is kept

### Requirement: An agent machine shares nothing with the workstation

For an agent machine, `create` SHALL share no folder of the workstation, whatever `DEVVM_SHARE_WORKSPACE` says, and `devvm ssh` SHALL forward no SSH agent, whatever `DEVVM_SSH_FORWARD_AGENT` says. For an ordinary VM both stay as they are (answers 74 P and 76 P; E54; D 15, 26).

#### Scenario: Created with the default for sharing (answer 74 P; E54)

- **WHEN** `devvm -n w1 create --agent --from REMOTE` runs with `DEVVM_SHARE_WORKSPACE=1`, devvm's default, in a folder that holds a file `egg`
- **THEN** the machine has no shared workspace, no file `egg` and no mount of the workstation (`findmnt -t virtiofs` in the machine prints nothing)

#### Scenario: A bind mount of a workstation folder (assumed; E54)

- **WHEN** `DEVVM_MOUNTS` names a folder of the workstation and `devvm -n w1 create --agent --from REMOTE` runs
- **THEN** `create` stops before a VM is made and names the entry

#### Scenario: Agent forwarding (answer 76 P; change `d4-ssh-options`)

- **WHEN** `site.env` holds `DEVVM_SSH_FORWARD_AGENT=1` and `devvm ssh -A` runs on an agent machine
- **THEN** no connection is made, and the message says that an agent machine never gets a forwarded agent

### Requirement: No identity of the user in an agent machine

For an agent machine, `create` and `setup-dev` SHALL NOT copy the workstation's git name and e-mail into the machine (issue 7; D 15; D 37: 99).

#### Scenario: The git identity is empty before the enrolment (issue 7, acceptance)

- **WHEN** an agent machine was created and `setup-dev` has not run
- **THEN** `git config --global user.name` and `user.email` in the machine print nothing

### Requirement: A Claude token per machine, from a file named on the command

For an agent machine, `setup-dev` SHALL place a Claude token only when the command names one with `--claude-token-file FILE`, and SHALL hand it to the enrolment on standard input (row I4), never as an argument (answers 2 E and 31 E; E53 for this token).

#### Scenario: The shared token line is refused (answer 54 P; open item I1-d)

- **WHEN** `DEVVM_CLAUDE_TOKEN_FILE` is set, by `site.env`, a project or the environment, and `setup-dev` runs on an agent machine
- **THEN** it stops before anything is sent, says that one token for every machine is not placed in agent machines, and names `--claude-token-file`

#### Scenario: A token file others can read is refused (assumed)

- **WHEN** `FILE` is readable by group or others
- **THEN** `setup-dev` stops and says `chmod 600`

#### Scenario: No token is not an error (assumed)

- **WHEN** `setup-dev` runs without `--claude-token-file`
- **THEN** the enrolment is called without `--claude-token-stdin`, and devvm does not offer a login

### Requirement: setup-dev runs the site's enrolment instead of its own installs

For an agent machine, `setup-dev` SHALL carry out rows I1 to I6 of `enrolment-interface` and SHALL NOT run `guest/setup-dev.sh` (answer 1 P: "Yes!").

#### Scenario: No enrolment named

- **WHEN** `setup-dev` runs on an agent machine and one of `DEVVM_ENROL_REMOTE`, `DEVVM_ENROL_COMMIT`, `DEVVM_ENROL_SCRIPT` is missing (assumed)
- **THEN** `setup-dev` stops, names the missing setting, and installs nothing

#### Scenario: A commit that is not a full id (answer 29 R)

- **WHEN** `DEVVM_ENROL_COMMIT` is a branch, a tag or a short id
- **THEN** `setup-dev` stops before it fetches and says so

#### Scenario: An ordinary VM on a workstation that names an enrolment (answer 76 P)

- **WHEN** `site.env` holds the `DEVVM_ENROL_*` lines and `setup-dev` runs on a VM without the mark
- **THEN** `setup-dev` does what it does today and does not run the enrolment

### Requirement: devvm's hints do not name plain claude

For an agent machine, the lines devvm prints after `create` and `setup-dev` SHALL NOT tell the user to run `claude`, and SHALL NOT say "git identity from the host" (issue 7; row I5).

#### Scenario: After create (issue 7; `wt-09`, "For the project": "`devvm` says which of these it left out")

- **WHEN** `create` ends for an agent machine
- **THEN** its hints name `setup-dev` as the next step, say that no git identity and no Claude token were placed, and no line contains "then: claude"

### Requirement: A new host key at re-creation

For an agent machine, `destroy` SHALL remove the machine's SSH host key from the pool, so that a machine re-created under the same name gets a new one (issue 7; `part-2-check.md`, A12: with the key kept, a re-created machine cannot be told from the old one; N2 of devvm's requirements keeps the key for other machines).

#### Scenario: Destroy and create again (issue 7)

- **WHEN** an agent machine is destroyed and created again under the same name
- **THEN** the public host key differs from the earlier one, and `devvm ssh` verifies the new one
