# devvm-cp Specification

## Purpose

`devvm cp VM:SRC DEST` copies a file or folder out of a VM, `devvm cp SRC VM:DEST` into it, with the rules of `docker cp` (an existing destination, `SRC/.` for a folder's contents, links kept as links), over the VM's verified host key. It is for devvm users whose VMs share no folder with the workstation.

Specified in the change d5-copy, archived 2026-12-07.

## Requirements

### Requirement: cp copies one file or folder between the workstation and a VM
`devvm cp SRC DEST` SHALL take exactly one source and one destination, of which exactly one names a VM as `VM:PATH`; `:PATH` SHALL mean the VM the command acts on. A local path with a colon SHALL be written as an absolute path or with a leading `./`. A relative PATH in the VM SHALL be relative to the VM user's home folder. Folders SHALL be copied with everything in them, modes kept, and a link copied as a link.

#### Scenario: A file out and in (assumed; acceptance of uellue-bot/devvm#5)
- **WHEN** `devvm cp VM:report.md ./report.md` runs and then `devvm cp ./report.md VM:back.md`
- **THEN** `back.md` in the VM user's home folder has the content and mode of `report.md`

#### Scenario: A folder with a link, an executable and an empty folder (assumed; the trial in the comment on uellue-bot/devvm#5)
- **WHEN** a folder with a file whose name has a space, an executable, a symbolic link and an empty folder is copied into a VM and back out to a new name
- **THEN** content, modes, the link and the empty folder are the same as before

#### Scenario: Both local, or both in a VM (assumed)
- **WHEN** neither or both of SRC and DEST name a VM, or more than two paths are given
- **THEN** `cp` fails with a line of usage and copies nothing

### Requirement: a source file lands by docker's rules
For a source file: if DEST does not exist, the file SHALL be written as DEST, and a DEST ending in `/` SHALL be an error; if DEST is a file, it SHALL be replaced; if DEST is a folder, the file SHALL be written into it under its own name.

#### Scenario: A file into an existing folder (assumed; docker's documentation)
- **WHEN** `devvm cp ./a.txt VM:docs` runs and `docs` is a folder in the VM
- **THEN** the file is `docs/a.txt`

#### Scenario: A missing destination with a trailing slash (assumed; docker's documentation)
- **WHEN** `devvm cp ./a.txt VM:nothing/` runs and `nothing` does not exist
- **THEN** `cp` fails and creates nothing

### Requirement: a source folder lands by docker's rules
For a source folder: if DEST does not exist, it SHALL be created with the folder's contents; if DEST is a file, `cp` SHALL fail; if DEST is a folder, the source folder SHALL be copied into it under its own name, or, when SRC ends in `/.`, its contents SHALL be copied into DEST.

#### Scenario: A folder's contents (assumed; docker's documentation)
- **WHEN** `devvm cp ./site/. VM:www` runs and `www` is a folder in the VM
- **THEN** the files of `site` lie directly in `www`

#### Scenario: A folder into an existing folder (assumed; docker's documentation)
- **WHEN** `devvm cp ./site VM:www` runs and `www` is a folder in the VM
- **THEN** the files lie in `www/site`

### Requirement: cp does not create parent folders
A missing parent folder of DEST SHALL be an error that names it.

#### Scenario: A missing parent (assumed; docker's documentation)
- **WHEN** DEST is `VM:no/such/folder/file`
- **THEN** `cp` fails, names the missing folder and creates nothing

### Requirement: a copy out of a VM is unpacked apart and then moved
What comes out of a VM SHALL be unpacked by a process of the invoking user, never root, into a new empty folder beside the destination, and moved into place only if that folder holds exactly the one entry that was asked for.

#### Scenario: An archive that holds something else (assumed)
- **WHEN** the VM answers a request for `report.md` with an archive that holds another name, or more than one entry at the top
- **THEN** `cp` fails and nothing is moved into the destination

#### Scenario: A member that points outside (assumed; tried with GNU tar 1.35)
- **WHEN** the VM's archive holds a member whose name has `..` or is absolute
- **THEN** `cp` fails and no file is written outside the new folder

### Requirement: only files, folders and links are taken from a VM
If what was unpacked holds an entry that is not a regular file, a folder or a link, `cp` SHALL stop, name the entry, and write nothing into the destination.

#### Scenario: A FIFO in the folder (assumed; review of 2026-12-02, finding V14 a, tried with GNU tar 1.35)
- **WHEN** the VM's folder holds a FIFO at `d/pipe` and `devvm cp VM:out ./x` runs
- **THEN** `cp` stops and names `d/pipe`, and `./x` does not exist

### Requirement: what a VM sends as text is printed as data
File names from the VM in `cp`'s messages, and the error output of the VM's side, SHALL be printed with control characters removed.

#### Scenario: A file name with an escape character (assumed; review, finding V14 b)
- **WHEN** a link in the way, or an entry that is refused, has an escape character in its name
- **THEN** the character does not reach the terminal

### Requirement: a folder out of a VM is merged into an existing folder
Where docker's rules write a folder from a VM into an existing folder on the workstation, `cp` SHALL merge it: files of the same name are replaced, other files in the destination stay.

#### Scenario: The same folder a second time (assumed; answers file, 52 P)
- **WHEN** `devvm cp VM:results/. ./results` runs and `./results` holds an older `a.txt` and a file `mine.txt` that the VM's folder does not have
- **THEN** `a.txt` has the VM's content and `mine.txt` is unchanged

### Requirement: a copy out of a VM stops at a link in the way
Before anything is written into the destination, `cp` SHALL look at every place where it would write a file or folder. If one of them is a link that already lies in the destination, `cp` SHALL stop, name that link, and write nothing, inside or outside the destination. A link that comes from the VM SHALL replace a link of the same name and SHALL NOT be followed.

#### Scenario: The second copy through a link (assumed; the look at where copies land, case 3; answers file, 52 P)
- **WHEN** `devvm cp VM:out ./x` has left `./x/d` as a link to `../outside-marker`, the VM's `out` now holds `d/f` and a new file `g`, and `devvm cp VM:out/. ./x` runs
- **THEN** `cp` stops and names `./x/d`, no `f` exists in `./outside-marker`, and no `g` exists in `./x`

#### Scenario: A link deeper in the tree (assumed; tried in a scratch folder)
- **WHEN** `./x/a/b/c` is a link to a folder outside `./x` and the VM's folder holds `a/b/c/f`
- **THEN** `cp` stops and names `./x/a/b/c`, and nothing is written

#### Scenario: A link as the last component (assumed; tried in a scratch folder)
- **WHEN** `./report.md` on the workstation is a link to another file and `devvm cp VM:report.md ./report.md` runs
- **THEN** `cp` stops and names `./report.md`, and the other file is unchanged

#### Scenario: The destination itself is a link to a folder (assumed; review, finding V14 d)
- **WHEN** `./x` on the workstation is a link to a folder and `devvm cp VM:out/. ./x` runs
- **THEN** `cp` stops and names `./x`, nothing is written into the folder it leads to, and the message says to type that folder if it is meant

#### Scenario: A link from the VM over a link (assumed; tried in a scratch folder)
- **WHEN** `./x/latest` is a link and the VM's folder holds a link `latest` with another target
- **THEN** `./x/latest` is the VM's link, and the old link's target is unchanged

### Requirement: cp uses devvm's verified connection and needs a running VM
`cp` SHALL connect as every other command of devvm does (the VM's host key from the pool, and the options of the change d4-ssh-options once that is built), SHALL exit with a status other than 0 when either side fails, and SHALL refuse a VM that is shut off, saved or paused with the message `devvm ssh` gives for it.

#### Scenario: The VM is off (assumed; acceptance of uellue-bot/devvm#5)
- **WHEN** `devvm cp ./a VM:a` runs and the VM is shut off
- **THEN** `cp` fails with devvm's message for a VM that is shut off

#### Scenario: The source is missing in the VM (assumed)
- **WHEN** `devvm cp VM:nothing-here ./x` runs
- **THEN** the exit status is not 0 and `./x` does not exist
