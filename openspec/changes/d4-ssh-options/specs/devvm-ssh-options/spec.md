## ADDED Requirements

### Requirement: devvm's connections verify the VM's host key
Every SSH connection devvm makes SHALL use the VM's own known-hosts file in the pool, the VM's name as host key alias, and strict host key checking. This is the behaviour at `2649ab5` (`~/devvm/design/requirements.md`, N2), stated here because no spec existed.

#### Scenario: The three options stay (assumed)
- **WHEN** devvm connects to a VM for any command
- **THEN** the options `UserKnownHostsFile`, `HostKeyAlias` and `StrictHostKeyChecking=yes` are given as at `2649ab5`

### Requirement: devvm's connections forward nothing by themselves
Every SSH connection devvm makes, for `ssh`, `wait`, `start`, `reset`, `test`, `setup-dev`, `push` and `fetch` alike, SHALL give `ForwardAgent=no`, `ForwardX11=no` and `PermitLocalCommand=no` as its first options, so that they hold against the user's SSH configuration.

#### Scenario: Agent forwarding in the user's configuration (assumed; acceptance of uellue-bot/devvm#4)
- **WHEN** the user's SSH configuration has `ForwardAgent yes` for all hosts and an agent runs, and `devvm ssh 'echo ${SSH_AUTH_SOCK:-none}'` runs
- **THEN** the output is `none`

#### Scenario: push and fetch (assumed; uellue-bot/devvm#4)
- **WHEN** `devvm push` or `devvm fetch` runs with the same configuration
- **THEN** the `ssh` command git is given carries the three options first

#### Scenario: A local command in the user's configuration (assumed)
- **WHEN** the configuration has `PermitLocalCommand yes` and a `LocalCommand` for all hosts
- **THEN** no local command runs on a connection of devvm

### Requirement: devvm ssh refuses arguments that switch forwarding on
Before `devvm ssh` connects with arguments of the user, it SHALL ask `ssh` for the configuration that those arguments give, and SHALL refuse to connect unless agent forwarding, X11 forwarding and local commands are off. The message SHALL name what was refused and, for the agent, `--forward-agent`.

#### Scenario: `-A` (assumed; uellue-bot/devvm#4, "`devvm ssh -A` works today")
- **WHEN** `devvm ssh -A` runs
- **THEN** no connection is made, the exit status is not 0, and the message names `devvm ssh --forward-agent`

#### Scenario: `-A` inside a group of flags (assumed)
- **WHEN** `devvm ssh -tA true` or `devvm ssh -X` or `devvm ssh -Y` runs
- **THEN** no connection is made

#### Scenario: Other options still pass (assumed; devvm's README, "`devvm ssh -L ...`")
- **WHEN** `devvm ssh -L 8080:localhost:8080` runs
- **THEN** the connection is made with the port forwarding

### Requirement: forwarding the agent is a named decision
`devvm ssh --forward-agent [ARGS]` SHALL print a warning that every process of the VM user can use the agent while the session is open, and connect with agent forwarding on. The flag SHALL exist for `ssh` only. With `DEVVM_SSH_FORWARD_AGENT=0` in `site.env`, the flag SHALL be refused with a message that names `site.env`; the setting SHALL be taken from `site.env` only.

#### Scenario: The flag (assumed; answers file, 7 E)
- **WHEN** `devvm ssh --forward-agent` runs on a site that does not refuse it
- **THEN** the warning is printed on standard error and the VM's session has an agent socket

#### Scenario: A site that refuses it (assumed; answers file, 7 E)
- **WHEN** `site.env` has `DEVVM_SSH_FORWARD_AGENT=0` and `devvm ssh --forward-agent` runs, also with `DEVVM_SSH_FORWARD_AGENT=1` in the environment or in the project's `config.env`
- **THEN** no connection is made, and the message names `site.env`
