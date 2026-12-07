# repository-check Specification

## Purpose

One command at the root of Werkstatt's repository that says whether the design text is consistent with the record of the principal's decisions and whether what is built passes its tests and lint.

## Requirements

### Requirement: Every D mark names a round of the collection

`check.sh` SHALL fail when a `D` mark in `design/design.md`, in square brackets or in parentheses, names a round that has no heading `## Round N` in `design/record/debriefs/fmea-collection.md`, and SHALL print the file, the line and the mark. Source: `design/plan.md`, section 3, row c; answer 12 (R).

#### Scenario: A mark with an unknown round (assumed)

- **WHEN** `design/design.md` holds a line with `[D 999: 1]` and the collection has no round 999
- **THEN** `check.sh` exits with a non-zero status and prints `design/design.md`, the line's number and `D 999`

#### Scenario: A mark in parentheses (assumed)

- **WHEN** `design/design.md` holds `(D 999: 144)`
- **THEN** `check.sh` fails in the same way as for square brackets

#### Scenario: Several rounds in one bracket (assumed)

- **WHEN** a line holds `[D 15, 26]`, `[D 13 to 15]` or `[L 76: 169; D 77: 181]` and all the rounds exist
- **THEN** the check of marks finds nothing on that line

#### Scenario: One unknown round among several (assumed)

- **WHEN** a line holds `[D 15, 999]`
- **THEN** `check.sh` fails and names round 999 only

### Requirement: No second file carries the heading of a design part

`check.sh` SHALL fail when a Markdown file tracked by git, other than `design/design.md`, holds a heading whose text equals a numbered part heading of `design/design.md`, and SHALL print the file and the line. Files under `design/record/`, `design/research/` and `design/walkthroughs/` SHALL be skipped. Source: `design/plan.md`, section 3, row c; answer 11 (R).

#### Scenario: A second design text (assumed)

- **WHEN** a tracked file `design/second.md` holds the heading `## 2. Identity and credentials`
- **THEN** `check.sh` exits with a non-zero status and prints `design/second.md` and the line's number

#### Scenario: The record keeps its earlier versions (assumed)

- **WHEN** `design/record/debriefs/synthesis/stepback/whole.md` holds all nine part headings, as it does at commit `3dd197d`
- **THEN** the check of headings finds nothing

#### Scenario: A heading without the number (assumed)

- **WHEN** `GLOSSARY.md` holds the heading `### Identity and credentials`
- **THEN** the check of headings finds nothing

### Requirement: The tests and the lint of what is built run in the same command

`check.sh` SHALL run the tests in `tests/` and `shellcheck` on the tracked shell scripts, and SHALL exit with a non-zero status when one of them fails. Source: `design/plan.md`, section 3, row c ("the lint and tests of what is built").

#### Scenario: A failing test (assumed)

- **WHEN** a test in `tests/` fails
- **THEN** `check.sh` exits with a non-zero status and the test's own output is shown

#### Scenario: Today's tree passes (assumed)

- **WHEN** `check.sh` runs on the tree of the commit that adds it
- **THEN** it exits with status 0
