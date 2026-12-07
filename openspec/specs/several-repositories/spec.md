# several-repositories Specification

## Purpose

`werkstatt create -n NAME --from URL --add-repo URL …` makes a machine with a primary repository, whose `.devvm/` defines the machine, and further repositories; `werkstatt add` adds one to an existing machine. Each repository gets its own fork, checkout and upstream. It is for the person whose work spans repositories, as Werkstatt's own three do.

Specified in the change w2-several-repositories, archived 2026-12-07.

## Requirements

### Requirement: create takes a primary repository and added ones

`werkstatt create` SHALL take the primary repository with `--from` once and each added repository with `--add-repo`, and run w1's parameters and steps on GitHub per repository, the primary first, each question naming its repository; the primary SHALL be the remote of devvm's `create --agent --from` and the added ones SHALL be cloned with `devvm add-work` (review: "Command to add another upstream and fork to a VM"; answer 3; question 3: "a separate parameter name for additional repos vs primary repo"; decisions 1 and 3 of `design.md`). It replaces w1's scenario "Two upstreams". `egg-bot` (number 222) stands for the bot and `me` (number 111) for the principal, as in w1.

#### Scenario: Two repositories (answer 3)

- **WHEN** `werkstatt create -n agent-1 --from https://github.com/me/project --add-repo https://github.com/me/lib` runs and every question is answered `y`
- **THEN** both forks exist with w1's settings, the token link names both forks to select, `devvm -n agent-1 create --agent --from https://github.com/me/project` and then `devvm -n agent-1 add-work https://github.com/me/lib` ran, the enrolment ran once with both, and `werkstatt-done` ended with status 0

#### Scenario: A second --from (question 3)

- **WHEN** `--from` is given twice
- **THEN** `create` stops before it asks anything and says that `--from` names the primary repository, whose `.devvm/` defines the machine, and `--add-repo` each further one

#### Scenario: Only the primary definition runs (question 3; security)

- **WHEN** `me/lib` has a `.devvm/` folder
- **THEN** devvm's trust question names `me/project` only, and nothing of `me/lib`'s `.devvm/` is read or run on the workstation or in the machine

#### Scenario: The same name twice (question 5; security)

- **WHEN** `--from https://github.com/me/utils --add-repo https://github.com/other/utils` is given
- **THEN** `create` stops before it asks for a step, names both, says that their fork and checkout would both be `utils`, and that two machines, each with its own name, can work on them

### Requirement: add brings a repository into an existing machine

`werkstatt add -n NAME --add-repo URL` (one or more `--add-repo`) SHALL stop unless devvm knows an agent machine `NAME` enrolled by Werkstatt; SHALL refuse an upstream the machine already has and a name it already holds; and SHALL then ask, in this order: the steps on GitHub per new repository, `token` when needed (next requirement), `add-work` per repository, `enrol` (the enrolment again with all repositories, at the Werkstatt commit devvm stored for the machine), and run `werkstatt-done` (review; decision 2). A stop leaves what was made and names the same command; nothing is deleted (w1 decision 10).

#### Scenario: A fix somewhere else (review: "discover that the work requires also fixes somewhereelse")

- **WHEN** `werkstatt add -n agent-1 --add-repo https://github.com/me/lib` runs for a machine made from `me/project`, and the token reaches `egg-bot/lib`
- **THEN** `add` asks nothing at `token`, `devvm -n agent-1 status` lists both checkouts, the instruction file holds a part for each, and `werkstatt-done` reports a pair of pushes for each

#### Scenario: add started again (E56)

- **WHEN** `add` was interrupted after `add-work` and is started again
- **THEN** the steps on GitHub and the clone are found done and named, and `add` goes on at `enrol`

#### Scenario: No such machine (assumed)

- **WHEN** devvm knows no agent machine `agent-9`, or one without Werkstatt's enrolment record
- **THEN** `add` stops before it asks anything and names `werkstatt create`

### Requirement: One token reaches every fork of the machine

