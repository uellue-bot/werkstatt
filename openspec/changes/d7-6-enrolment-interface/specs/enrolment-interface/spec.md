## ADDED Requirements

### Requirement: One interface between devvm and a site's enrolment

devvm and a site's enrolment SHALL meet only through rows I1 to I9 of the table in the scenario "The rows". devvm knows nothing of Werkstatt beyond it; the enrolment expects nothing of devvm beyond it. All names are an agent's proposal; the sources of each row are in `design.md` of the change `d7-6-enrolment-interface`.

#### Scenario: The rows (issue 7; the answers 1, 2, 26, 29 and 31 of `openspec/stage-3-answers.md`)

- **WHEN** `devvm setup-dev` runs on an agent machine (a VM created with the mark of the change `d7-devvm-agent-machine`) of a site that names an enrolment
- **THEN** each row of this table holds:

| Row | What | Rule |
|---|---|---|
| I1 | What a site sets | In `~/.config/devvm/site.env` only, never from a project's `config.env`: `DEVVM_ENROL_REMOTE` (a remote the workstation trusts, piece d3), `DEVVM_ENROL_COMMIT` (a full commit id of 40 hex digits), `DEVVM_ENROL_SCRIPT` (a path inside that commit's tree), and optionally `DEVVM_ENROL_PARAMS` (a file on the workstation). |
| I2 | How the tree reaches the machine | devvm fetches exactly that commit on the workstation, runs nothing from it, and unpacks its tree in the machine at `/var/lib/devvm/enrolment/<commit>/`, owned by root and not writable by the machine's user. The parameter file, if set, is copied unread to `/var/lib/devvm/enrolment/params`. The machine fetches neither. |
| I3 | The call | As the machine's user, in the tree's root: `<script> --vm <name> --commit <id> --checkout <path> --upstream <url>`, with `--params <path>` and `--claude-token-stdin` when they apply. `<path>` is the checkout in the machine and `<url>` the remote the machine was created from (both from piece d3). |
| I4 | Standard input | With `--claude-token-stdin`: the Claude token, one line. Otherwise empty. Never a terminal; the enrolment never prompts. |
| I5 | Output | devvm passes the enrolment's output through and prints no hint of its own that names `claude`. The enrolment's last lines say what to do next. |
| I6 | Exit status | 0 when every step ended well; anything else is `setup-dev`'s exit status. |
| I7 | A second call | Allowed on the same machine, at the same or another commit; the machine is then as after a first call at that commit. |
| I8 | What devvm leaves undone before the call | No git identity, no Claude token, none of `guest/setup-dev.sh`'s installs. Given: git, network, and `sudo` without a password for the machine's user. |
| I9 | What crosses | Into the machine: the tree, the parameter file, the Claude token. Out of it: output and the exit status. Nothing else of the workstation is reachable from the enrolment. |

#### Scenario: A stub enrolment sees exactly the interface (assumed)

- **WHEN** a site names a stub script that records its arguments, its standard input, its user and its working directory, and `devvm setup-dev --claude-token-file FILE` runs on an agent machine
- **THEN** the record shows the call of row I3 with the four values, the content of `FILE` as the one line of standard input, the machine's user, and a tree at `/var/lib/devvm/enrolment/<commit>/` that the user cannot write

#### Scenario: The enrolment's exit status is setup-dev's (issue 7, acceptance)

- **WHEN** the stub ends with status 7
- **THEN** `devvm setup-dev` ends with status 7
