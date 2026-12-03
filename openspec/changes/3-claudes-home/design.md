# Design: Claude's home, the instruction text, the starter command

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change. Documentation is code.claude.com/docs/en, fetched 2026-12-02; the page is named at each statement.

## Context

- Tried by the principal, each once, on the smallest model: round 99 (a session started elsewhere with `--add-dir` does not load the checkout's `CLAUDE.md`; with `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` it does, without `@` imports); round 100 (the checkout's skills, agents and commands are listed with `--add-dir`); 2026-12-02 (answer 22 P, result C: with `--add-dir` and the project setting source left out, no skill, agent or command is listed). Not shown by the last: hooks, MCP servers, plugin keys, whether a file can be written.
- One real use exists: the build machine's sessions start in `~/claude-home` with `--add-dir` and all setting sources; they read and edit files of the checkouts and load that folder's `CLAUDE.md` (`design/plan.md`, section 11).
- This change adds a placing step to the enrolment (change `6-enrolment-machine-half`) and reads its parameter file. Piece 4 adds the reading helper's hook, its deny rules and its lines of instruction text in its own change, in the way decisions 2a and 2b give: `/etc/claude-code/managed-settings.d/40-werkstatt-reading-helper.json` and `enrolment/instructions.d/40-reading-helper.md`.
- The repository's rules come from the URL the enrolment is given as upstream. That may be the bot's fork (the principal, answer 78 P: "Warn, say what is what, but no refusal." [D 117: 296]). The rules then come from the fork's default branch, which the bot's token can write, so "the repository's rules as on the principal's main" does not hold for such a machine; the heading of that part says so, and so does the machine half (change `6-enrolment-machine-half`, decision 7a).

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The checkout is added with `--add-dir`, and the starter passes `--setting-sources user`, which leaves out `project` and `local`. | the principal, 2026-12-02 ("Yes, checkouts should go in with --add-dir") and round 16 ("It needs its own home folder, and use a feature that was called sth like --addDir to add the repo folder", `design/requirements.md`, 3.2.11); D 15, 16; answer 22 P, result C | the flag: no; the list of sources: yes |
| 2 | The settings go into the managed settings file, `/etc/claude-code/managed-settings.json`: owned by root, read whatever the setting sources are (see below), and read however `claude` is started. The check of the sheet found that plain `claude` in the checkout "loads none of Claude's home" (`part-3-check.md`, C9, B1); with the managed file the settings and the list of loaded files hold there too, though the checkout's own configuration then loads beside them. | proposal; L3-e is the security pass's proposal | yes |
| 2a | A later piece adds settings as a file of its own in Claude Code's drop-in directory, `/etc/claude-code/managed-settings.d/<NN>-werkstatt-<piece>.json`, placed by that piece's own step. Claude Code "merges `managed-settings.json` first, then every `*.json` file in the directory in alphabetical order"; lists such as `permissions.deny` combine, nested blocks merge key by key, a single value of a later file replaces an earlier one; hidden files and files that do not end in `.json` are ignored (`managed-settings.md`, "Split a file-based policy across teams", fetched 2026-12-02). So this piece's file stays equal to its template, and its step never rewrites another piece's settings. Three rules follow from the same page: the file is readable by all, since a file the operating system denies is skipped and the session starts without it; it is a JSON object, since a drop-in that cannot be parsed keeps every session from starting; a later piece does not set a single-valued key of this piece's template. This piece's step empties the directory of `*-werkstatt-*.json` before the later steps run, so that a piece dropped from the tree leaves nothing. Not tried: that hooks of two files both run (probe P4). | the review's V9; the directing session, 2026-12-02; the names are a proposal | yes |
| 2b | Instruction lines have no drop-in: the documentation names one managed file, `/etc/claude-code/CLAUDE.md` (`memory.md`), and the settings key `claudeMd`, a single value that a later file would replace. So a piece adds a fragment to the tree, `enrolment/instructions.d/<NN>-<piece>.md`, and this piece's step assembles them; a piece needs no step of its own for its lines. | the review's V9; the directing session, 2026-12-02; the names are a proposal | yes |
| 3 | The instruction text goes to `/etc/claude-code/CLAUDE.md`, one assembled file without imports. The second candidate is the user scope, `~/.claude/CLAUDE.md`, which the machine's user can write without `sudo`. | proposal; test P1 decides | yes |
| 4 | The starting folder holds nothing that Claude Code reads. It exists so that a session does not start in a repository's root. | rounds 15 and 16 (`design/requirements.md`, 3.2.11); D 15, 16 | yes |
| 5 | The repository's rules are copied from upstream's default branch at the enrolment; a session never replaces its own instruction text. **A trial:** a session that works on a repository's own `CLAUDE.md` reads its branch's version as a file and is steered by `main`'s until the principal merges; how that goes, in the skills repository above all, is looked at after the first try-out. | 23 E; the trial: the principal, answer 59 P ("yes let's try your lean, esp in skills we'll see how that goes.") | yes |
| 5a | **A trial:** after a merge that changes a repository's rules, the starter says at the next start that the placed rules are behind, and the principal runs the enrolment again from the workstation. | the principal, answer 58 P ("sounds about right, let's try that!") | yes |
| 6 | The token reaches `claude` from the starter command; without a token the starter stops and offers no login. | D 106: 265 (a trial); 31 E | yes |
| 7 | Names: `/opt/werkstatt/claude-home`, `/usr/local/bin/werkstatt-claude`, `werkstatt-loaded`. | proposal (25 O); the principal, answer 60 P: the names stay, since tab completion works | yes, one place each |
| 8 | No hook of the template can stop a session: `InstructionsLoaded` has no decision control, and the `SessionStart` hook only adds a line. The way back from a broken settings file is written first, in the README: remove the file with `sudo` and run the enrolment again. A walk found that a template whose hook blocks "blocks the session that would fix it" (`wt-09`, step 12). | proposal; `wt-09`, step 12 | yes |
| 9 | The kaizen plugin's standing instructions are taken from the plugin at its pinned commit, not by `/kaizen:update` in a session. A walk found the source unsaid (W10-19). | proposal | yes |
| 10 | The exception for a machine that develops a plugin is built with the first try-out: the parameter `plugin_dir` makes the starter add `--plugin-dir`. The condition is that the user is pointed to it: the starter's help text and the README name the option and when it is meant. Known against it and accepted: a skill of that folder which the principal starts by name arrives as the principal's request, and another machine on the same fork can push to the branch (`part-3-check.md`, A7). | the principal, answer 61 P ("if we can point the user towards that"); D 31: 95 | yes |
| 11 | **A trial:** the template holds `strictPluginOnlyCustomization: true`, which stops the VM user's own hooks, skills, agents and commands and keeps the installed plugins and Werkstatt's hooks (`probes.md`, "Second probe"); it is lifted where it gets in the way. `allowManagedHooksOnly` is not added: it added nothing beyond it in the probe and may stop a plugin's own hook. | the principal, `openspec/stage-3-answers.md`, entry 85 ("tighten what we reasonably can there ... and lift restrictions that turn out problematic in tests"); the directing session for the choice of key | yes |