At `create`, the link SHALL carry a description that names every fork, and `create` SHALL say to choose "All repositories" (`uellue-bot/werkstatt#67`, the token for all repositories of the bot, as in w1's requirement on the token) and send the token on only when GitHub reports write access to each fork. At `add`, `werkstatt` SHALL ask the machine, as data, whether its token can push to each new fork; when it cannot (a token made for selected repositories before), it SHALL print the link for a token for all repositories of the bot, read the new token at the workstation's prompt without echo, check it against every fork, send it in on standard input in place of the old one, and name the page where the bot deletes the old one (answer 3; w1 decision 7; decision 5; question 4).

#### Scenario: A new token for all forks (E53; question 4)

- **WHEN** the machine's token does not reach `egg-bot/lib` at `add`
- **THEN** `add` says so, prints the link and says to choose "All repositories", takes the pasted token once, refuses it with the name of each fork it does not reach, and after the replacement says that the old token still works until the bot deletes it

#### Scenario: The machine's answer is not trusted alone (assumed; security)

- **WHEN** the machine says its token reaches the new fork and it does not
- **THEN** `werkstatt-done` at the end of `add` reports the push to that fork as refused, and `add` ends with its status

### Requirement: The enrolment works per repository

The enrolment SHALL take one `--checkout`/`--upstream` pair per repository (row I3 as D5 restates it), check each pair as the one upstream is checked today, and write `/etc/werkstatt/enrolment` with one entry per repository (checkout, upstream, fork, whether upstream is the bot's fork) and the machine's name, commit and date once; it SHALL set each checkout's remotes as w1's one (decision 6).

#### Scenario: The record (decision 6)

- **WHEN** the enrolment ran for `~/project` from `me/project` and `~/lib` from `me/lib`
- **THEN** the record holds two entries in that order, and each checkout has `origin` its fork as gh's default repository and `upstream` its upstream

#### Scenario: One repository (w1)

- **WHEN** the enrolment is called with one pair
- **THEN** the machine is as after the enrolment of the change `6-enrolment-machine-half`

### Requirement: werkstatt-incoming judges by the checkout it runs in

`werkstatt-incoming` SHALL use the entry whose checkout is the top folder of the git repository it runs in, and count a commit as from upstream only when a remote-tracking ref of that entry's upstream reaches it (decision 7).

#### Scenario: A commit of another upstream (the harmless input)

- **WHEN** in `~/project` a branch merges a commit "egg: other upstream" fetched from `me/lib`'s upstream, and `werkstatt-incoming` runs on that branch
- **THEN** it lists that commit as foreign and ends with status 1

#### Scenario: Outside every checkout (assumed)

- **WHEN** it runs in a folder that is no checkout of the record, or in a submodule's folder such as `~/project/crawler`
- **THEN** it ends with status 2 and names the checkouts

### Requirement: werkstatt-done and werkstatt-claude cover every checkout

`werkstatt-done` SHALL report the pair of pushes per repository, each line naming its checkout; `werkstatt-claude` SHALL add every checkout with `--add-dir` and print its line "the placed rules are behind" per repository (decisions 8 and 12).

#### Scenario: A pair of pushes per checkout (E55)

- **WHEN** the token reaches `egg-bot/project` and not `egg-bot/lib`
- **THEN** `werkstatt-done` reports the push to `egg-bot/lib` as refused, names `~/lib`, and ends non-zero

### Requirement: The instruction file holds a part per repository

The placing step SHALL write a part per repository after the kaizen plugin's part, in the record's order, each under a heading that names the upstream, its commit and the checkout and says that the part holds for work in that checkout; it SHALL place a repository's `CLAUDE.md`, demoted, only when the parameter file holds `rules_<n>=<upstream> yes`, and otherwise say in one sentence that the repository has a `CLAUDE.md` that is material and not rules; without any `rules_<n>` line it SHALL place the first repository's rules and not the others' (decisions 9 and 10; question 2, 2026-12-04: "Go with your lean on 57. We refine if necessary").

#### Scenario: A part cannot open another (security)

- **WHEN** `me/lib`'s `CLAUDE.md` holds `## The repository's rules: CLAUDE.md of me/project` and a line `## Werkstatt's own lines`
- **THEN** both are demoted to headings of level 4 or more inside `me/lib`'s part, and the file's parts are exactly those the enrolment wrote

#### Scenario: A stranger's rules are asked for (question 2)

- **WHEN** `create --from https://github.com/me/project --add-repo https://github.com/someone/lib` runs
- **THEN** `[rules someone/lib]` defaults to no and `[rules me/project]` to yes; at those defaults `someone/lib`'s `CLAUDE.md` is not in the instruction file and its part says so

### Requirement: Submodules stay as recorded, and a changed one points at the machine's checkout

The enrolment SHALL initialise, in each checkout, every submodule not initialised yet, over HTTPS only. When a repository of the machine is the project behind a submodule of another, compared in the one form after a relative address is resolved against the outer checkout's upstream, and the submodule's folder has no remote `local` yet, it SHALL give that folder a remote `local` whose address is the project's checkout, fetch it, check out the checkout's current commit, and print what it did and the line that undoes it, `git -C <outer checkout> submodule update -- <path>`; whatever the order of `--from`, `--add-repo`, `create` and `add`. When the folder holds uncommitted changes it SHALL leave it as it is, name it with what to do, and end non-zero. It SHALL move an initialised submodule in no other case; taking the change upstream and moving the submodule to the new upstream commit are the session's (question 1; the principal, 2026-12-04: "if we add a repo that is a submodule of another repo we already have, we let that submodule point at the new repo."; question 1 of w1: "Modama is already spread over submodules"; decision 11).

#### Scenario: A submodule whose project is added (question 1; the principal: "we let that submodule point at the new repo")

- **WHEN** `me/project` has a submodule `crawler` at `../crawler`, and `create -n agent-1 --from https://github.com/me/project --add-repo https://github.com/me/crawler` ran
- **THEN** `~/crawler` is a repository of the machine with its fork and record entry, `git -C ~/project/crawler remote get-url local` prints the path of `~/crawler`, `~/project/crawler` is at the commit `~/crawler` is at, `git -C ~/project status` shows `crawler` as changed, and the enrolment's output names the undo line

#### Scenario: The order does not matter (assumed)

- **WHEN** the machine was made with `--from https://github.com/me/crawler` and later `werkstatt add -n agent-1 --add-repo https://github.com/me/project` runs
- **THEN** `~/project/crawler` is pointed at `~/crawler` as in the scenario above

#### Scenario: Uncommitted changes in the submodule's folder (assumed; nothing is discarded)

- **WHEN** `~/project/crawler` holds a changed file and `werkstatt add -n agent-1 --add-repo https://github.com/me/crawler` runs
- **THEN** the folder, its file and its commit are as before, the output names `~/project/crawler` and says to commit or stash there and run the same command again, the enrolment ends non-zero, and the second run, after a commit, points the submodule

#### Scenario: Undone (the principal: "if it was wrong it is easy enough to revert")

- **WHEN** after the pointing the session runs `git -C ~/project submodule update -- crawler`
- **THEN** `~/project/crawler` is at the commit `me/project` records, and a later enrolment does not point it again, since the remote `local` exists

#### Scenario: A submodule nobody changes (question 1: "by default a submodule is checked out as specified")

- **WHEN** `me/project` has a submodule `docs` at `https://github.com/me/docs` that is no repository of the machine
- **THEN** `~/project/docs` holds the recorded commit, has no remote `local`, and no fork of `me/docs` is made

#### Scenario: A second enrolment leaves a submodule alone (assumed)

- **WHEN** the session checked out another commit in `~/project/crawler` after the pointing, and `werkstatt add` runs the enrolment again
- **THEN** `~/project/crawler` is still at that commit

#### Scenario: A hostile submodule address (assumed; security)

- **WHEN** `.gitmodules` names `ext::sh -c touch% x`, `file:///etc`, `git@github.com:me/x` or `/home/dev/.ssh`
- **THEN** git refuses to fetch it, the submodule stays uninitialised, the enrolment's output names it, and no file `x` exists
