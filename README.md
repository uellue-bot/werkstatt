# werkstatt
Tools and infrastructure to coordinate agentic workflows

## Check

Run `./check.sh` before calling any change ready. It checks that every `[D …]` mark in `design/design.md` names a round that `design/record/debriefs/fmea-collection.md` has a heading for (only the round numbers, not the item numbers after the colon), that no other tracked Markdown file carries the heading of a design part, and it runs the tests in `tests/` and `shellcheck` on the tracked shell scripts.

On a failure it prints the file, the line and a "What to do" line, and exits non-zero. A passing run ends with `check.sh: all parts passed` and exit status 0. Only files git tracks are checked: untracked `.md` and `.sh` files are not, and the output says how many were left out (`git add` includes them). It needs `python3` and `shellcheck`; no hook or CI runs it for you.

## Starting a session in an agent machine: `werkstatt-claude`

In an agent machine that the enrolment has set up, start Claude Code with

```sh
werkstatt-claude                 # an interactive session
werkstatt-claude --resume        # any argument goes to claude unchanged
werkstatt-claude --help          # what it does; starts no session
```

not with plain `claude`. The session starts in Claude's home, `/opt/werkstatt/claude-home`, a folder that holds nothing, and gets the checkout with `--add-dir` and `--setting-sources user`. It reads and edits the checkout's files, but the checkout's `CLAUDE.md`, `AGENTS.md`, skills, agents, commands, hooks, MCP servers and settings do not steer it; a branch's `CLAUDE.md` is a file to work on, not an instruction.

