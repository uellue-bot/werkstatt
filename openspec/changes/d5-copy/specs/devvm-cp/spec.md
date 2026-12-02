## ADDED Requirements

### Requirement: cp copies one file or folder between the workstation and a VM
`devvm cp SRC DEST` SHALL take exactly one source and one destination, of which exactly one names a VM as `VM:PATH`. `:PATH` SHALL mean the VM the command acts on (`-n`, or the checkout's). A local path with a colon SHALL be written as an absolute path or with a leading `./`. A relative PATH in the VM SHALL be relative to the VM user's home folder. Folders SHALL be copied with everything in them; modes SHALL be kept; a link SHALL be copied as a link.

#### Scenario: A file out and in (assumed; acceptance of uellue-bot/devvm#5)
- **WHEN** `devvm cp VM:report.md ./report.md` runs and then `devvm cp ./report.md VM:back.md`
- **THEN** `back.md` in the VM user's home folder has the content and mode of `report.md`

#### Scenario: A folder with a link, an executable and an empty folder (assumed; the trial in the comment on uellue-bot/devvm#5)
- **WHEN** a folder with a file whose name has a space, an executable, a symbolic link and an empty folder is copied into a VM and back out to a new name
- **THEN** content, modes, the link and the empty folder are the same as before

#### Scenario: Both local, or both in a VM (assumed)
- **WHEN** neither or both of SRC and DEST name a VM, or more than two paths are given
- **THEN** `cp` fails with a line of usage and copies nothing

### Requirement: the destination follows docker's rules
For a source file: if DEST does not exist, the file SHALL be written as DEST, and DEST ending in `/` SHALL be an error; if DEST is a file it SHALL be replaced; if DEST is a folder the file SHALL be written into it under its own name. For a source folder: if DEST does not exist it SHALL be created with the folder's contents; if DEST is a file it SHALL be an error; if DEST is a folder, the source folder SHALL be copied into it under its own name, or, when SRC ends in `/.`, its contents SHALL be copied into DEST. A missing parent folder of DEST SHALL be an error; `cp` SHALL NOT create it.

#### Scenario: A file into an existing folder (assumed; docker's documentation)
- **WHEN** `devvm cp ./a.txt VM:docs` runs and `docs` is a folder in the VM
- **THEN** the file is `docs/a.txt`

#### Scenario: A folder's contents (assumed; docker's documentation)
- **WHEN** `devvm cp ./site/. VM:www` runs and `www` is a folder in the VM
- **THEN** the files of `site` lie directly in `www`

#### Scenario: A missing parent (assumed; docker's documentation)
- **WHEN** DEST is `VM:no/such/folder/file`
- **THEN** `cp` fails, names the missing folder and creates nothing

### Requirement: a copy out of a VM cannot write outside its destination
What comes out of a VM SHALL be unpacked by a process of the invoking user, never root, into a new empty folder beside the destination, and moved into place only if it holds exactly the one entry that was asked for. A folder copied out SHALL NOT be merged into an existing folder: where docker's rules would write into an existing folder of the same name, or copy `SRC/.` into a folder that is not empty, `cp` SHALL refuse and name the folder. A file copied out SHALL replace an existing file or link of its name, and SHALL NOT be written through a link.

#### Scenario: The second copy into the same place (assumed; the look at where copies land)
- **WHEN** `devvm cp VM:out ./x` has left `./x/d` as a link to `../outside-marker`, and the VM's `out` now holds `d/f`, and `devvm cp VM:out/. ./x` runs
- **THEN** `cp` refuses, and no `f` exists in `./outside-marker`

#### Scenario: An archive that holds something else (assumed)
- **WHEN** the VM answers a request for `report.md` with an archive that holds another name, or more than one entry at the top
- **THEN** `cp` fails and nothing is moved into the destination

#### Scenario: A file over a link (assumed)
- **WHEN** `./report.md` on the workstation is a link to another file and `devvm cp VM:report.md ./report.md` runs
- **THEN** `./report.md` is the copied file and the other file is unchanged

### Requirement: cp uses devvm's verified connection and needs a running VM
`cp` SHALL connect as every other command of devvm does (the VM's host key from the pool, and the options of the change d4-ssh-options once that is built), SHALL exit with a status other than 0 when either side fails, and SHALL refuse a VM that is shut off, saved or paused with the message `ssh` gives for it.

#### Scenario: The VM is off (assumed; acceptance of uellue-bot/devvm#5)
- **WHEN** `devvm cp ./a VM:a` runs and the VM is shut off
- **THEN** `cp` fails with devvm's message for a VM that is shut off, and no plain `ssh` error

#### Scenario: The source is missing in the VM (assumed)
- **WHEN** `devvm cp VM:nothing-here ./x` runs
- **THEN** the exit status is not 0 and `./x` does not exist
