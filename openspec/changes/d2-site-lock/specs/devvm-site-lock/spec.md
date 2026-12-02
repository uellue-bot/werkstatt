## ADDED Requirements

### Requirement: create says what it shares before it creates
After the line with the VM's size and before anything is created, `create` SHALL print one line per shared folder with its host path, its path in the VM and "read-only" or "writable", or one line that nothing is shared. At `2649ab5` the folders are printed after the VM exists, and only read-only ones are marked.

#### Scenario: A shared checkout and a read-only mount (assumed; uellue-bot/devvm#2, third proposal)
- **WHEN** `create` runs with the default `DEVVM_SHARE_WORKSPACE=1` and one mount with the word `readonly`
- **THEN** before the base image is fetched or a disk is made, it prints the checkout as "writable" and the mount as "read-only"

#### Scenario: Nothing shared (assumed; uellue-bot/devvm#2)
- **WHEN** `create` runs for a VM that shares no checkout and has no bind mount
- **THEN** it prints that the VM shares no folder with the host
