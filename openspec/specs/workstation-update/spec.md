# workstation-update Specification

## Purpose

Moves the workstation's clones of Werkstatt and of devvm from release to release with one plain command, a release being the tip of the branch `stable` of the principal's repository, so that a merge is not yet a change of the code that runs beside the principal's keys; and keeps a candidate, a commit that is not a release, apart from a release.

## Requirements

### Requirement: A plain update moves both clones to their releases
Run without an argument, the command SHALL move the clones `werkstatt` and `devvm` to the tip of the branch `stable` of each clone's remote `origin`, asking nothing, and SHALL print one line per clone: the commit it moved from and to, or that it is already at the release. Source: the principal, "updating from release to release is a plain `update` without ceremony, like `apt upgrade`" (answer 67, P); a release is the tip of `stable` (answer 77, P).

#### Scenario: A new release of both (assumed)
- **GIVEN** both clones at an older commit of their `stable`, and `stable` of each remote moved forward
- **WHEN** the principal runs the command without an argument
- **THEN** both clones are at the tips of their `stable`, no question was asked, and the output has one line per clone with the old and the new commit

#### Scenario: Nothing new (assumed)
- **GIVEN** both clones at the tips of their `stable`
- **WHEN** the principal runs the command without an argument
- **THEN** nothing moves, and each line says that the clone is at the release

### Requirement: The plain update stops where a release cannot be taken as one
For a clone, the plain update SHALL move nothing, say why, and end with a status other than 0 when the remote has no branch `stable`, when the fetch fails, or when the clone is at a release and the tip of `stable` is not that commit or a descendant of it. The other clone SHALL still be handled. Source: agent's proposal (security: a `stable` that moved backwards is not a new release); answer 77 ("moved only by the principal").

#### Scenario: A stable that moved backwards (assumed)
- **GIVEN** a clone at commit B of `stable`, and a remote whose `stable` now points at an older commit A
- **WHEN** the principal runs the command without an argument
- **THEN** the clone stays at B, and the command says that `stable` no longer contains B and names A

#### Scenario: No stable branch (assumed)
- **GIVEN** a clone whose remote has no branch `stable`, and a second clone whose remote has a new release
- **WHEN** the principal runs the command without an argument
- **THEN** the first clone is where it was and the command says that the remote has no `stable`, the second clone is at its release, and the status is other than 0

### Requirement: A commit is taken only as a candidate
The command SHALL refuse a commit id, a branch or any other name given without the option for a candidate, and SHALL leave the clones as they were. Source: rounds 27 and 34 as `part-4.md`, section 7, records them [D 27, 31, 34]; answer 77.

#### Scenario: A commit that exists only on the bot's fork, given to the plain command (assumed)
- **GIVEN** a commit that is on a branch of the bot's fork only
- **WHEN** the principal runs the command with that id and without the option for a candidate
- **THEN** the command refuses, says that a commit that is not a release needs the option for a candidate, and both clones are where they were

### Requirement: A candidate is taken only by the named way
With the option for a candidate, a clone's name and a commit, the command SHALL move that clone to the commit only when it is named by its full id, lies on a branch of the clone's remote `origin` or `candidate`, and the principal has typed "yes" at a terminal to the question whether the planned checks ran on it. Source: the principal, 2026-12-02 (the checks "should have run first"); [D 79: 189; D 94: 235]; answer 77.

#### Scenario: A candidate with its full id and a yes (assumed)
- **GIVEN** a clone at the release A, and a commit C on a branch of the remote `candidate` that is not on `stable`
- **WHEN** the principal runs the command with the option for a candidate, the clone's name and the full id of C, and types "yes"
- **THEN** the clone is at C, and the command says that the clone is now at a candidate, names the remote, and says that a plain update is the way back to the release

#### Scenario: A shortened id (assumed)
- **WHEN** the principal runs the command with the option for a candidate and a shortened id
- **THEN** the command refuses and says that a candidate needs the full id, and the clone is where it was

#### Scenario: A commit that is on neither remote (assumed)
- **WHEN** the full id names a commit that is on no branch of the remotes `origin` and `candidate`
- **THEN** the command refuses and names the remotes it looked at, and the clone is where it was

#### Scenario: No yes (assumed)
- **WHEN** the principal answers anything but "yes", or the command's input is not a terminal
- **THEN** the clone is where it was, and the command ends with a status other than 0

