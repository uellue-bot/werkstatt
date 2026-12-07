# ready-link Specification

## Purpose

A script of the kaizen plugin that builds the one link with which a person opens a pull request from a fork's branch, with an agent's draft of title and description filled into GitHub's form.

## Requirements

### Requirement: The link opens the form from the fork's branch with the draft filled in

Given a base repository, a base branch, a head owner, a head branch, a title and a description file, the script SHALL print a compare link on the base repository with `quick_pull=1`, `title` and `body`, and no other parameter. Source: [D 53: 134]; uellue-bot/skills#15.

#### Scenario: A draft with characters that need encoding (assumed)

- **WHEN** the title is `Fix a & b` and the description holds a line break, `#12`, `+` and `ä`
- **THEN** the link's query, parsed again, gives exactly `quick_pull=1`, the same title and the same description followed by the mark

#### Scenario: Text that looks like a parameter (assumed)

- **WHEN** the description holds the line `&assignees=octocat`
- **THEN** the parsed query has the three parameters only, and the line is part of `body`

### Requirement: The description ends with the mark of an agent's draft

The script SHALL end the description in the link with the line that marks it as an agent's draft, once. Source: [D 53: 134]; uellue-bot/werkstatt#6.

#### Scenario: A description without the mark (assumed)

- **WHEN** the description file does not end with the mark
- **THEN** the description in the link ends with it

#### Scenario: A description that already carries it (assumed)

- **WHEN** the description file ends with the mark
- **THEN** the description in the link holds it once

### Requirement: Repository, base and head are shown as text beside the link

The script SHALL print the base repository, the base branch and the head on lines of their own, apart from the link. Source: uellue-bot/werkstatt#6; uellue-bot/skills#3, comment of 2026-11-22.

#### Scenario: The hand-over names both sides (assumed)

- **WHEN** the script is run for base `octo-org/octo-repo`, `main` and head `octo-bot`, `fix-links`
- **THEN** its output holds the link and, as plain text, `octo-org/octo-repo`, `main` and `octo-bot:fix-links`

### Requirement: A link over the limit is not printed

The script SHALL print no link and exit with a non-zero status when the link is longer than the limit, and SHALL say the link's length and the limit. Source: answer 37 (E).

#### Scenario: A long description (assumed)

- **WHEN** the description makes the link longer than the limit
- **THEN** no link is printed, the status is non-zero, and the message gives both figures

### Requirement: A name that would change the link is refused

The script SHALL print no link and exit with a non-zero status when the repository, an owner or a branch holds a character that such a name cannot hold on GitHub or in git, and SHALL name the input. Source: agent's proposal for the guard; `design/design.md`, section 0 (spread that is "stealthy").

#### Scenario: A base with a parameter of its own (assumed)

- **WHEN** the base branch is given as `main?template=x.md` or the head branch as `fix&labels=bug`
- **THEN** no link is printed and the message names the input

#### Scenario: A branch with a slash (assumed)

- **WHEN** the head branch is `vm-a/fix-links`
- **THEN** the link is printed with the branch as given

### Requirement: Text the person cannot see in the form is refused

The script SHALL print no link and exit with a non-zero status when the title or the description holds an HTML comment or a control or format character other than a line break or a tab, and SHALL name the line. Source: `part-3.md`, section 9 (a sheet's suggestion); `design/design.md`, section 3 ("hidden text is shown and is a finding").

#### Scenario: An HTML comment (assumed)

- **WHEN** the description holds the line `<!-- not shown -->`
- **THEN** no link is printed and the message names that line

#### Scenario: A zero-width character (assumed)

- **WHEN** the title holds U+200B
- **THEN** no link is printed and the message names the title