**Its instructions** are one file the enrolment placed, `/etc/claude-code/CLAUDE.md`, owned by root, in three parts, each with its source and commit in its heading: Werkstatt's own lines (`enrolment/instructions.d/` of this repository), the kaizen plugin's standing instructions at the commit in `enrolment/kaizen.pin`, and the repository's `CLAUDE.md` as on upstream's default branch when the enrolment ran. When upstream is the bot's fork, the heading of the last part says so. The repository's text is last and runs to the end of the file; its headings are moved three levels down, so that none can pass for a heading of Werkstatt's parts. That is done line by line, without following Markdown's grammar: every line break becomes a plain one, invisible characters such as U+200B are removed, every line whose first `#` comes after nothing but characters that are not ASCII letters or digits gets `###` more, and so does every run of one to three `#` after such a character and before a space (in code blocks too, where a `# comment` becomes `#### comment`), a line of only `=` or `-` is escaped with `\`, and the `<` of an HTML heading tag becomes `&lt;`. Every `@path` in it, anywhere in a line (an import, which can name a file the machine's user writes), is placed as it is, and the enrolment's output names it. The settings are in `/etc/claude-code/managed-settings.json` (and files of later pieces in `/etc/claude-code/managed-settings.d/`); Claude Code reads them however it is started.

**The first reply** shows the output of `werkstatt-loaded SESSION-ID` for the session's own id, which a hook tells the session at its start: the instruction files the session loaded. Expected is one line, `placed /etc/claude-code/CLAUDE.md (Managed, session_start)`. A line marked `UNEXPECTED`, such as the checkout's `CLAUDE.md` or `~/.claude/CLAUDE.md`, is a file the enrolment did not place: the session was started another way, or something was added; look before you go on. `No list was recorded for session …` means the list is missing, not that nothing was unexpected. `werkstatt-loaded` without an id lists the sessions that recorded a list. The lists lie in `~/.local/state/werkstatt/instructions-loaded/`, which the machine's user, and every command a session runs, can write: they show a mistake, not an attack.

**What a session loads, and from where.** A session started with `werkstatt-claude` takes in these, and nothing of the checkout's configuration:

| What | Where | Who can write it | What decides whether it loads |
|---|---|---|---|
| Werkstatt's lines and the kaizen plugin's standing instructions | `/etc/claude-code/CLAUDE.md` | root, by the enrolment | always loaded |
| The repository's rules | the same file, its last part: `CLAUDE.md` of upstream's default branch, copied at the enrolment | root; the text comes from whoever can merge upstream (the bot, when upstream is its fork) | always loaded; changes only when the enrolment runs again |
| The placed settings | `/etc/claude-code/managed-settings.json` and `managed-settings.d/` | root | read however `claude` is started |
| The checkout's `CLAUDE.md`, `AGENTS.md`, rules, skills, agents, commands, hooks, settings, MCP servers | the checkout | the session and the machine's user | not loaded: `--add-dir` with `--setting-sources user`, and the placed `env` holds `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=0` |
| The user's own `settings.json`, `CLAUDE.md`, rules | `~/.claude/` | the machine's user, and every command a session runs | loaded (the `user` source); hooks in that `settings.json` do not run (`strictPluginOnlyCustomization`), and the placed `env` wins over its `env` for the three variables it sets (`CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`, `CLAUDE_CODE_SHELL_PREFIX`, `CLAUDE_CODE_PLUGIN_DIRS`) |
| The user's own skills, agents, commands | `~/.claude/skills/`, `agents/`, `commands/` | the same | not loaded while the placed settings hold `strictPluginOnlyCustomization` (a trial) |
| The plugins, such as kaizen | `~/.claude/plugins/`, installed at user scope | the machine's user | loaded when `enabledPlugins` in `~/.claude/settings.json` names them; with `plugin_dir`, the checkout's copy instead |
| Auto memory of Claude's home | `~/.claude/projects/-opt-werkstatt-claude-home/memory/` | the machine's user, and every session | loaded, its `MEMORY.md` |
| Settings served by claude.ai | the account whose token the machine holds | that account's administrators | above the placed file: see below |

`werkstatt-loaded SESSION-ID` shows, after the session's instruction files, what `~/.claude/` holds of these kinds, with dates and whether the placed settings let each load, and then the auto memory: each file's size, date and lines, and the first lines of `MEMORY.md`. Auto memory stays on, so that a machine can hold notes across its sessions. Every session loads `MEMORY.md` and may write to it; review it now and then and move what should last to its proper place, the machine's instruction text or the project's documentation.

**Settings served by claude.ai.** An organization can serve settings to its members' Claude Code from the claude.ai admin console. They rank above the placed file: when the account whose token the machine holds is served any, Claude Code uses them and ignores `/etc/claude-code/managed-settings.json`, apart from a few keys such as `env`, which it merges per variable (Claude Code's documentation, `managed-settings.md`, "How Claude Code combines managed sources", read 2026-12-03). That works as designed; Werkstatt does nothing against it. To see which source is in force, type `/status` in a session and read the `Setting sources` line: `Enterprise managed settings (file + drop-ins)` means the placed files, `(remote)` means settings served by claude.ai, and a `Skipped sources` line names a source that was found and not used (the same page, "Read the source in /status"). The account whose token goes into agent machines should serve none, unless you mean it to.

**When the rules are behind.** Before the session starts, `werkstatt-claude` compares upstream's `CLAUDE.md` with the placed one. After a merge that changed it, one line says `the placed rules are behind`, with both commit ids and the command to run on the workstation, `devvm -n VM setup-dev`, which runs the enrolment again. The session still starts, with the placed rules. A line `could not compare` means upstream was out of reach; the session starts all the same. A session that edits `CLAUDE.md` on its branch keeps working by the placed rules until you have merged and run the enrolment again.

**No Claude token.** The token is read from `~/.config/werkstatt/claude-oauth-token`. Without it, `werkstatt-claude` starts no session and no login, and says to hand a token over from the workstation with `devvm -n VM setup-dev --claude-token-file FILE` (a token from `claude setup-token` there).

**Developing a plugin in the checkout: `plugin_dir`.** Only for a machine whose work is a Claude Code plugin that lives in its checkout, such as the kaizen plugin in a checkout of the skills repository, and for no other machine. Add the line

```
plugin_dir=plugins/kaizen
```

to the enrolment's parameter file on the workstation (the file `DEVVM_ENROL_PARAMS` names in `~/.config/devvm/site.env`; the folder is given relative to the checkout) and run the enrolment again. `werkstatt-claude` then adds `--plugin-dir CHECKOUT/plugins/kaizen` and says so in one line before the session starts. That copy takes the place of the pinned plugin of the same name, so the plugin's skills, agents, commands and hooks come from the work branch, which the session itself edits: a skill of that folder that you start by name runs as your request.

**A broken settings file.** A file in `/etc/claude-code/` that is not a JSON object keeps every Claude Code session in the machine from starting. Remove it with `sudo rm` in the machine and run the enrolment again from the workstation.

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

## Updating the workstation: `werkstatt-update`

Werkstatt and devvm run on your workstation from two clones, `~/.local/share/werkstatt` and `~/.local/share/devvm` (under `$XDG_DATA_HOME` when you set it). They move only when you run `werkstatt-update`: Werkstatt installs no timer and no hook, and a pull request merged into `main` changes nothing on the workstation.

**A release** is the tip of the branch `stable` of a repository (`uellue/werkstatt`, `modama-rdm/devvm`). Only the principal moves `stable`, after the checks of a release; until a repository has a branch `stable`, a plain update stops for its clone with "no branch stable".

### First install, once, by hand

Not into `~/werkstatt/`: that name is taken by the private records.

```sh
git clone --no-checkout https://github.com/uellue/werkstatt ~/.local/share/werkstatt
git -C ~/.local/share/werkstatt checkout --detach refs/remotes/origin/stable
mkdir -p ~/.local/bin
ln -sfn ~/.local/share/werkstatt/bin/werkstatt-update ~/.local/bin/werkstatt-update
```

devvm, where it is not yet a clone under `~/.local/share/devvm`:

```sh
git clone --no-checkout https://github.com/modama-rdm/devvm ~/.local/share/devvm
git -C ~/.local/share/devvm checkout --detach refs/remotes/origin/stable
ln -sfn ~/.local/share/devvm/devvm ~/.local/bin/devvm
```

`--no-checkout` keeps `main`, which is not a release, from ever being checked out; the full name `refs/remotes/origin/stable` cannot be taken for a tag of the same short name. devvm's `install.sh` is left out on purpose: the link is all it adds here. Where devvm is already a clone under `~/.local/share/devvm` on a branch, do nothing by hand: `werkstatt-update --status` calls it a candidate, and the first plain `werkstatt-update` takes it to the release. `~/.local/bin` must be on your `PATH`.

**While nothing is released yet**, the first install is itself a candidate. Clone as above; then, once the planned checks (see "Trying a candidate" below) have run on the commit you were given:

```sh
git -C ~/.local/share/werkstatt remote add --no-tags candidate https://github.com/uellue-bot/werkstatt
git -C ~/.local/share/werkstatt fetch candidate
git -C ~/.local/share/werkstatt checkout --detach FULL-COMMIT-ID
```

and the same for devvm with `https://github.com/uellue-bot/devvm`. Until `stable` exists, `werkstatt-update --status` names the clone a candidate and says that `origin` has no branch `stable`; from the first release on, a plain `werkstatt-update` moves it there.

