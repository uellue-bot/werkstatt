# Design: d5, a command to copy files into and out of a VM

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02.

## `docker cp`, point by point

Source: the page "docker container cp" of Docker's documentation, `https://docs.docker.com/reference/cli/docker/container/cp/`, fetched on 2026-12-02. The fetch tool returned a summary with short quotations, not the page's full text; syntax and options were also read from `docker cp --help` of Docker 26.1.5 on the build machine. Nothing was run with `docker cp`.

| What docker does | Here | Why |
|---|---|---|
| `docker cp CONTAINER:SRC_PATH DEST_PATH` and `docker cp SRC_PATH CONTAINER:DEST_PATH`; one source | followed, as `VM:PATH`; added: `:PATH` for the VM of this checkout or of `-n` | every devvm command acts on the checkout's VM unless `-n` names one (`usage`, lines 308 to 313) |
| a local path with a colon must be absolute or begin with `./` | followed | the same ambiguity |
| the six rules for a file or folder against a destination that is missing, a file, or a folder; `SRC/.` copies contents | followed in both directions, merge into an existing folder included; out of a VM, `cp` stops at a link in the way (decisions 3 and 4) | the principal, answers file, 52 P |
| parent folders are not created | followed | |
| like `cp -a`: recursive, permissions kept | followed | `tar` does this |
| a link is copied as a link; `-L` follows it | the default followed; `-L` not offered | nobody asked; it can be added when someone does |
| ownership: root's in the container, the invoking user's on the local side; `-a` keeps the source's | the local half followed (also under `sudo`: the invoking user, devvm's N4). In the VM the files belong to the VM user, not root. `-a` not offered | devvm logs in as the VM user; keeping numeric owners needs root on both sides |
| container paths are relative to the container's `/` | **not applicable as it is:** a relative path is relative to the VM user's home folder; an absolute path is absolute | an SSH session starts in the home folder; the trial on issue 5 wrote `~/DEST` |
| the container may be running or stopped | **not applicable:** a VM must run to be reached over SSH; a VM that is off is refused (acceptance of issue 5) | |
| `/proc`, `/sys`, `/dev`, tmpfs and mounts cannot be copied | **not applicable:** `tar` in the VM reads whatever the VM user can read, mounts included | the limit comes from how docker reads a container's file system |
| `-` streams a tar archive from standard input or to standard output | not offered | `devvm ssh 'tar ...'` already does it, both ways (tried, comment on issue 5) |
| `-q` suppresses progress output | not applicable: `cp` prints nothing when it succeeds | |

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | docker's syntax and rules as the model. | the principal (answers file, 8 P) | yes |
| 2 | Transport: a `tar` stream through `vm_ssh`, not `scp`. `scp -r` follows links (`scp(1)`), has no `SRC/.` rule, and the stream was tried both ways with 22 MB in 508 entries (comment on issue 5). | agent's proposal | yes |
| 3 | Out of a VM: unpack into a new empty folder made beside the destination, check that it holds exactly the entry asked for, bring that entry to its place (decision 4), remove the folder. Never as root: under `sudo` through `as_user`. | agent's proposal (security) | no |
| 4 | Out of a VM, merge into an existing folder as docker does, and stop only where something to be written would pass through a link that already lies in the destination: name the link, write nothing. | the principal (answers file, 52 P, choice (a)) | yes |
| 4a | How: two steps with tools every devvm host has (`find` and GNU `cp`; no new dependency). **The check:** `find` over the unpacked entry lists everything in it that is not itself a link (`find . -mindepth 1 ! -type l -print0`); for each, if the path of the same name in the destination is a link (`[ -L ]`), `cp` stops and prints that path. The place the entry itself goes to is checked the same way. Every folder on the way to a file is itself in the list, so a link at any depth is met before anything below it. **The merge**, only after the check passed for all: `cp -a --remove-destination -T ENTRY TARGET`. | agent's proposal, tried (next section) | yes |
| 4b | Where the VM sends a link and the destination has a link of that name, the old link is replaced by the new one and nothing is written through it (`--remove-destination`). Otherwise a folder that holds a link could never be copied out twice. | agent's proposal | yes |
| 4c | A DEST whose last part, as typed, is a link stops `cp` too, whether the link leads to a file or to a folder; the message names it and says to type the folder it leads to if that is meant. The first version followed a link to a folder; but an earlier copy from the VM can have left exactly that link (links are copied as links), and `devvm cp VM:out/. ./x` would then write wherever it leads (review of 2026-12-02, V14 d, which found the spec and this decision disagreeing). Links higher up in the typed path are followed, as everywhere: they are the person's file system. | agent's proposal, after review V14 d | yes |
| 4d | Between check and merge, an agent machine cannot change the destination: it shares nothing. An ordinary VM can when the destination lies in a folder shared with it; the README says not to copy out of a VM into a folder that VM shares (review V14 c). | agent's proposal | yes |
| 4e | From a VM only regular files, folders and links are taken. After unpacking, `find . ! -type f ! -type d ! -type l` over the new folder must print nothing; otherwise `cp` stops and names the entry. Tried: GNU tar 1.35 as an ordinary user unpacks a FIFO, a setuid bit arrives cleared (4755 as 755), and the `find` expression prints the FIFO. A FIFO in a folder makes the next recursive read of it hang (review V14 a). | review V14 a; tried | no |
| 4f | Text that comes from the VM is printed as data, as in d6: file names in `cp`'s own messages, and the error output of `tar` and of the far side's script, pass a filter that removes control characters (review V14 b). | review V14 b | yes |
| 5 | Into a VM: docker's rules in full, merge included; one script on the VM's side decides the case. What it overwrites is the VM's own. | agent's proposal | yes |
| 6 | `devvm cp NAME:...` without `-n` starts devvm again with `-n NAME`: settings and, after d3, the VM's stored definition are chosen by name at start-up, before the command is known. A NAME that differs from a given `-n` is an error. | agent's proposal | yes |
| 7 | Extraction passes `--warning=no-timestamp`: just after `start` a VM's clock lagged 0.2 s and `tar` printed a warning per file (comment on issue 5). The option was tried with GNU tar 1.35. | agent's proposal | yes |
| 8 | No rule on where the destination lies (in a checkout, in `.git/`). The README says in one sentence that a copy out of a VM is data the VM wrote. | the principal for not taking a landing-folder rule (8 P); the sentence is the agent's | yes |
| 9 | The `sshfs` note that issue 5 asks for in the README is left out: nobody has tried it. | agent's proposal | yes |