## What this way keeps out, by the documentation

| Of the added checkout | Documented | Source |
|---|---|---|
| skills, commands, subagents | kept out: they "load through the `project` setting source, so they don't load when you exclude that source with `--setting-sources`" | `permissions.md`, "Additional directories grant file access, not configuration"; seen in result C |
| `CLAUDE.md`, `.claude/rules/` | kept out while the variable is unset | same section, its table; `memory.md`; seen in round 99 |
| hooks, MCP servers, other settings keys | not among what `--add-dir` loads: hooks and settings "load from the current working directory's `.claude/` folder", and `--setting-sources user` reads "neither the project's settings files nor its `.mcp.json`" | same page; a probe of 2026-11-30 for hooks and MCP servers |
| `enabledPlugins`, `extraKnownMarketplaces` | **not settled:** the table says these two keys do load from an added directory, and no page says that the project source governs them | same table; test P2 |

**What leaving the project source out does to Claude's home itself.** The starting folder's own `CLAUDE.md`, rules and `.claude/settings.json` are project files and are not read (`agent-sdk/claude-code-features.md`: `<cwd>/CLAUDE.md` loads when the sources include `project`; `memory.md`: "Project rules are skipped if you exclude `project`"). So nothing is placed there, and the build machine's stand-in, a `CLAUDE.md` in the starting folder, does not carry over.

**How the settings and the text then reach a session.** Managed settings are "read regardless" of the setting sources (`agent-sdk/claude-code-features.md`, "What settingSources does not control"; `managed-settings.md` for the path). The user scope is read because `user` stays in the list; the pinned plugins are installed at user scope. For the managed `CLAUDE.md` the documentation names the path and that it "applies to all users on a machine" (`memory.md`), and does not say whether it loads with the project source left out: test P1.

**Left out of the first template,** each named in `part-1.md`, section 4, or `part-3.md`, section 9 [S]: deny rules for `SendMessage` and `ListAgents`; `disableSkillShellExecution` and a list of known marketplaces; `autoMemoryDirectory` (the folder it names comes with piece 8); a stated permission mode; `switchModelsOnFlag` (D 70: 157; its values were not read); the command sandbox (24 E). None has a decision that names the setting, or it binds something not tried.

**Open, and not solved here:** a project's own skills, commands and hooks no longer reach a session, and "need a decided home" (`stepback/changes-to-sheets.md`, row 1.10; open item L4-c). For a plugin the exception of decision 10 is that home; for the rest there is none yet.

## Checked

`claude --help` (2.1.334): `--add-dir`, `--setting-sources <user, project, local>`, `--plugin-dir`. `settings-reference.md`: the four keys of the template with scope "Any file" and the value `"refuse"`. `hooks.md`: `SessionStart` with `additionalContext`; `InstructionsLoaded` with `file_path`, `memory_type` (`Managed` among its values) and `load_reason`, no decision control, its output discarded. `managed-settings.md`: the drop-in directory `managed-settings.d/` and its merge rules, quoted in decision 2a. Nothing here was tried by its writer: no session was started.

## Contradictions

`part-3.md`, section 8, has the repository's text reach a session "at the state of the working branch" and does not propose "instruction text only from `main` as merged, which would stop a project from working on its own instructions". The security pass (section 3a) and answer 23 E say the opposite, and the later holds; what is lost is the trial of decision 5.

## Questions for the principal

None is open. Answered on 2026-12-02 (`openspec/stage-3-answers.md`, 58 to 61): the two leans on the repository's rules are taken as trials (decisions 5 and 5a); the names stay (decision 7); the plugin exception is built with the first try-out (decision 10).

## Who builds, who reviews

`design/plan.md`, section 5: the templates and the starter keep a checkout's configuration out, so they count as code of a piece that guards. Opus 5.5 builds; the review is on Fable 5.2.
