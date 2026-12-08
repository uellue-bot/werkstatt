# enrolment-interface Specification

## Purpose

One table of nine rows says how devvm calls a site's enrolment in an agent machine: what the person sets in `site.env`, how a named commit of Werkstatt reaches the machine, the call, and what crosses. It is for the people who build devvm and the enrolment, which are built against it, and for the person who sets the site's lines once.

Specified in the change d7-6-enrolment-interface, archived 2026-12-07.

## Requirements

### Requirement: One interface between devvm and a site's enrolment

devvm and a site's enrolment SHALL meet only through rows I1 to I9 of the table in the scenario "The rows". devvm knows nothing of Werkstatt beyond it; the enrolment expects nothing of devvm beyond it. All names are an agent's proposal; the sources of each row are in `design.md` of the change `d7-6-enrolment-interface`.

#### Scenario: The rows (issue 7; the answers 1, 2, 26, 29 and 31 of `openspec/stage-3-answers.md`)

- **WHEN** `devvm setup-dev` runs on an agent machine (a VM created with the mark of the change `d7-devvm-agent-machine`) of a site that names an enrolment
- **THEN** each row of this table holds:

| Row | What | Rule |
|---|---|---|
| I1 | What a site sets | From `~/.config/devvm/site.env` or the command line of `setup-dev`, neither from a project's `config.env` nor from the environment: `DEVVM_ENROL_REMOTE` (the site's own line; what runs is fixed by the commit id, so nothing is asked about the remote), `DEVVM_ENROL_COMMIT` (a full commit id of 40 hex digits), `DEVVM_ENROL_SCRIPT` (a path inside that commit's tree), and optionally `DEVVM_ENROL_PARAMS` (a file on the workstation). The options `--enrol-remote`, `--enrol-commit`, `--enrol-script` and `--enrol-params` of `setup-dev` each win over their line (requirement D1 of the change `w1-werkstatt-commands`); a command line is the workstation user's word, as `site.env` is. `setup-dev` stores the four values it used with the machine's definition in the pool; a later `setup-dev` takes, per value, the option, else the stored value, else the line, and `devvm status` shows the stored values (D2). |
| I2 | How the tree reaches the machine | devvm fetches exactly that commit on the workstation, runs nothing from it, and unpacks its tree in the machine at `/var/lib/devvm/enrolment/<commit>/`, owned by root and not writable by the machine's user. The parameter file, if set, is copied unread to `/var/lib/devvm/enrolment/params`. The machine fetches neither. |
| I3 | The call | As the machine's user, in the tree's root: `<script> --vm <name> --commit <id> --checkout <path> --upstream <url>`, with `--params <path>` and `--claude-token-stdin` when they apply. `<script>`, `<id>` and the parameter file are row I1's, from an option, the stored values or `site.env`; the call is the same whichever. `<path>` is where `create` clones the work repository in the machine, `~/<repository name>`, given whether or not that clone exists yet. `<url>` is the remote named with `--from` at `create`, read from the definition stored for the VM (both from the change `d3-create-from-remote`). `<url>` is that remote also when it is the bot's fork (answer 78 P): devvm warns in the question at `create` and refuses nothing. A machine with repositories added by `devvm -n <name> add-work <remote> [--branch <b>]` (which clones `<remote>` into `~/<its name>` as `create` clones, refusing a name the machine holds, and keeps it with the stored definition) gets one more `--checkout ~/<name> --upstream <remote>` pair per added repository, after the definition's own, in the order they were added, whether or not that clone exists (D4 and D5 of the change `w2-several-repositories`). |
| I4 | Standard input | With `--claude-token-stdin`: the Claude token, one line. Otherwise empty. Never a terminal; the enrolment never prompts. |
| I5 | Output | devvm passes the enrolment's output through and prints no hint of its own that names `claude`. The enrolment's last lines say what to do next. |
| I6 | Exit status | 0 when every step ended well; anything else is `setup-dev`'s exit status. |
| I7 | A second call | Allowed on the same machine, at the same or another commit; the machine is then as after a first call at that commit. |
| I8 | What devvm leaves undone before the call | No git identity, no Claude token, none of `guest/setup-dev.sh`'s installs. Given: git, network, and `sudo` without a password for the machine's user. |
| I9 | What crosses | Into the machine: the tree, the parameter file, the Claude token. Out of it: output and the exit status. Nothing else of the workstation is reachable from the enrolment. |

#### Scenario: A stub enrolment sees exactly the interface (assumed)

- **WHEN** a site names a stub script that records its arguments, its standard input, its user and its working directory, and `devvm setup-dev --claude-token-file FILE` runs on an agent machine
- **THEN** the record shows the call of row I3 with the four values, the content of `FILE` as the one line of standard input, the machine's user, and a tree at `/var/lib/devvm/enrolment/<commit>/` that the user cannot write

#### Scenario: The enrolment named on the command line, and remembered (D1, D2 of the change `w1-werkstatt-commands`)

- **WHEN** `site.env` names no enrolment, `devvm -n w1 setup-dev --enrol-remote R --enrol-commit C --enrol-script S --enrol-params P` runs, and later `devvm -n w1 setup-dev` without options
- **THEN** the stub sees commit `C` of `R`, script `S` and the parameter file `P` both times, and `devvm -n w1 status` names `R`, `C`, `S` and `P`

#### Scenario: Where upstream comes from (answer 78 P; D 117: 296)

- **WHEN** a machine was made with `devvm -n w1 create --agent --from https://github.com/egg-bot/project`, the bot's fork, and `setup-dev` runs
- **THEN** the enrolment is called with `--upstream https://github.com/egg-bot/project`; `setup-dev` neither refuses nor asks again, since the warning was given in the question at `create`

#### Scenario: The enrolment's exit status is setup-dev's (issue 7, acceptance)

- **WHEN** the stub ends with status 7
- **THEN** `devvm setup-dev` ends with status 7