### Updating: `werkstatt-update`

```sh
werkstatt-update
```

It asks nothing. For devvm, then werkstatt, it fetches only the branch `stable` of the clone's remote `origin`, checks out its tip detached, with git's hooks, filters and file system monitor switched off, and prints one line per clone: the commit it moved from and to, with the new commit's subject and the remote's address, or that it is already at the release. Update devvm with `werkstatt-update`, not with `devvm update`.

When the address git really uses for `origin` (after any `url.*.insteadOf` of your git configuration) is not the project's repository (`https://github.com/uellue/werkstatt` or `https://github.com/modama-rdm/devvm`, over https or ssh), a line starting `NOT the project's repository:` comes first and names it; the update goes on, since you may point a clone at a mirror or a fork on purpose. The command's own file and your git configuration are outside any promise it makes: whoever can write them decides what the command does.

It stops for a clone, leaves it where it is, says why and ends with status 1, when:

- tracked files in a clone at a release are changed (it names them; a clone at a candidate is replaced instead, see "The way back"; untracked files are left alone and do not stop it, unless the release would overwrite one);
- `origin` has no branch `stable`, or the fetch fails;
- an untracked `.gitattributes` lies anywhere in the clone, or a `.git/info/attributes`: either changes what a checkout writes (line ends, encodings);
- `git fsck` finds an object in the clone that is not what its id says, or one that is missing: code that ran in the clone can replace an object under its id, and git would trust it. Then nothing is said of where the clone stands, and the line names `--replace-clone` (below). `git fsck` reads every object of the clone on each run;
- the new tip of `stable` does not contain the release the last plain update took: `stable` moved backwards or sideways, or code that ran in the clone (a candidate's) changed the command's record of it, and the command cannot tell which. The line gives the command that takes the new tip as the release.

After the checkout it compares the clone's files with the release once more. Where they differ, the clone's objects are not what their ids say (code that ran in the clone can plant them): the line starts with `STOPPED after the checkout`, names the files, and the status is 1; do not run code from that clone.

The other clone is still handled. A stopped clone's line ends with the commit it stays at and whether that is the release, an older release or a candidate, judged against the tip of `stable` fetched in the same run; when the fetch failed, it says that this is not known.

Where a stop names a state the command cannot explain (files that differ from the commit although `git status` shows no change, or its record of the release changed), the way out is

```sh
werkstatt-update --replace-clone werkstatt
```

(or `devvm`). It makes a fresh clone of the release beside the clone, from the address of its `origin`, as the first install does, checks it and swaps it in. The old clone is kept beside it as `werkstatt.old-<short id>-<date>`, with any changed and untracked files; nothing is deleted, and the line says where it is. Remove it when you no longer need it. Of the old clone only the addresses of `origin` and `candidate` and the commit of `HEAD` are read, as files; no git command runs in it. `candidate` is added to the fresh clone again.

The swap is two renames. If the command is interrupted between them, no clone lies at `~/.local/share/werkstatt` (or `…/devvm`): the old one is then `werkstatt.candidate-<short id>-<date>` or `werkstatt.old-<short id>-<date>` beside it (without the short id where it could not be read), and the fresh one `werkstatt.new-<random letters>`. Put the old one back, for example `mv ~/.local/share/werkstatt.old-1a2b3c4-2026-12-03 ~/.local/share/werkstatt`, and run `werkstatt-update` again; the `.new-` folder can be removed.

It takes no commit, branch or other name: `werkstatt-update 3f2c…` is refused. A commit that is not a release goes by `--candidate`.

### Release or candidate: `werkstatt-update --status`

```sh
werkstatt-update --status
```

It moves nothing. Per clone, after fetching `stable`: `release` when the clone's commit is the tip of `stable` or an ancestor of it (and whether a newer release exists), or `candidate: not on stable of origin …` otherwise. A candidate that `stable` later contains reads as a release from then on.

While a candidate of Werkstatt is checked out, this command is the candidate's own code. Git's own test does not depend on it:

```sh
git -C ~/.local/share/werkstatt fetch origin stable
git -C ~/.local/share/werkstatt merge-base --is-ancestor HEAD refs/remotes/origin/stable && echo release || echo candidate
```

### Trying a candidate

A candidate is a commit that is not a release: a pull request on the bot's fork before it is merged, or a commit merged into `main` and not yet released. The preferred place to try one is a VM; trying it on the workstation is your call. Add the bot's fork once as the remote `candidate`:

```sh
git -C ~/.local/share/werkstatt remote add --no-tags candidate https://github.com/uellue-bot/werkstatt
werkstatt-update --candidate werkstatt FULL-COMMIT-ID
```

`NAME` is `werkstatt` or `devvm`; the commit is given by its full id (40 hexadecimal digits) and must lie on a branch of `origin` or `candidate`. The command then lists the planned checks: the repository's check, a review by an agent that did not write it, the hallway test and the tests of the whole. It cannot see whether any of them ran on that commit; it takes your word. Type `yes` at the terminal to move the clone; any other answer, or no terminal, moves nothing.

**The way back** is a plain `werkstatt-update`. It takes a clone at a candidate back to the release without asking, and its line gives the candidate's full id, so that `werkstatt-update --candidate NAME ID` returns to it. The candidate's code ran as you and could have changed anything in the clone's `.git`, so the clone is not repaired in place: a fresh clone of the release is made beside it, as the first install does, checked and swapped in. The old clone is kept beside it as `werkstatt.candidate-<short id>-<date>` (or `devvm.…`), with any changed and untracked files it held; nothing is deleted, the line says where it is, and you remove it when you no longer need it. The links in `~/.local/bin` lead to the fresh clone, since they name the clone's path. Updating for one clone thus ends a candidate of the other. By hand, without this command: `git -C ~/.local/share/werkstatt fetch origin stable`, then `git -C ~/.local/share/werkstatt checkout --detach refs/remotes/origin/stable`. By hand, write the full name `refs/remotes/origin/stable` wherever you check out or compare, and add the fork with `--no-tags`: the fork can hold a tag `origin/stable` at a commit of its own, and git takes a tag before a remote branch of the same short name.

`werkstatt-update --help` gives the full description. Exit status 0 means done; 1, a clone stopped or a candidate was not taken; 2, wrong arguments.