## The look at where copies land: what was run

In a scratch folder, GNU tar 1.35: (1) an archive with a member renamed to `../victim/escaped`, and one with an absolute name: "Member name contains '..'", exit 2, nothing written outside. (2) One archive with `d -> ../outside` and then `d/f`: "Cannot open: Not a directory", exit 2. (3) Two extractions into one folder, first `d -> ../outside`, then `d/f`: exit 0, and `outside/f` exists. (4) As (3), but the second archive also holds `d` as a folder: tar replaces the link, nothing outside. Case (3) is why decisions 3 and 4 exist.

## The merge of decision 4a: what was run

In a scratch folder on the build machine, 2026-12-02, with `cp` of GNU coreutils 9.7; the machine's `find` is bfs 4.1.1. `stage` stands for the unpacked entry, `dest` for the destination, `outside/victim` for a file that must not change.

| Case | Destination before | Unpacked | Result |
|---|---|---|---|
| (3) of the look | `dest/d -> ../outside` | `d/f` | stops, names `dest/d`; nothing in `outside` |
| a link deeper in the tree | `dest/a/b/c -> ../../../outside` | `a/b/c/f` | stops, names `dest/a/b/c`; nothing in `outside` |
| a link as the last component | `dest/f -> ../outside/victim` | a file `f` | stops, names `dest/f`; `victim` unchanged |
| an honest merge | `dest/sub/x`, `dest/sub/z`, a link `dest/l` | `sub/x` (new content), an executable `sub/y`, an empty folder, a link `l` | exit 0: `x` replaced, `y` executable, `z` kept, the empty folder made, `l` is the new link; nothing in `outside` |
| a link from the VM beside an old link | `dest/l -> ../outside` | `sub/k -> ../l/victim` | exit 0: the link `k` is made, `victim` unchanged |

Without the check, for comparison: `cp -a --remove-destination -T` alone refuses case (3) by itself ("cannot overwrite non-directory ... with directory") and replaces the link of the third case instead of stopping; a plain `cp -a` in the third case **writes through the link** and changes `victim`. So the check is what gives the principal's rule, `--remove-destination` is needed for 4b, and `cp`'s own refusal is a second line behind the check.

## Questions

None open. d5-a is answered: merge as docker does, stop at a link in the way (answers file, 52 P).

## Seam with d7

- needs from d7: nothing. gives to d7: nothing; a token is not handed over with `cp` (d7 has its own way over standard input).

## Not verified

- `docker cp` itself was not run; its rules are from the page as summarised and from `--help`. The principal said "look it up, do not recall it" (answers file, 8 P), and Docker 26.1.5 is on the build machine: task 1.0 runs the six rules once before the tests are written, and corrects this change if one differs (review V14 e).
- How tar treats hard-link and device members from a hostile archive in a new empty folder: not tried; the review tries both (tasks, 4.2).
- The check was first tried with bfs as `find`; the build found that bfs is only a shell function of Claude Code's own shell on the build machine, that scripts get GNU findutils 4.10.0, and that the piece's three expressions give the same output with both (2026-12-03). A hard link in the destination to a file outside it is not a link in this sense. It is replaced, not written into: the merge uses `cp -a --remove-destination`, and the file outside stays unchanged (corrected after the build's review, 2026-12-03; this line said "written into" before).
- Whether tar's own error messages show a file name's control characters as they are.
- Whether a project in use has its own `cp` command.

## Who builds and who reviews

The copy out guards: code Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test Sonnet 5.5 (`design/plan.md`, section 5).
