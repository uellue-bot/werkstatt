## ADDED Requirements

### Requirement: devvm reads a project's definition from the current checkout
Without `--from` and on a site without trusted remotes, devvm SHALL act on the git repository of the current folder and source its `.devvm/config.env` and `.devvm/commands.sh` before it runs a command. This is the behaviour at `2649ab5` (`~/devvm/design/spec.md`, "Components"), stated here because no spec existed.

#### Scenario: A site without trusted remotes (assumed)
- **WHEN** `site.env` does not set `DEVVM_TRUSTED_REMOTES`
- **THEN** every command behaves as at `2649ab5`

### Requirement: the definition of a VM comes from a trusted remote
`devvm -n VM create --from REMOTE [--commit REV]` SHALL compare REMOTE with the entries of `DEVVM_TRUSTED_REMOTES` (a trailing `/` or `.git` ignored) before any git command is given it, and refuse a remote that is not listed. `DEVVM_TRUSTED_REMOTES` SHALL be taken from `site.env` only. REV SHALL be a commit that the remote's default branch contains, by default its head; devvm SHALL print the commit id it uses.

#### Scenario: A remote that is not listed (assumed; walk-through wt-10, examples at its end)
- **WHEN** `create --from` names a remote that `DEVVM_TRUSTED_REMOTES` does not list
- **THEN** `create` fails before it contacts the remote, and names `site.env` and the line to add

#### Scenario: A commit that is not on the main branch (assumed; uellue-bot/devvm#3)
- **WHEN** `--commit` names a commit that the default branch of the trusted remote does not contain
- **THEN** `create` fails, creates nothing and stores no definition

#### Scenario: No commit given (assumed; wt-10, finding W10-10)
- **WHEN** `create --from REMOTE` runs without `--commit`
- **THEN** the head of the remote's default branch is used and its id is printed

#### Scenario: The list set elsewhere (assumed)
- **WHEN** the environment or a `config.env` sets `DEVVM_TRUSTED_REMOTES`
- **THEN** only the entries of `site.env` count

### Requirement: a VM keeps its definition for life
`create --from` SHALL store the `.devvm/` folder of the commit, with the remote and the commit id, in the pool under the VM's name. Every later command that addresses this VM SHALL read `config.env` and `commands.sh` from that copy and from nowhere else, also when it runs inside a checkout. `destroy` SHALL remove the copy. `status` SHALL show the remote and the commit.

#### Scenario: A later command inside another checkout (assumed; acceptance of uellue-bot/devvm#3)
- **WHEN** `devvm -n VM status` runs in a checkout whose `.devvm/commands.sh` prints a marker, and VM was made with `--from`
- **THEN** the marker is not printed, and `status` shows the trusted remote and the commit

#### Scenario: A project without `.devvm/` (assumed; wt-10, finding W10-9)
- **WHEN** the commit has no `.devvm/` folder
- **THEN** the VM is made with the defaults and the site's settings

### Requirement: the work repository is cloned inside the VM only
`--work REMOTE` and `--branch BRANCH` SHALL name what the VM clones into `~/<repository name>` after its provisioning and before the snapshot `clean`; without `--work`, the trusted remote is cloned. devvm SHALL NOT give the work remote or branch to a git command on the workstation, and SHALL NOT read any file of it there. A VM made with `--from` shares no checkout.

#### Scenario: A hostile work branch (assumed; acceptance of uellue-bot/devvm#3)
- **WHEN** the work remote's branch has a `.devvm/commands.sh` and a `.devvm/config.env` that print `d3-marker`, and the VM is created, addressed by `status`, `ssh true` and `destroy`
- **THEN** `d3-marker` appears in no output on the workstation

#### Scenario: The checkout in the VM (assumed; `design/plan.md`, section 4)
- **WHEN** `create --from R --work F --branch B` ends
- **THEN** `~/<repository name>` in the VM is a clone of F on branch B, and the snapshot `clean` holds it

#### Scenario: The clone fails (assumed)
- **WHEN** the VM cannot clone the work remote
- **THEN** `create` exits with a status other than 0 after the snapshot, says that the VM is ready without a checkout, and prints the clone command to run in the VM

### Requirement: a site with trusted remotes reads no definition from the current folder
When `DEVVM_TRUSTED_REMOTES` is not empty, devvm SHALL NOT source `.devvm/` of the current folder, and `create` without `--from` SHALL be refused, unless the command carries `--unlock DEVVM_TRUSTED_REMOTES`.

#### Scenario: A checkout with a hostile definition (assumed; answers file, 5 E)
- **WHEN** `devvm ls` runs on such a site in a checkout whose `.devvm/commands.sh` prints a marker
- **THEN** the marker is not printed

#### Scenario: The deliberate step (assumed; D 8)
- **WHEN** `devvm --unlock DEVVM_TRUSTED_REMOTES create` runs in a checkout
- **THEN** the VM is made from the checkout as at `2649ab5`, and one line says that the lock was lifted

### Requirement: push, fetch and test on a VM made from a remote
For a VM made with `--from`, `push` and `fetch` SHALL refuse and say that the VM clones and pushes by itself. `test` SHALL run the test command in the VM's checkout with `--no-reset`, and without it SHALL refuse and say why.

#### Scenario: test with a reset (assumed)
- **WHEN** `devvm -n VM test` runs on such a VM
- **THEN** it refuses before any reset, and names `--no-reset`
