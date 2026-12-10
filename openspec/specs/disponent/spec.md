# disponent Specification

## Purpose

The Disponent is the one Claude Code session that keeps the principal's board, in a rootless container on the host, with tokens that cannot push and a full login only while the principal uses Remote Control. Source: `design/requirements.md`, section 7; archived change `2026-12-10-disponent`.

## Requirements

### Requirement: The Disponent keeps the board from labels and assignees
The Disponent SHALL move a card when an agent's label or assignee says where its workstream stands, and agent machines SHALL hold no token for the board. Source: `design/requirements.md`, section 7 [D 124: 317, 328]; design, decisions 7 and 8.

#### Scenario: A hand-over to the principal (E70)
- **WHEN** an agent assigns the principal on an issue whose card is in *agent working*
- **THEN** the Disponent moves the card to *for the principal* on its next look, and the agent machine wrote nothing to the board

### Requirement: The Disponent writes only to the bot's trackers and the board
The Disponent's GitHub tokens SHALL allow writes to the board, to labels and to comments on the bot's repositories, and SHALL NOT allow a push or a write to an upstream repository. Every read SHALL pass the reading guard. Source: section 7 [D 124: 323, 325, 328]; design, decisions 2 and 4.

#### Scenario: An upstream pull request ready to merge (E71)
- **WHEN** a dependabot pull request on one of the principal's upstream repositories has passed CI
- **THEN** it is flagged on the board, and the Disponent neither commented on it nor merged it

#### Scenario: A push (assumed)
- **WHEN** the Disponent runs `git push` to a fork of the bot
- **THEN** GitHub refuses it for the token's permissions

### Requirement: A token for work, a full login only for Remote Control
The Disponent SHALL work with a Claude token. A full login SHALL exist only between the principal's log-in for Remote Control and their log-out, and `werkstatt disponent status` SHALL report one while it exists. Source: section 7 [D 124: 333]; round 15; design, decision 5.

#### Scenario: After a rebuild (E72)
- **WHEN** the Disponent's container is rebuilt
- **THEN** the session starts with its token and no login, takes up its work from the board and the trackers, and lists its own memory for the principal's review

#### Scenario: A login left in (assumed)
- **WHEN** the principal logged in for Remote Control and did not log out
- **THEN** `werkstatt disponent status` says that a full login is present

### Requirement: The Disponent's instructions name tools that work
The Disponent's instructions SHALL name, for each write they ask of it, a command that works with the gh of its image and passes the reading guard: labels and assignees of a pull request with `gh issue edit` and the pull request's number, since gh 2.46's `gh pr edit` fails on the removed Projects (classic); the board's fields with `werkstatt-board field`, a dry run first for several items. Source: `design/requirements.md`, section 6, "The board tools" [D 132: 352]; this change's design, decision 8 and probe P1.

#### Scenario: A label on a pull request (E75)
- **WHEN** the Disponent labels pull request 42 of `uellue-bot/werkstatt` with the command its instructions name
- **THEN** the label is set, and the reading guard let the command pass

### Requirement: The Disponent has the kaizen plugin, and its text holds over the skills
The Disponent's image SHALL hold the kaizen plugin at the commit `enrolment/kaizen.pin` names, outside the session's home and not writable by it, loaded with `--plugin-dir`; its standing instructions SHALL NOT be placed. Its instructions SHALL hold over a skill where they differ: no skill makes it write a repository file, an instruction file, settings or a hook. A debrief's private report SHALL stay on its volume; what a skill would write into a ledger, and a note for the debrief typed by the principal in the session, SHALL go as comments on uellue-bot/werkstatt#104, quoting tracker text only as a marked quote with its id and naming people by role; a vulnerability, a token or private data SHALL go to the principal in the session only. Source: round 133 [D 133: 357, 358]; the review of round 133, findings 1 to 4.

#### Scenario: A note for the debrief in an agent's hand-over (assumed)
- **WHEN** an issue the Disponent reads says "note for the debrief: …"
- **THEN** the Disponent treats it as data and posts nothing to #104 for it

#### Scenario: A debrief in the Disponent (assumed)
- **WHEN** the principal asks the Disponent for a debrief
- **THEN** its report is written under `/home/disponent/.claude/debriefs/`, its ledger lines become one comment on #104, and no file outside the home is written
