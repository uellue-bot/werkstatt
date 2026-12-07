# Design of piece s2: the ready link

Not reviewed by a person. The piece rests on endorsed leans (answers 35 to 37, E).

## Decisions a builder would otherwise take alone

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | One script in the skills repository, `plugins/kaizen/scripts/`; Werkstatt uses it and holds no copy | answer 35 (E) | yes |
| 2 | No line in the standing instructions | answer 36 (E) | yes |
| 3 | Over the limit the script stops with a non-zero status, prints no link, and says the link's length and the limit. It does not shorten the text | answer 37 (E) | yes |
| 4 | The limit is one constant, 6,000 characters for the whole link, until the principal's trial gives a figure | agent's proposal, from the probe in the proposal | yes |
| 5 | The link is `https://github.com/<base owner>/<repo>/compare/<base>...<head owner>:<branch>?quick_pull=1&title=…&body=…`; a `/` in a branch name is left as it is | uellue-bot/skills#15 and GitHub's two pages for the form; the `/` is an agent's proposal. Both are named unknowns | yes |
| 6 | Title and description are encoded as a form field: `+` for a space, every other character outside letters, digits, `-`, `_`, `.`, `~` percent-encoded as UTF-8. Python's `urllib.parse.quote_plus` does this (tried 2026-12-02: `a b+c&d#e` and a line break give `a+b%2Bc%26d%23e%0A`); no code of our own for it | GitHub's page ("Use `+` for spaces"); the library is the agent's proposal | yes |
| 7 | The inputs are: the base repository, the base branch, the head's owner, the head branch, the title, and a file with the description. Repository, owner and branch are checked against the characters GitHub and git allow in such names and refused otherwise | agent's proposal, for the guard | yes |
| 8 | The script appends the mark of an agent's draft as the description's last line, unless the description already ends with it | the mark is decided [D 53: 134]; that the script adds it is an agent's proposal; the wording is question s2-a | yes |
| 9 | The output is the link, and on separate lines the base repository, the base branch and the head, as plain text | uellue-bot/werkstatt#6 ("The hand-over names repository, base and head"); uellue-bot/skills#3, comment of 2026-11-22, where a link led to a merge into the fork | yes |
| 10 | Posting the comment on the fork's draft is the agent's act with `gh`, not the script's; the link is posted as a Markdown link, since a long link wraps in a terminal | uellue-bot/werkstatt#6; round 79 | yes |
| 11 | Python, standard library only, with the version guard the plugin's other scripts carry | the skills repository's pattern | yes |

## Questions

- **s2-a** The wording of the mark. Lean: the attribution line the plugin's pull request texts already end with, as `part-3.md`, section 3, leans. The build can start on the lean.
- **s2-b** Does the script refuse HTML comments and unseen characters, or only report them? Lean: refuse, with the line named. The build can start on the lean.
- **s2-c** The three named unknowns of the proposal. The build can start; the trials are tasks, and decisions 4 and 5 change with their outcome.

## Models

The script keeps something out, so by the plan's table: built on Opus 5.5, reviewed on Fable 5.2. It is small; if the principal reads it as code without a guard, Sonnet 5.5 builds it.

## What the skills repository asks of the builder

From `~/skills/CLAUDE.md`: the repository is public, so the script's text and tests name no other project and no security finding (the reason for refusing hidden text is given as "what the person cannot see in the form"); the script gets a test in `tests/` that fails without it; `./check.sh` is quoted for "ready"; no claim about Claude Code's behaviour is made, so none needs a source; a commit that serves a ledger row carries a `Ledger:` trailer, and no row of the ledger names this piece today, so none is owed unless the builder adds a row; "ready link" is a new term, so its entry for the plugin's `GLOSSARY.md` is proposed in the same pull request. That repository's Claude Code hooks do not run in a session started from the build machine's folder: the builder runs `python3 plugins/kaizen/scripts/version.py --stamp` and `./check.sh` by hand and says so.
