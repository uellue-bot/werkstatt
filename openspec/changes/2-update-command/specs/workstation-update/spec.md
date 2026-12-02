# Spec Delta

## Purpose

Moves the workstation's clone of Werkstatt or of devvm to a commit the principal names, and to nothing else, so that a merge is not yet a change of the code that runs beside the principal's keys; and keeps a candidate from the bot's fork apart from a merged state.

## ADDED Requirements

### Requirement: The clone moves to the named commit
The command SHALL take the name of a clone, `werkstatt` or `devvm`, and a commit id, and SHALL leave that clone checked out at that commit, saying which remote it fetched from and from which commit to which it moved. Source: sheet `part-4.md`, section 7 [S]; answers 19 and 21 (E).

#### Scenario: A commit on main (assumed)
- **GIVEN** a clone at commit A, and a commit B that is on `main` of the clone's remote
- **WHEN** the principal runs the command with the clone's name and B
- **THEN** the clone is at B, and the command prints the remote's address, A and B

#### Scenario: An older commit (assumed)
- **WHEN** the principal names a commit on `main` that is older than the clone's present one
- **THEN** the clone is at that commit, and the command says that it moved backwards

### Requirement: A commit that is not on main is refused
Without the option for a candidate, the command SHALL refuse a commit that is not `main` of the clone's remote or one of its ancestors, SHALL leave the clone as it was, and SHALL end with a status other than 0. Source: rounds 27 and 34 as `part-4.md`, section 7, records them [D 27, 31, 34]; `wt-09`, proposed example.

#### Scenario: A commit that exists only on the bot's fork (assumed)
- **GIVEN** a commit that is on a branch of the bot's fork and not on `main` of the clone's remote
- **WHEN** the principal runs the command with that commit
- **THEN** the command says that the commit is not on `main` of the remote it names, and the clone is where it was

#### Scenario: An unknown id (assumed)
- **WHEN** the principal names an id that no commit has
- **THEN** the command says so, and the clone is where it was

### Requirement: A candidate is taken only by the named way
With the option for a candidate the command SHALL move a clone to a commit that is not on `main` only when the commit is named by its full id, lies on a branch of the clone's remote `candidate`, and the principal has typed "yes" at a terminal to the question whether the planned checks ran on it. Source: the principal, 2026-12-02 ("a local try-out before merging upstream is good, but the checks we are planning should have run first"); [D 79: 189; D 94: 235].

#### Scenario: A candidate with its full id and a yes (assumed)
- **GIVEN** a clone at commit A on `main`, and a commit C on a branch of the remote `candidate` that is not on `main`
- **WHEN** the principal runs the command with the option for a candidate and the full id of C, and types "yes"
- **THEN** the clone is at C, and the command says that the clone is now at a candidate, names the remote, and prints the ordinary command with A as the way back

#### Scenario: A shortened id (assumed)
- **WHEN** the principal runs the command with the option for a candidate and a shortened id
- **THEN** the command refuses and says that a candidate needs the full id, and the clone is where it was

#### Scenario: A commit that is not on the candidate remote (assumed)
- **WHEN** the full id names a commit that is on no branch of the remote `candidate`
- **THEN** the command refuses and names the remote it looked at, and the clone is where it was

#### Scenario: No yes (assumed)
- **WHEN** the principal answers anything but "yes", or the command's input is not a terminal
- **THEN** the clone is where it was, and the command ends with a status other than 0

