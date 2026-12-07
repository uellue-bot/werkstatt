# code-running-files Specification

## Purpose

Splits the files changed between two commits into those whose change counts as code and the quiet rest, so that a reader knows which files to read line by line. It points and clears nothing.

## Requirements

### Requirement: Everything not declared quiet counts as code
The command SHALL take a git repository, a base commit and a head commit, and list every file changed from the merge base of the two to the head as code unless the project declared its path quiet. Source: sheet `part-4.md`, section 2, with its check A11 [S].

#### Scenario: A file outside the quiet paths (assumed)
- **GIVEN** a project that declares `docs/` quiet
- **WHEN** the head changes `tests/test_x.py` and `docs/a.md`
- **THEN** `tests/test_x.py` is listed as code with the reason "not declared quiet", and `docs/a.md` is counted as quiet

#### Scenario: A renamed file (assumed)
- **WHEN** the head moves a file from a path outside the quiet paths to a quiet path
- **THEN** the old path is listed as code

### Requirement: The quiet declaration is read from the base
The command SHALL read the quiet declaration from the base commit and never from the head, and SHALL list every changed file that holds a declaration as code. Source: sheet, section 2 ("never from the branch looked at"); security pass, M3-b.

#### Scenario: The head declares its own script quiet (assumed)
- **GIVEN** a base in which `run.sh` is not quiet
- **WHEN** the head adds a declaration that covers `run.sh` and changes `run.sh`
- **THEN** both `run.sh` and the file with the declaration are listed as code

### Requirement: Changes by kind count as code in a quiet path
The command SHALL list a changed file under a quiet path as code when its file mode changed, when it is or becomes a symbolic link, when it is an entry for a submodule, when it is binary, or when an added line holds a long encoded run. Source: sheet, section 2 ("By kind"), with its check A13 [S]; the submodule: review of 2026-12-02, V18.

#### Scenario: A submodule (assumed)
- **WHEN** the head adds a submodule under a quiet path, or moves one there to another commit
- **THEN** its entry is listed as code with the reason "submodule"

#### Scenario: A file mode (assumed)
- **WHEN** the head makes a quiet file executable without changing its content
- **THEN** the file is listed as code with the reason "file mode changed"

#### Scenario: A symbolic link (assumed)
- **WHEN** the head adds a symbolic link under a quiet path
- **THEN** the link is listed as code with the reason "symbolic link"

#### Scenario: A binary file (assumed)
- **WHEN** the head adds a binary file under a quiet path
- **THEN** the file is listed as code with the reason "binary"

#### Scenario: A long encoded run (assumed)
- **WHEN** the head adds, in a quiet file, a line with an unbroken run of base64 or hexadecimal characters at or above the set length
- **THEN** the file is listed as code with the reason "encoded run"

### Requirement: A line of a skill that runs or allows something counts as code
The command SHALL list a quiet skill file as code when a changed line is a `` !`command` `` line or lies in the keys `allowed-tools` or `hooks` of its frontmatter. Source: sheet, section 2 ("Two rules by content"), with its check A11 [S].

#### Scenario: A command line in a skill body (assumed)
- **GIVEN** a project that declares its skill bodies quiet
- **WHEN** the head adds a `` !`command` `` line to a `SKILL.md`
- **THEN** that file is listed as code with the reason "a line that runs or allows"

#### Scenario: Prose in a skill body (assumed)
- **WHEN** the head changes only prose lines of a quiet `SKILL.md`
- **THEN** the file is counted as quiet

### Requirement: Files a session loads at its start are never quiet
The command SHALL list a changed `CLAUDE.md` or `AGENTS.md` at any depth, and any changed file under a folder `.claude/`, as code even where the declaration covers its path. Source: security pass, `items-B.md`, M3-b (an agent's rule).

#### Scenario: An instruction file under a quiet path (assumed)
- **GIVEN** a project that declares `docs/` quiet
- **WHEN** the head adds `docs/CLAUDE.md`
- **THEN** the file is listed as code with the reason "loaded at a session's start"

### Requirement: It works on git objects and runs nothing of the branch
The command SHALL work on a bare repository, SHALL check out or unpack no file, and SHALL run no hook, filter or program that the head or the repository's configuration names. Source: sheet, section 2 ("It works on git objects, unpacks nothing and runs nothing of the branch") [S].

#### Scenario: A bare repository (assumed)
- **GIVEN** a bare repository that holds the base and the head
- **WHEN** the command runs
- **THEN** it prints the list, and the repository holds no working tree and no file it did not hold before

### Requirement: What comes from the branch is printed escaped, and the list comes last
The command SHALL print every string that comes from the head with control characters escaped, and SHALL print the list of code files as the last part of its output. Source: sheet, section 2 ("What it prints is the branch author's text"), with its check A13 [S].

#### Scenario: A file name with an escape sequence (assumed)
- **WHEN** the head adds a file whose name holds the bytes of a cursor-up sequence
- **THEN** the name is printed with those bytes shown as visible escapes, and no line printed before it is overwritten

### Requirement: It points and clears nothing
The command SHALL end with the same status whether or not a file counts as code, SHALL say how many files it counted as quiet, and SHALL print no statement that a change is safe. Source: sheet, section 2 ("It points and clears nothing"); `design.md`, section 0 (a flag only raises attention).

#### Scenario: Only quiet files changed (assumed)
- **WHEN** every changed file is quiet
- **THEN** the command prints that no file counts as code and how many quiet files changed, and ends with status 0

### Requirement: In doubt a file counts as code
The command SHALL count every changed file as code when the declaration in the base cannot be read, and SHALL end with a status other than 0 and list nothing as quiet when the base or the head is not a commit of the repository. Source: agent's proposal, from the sheet's check A11 ("fails open").

#### Scenario: No declaration in the base (assumed)
- **WHEN** the base holds no quiet declaration
- **THEN** every changed file is listed as code

#### Scenario: An unknown commit (assumed)
- **WHEN** the head named is not a commit of the repository
- **THEN** the command says which name it could not resolve, prints no list and ends with a status other than 0
