## ADDED Requirements

### Requirement: settings are layered, with the site's limits as the exception
devvm SHALL read its settings in the order `defaults.env`, `site.env`, the project's `config.env`, the environment, later ones winning, and SHALL keep `DEVVM_MAX_VCPUS`, `DEVVM_MAX_RAM_MB` and `DEVVM_MAX_DISK_GB` as `site.env` or the environment set them, whatever the project's file says. This is the behaviour at `2649ab5` (`~/devvm/design/requirements.md`, F10), stated here because no spec existed.

#### Scenario: A site that locks nothing (assumed)
- **WHEN** `site.env` does not set `DEVVM_SITE_LOCKED`
- **THEN** every setting resolves as at `2649ab5`, the size limits included

### Requirement: a site can keep settings for itself
`DEVVM_SITE_LOCKED` in `site.env` SHALL be a list of setting names separated by whitespace. For each listed name, the value after `site.env` was read (the site's, or the default) SHALL hold, whatever the project's `config.env` and the environment set. `DEVVM_SITE_LOCKED` itself SHALL be taken from `site.env` only. A listed name that does not begin with `DEVVM_` SHALL be an error that names `site.env`.

#### Scenario: A project asks for a shared checkout (assumed; acceptance of uellue-bot/devvm#2)
- **WHEN** `site.env` has `DEVVM_SHARE_WORKSPACE=0` and lists it in `DEVVM_SITE_LOCKED`, and the project's `config.env` has `DEVVM_SHARE_WORKSPACE=1`
- **THEN** `create` shares no checkout

#### Scenario: The environment asks for a shared checkout (assumed; answers file, 4 E)
- **WHEN** the same site runs `DEVVM_SHARE_WORKSPACE=1 devvm create`
- **THEN** `create` shares no checkout

#### Scenario: A size limit that the site lists (assumed)
- **WHEN** `site.env` has `DEVVM_MAX_RAM_MB=8192` and lists it, and the environment has `DEVVM_MAX_RAM_MB=65536`
- **THEN** the limit is 8192

### Requirement: create says which value it did not apply
When the project's file or the environment set a locked setting to another value than the site's, `create` SHALL print, before it creates anything, the name, the value that is not applied, where it was set, the file that locks it, and the command that lifts the lock once.

#### Scenario: The message (assumed; acceptance of uellue-bot/devvm#2, "`create` says why")
- **WHEN** `create` runs in the project of the first scenario above
- **THEN** its output names `DEVVM_SHARE_WORKSPACE=1`, the project's `config.env`, `site.env`, and `devvm --unlock DEVVM_SHARE_WORKSPACE create`

### Requirement: one flag lifts a lock for one command
The global option `--unlock NAME`, given before the command and repeatable, SHALL make devvm resolve NAME for this one run as if it were not listed, and print one line that says so. No setting in a file or in the environment SHALL lift a lock.

#### Scenario: The way out (assumed; answers file, 4 E)
- **WHEN** `DEVVM_SHARE_WORKSPACE=1 devvm --unlock DEVVM_SHARE_WORKSPACE create` runs on the locked site
- **THEN** the checkout is shared, and the output says that the site's lock on `DEVVM_SHARE_WORKSPACE` was lifted for this command

#### Scenario: A variable is no way out (assumed; D 8)
- **WHEN** the environment or `config.env` sets `DEVVM_SITE_LOCKED` to an empty value
- **THEN** the site's list holds

### Requirement: host folders can be read-only unless stated
With `DEVVM_MOUNTS_READONLY=1`, a `type=bind` mount of `DEVVM_MOUNTS` SHALL be read-only unless its string has the word `readwrite`. With the default 0, a mount is writable unless it says `readonly`, as at `2649ab5`, and `readwrite` is accepted. A mount with both words SHALL be an error. When `DEVVM_MOUNTS_READONLY=1` is locked, `readwrite` SHALL NOT make a mount writable, and `create` SHALL say so as in the requirement above. The setting does not concern the shared checkout or volumes.

#### Scenario: Read-only by default (assumed; uellue-bot/devvm#2)
- **WHEN** `DEVVM_MOUNTS_READONLY=1` and a mount names a host folder without `readwrite`
- **THEN** the folder is shared read-only, and a write to it by root in the VM fails

#### Scenario: Stated writable (assumed)
- **WHEN** `DEVVM_MOUNTS_READONLY=1` is set and not locked, and a mount says `readwrite`
- **THEN** the folder is shared writable

#### Scenario: A project's writable mount on a locked site (assumed; acceptance of uellue-bot/devvm#2)
- **WHEN** the site locks `DEVVM_MOUNTS_READONLY=1` and the project's mount says `readwrite`
- **THEN** the folder is shared read-only and `create` names the mount and `--unlock DEVVM_MOUNTS_READONLY`

### Requirement: create says what it shares before it creates
After the line with the VM's size and before anything is created, `create` SHALL print one line per shared folder with its host path, its path in the VM and "read-only" or "writable", or one line that nothing is shared.

#### Scenario: Nothing shared (assumed)
- **WHEN** `create` runs with `DEVVM_SHARE_WORKSPACE=0` and no bind mount
- **THEN** it prints that the VM shares no folder with the host
