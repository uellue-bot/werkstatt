# Design: Claude's home, the instruction text, the starter command

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change.

## Context

- What a session loads was tried three times by the principal, each once, on the smallest model: round 99 (a session started elsewhere with `--add-dir` does not load the checkout's `CLAUDE.md`; with `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` it does, without `@` imports); round 100 (the checkout's skills, agents and commands are listed with `--add-dir`); and 2026-12-02 (answer 22 P: with the checkout named in settings and no `--add-dir`, nothing of the three is listed and a file can be read; with `--add-dir` and the project setting source left out, nothing is listed either).
- One real use exists: the build machine's sessions start in `~/claude-home` with `--add-dir`; they load that folder's `CLAUDE.md` as project instructions and not the checkouts' (`design/plan.md`, section 11).
- This change adds a placing step to the enrolment of the change `d7-6-enrolment-seam` and reads its parameter file and `/etc/werkstatt/enrolment`. Piece 4 adds the reading helper's hook and its lines of instruction text in its own change.

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | **The checkout is named in `permissions.additionalDirectories`; no `--add-dir`.** The documentation says such a directory grants "file access only" and loads none of what `--add-dir` loads, which includes the two plugin keys `enabledPlugins` and `extraKnownMarketplaces` (`permissions.md`, "Additional directories grant file access, not configuration"). The other way, `--add-dir` with `--setting-sources` without `project`, is documented to keep out skills, commands and agents only; it also leaves out the project source for Claude's home itself, and no probe showed whether that folder's `CLAUDE.md` then loads. | proposal; both ways are named in `design/design.md`, section 1 [S], and probed by the principal (22 P) | yes |
| 2 | **The settings go into Claude Code's managed settings file**, `/etc/claude-code/managed-settings.json`. It is read however `claude` is started, is owned by root, and needs no trust dialog; `permissions.additionalDirectories` in a folder's own settings waits for that dialog (`settings.md`; open item L4-g, round 100). | proposal; L3-e is the security pass's proposal | yes |
| 3 | **The instruction text is `CLAUDE.md` in the folder the session starts in**, one assembled file without imports. That such a file loads is the one thing seen in real use. | proposal | yes |
| 4 | **The repository's rules are copied from upstream's default branch at the enrolment.** This follows answer 23 E and the plan's row. It sets aside a sheet's line (see "Contradictions"). | 23 E | yes |
| 5 | **Up to date after a merge:** the starter command compares and says; the enrolment, run again from the workstation, places. A session never replaces its own instruction text. | proposal (23 O) | yes |
| 6 | **The token reaches `claude` from the starter command**, not from `.bashrc` (decision 5 of the seam's change). Without a token the starter stops; it offers no login, since a login typed there is the principal's secret in a machine's window. | D 106: 265 (a trial); 31 E | yes |
| 7 | **Names:** `/opt/werkstatt/claude-home`, `/usr/local/bin/werkstatt-claude`, `werkstatt-loaded`. | proposal (25 O) | yes, one place each |

**Left out of the first template, each named in `part-1.md`, section 4, or `part-3.md`, section 9 [S]:** deny rules for `SendMessage` and `ListAgents` (the sheet wants a check first that subagents still work); `strictPluginOnlyCustomization`, `disableSkillShellExecution` and a list of known marketplaces (decision 1 keeps the checkout's skills out without them; they also bind the pinned plugins, which is not tried); `autoMemoryDirectory` (D 44: 117; the folder it names, a machine's private record, comes with piece 8); a stated permission mode and `denyInsteadOfPrompting` (no decision); `switchModelsOnFlag` for "ask each time" (D 70: 157: the setting exists, its values were not read); the command sandbox (24 E). The re-adding of the text after a summary is not built: the documentation gives `compact` as a reason for which instruction files are loaded again.

## Checked, and not

- `claude --help` (2.1.334, 2026-12-02): `--add-dir`, `--setting-sources <user, project, local>`, `--settings <file-or-json>`, `--plugin-dir <path>`.
- code.claude.com/docs/en, fetched 2026-12-02: `permissions.md` (the section named in decision 1; the table of what loads from `--add-dir`); `managed-settings.md` (`/etc/claude-code/managed-settings.json` on Linux); `settings-reference.md` (`permissions.additionalDirectories`, `crossSessionInbound` with `"refuse"`, `disableClaudeAiConnectors`, `disableRemoteControl`, `autoUpdatesChannel`, each with scope "Any file"; `strictPluginOnlyCustomization` with scope "Managed"); `hooks.md` (`SessionStart` with `additionalContext`; `InstructionsLoaded` with `file_path`, `memory_type`, `load_reason`, no decision control, its output discarded); `memory.md` (the variable; `/etc/claude-code/CLAUDE.md`).
- **Not verified, and the first tests of `tasks.md`:** that `permissions.additionalDirectories` is honoured from the managed file (the probe does not say which settings file it used; if not, the user settings of the machine's user take the key); that a file of the checkout can be written, and without a question at each edit; that hooks, MCP servers and plugin keys of the checkout stay out (documentation and a probe of 2026-11-30 for hooks and MCP servers only); that `InstructionsLoaded` has fired for the files of the start before the first reply; how `--plugin-dir` sits with the same plugin installed at its pin; the trust dialog of Claude's home at a first start, which stays (L4-g).
- The probe script of answer 22 is not in this repository. Nothing here was tried by its writer: no session was started.

## Contradictions

- `part-3.md`, section 8: the repository's text reaches a session "at the state of the working branch", and "Not proposed: instruction text only from `main` as merged, which would stop a project from working on its own instructions". The security pass (section 3a) and answer 23 E say the opposite, and the later holds. What is lost is put to the principal as p3-c.
- The glossary's starter command "starts `claude` … with the checkout added"; `design/design.md`, section 1, says "added with `--add-dir`". With decision 1 the checkout is added by a setting.

## Questions for the principal

- **p3-a** After a merge that changes a repository's rules: the starter says so at the next start, and you run the enrolment again from the workstation. Lean: yes. The build can start on the lean.
- **p3-b** The names and paths of decision 7, and the settings in `/etc/claude-code`. Lean: as proposed. The build can start on the lean.
- **p3-c** A session that works on a repository's own `CLAUDE.md` reads its branch's version as a file, and is steered by `main`'s until you merge. Lean: accept for the first try-out. The build can start on the lean.
- **p3-d** The exception for a machine that develops a plugin, as one parameter: needed for the first try-out? Lean: yes, since the skills repository is one of the three. The build can start on the lean; the scenario is dropped if you say no.

## Who builds, who reviews

`design/plan.md`, section 5: the templates and the starter command keep a checkout's configuration out, so they count as code of a piece that guards: Opus 5.5, reviewed on Fable 5.2. Werkstatt's own lines of the instruction text are text: written with the code, read by the reviewer as a session would read them.