### Requirement: The command says that it is told, not shown, that the checks ran
Before it asks, the command SHALL print the planned checks (the repository's check, the review by an agent that did not write the piece, the hallway test, the tests of the whole), the full id, and that it cannot see whether any of them ran on that commit. Source: the principal, 2026-12-02; `design/plan.md`, section 5 (the checks); agent's proposal for the form.

#### Scenario: The question (assumed)
- **WHEN** the principal runs the command with the option for a candidate, a clone's name and a full id on the remote `candidate`
- **THEN** before any file changes, the output lists the four checks, holds the full id, and says that the command has not checked them and takes the principal's word

### Requirement: The command says whether a clone is at a release or at a candidate
Run with the option for the state, the command SHALL move nothing and SHALL say for each clone whether its commit is the tip of `stable` of its remote or an ancestor of it, a release, or not, a candidate. Every line a move prints SHALL carry the same word. Source: the directing session's brief of 2026-12-02 from the principal's word ("so that a candidate is never mistaken for a merged state"); answer 77; agent's proposal for the form.

#### Scenario: A release (assumed)
- **GIVEN** a clone at the tip of `stable` of its remote
- **WHEN** the principal runs the command with the option for the state
- **THEN** it prints the commit, the remote and "release", and the clone is where it was

#### Scenario: An older release (assumed)
- **GIVEN** a clone at an ancestor of the tip of `stable`
- **WHEN** the principal runs the command with the option for the state
- **THEN** it prints "release" and that a newer one exists

#### Scenario: A candidate (assumed)
- **GIVEN** a clone that was put at a commit that is not on `stable`, by the option or by hand
- **WHEN** the principal runs the command with the option for the state
- **THEN** it prints the commit and "candidate: not on stable of" the remote, and that a plain update goes back to the release

### Requirement: A plain update takes a clone from a candidate back to the release
The plain update SHALL move a clone that is at a candidate to the tip of `stable`, asking nothing, and SHALL say in that clone's line that it left a candidate, with the candidate's full id. Source: the directing session's brief of 2026-12-02 ("what the way back is"); answer 67 ("without ceremony"); agent's decision for the direction.

#### Scenario: Back to the release (assumed)
- **GIVEN** the clone `werkstatt` at a candidate C and the clone `devvm` at its release
- **WHEN** the principal runs the command without an argument
- **THEN** `werkstatt` is at the tip of its `stable`, its line says that it left the candidate C and gives C in full, and `devvm`'s line says that it is at the release

#### Scenario: A candidate is left by a fresh clone (assumed)
- **GIVEN** the clone `werkstatt` at a candidate C, with untracked and changed files in it, and the links of the first install in `~/.local/bin`
- **WHEN** the principal runs the command without an argument
- **THEN** the clone `werkstatt` is a fresh clone at the tip of `stable`, the old clone lies beside it under a name with C's short id and the date, with its files, nothing is deleted, the line says where the old clone is and that it can be removed, and the links lead into the fresh clone. Source: the review of the build, second look, point 17; adopted by the directing session on 2026-12-03

#### Scenario: An ordinary day stays in place (assumed)
- **GIVEN** both clones at a release, and `stable` moved forward
- **WHEN** the principal runs the command without an argument
- **THEN** both clones are moved in place, no folder is made beside them, and the output has one line per clone

#### Scenario: An object replaced under its id (assumed)
- **GIVEN** a clone at the release, or at an older one, in which code that ran there replaced the tree object of the release under its real id, so that it names other content, and wrote that content
- **WHEN** the principal runs the command without an argument, or with the option for the state
- **THEN** before it says anything of where the clone stands, `git fsck` finds the object; the clone's line says so, does not say "release", names `werkstatt-update --replace-clone NAME`, the clone is where it was, and the status is other than 0. Source: the review of the build, last look, finding 1

#### Scenario: A commit made in the clone, named by a forged parent (assumed)
- **GIVEN** a clone whose `HEAD` is a commit made in the clone, and the commit object of the tip of `stable` forged under its id to name that commit as its parent
- **WHEN** the principal runs the command without an argument, or with the option for the state
- **THEN** neither says "release" of the clone; both name `werkstatt-update --replace-clone NAME`, and the clone is where it was. Source: the review of the build, last look, finding 2

#### Scenario: Files that differ from the release after the checkout (assumed)
- **GIVEN** a clone at an older release whose objects were forged so that a file of the new release has other content, where `git fsck` did not stop it first
- **WHEN** the principal runs the command without an argument
- **THEN** the clone's line starts with "STOPPED after the checkout", names the file, and names `werkstatt-update --replace-clone NAME`; the status is other than 0, and the record of the release is not written

#### Scenario: The way out of a state the command cannot explain (assumed)
- **GIVEN** a clone that a stop named as being in a state the command cannot explain
- **WHEN** the principal runs `werkstatt-update --replace-clone NAME`
- **THEN** the clone is a fresh clone at the tip of `stable`, the old one lies beside it, and the clone's own configuration did not decide where the fresh clone came from. Source: the review of the build, second look, points 12 and 17

#### Scenario: No git runs in the clone that is replaced (assumed)
- **GIVEN** a clone whose configuration holds a promisor remote with a program as its `uploadpack`, and whose `HEAD` names a commit that is missing
- **WHEN** the principal runs `werkstatt-update --replace-clone NAME`
- **THEN** the program does not run, the clone is a fresh clone at the tip of `stable`, and the old one lies beside it under a name with the short id `HEAD` names. Source: the review of the build, last look, finding 3

#### Scenario: A candidate that became the release (assumed)
- **GIVEN** a clone at a candidate C, and a `stable` whose tip now is C
- **WHEN** the principal runs the command with the option for the state
- **THEN** it prints "release"

### Requirement: A merge alone moves nothing
Werkstatt SHALL move a clone on the workstation only when this command is run; it SHALL install no timer and no hook that fetches or moves a clone, and a commit merged into `main` SHALL not reach a clone by the plain update before `stable` contains it. Source: "a merge is not yet a change on the workstation" (`part-4.md`, section 7 [S]; answer 19, E); answer 77.

#### Scenario: A merge upstream (assumed)
- **GIVEN** a clone at the release A
- **WHEN** a pull request is merged into `main` of the clone's remote, `stable` is not moved, and the principal runs the command without an argument
- **THEN** the clone is still at A

### Requirement: A changed clone is not moved
The command SHALL refuse to move a clone whose tracked files differ from its present commit, and SHALL name the changed files. A clone at a candidate is not moved either: a plain update replaces it by a fresh clone and keeps it beside it with its files. Source: agent's proposal (safety: code on the workstation is only what a release or a named candidate holds); the second sentence from the review of the build, second look, point 17; adopted by the directing session on 2026-12-03.

#### Scenario: A file edited in the clone (assumed)
- **GIVEN** a clone in which a tracked file was edited
- **WHEN** the principal runs the command without an argument
- **THEN** the command names the file, does not move that clone and ends with a status other than 0

### Requirement: The command can move its own clone
The command SHALL complete a move of the clone it was started from, also when the new commit changes the command itself. Source: `wt-09`, step 11 ("the first run of the update command is the update to itself").

#### Scenario: A release of Werkstatt that changes the command (assumed)
- **GIVEN** the command started from the clone `werkstatt`, and a new release in which the command's file differs
- **WHEN** the principal runs it without an argument
- **THEN** it ends with status 0 and its usual lines, and the clone is at the release

### Requirement: The command says when devvm on the path is another copy
After moving the clone `devvm`, the command SHALL say so when the `devvm` command found on the path does not lie in that clone. Source: agent's proposal; `design/plan.md`, section 2, step 7 (devvm linked from a clone).

#### Scenario: devvm linked from a working checkout (assumed)
- **GIVEN** a `devvm` on the path that is a link into another folder
- **WHEN** the principal moves the clone `devvm`
- **THEN** the command says which folder the `devvm` on the path runs from, and that it was not moved

### Requirement: What comes from the repository is printed escaped
The command SHALL print every string that comes from a commit or from the remote with control characters escaped. Source: sheet `part-4.md`, section 2, with its check A13 (text from a branch reaches the principal's terminal) [S].

#### Scenario: A commit subject with an escape sequence (assumed)
- **WHEN** the subject of the commit a clone moves to holds the bytes of a cursor-up sequence
- **THEN** the subject is printed with those bytes shown as visible escapes