### Requirement: The command says that it is told, not shown, that the checks ran
Before it asks, the command SHALL print the planned checks (the repository's check, the review by an agent that did not write the piece, the hallway test, the tests of the whole), the full id, and that it cannot see whether any of them ran on that commit. Source: the principal, 2026-12-02; `design/plan.md`, section 5 (the checks); agent's proposal for the form.

#### Scenario: The question (assumed)
- **WHEN** the principal runs the command with the option for a candidate and a full id on the remote `candidate`
- **THEN** before any file changes, the output lists the four checks, holds the full id, and says that the command has not checked them and takes the principal's word

### Requirement: The command says which way a clone is in
Run with a clone's name and no commit, the command SHALL move nothing and SHALL say whether the clone's commit is on `main` of its remote, a merged state, or not, a candidate. Every move SHALL end with the same statement. Source: the directing session's brief of 2026-12-02 from the principal's word ("so that a candidate is never mistaken for a merged state"); agent's proposal for the form.

#### Scenario: A merged state (assumed)
- **GIVEN** a clone at a commit on `main` of its remote
- **WHEN** the principal runs the command with the clone's name only
- **THEN** it prints the commit, the remote and "merged state", and the clone is where it was

#### Scenario: A candidate (assumed)
- **GIVEN** a clone that was put at a commit of the bot's fork, by the option or by hand
- **WHEN** the principal runs the command with the clone's name only
- **THEN** it prints the commit and "candidate: not on main of" the remote, and the ordinary command as the way back

#### Scenario: A candidate that was merged by a fast-forward (assumed)
- **GIVEN** a clone at a candidate C
- **WHEN** C becomes part of `main` of the remote and the principal runs the command with the clone's name only
- **THEN** it prints "merged state"

### Requirement: The ordinary command is the way back from a candidate
The command SHALL move a clone from a candidate to a named commit on `main` like any other move, and SHALL say that the clone left a candidate. Source: the directing session's brief of 2026-12-02 ("what the way back is"); agent's proposal.

#### Scenario: Back to main (assumed)
- **GIVEN** a clone at a candidate C
- **WHEN** the principal runs the ordinary command with a commit A on `main`
- **THEN** the clone is at A, and the command says that it left the candidate C and that the clone is at a merged state

### Requirement: Only a commit id names the target
The command SHALL accept as its target only a commit id in hexadecimal, full or shortened while it names one commit, and SHALL refuse a branch, a tag or any other name. Source: `part-4.md`, section 7 ("a named commit") [S]; agent's proposal for the form.

#### Scenario: A branch name (assumed)
- **WHEN** the principal runs the command with `main` as the target
- **THEN** the command refuses, says that it takes a commit id, and the clone is where it was

### Requirement: A merge alone moves nothing
Werkstatt SHALL move a clone on the workstation only when this command is run with a commit; it SHALL install no timer and no hook that fetches or moves a clone. Source: "a merge is not yet a change on the workstation" (`part-4.md`, section 7 [S]; answer 19, E).

#### Scenario: A merge upstream (assumed)
- **GIVEN** a clone at commit A
- **WHEN** a pull request is merged into `main` of the clone's remote and the command is not run
- **THEN** the clone is still at A

### Requirement: A changed clone is not moved
The command SHALL refuse to move a clone whose tracked files differ from its present commit, and SHALL name the changed files. Source: agent's proposal (safety: code on the workstation is only what a named commit holds).

#### Scenario: A file edited in the clone (assumed)
- **GIVEN** a clone in which a tracked file was edited
- **WHEN** the principal runs the command with a commit on `main`
- **THEN** the command names the file, moves nothing and ends with a status other than 0

### Requirement: The command can move its own clone
The command SHALL complete a move of the clone it was started from, also when the named commit changes the command itself. Source: `wt-09`, step 11 ("the first run of the update command is the update to itself").

#### Scenario: An update of Werkstatt that changes the command (assumed)
- **GIVEN** the command started from the clone `werkstatt`, and a commit B on `main` in which the command's file differs
- **WHEN** the principal runs it with `werkstatt` and B
- **THEN** it ends with status 0 and its usual message, and the clone is at B

### Requirement: The command says when devvm on the path is another copy
After moving the clone `devvm`, the command SHALL say so when the `devvm` command found on the path does not lie in that clone. Source: agent's proposal; `design/plan.md`, section 2, step 7 (devvm linked from a clone).

#### Scenario: devvm linked from a working checkout (assumed)
- **GIVEN** a `devvm` on the path that is a link into another folder
- **WHEN** the principal moves the clone `devvm`
- **THEN** the command says which folder the `devvm` on the path runs from, and that it was not moved

### Requirement: What comes from the repository is printed escaped
The command SHALL print every string that comes from a commit or from the remote with control characters escaped. Source: sheet `part-4.md`, section 2, with its check A13 (text from a branch reaches the principal's terminal) [S].

#### Scenario: A commit subject with an escape sequence (assumed)
- **WHEN** the named commit's subject holds the bytes of a cursor-up sequence
- **THEN** the subject is printed with those bytes shown as visible escapes
