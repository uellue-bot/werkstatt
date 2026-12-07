# commit-reference-check Specification

## Purpose

The kaizen plugin's check of a new commit's message, run by the plugin's hook after an agent commits and by the skills repository's own `commit-msg` hook: it warns about issue references and never blocks a commit.

## Requirements

### Requirement: A closing keyword is reported, with or without a tracker

The check SHALL warn when a message holds a closing keyword (`Closes`, `Fixes`, `Resolves` and their forms) followed by `#n` or by `owner/repo#n`, SHALL quote the reference as written, and SHALL say that it closes the issue on the default branch and needs the person's confirmation. Current behaviour for `#n`; new for `owner/repo#n`. Source: [D 79: 186]; the standing instructions' line on `Closes`.

#### Scenario: The short form, as today (assumed)

- **WHEN** a commit message holds `Closes #13`
- **THEN** the warning quotes `Closes #13`

#### Scenario: The full form (assumed)

- **WHEN** a commit message holds `Closes octo-org/octo-repo#13`
- **THEN** the warning quotes `Closes octo-org/octo-repo#13`

#### Scenario: A reference that does not close (assumed)

- **WHEN** a commit message holds `Refs octo-org/octo-repo#13` and no closing keyword
- **THEN** no warning about closing is given

### Requirement: A ledger row's issue is satisfied by a reference in either form

When the `Ledger:` trailer names a row that cites an issue, the check SHALL warn if the message has no reference to that issue's number, and SHALL accept `#n` and `owner/repo#n` after `Refs` or a closing keyword. Current behaviour for `#n`; new for `owner/repo#n`. Source: [D 79: 186]; `design/plan.md`, section 5 ("A change says `Refs uellue-bot/<repo>#n`").

#### Scenario: The short form, as today (assumed)

- **WHEN** row 310 cites "issue 13" and the message holds `Refs #13` and `Ledger: 310`
- **THEN** no warning is given

#### Scenario: The full form (assumed)

- **WHEN** row 310 cites "issue 13" and the message holds `Refs octo-org/octo-repo#13` and `Ledger: 310`
- **THEN** no warning is given

#### Scenario: Another number on a named tracker (assumed)

- **WHEN** row 310 cites "issue 13" and the message holds `Refs octo-org/octo-repo#131` and `Ledger: 310`
- **THEN** the warning says that row 310 cites issue 13 and the message has no reference to it

### Requirement: The check never blocks and both hooks agree

The check SHALL leave the commit as it is and end without an error status, and the plugin's hook and the repository's `commit-msg` hook SHALL give the same warnings for the same message. Current behaviour, kept. Source: the script's own text and `tests/test_commit_check.py` at `a5cecd4`.

#### Scenario: A commit with a full closing reference (assumed)

- **WHEN** a commit with `Closes octo-org/octo-repo#13` is made with the repository's `commit-msg` hook on
- **THEN** the commit exists, and the hook's warning matches the plugin hook's for the same message
