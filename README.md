# werkstatt
Tools and infrastructure to coordinate agentic workflows

## Check

Run `./check.sh` before calling any change ready. It checks that every `[D …]` mark in `design/design.md` names a round that `design/record/debriefs/fmea-collection.md` has a heading for (only the round numbers, not the item numbers after the colon), that no other tracked Markdown file carries the heading of a design part, and it runs the tests in `tests/` and `shellcheck` on the tracked shell scripts.

On a failure it prints the file, the line and a "What to do" line, and exits non-zero. A passing run ends with `check.sh: all parts passed` and exit status 0. Only files git tracks are checked: untracked `.md` and `.sh` files are not, and the output says how many were left out (`git add` includes them). It needs `python3` and `shellcheck`; no hook or CI runs it for you.

## Which changed files run code: `bin/werkstatt-code-files`

Before you read a change that an agent wrote, this command tells you which of its files to read line by line. It points and clears nothing: a file it does not list can still hold a harmful line, and a listed file is not judged.

```sh
bin/werkstatt-code-files REPOSITORY BASE HEAD
bin/werkstatt-code-files ~/src/skills refs/remotes/origin/main refs/remotes/bot/some-branch
bin/werkstatt-code-files ~/mirror/skills.git refs/heads/main 3f2c1e9…
```

In a checkout, upstream's branches are `refs/remotes/<remote>/…`. A bare clone has no remote branches: its branches are `refs/heads/…` (`git -C REPOSITORY for-each-ref` lists them), or give commit ids. Full ref names cannot be confused with a tag of the same short name.

- `REPOSITORY` is a bare repository or a checkout; the command reads git objects only, checks out nothing and runs no hook, filter or program that the repository's configuration or `HEAD` names.
- `BASE` is upstream's `main`; `HEAD` is the commit to read. It compares the merge base of the two with `HEAD`, which is what a pull request's page shows.
- It prints the commits it used, one line when `BASE` declares no quiet paths (then every changed file counts as code), how many files changed and how many are quiet, and last the files that count as code, each with what happened to it (`added`, `deleted` or `modified`, and for a rename the path it came from or went to) and its reasons. Both paths of a rename are judged. When no file counts as code, the list reads `none`; when no file changed at all, `none, because no file changed`. Names from the repository are printed with bytes outside printable ASCII as `\xNN`.
- When `HEAD` does not contain `BASE` (upstream moved on since the branch began), one line says so and the comparison starts at the merge base; that is a note, not an error.
- Exit status 0 whether or not a file counts as code. Status 2, with no list: wrong arguments; a name that is not a commit or fits more than one ref (give the full ref name, such as `refs/remotes/origin/main`, or the commit id); or `HEAD` already part of `BASE`, which is what swapped arguments look like. Status 1, with no list: git failed.

**Declaring quiet paths.** A project declares the paths whose changes are text to read, not code that runs, with the git attribute `werkstatt-quiet` in `.gitattributes`, for example:

```
docs/**/*.md werkstatt-quiet
design/record/**/*.md werkstatt-quiet
```

Every file not declared quiet counts as code. The declaration is read from `BASE` only, never from `HEAD`, the repository's `info/attributes` or a user's attributes file, so a branch cannot declare its own files quiet; a change to any `.gitattributes` is itself listed. Only the plain form `werkstatt-quiet` makes a path quiet (`werkstatt-quiet=…` and `-werkstatt-quiet` do not).

- Use `dir/**/*.md`, naming the kinds of file that are text to read. A whole-folder declaration such as `dir/**` makes every type of file in that folder quiet, except the names and extensions listed below; any other file that a tool runs (an `.ini`, a `.toml` of another tool, a script without a known extension) then passes as quiet. That is the risk of whoever declares it.
- Write `dir/**`, not `dir/`, where you do declare a whole folder: in `.gitattributes` a pattern for a folder does not cover the files in it.
- Git ignores a pattern that starts with `!` in `.gitattributes`; you cannot exempt a file from a quiet folder that way.
- A file that `CLAUDE.md` includes with `@path` is not followed: if such a file lies in a quiet folder, it is quiet.

A quiet file still counts as code when:

- its name is `.gitattributes`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, `.mcp.json`, `Makefile`, `GNUmakefile`, `Justfile`, `Dockerfile`, `conftest.py`, `.envrc`, `.npmrc`, `package.json`, `pyproject.toml`, `tox.ini` or `.pre-commit-config.yaml` (in any folder, in any case), or it lies under a `.claude/` or `.claude-plugin/` folder;
- its name ends in `.sh`, `.bash` or `.py`.

It also counts as code when its file mode changed, it is executable, a symbolic link or a submodule; when it starts with `#!` (also after a byte order mark), is binary or larger than 8 MiB; when an added line holds 200 or more base64 or hexadecimal characters without a break; and, in any Markdown file (skills, commands, agents), when a `` !`command` `` or a ```` ```! ```` block changed, or the frontmatter changed in any key other than `name` and `description`. `bin/werkstatt-code-files --help` gives the full list.
