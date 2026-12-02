## ADDED Requirements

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

- **WHEN** `DEVVM_AGENT_MACHINE=1` and one of `DEVVM_ENROL_REMOTE`, `DEVVM_ENROL_COMMIT`, `DEVVM_ENROL_SCRIPT` is missing (assumed)
- **THEN** `setup-dev` stops, names the missing setting, and installs nothing

#### Scenario: A remote that is not trusted, or a commit that is not a full id (D 27, 31, 34; answer 29 R)

- **WHEN** `DEVVM_ENROL_REMOTE` is not on the site's list of trusted remotes, or `DEVVM_ENROL_COMMIT` is a branch, a tag or a short id
- **THEN** `setup-dev` stops before it fetches and says which

#### Scenario: A project cannot name the enrolment (assumed; D 27, 31, 34)

- **WHEN** a project's `.devvm/config.env` sets any `DEVVM_ENROL_*` or `DEVVM_AGENT_MACHINE`
- **THEN** the site's values hold, and devvm says that the project's line was ignored

#### Scenario: A shared checkout (E54)

- **WHEN** the agent machine shares the workstation's checkout
- **THEN** `setup-dev` stops before the token is read and says how to create a machine that shares nothing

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
