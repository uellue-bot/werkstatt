## ADDED Requirements

### Requirement: Stage 1, Werkstatt's licence

Werkstatt's repository SHALL carry an MIT `LICENSE` crediting "Dieter Weber (Forschungszentrum Jülich)" (the principal, 2026-12-07), with the copyright line and permission notice of `uellue-bot/energymanager` at `342500e` under a heading naming `enrolment/reading-helper/werkstatt-reading-guard` and `enrolment/reading-helper/werkstatt-read` (proposal).

#### Scenario: The notice of the taken code stays with the tree (assumed)

- **WHEN** an agent machine is enrolled at `v0.0.1` or later
- **THEN** the unpacked tree in the machine holds `LICENSE` with the energymanager notice, and both files' headers name `LICENSE`

### Requirement: Stage 1, release v0.0.1 by tag, with `stable` at the same commit

Release v0.0.1 SHALL be an annotated tag `v0.0.1` and a GitHub release in `uellue/werkstatt` and `modama-rdm/devvm`, made by the principal (the principal, 2026-12-07: "release v0.0.1 on GitHub first, without the conda-forge part"), and the branch `stable` of each repository SHALL point at the same commit (proposal).

#### Scenario: A plain update reaches v0.0.1 (assumed)

- **WHEN** the principal has tagged `v0.0.1` and moved `stable` to its commit, and a workstation installed as the README's "First install, once, by hand" runs `werkstatt-update`
- **THEN** both clones are at the commit of `v0.0.1`, and `werkstatt-update --status` says `release` for each

### Requirement: Stage 2, two conda-forge packages for Linux

devvm and Werkstatt SHALL each be a conda-forge package of version 0.1.0 or later, built from the GitHub archive of the tag `vX.Y.Z` with its `sha256` (the principal, 2026-12-07, issue 41; R). `werkstatt` SHALL depend on `devvm`; both SHALL declare `gh`, `git`, `curl` and `python` as run dependencies and SHALL NOT declare the virtualisation stack or `ssh` (the principal, 2026-12-07). Each SHALL be `noarch: generic` with the run dependency `__linux` (proposal).

#### Scenario: An install on Linux without libvirt (assumed)

- **WHEN** `conda create -n werkstatt -c conda-forge werkstatt` runs on a Linux machine without libvirt
- **THEN** it installs `werkstatt`, `devvm`, `gh`, `git`, `curl` and `python` into the environment, and `werkstatt --version` and `devvm --version` work; the missing virtualisation stack is reported when a command needs it (#38)

#### Scenario: Not on another system (assumed)

- **WHEN** the same command runs on macOS
- **THEN** conda finds no installable `werkstatt`

#### Scenario: A wrong source hash fails the build (the guard's harmless input)

- **WHEN** the recipe is built locally with one digit of its `sha256` changed
- **THEN** the build stops before a package is made and names the actual hash

### Requirement: Installed files and how the commands find them

A package SHALL install the files that run on the workstation under `$PREFIX/share/<name>/`, with each command a link in `$PREFIX/bin` (proposal). devvm SHALL find `defaults.env`, `cloud-init/` and `guest/` through that link as it does from a clone (devvm's README). Werkstatt's `enrolment/` SHALL NOT be installed: machines take it from a repository at a commit (the principal's lean, 2026-12-07).

#### Scenario: devvm from the package (assumed)

- **WHEN** `devvm -n test create` runs from an activated environment
- **THEN** it renders `$PREFIX/share/devvm/cloud-init/user-data.tmpl`, as from a clone

### Requirement: `--version` from the package's version

`werkstatt --version` and `devvm --version` SHALL print the name and version that the package's build wrote to `$PREFIX/share/<name>/VERSION`, without network access (#34, devvm#16; the form proposal). From a checkout without that file, they SHALL print `git describe --tags --always --dirty` of the checkout and say that it runs from a checkout.

#### Scenario: Installed and from a checkout (assumed)

- **WHEN** `werkstatt --version` runs from a package of 0.1.0, then from a checkout three commits after `v0.1.0`
- **THEN** it prints `werkstatt 0.1.0`, then `werkstatt v0.1.0-3-g<id> (from a checkout at <path>)`

### Requirement: The enrolment's default follows the installed version

The default Werkstatt version that `create` enrols SHALL be `https://github.com/uellue/werkstatt@vX.Y.Z` for the installed version X.Y.Z, resolved with `git ls-remote` and shown as its full commit id (the default: the principal's lean, 2026-12-07; the form proposal). `init` SHALL offer "the installed version" as the default and then write no `WERKSTATT_ENROL_SOURCE`.

#### Scenario: After an update, a new machine gets the new version (assumed)

- **WHEN** `site.env` holds no `WERKSTATT_ENROL_SOURCE`, `conda update` moved Werkstatt from 0.1.0 to 0.2.0, and `werkstatt create` runs
- **THEN** the row `werkstatt` shows `https://github.com/uellue/werkstatt@v0.2.0` and the full commit id of that tag

### Requirement: A machine can be enrolled from a fork

A value of `WERKSTATT_ENROL_SOURCE` typed at `init`, or `--werkstatt` at `create`, SHALL take the place of the default, so that a user can enrol their own Werkstatt version (the principal's lean, 2026-12-07).

#### Scenario: A fork (assumed)

- **WHEN** `werkstatt create --werkstatt https://github.com/me/werkstatt@my-branch` runs from a package of 0.2.0
- **THEN** the machine is enrolled at the tip of `my-branch` of the fork, and the host's version is not used

### Requirement: Host and machine at different versions are said, not refused

When the commit a machine is enrolled at is not the commit of the host's version, `create` and `add` SHALL print both, the host's version and the machine's enrolment commit, and go on; `add` SHALL enrol again at the commit devvm stored for the machine (proposal; `add` as today).

#### Scenario: `add` against an older enrolment (assumed)

- **WHEN** a machine was enrolled at `v0.1.0`, the host runs 0.2.0, and `werkstatt add -n agent-1 --add-repo https://github.com/me/lib` runs
- **THEN** one line names the host's 0.2.0 and the machine's commit of `v0.1.0`, the enrolment runs again at that commit, and `werkstatt-done` in the machine reports with its own version

### Requirement: From stage 2, no update command of Werkstatt's own

From v0.1.0 on, Werkstatt SHALL ship no `werkstatt-update`, and the README SHALL describe install, update and pinning by conda instead of the branch `stable` and the first install by hand (proposal). `devvm update` from a package SHALL say `installed by conda: conda update devvm` and change nothing (proposal).

#### Scenario: Pinning (assumed)

- **WHEN** a user installs `werkstatt=0.1.0` and later runs `conda update -n werkstatt werkstatt`
- **THEN** the README has told them how the pin is changed, and `werkstatt --version` shows the version they chose

### Requirement: What a user can check

Werkstatt's README SHALL say who can change what a user installs (the upstream repositories' writers, the feedstock maintainers, conda-forge's core team) and give commands that compare the installed files with the tag of the installed version in the upstream repository (proposal; `design/requirements.md`, the principal 2026-11-27 on checks by the installing tool).

#### Scenario: A changed installed file shows (assumed)

- **WHEN** one byte of `$CONDA_PREFIX/share/werkstatt/bin/werkstatt` differs from the tag's file, and the user runs the README's comparison
- **THEN** the comparison names that file and ends non-zero
