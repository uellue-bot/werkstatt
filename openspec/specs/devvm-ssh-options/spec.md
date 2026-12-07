# devvm-ssh-options Specification

## Purpose

Every SSH connection of devvm switches off agent forwarding, X11 and local commands, against `~/.ssh/config` too. `devvm ssh -A` is refused by default, and the refusal names the one line in `site.env` that allows it; into an agent machine it is always refused. It is for devvm users, so that no process in a VM can use their SSH agent unnoticed.

Specified in the change d4-ssh-options, archived 2026-12-07.

## Requirements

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
Before `devvm ssh` connects with arguments of the user, it SHALL ask `ssh` for the configuration that those arguments give, and SHALL refuse to connect unless X11 forwarding and local commands are off, and agent forwarding is off or allowed by the next requirement. The message SHALL name what was refused.

#### Scenario: `-X` and `-Y` (assumed; uellue-bot/devvm#4)
- **WHEN** `devvm ssh -X` or `devvm ssh -Y` runs
- **THEN** no connection is made and the exit status is not 0

#### Scenario: `-A` inside a group of flags (assumed; tried with `ssh -G`)
- **WHEN** `devvm ssh -tA true` runs on a workstation that does not allow agent forwarding
- **THEN** no connection is made

#### Scenario: Other options still pass (assumed; devvm's README, "`devvm ssh -L ...`")
- **WHEN** `devvm ssh -L 8080:localhost:8080` runs
- **THEN** the connection is made with the port forwarding

### Requirement: devvm ssh -A is refused unless the workstation allows it
`devvm ssh -A` SHALL be refused by default, with a message that names the line `DEVVM_SSH_FORWARD_AGENT=1` and the `site.env` file it belongs in, and says in one sentence why forwarding an agent into a VM is seldom a good idea. The setting SHALL be taken from `site.env` only. There SHALL be no other option of devvm that forwards an agent.

#### Scenario: Refused by default (assumed; answers file, 49a P)
- **WHEN** `devvm ssh -A` runs and `site.env` does not set `DEVVM_SSH_FORWARD_AGENT`
- **THEN** no connection is made, the exit status is not 0, and the message names `DEVVM_SSH_FORWARD_AGENT=1`, the path of `site.env`, and that every process in the VM can use the keys while the session is open

#### Scenario: A variable or a project is no way in (assumed; D 8)
- **WHEN** `DEVVM_SSH_FORWARD_AGENT=1` is set in the environment or in the project's `config.env` and not in `site.env`, and `devvm ssh -A` runs
- **THEN** no connection is made

### Requirement: an allowed -A forwards with a warning
With `DEVVM_SSH_FORWARD_AGENT=1` in `site.env`, `devvm ssh -A [ARGS]` SHALL print one line of warning on standard error and connect with agent forwarding on. A `devvm ssh` without `-A`, and every other command of devvm, SHALL NOT forward an agent on such a workstation either.

#### Scenario: Allowed (assumed; answers file, 49 P and 49a P)
- **WHEN** `site.env` has `DEVVM_SSH_FORWARD_AGENT=1`, an agent runs, and `devvm ssh -A 'test -n "$SSH_AUTH_SOCK"'` runs
- **THEN** the warning is printed and the command succeeds

#### Scenario: Plain ssh on a workstation that allows -A (assumed; answers file, 49 P)
- **WHEN** the same workstation has `ForwardAgent yes` for all hosts in the user's SSH configuration and `devvm ssh 'echo ${SSH_AUTH_SOCK:-none}'` runs
- **THEN** the output is `none`

### Requirement: no agent is forwarded into an agent machine
For a VM that carries the mark of an agent machine (as the change `d7-devvm-agent-machine` defines and stores it), `devvm ssh -A` SHALL be refused whatever `DEVVM_SSH_FORWARD_AGENT` says, with a message that says the VM is an agent machine and that no setting allows it.

#### Scenario: `-A` into an agent machine on a workstation that allows `-A` (assumed; answers file, 76 P, as put by the build session: the mark implies no forwarded SSH agent)
- **WHEN** `site.env` has `DEVVM_SSH_FORWARD_AGENT=1` and `devvm -n VM ssh -A` runs for a VM made with `create --agent`
- **THEN** no connection is made, the exit status is not 0, and the message names the VM as an agent machine

#### Scenario: `-A` into an ordinary VM on the same workstation (assumed)
- **WHEN** the same command runs for a VM made with `--no-agent`
- **THEN** it forwards, with the warning
