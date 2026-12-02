## ADDED Requirements

### Requirement: A VM is marked as an agent machine when it is created

`devvm create --agent NAME` SHALL make an agent machine and `devvm create --no-agent NAME` an ordinary VM. `create` SHALL store the mark in the VM's libvirt metadata under devvm's namespace, and every later command SHALL read it from there and take no option or setting in its place. The line `DEVVM_AGENT_DEFAULT=1`, read from `site.env` only, SHALL make `--agent` the default of `create` on that workstation; without it the default is an ordinary VM (answer 76 P: "sounds good!").

#### Scenario: The mark lasts for the VM's life (answer 76 P)

- **WHEN** a VM was created with `--agent`, and later `site.env`, the project's `config.env` or the environment change
- **THEN** `ssh`, `cp`, `setup-dev` and `destroy` treat it as an agent machine; no command changes the mark, and it goes when `destroy` removes the VM

#### Scenario: The default of a workstation (answer 76 P)

- **WHEN** `site.env` holds `DEVVM_AGENT_DEFAULT=1`
- **THEN** `devvm create NAME` makes an agent machine and `devvm create --no-agent NAME` an ordinary VM; without the line, `devvm create NAME` makes an ordinary VM as today

#### Scenario: Both options, or the default from elsewhere (assumed)

- **WHEN** `create` is given `--agent` and `--no-agent`, or `DEVVM_AGENT_DEFAULT` is set by a project's `config.env` or the environment
- **THEN** in the first case `create` stops and makes nothing; in the second the line is ignored and devvm says so

#### Scenario: A VM made before the mark existed (assumed)

- **WHEN** a VM has no mark in its metadata
- **THEN** it is an ordinary VM

### Requirement: devvm setup settles the default kind of VM with the user

`devvm setup` SHALL ask, after the pool directory and the public key, whether VMs on this workstation are agent machines by default, with "no" as the default answer, and SHALL write `DEVVM_AGENT_DEFAULT` with a comment line to `site.env`. When `site.env` exists, `setup` SHALL offer its values as the defaults of its questions and SHALL keep every line it does not ask about.

#### Scenario: A first run (the principal, in the chat on 2026-12-02: "`devvm setup` would be a good place to settle the defaults with the user, no?")

- **WHEN** no `site.env` exists and the user answers the three questions, the third with "yes"
- **THEN** `site.env` holds `DEVVM_AGENT_DEFAULT=1` under a comment line that says what it does and names `--no-agent`; with "no" or an empty answer it holds `DEVVM_AGENT_DEFAULT=0`

#### Scenario: A second run keeps the lines it does not ask about (the directing session's proposal)

- **WHEN** `site.env` holds `DEVVM_ENROL_REMOTE=https://example.org/site.git` and `DEVVM_AGENT_DEFAULT=0`, and the user runs `devvm setup`, accepts the offered pool directory and key, and answers the third question with "yes"
- **THEN** the pool directory and the key were offered as they stood, `site.env` holds `DEVVM_AGENT_DEFAULT=1`, and the `DEVVM_ENROL_REMOTE` line and every other line are as before

#### Scenario: Agent forwarding is not asked (the directing session's proposal)

- **WHEN** `devvm setup` runs
- **THEN** it asks nothing about `DEVVM_SSH_FORWARD_AGENT` and writes no such line; a line that is there is kept

### Requirement: An agent machine shares nothing with the workstation

For an agent machine, `create` SHALL share no folder of the workstation, whatever `DEVVM_SHARE_WORKSPACE` says, and `devvm ssh` SHALL forward no SSH agent, whatever `DEVVM_SSH_FORWARD_AGENT` says. For an ordinary VM both stay as they are (answers 74 P and 76 P; E54; D 15, 26).

#### Scenario: Created with the default for sharing (answer 74 P; E54)

- **WHEN** `devvm create --agent NAME` runs with `DEVVM_SHARE_WORKSPACE=1`, devvm's default
- **THEN** the machine has no shared workspace and gets its commits by push, and `create` says so in one line

#### Scenario: A bind mount of a workstation folder (assumed; E54)

- **WHEN** `DEVVM_MOUNTS` names a folder of the workstation and `devvm create --agent NAME` runs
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

#### Scenario: A remote that is not trusted, or a commit that is not a full id (D 27, 31, 34; answer 29 R)

- **WHEN** `DEVVM_ENROL_REMOTE` is not a remote the workstation trusts (piece d3), or `DEVVM_ENROL_COMMIT` is a branch, a tag or a short id
- **THEN** `setup-dev` stops before it fetches and says which

#### Scenario: A project cannot name the enrolment (assumed; D 27, 31, 34)

- **WHEN** a project's `.devvm/config.env` sets any `DEVVM_ENROL_*`
- **THEN** the site's values hold, and devvm says that the project's line was ignored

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
