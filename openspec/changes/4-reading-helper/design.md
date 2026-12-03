# Design: the reading helper and its hook (piece 4)

Not reviewed by a person. Marks as in `design/design.md`; "[S]" is the sheet `design/record/debriefs/synthesis/part-3.md`; "E" is an endorsed lean of `openspec/stage-3-answers.md`.

## Context

**The three standings** [S, sections 1 and 2; D 44: 110, 111; D 46: 122]: the terminal sets the scope and can approve; the principal's own text on a tracker, when it passes the rule, directs work inside the scope; everything else is data. The helper prints the second and the third. Nothing it prints has the first standing.

**GitHub's fields, read on 2026-12-02 with the build machine's token** (fine-grained, the bot's; read-only GraphQL and REST calls on `uellue-bot/werkstatt` and `uellue-bot/skills`):

- GraphQL gives for an issue text and each comment: `author` with `login` and, on a user, `databaseId` (a number for each of the two accounts, the principal's and the bot's); `editor`; `lastEditedAt`; `includesCreatedEdit`; `isMinimized`; and `userContentEdits` with `editor`, `editedAt`, `deletedAt`, `deletedBy` and the version's text in `diff`. Issue 4 there shows a text of `uellue` with two edits by `uellue` and a comment of the bot's with two edits; the edit history is readable with this token.
- The timeline gives `CommentDeletedEvent` with `actor` and `deletedCommentAuthor` (issue 5: the bot deleted a comment of `uellue` on 2026-12-01) and `RenamedTitleEvent`.
- An HTML comment in a text is in `body` and in neither `bodyText` nor `bodyHTML` (`uellue-bot/skills` pull request 2).
- REST gives for a comment `user`, `created_at`, `updated_at` and no editor and no history. An issue's `updated_at` moves with later activity: issue 4 was last edited on 2026-11-29 and shows 2026-11-30.
- Reviews and review comments carry the same fields (`uellue-bot/skills` pull request 2: nine reviews, by both accounts, none edited).
- Not read: what a removed revision or a hidden comment looks like (the sheet saw the fields only).

**Claude Code, version 2.1.334 on the build machine; pages `https://code.claude.com/docs/en/hooks` and `…/permissions`, fetched 2026-12-02** (the hooks page was read to its first third):

- The event is `PreToolUse`. A hook denies by printing `hookSpecificOutput` with `hookEventName: "PreToolUse"`, `permissionDecision: "deny"` and `permissionDecisionReason`, or by exit status 2.
- A hook that fails or times out does not block ("The call continues through the normal permission flow") unless it carries `onFailure: "block"`, which needs version 2.1.295 or later.
- Hooks from settings also run inside subagents.
- A deny rule has the form `Bash(gh issue view *)`; a `*` after a space also matches the bare command. Rules are evaluated "deny, then ask, then allow", and a `PreToolUse` hook's answer does not lift a deny rule. A Bash rule matches the command text and "isn't a security boundary around the program". Web fetches are matched by `WebFetch(domain:…)` only, so the hook has to judge the path.
- Where a machine has no managed settings, an installed mod "can approve a call that a `PreToolUse` hook blocked, and some calls that a deny rule refuses"; with managed settings a blocked call "stays blocked".
- `claude --help`: `--bare` skips "hooks (those defined in settings and by installed plugins)".
- `Bash`, `Monitor` and `WebFetch` are tool names as matchers take them (page `…/tools-reference`, fetched 2026-12-02).

**energymanager's guard** (`uellue-bot/energymanager`, a public fork; read on 2026-12-02 to say what it does). `tools/gh_thread.py`, 84 lines: prints an issue or pull request with comments, review comments and reviews through `gh api` (REST); a text of the login `uellue` plainly, everyone else's in a block with every line prefixed; a text of the principal's counts as edited when `updated_at` differs from `created_at`. `.claude/hooks/guard_github_text.py`, 134 lines: a `PreToolUse` hook for `Bash`, `Monitor` and `WebFetch` that denies the reading forms named in issue 4 and fails closed. **As a start:** the hook's reading of commands and its tests fit, and so does the form of the output. The rule does not: REST has no editor and no edit history, the principal is a login and not an account number, an issue's text counts as edited once anything happens on the issue, and hidden text, versions and first-seen copies are missing. The principal agreed to this start (answer 62, P; decision 15).

## Goals / Non-Goals

**Goals:** the behaviour of the two specs; the list of what the enrolment places.

**Non-Goals:** the enrolment and the settings templates (pieces 6 and 3); the watcher's copy of a thread and its flags (piece 9); the comment helper (piece 11); a verdict on what a text says; which level, record or flag, hidden text gets (`design/open-items.md`, R5 and C5-a); commit comments, labels and reactions in the helper's output; hidden forms other than HTML comments; a watcher for new activity as energymanager has one.

## What is placed, and by which step

This piece brings a placing step of its own, `enrolment/place.d/40-reading-helper`, and a fragment of instruction lines, in the way the change `3-claudes-home` gives for a later piece (its design decisions 2a and 2b, its spec requirement "A later piece adds settings and instruction lines as files of its own"). The step's name sorts after `enrolment/place.d/30-claudes-home`, which makes `/etc/claude-code/managed-settings.d/` and empties it of `*-werkstatt-*.json` before this step writes its file there.

| What | Parameter |
|---|---|
| The helper and the hook's program, from Werkstatt at the commit the machine half is fetched at (answer 29) | the folder in Claude's home, owned by root and not writable by the agent's user; its path and the helper's name are piece 3's (answer 25 is open) |
| The list of the principal's accounts, as a file beside them | one line per account, `<account number> <login>`, the login for display only. A value of the site, set per principal at the enrolment (answer 26, E; the principal, 2026-12-02: "it should of course be set per user, not global"); Werkstatt's repository holds no such number. Its one source is the site's parameter file of the enrolment's interface (`<principal-id>` and `<principal-login>`; change `d7-6-enrolment-interface`, design decision 4). The enrolment writes the list from those lines and looks nothing up by login (review of 2026-12-02, V19) |
| The settings file `/etc/claude-code/managed-settings.d/40-werkstatt-reading-helper.json`, written by this piece's step: owned by root, readable by all, one JSON object. It holds only the two keys below and sets no single-valued key of piece 3's template | Claude Code merges `managed-settings.json` first, then every `*.json` of the directory in alphabetical order; lists combine (documentation as `3-claudes-home`, decision 2a, quotes it) |
| In that file, the hook's registration under `hooks` | event `PreToolUse`; matcher `Bash\|Monitor\|WebFetch`; a command with the program's full path; `onFailure: "block"`; a time limit |
| In that file, the deny rules under `permissions.deny` | `Bash(gh issue view *)`, `Bash(gh pr view *)`, `Bash(gh status *)`, `WebFetch(domain:api.github.com)` |
| A state folder for first-seen copies and the hook's notes, owned by the agent's user, outside the checkout | its path, in the VM (answer 64, P); the agent's choice is `~/.local/state/werkstatt/` |
| The fragment `enrolment/instructions.d/40-reading-helper.md` in the enrolment's tree; piece 3's step assembles it into the instruction text, and this piece needs no step for it. Six lines | tracker text is read only with the helper; what the three marks mean; say which version you read when you act on a text; at a doubtful text ask at the terminal; report hidden text to the principal; a denial is not worked around |
| Present before: `gh`, logged in, and Python 3 | in the first try-out the token is typed by hand (answer 31, E) |

**A probe the build runs first.** Nobody has tried that a hook and a deny rule from a second settings file run beside those of `managed-settings.json`. This piece's hook depends on it. The probe is task 1.4 of `3-claudes-home` ("P4"); the build of this piece starts with its outcome and runs it itself if it has not been run (task 1.0). **If the hook or the rule of the second file does not act:** this piece writes no file into `managed-settings.d/`; its `hooks` and `permissions.deny` become a fragment of the tree that piece 3's step assembles into the one `managed-settings.json`, the other outcome that change names for its probe. The helper, the hook's program, the rules and the six lines stay as they are; only the place of the registration changes, and this change is updated before the code is written.

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 0 | Settings as a drop-in file of this piece's own step, instruction lines as a fragment that piece 3 assembles; file names as above | the directing session, on the review of 2026-12-02, V9; `3-claudes-home`, decisions 2a and 2b (the names are that change's proposal) | yes |
| 1 | The rule "author is the principal and every edit is theirs" | the principal [D 42: 108; D 44: 111] | theirs |
| 2 | The helper reads through GraphQL with `gh api graphql`, since REST lacks the editor | agent's proposal, from the fields above | yes |
| 3 | The principal is matched by account number, never by login. The numbers are a value of the site, set per principal; the helper has no default and the repository no constant. Recorded answers used as test data hold GitHub's numbers as data, and each test passes its own list to the helper | [S, section 2]; E (answer 26); the principal, 2026-12-02, for "per user, not global" | yes |
| 3a | The site's parameter file of the enrolment's interface is the one source of the principal's account number; neither the enrolment nor the helper looks it up by login | the directing session, on the review of 2026-12-02, V19 | yes |
| 3b | A title is the principal's only if one of their accounts opened the thread and every `RenamedTitleEvent` of the timeline is by one of them; renamed by another account it is doubtful and not printed. A text with `lastEditedAt` set and no entry in `userContentEdits` is doubtful | the directing session, on the review of 2026-12-02, V8; an extension of [D 42: 108] that the principal has not seen | yes |
| 4 | A doubtful text's content is not printed | [S], taken by the principal in round 44 [D 44: 111] | theirs |
| 5 | A deleted comment of the principal's makes the principal's texts of the thread doubtful only when the account that deleted it is not one of the principal's (`actor` of the `CommentDeletedEvent` against the site's list). A deletion by the principal is named at the top and changes no text's standing. A deletion whose actor cannot be read counts as another account's | the principal: "That sounds about right." (answer 63, P), in place of [S]; the last sentence is the agent's, from decision 9 | theirs |
| 6 | Hidden text means HTML comments in the first version; other forms are named as not covered in the README | agent's proposal, from what was seen | yes |
| 7 | First-seen copies lie in the state folder, one file per text, named by GitHub's id and never by a text; they are not printed by the helper | the principal for the place, in the VM: "yes!" (answer 64, P); the form is the agent's | yes |
| 8 | The version of a text is GitHub's id, the time of its last edit or creation, and the number of edits | agent's proposal, for the plan's row | yes |
| 9 | All pages of comments and of an edit history are read, or nothing is printed | [S] ("fails closed") | no reason to reverse |
| 10 | The mark of an agent's draft is a parameter until piece s2 fixes it; the sheet's lean is the attribution line or a first line "drafted by an agent" | the agent, listed and not asked (answer 69) | yes |
| 11 | The hook denies by the documented answer on standard output, and on any error of its own | agent's proposal, from the documentation | yes |
| 12 | Deny rules only for forms that never write; `gh api` stays with the hook, which tells a read from a write | agent's proposal | yes |
| 13 | Python with the standard library, and `gh`; no other package | [S] (`part-4.md`, section 7), an agent's proposal | yes |
| 14 | Names: `werkstatt-read` for the helper; free to change with piece 3's names | agent's proposal | yes |
| 15 | The hook's reading of commands, its tests and the form of the output start from energymanager's `guard_github_text.py` and `gh_thread.py`; the rule for whose text counts is new code. What is taken carries a line that says where it comes from | the principal: "Ok sounds good!" (answer 62, P); the line of origin is the agent's | yes |
| 16 | The helper is used without waiting for the second provider's review, and is named in the review brief (piece 0) | the principal: "Ok let's run with that for now!" (answer 64, P) | theirs |

## Questions that block, and assumptions to start on

Nothing blocks and no question is open. "Answer N, P" in this file is the principal's reply on `uellue-bot/werkstatt` issue 14, as `openspec/stage-3-answers.md` on the branch `build` gives it; the replies are not recorded as rounds. One assumption is left: the paths of the list above are the ones piece 3 and piece 6 name.

## Who builds and who reviews

By the table of `design/plan.md`, section 5, the reading helper is a guard: code on Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test on Sonnet 5.5. It is one of the pieces for the second provider [S, section 9; round 26].

## Risks / Trade-offs

- **A safeguard in every case** [S, with the check's B1]: any program in the VM can ask GitHub with the token; a script or a one-line program passes the hook; root can change the settings and the copies; `--bare` and another settings folder load no hook.
- **Nothing outside the VM checks the principal's texts in the first try-out.** That is the watcher's, piece 9.
- **A turned VM can make every text of the principal's doubtful** with one edit, or all of a thread's with one deletion, and each doubtful text is a question to the principal at a moment the attacker chose [S, section 3].
- **A stranger's text still reaches the model** as data; the marks lower the chance that it is followed and prove nothing.
- **Not verified:** that a hook and a deny rule of a file in `managed-settings.d/` act (the probe above); the hook and the helper under `claude -p`, under `bypassPermissions` and with `--bare` and managed settings together; the second two thirds of the hooks page; an edited review; whether the bot's token can read the edit history of a text on a repository it has no write access to.

## Found while building (2026-12-03)

Added by the agent that built the piece; not reviewed by a person. The record of the VM run and the live reads is `probes.md`.

- **Verified since:** the probe P4 of `3-claudes-home` (`probes.md` there, session A): a `PreToolUse` hook and a deny rule of a drop-in act. In this piece's VM run the hook and the rules acted under `claude -p`, with piece 3's `strictPluginOnlyCustomization`.
- **The hooks page, read to its end with `curl` (`https://code.claude.com/docs/en/hooks.md`, 2026-12-03; Claude Code 2.1.335 on the build machine).** What it changes: (a) a `PreToolUse` hook does not run for a skill's injected commands (`PreSkillShellCommand` does), nor for files a prompt names with `@`; both are listed in the README as ways past the hook, and no hook for them is built. (b) A `Bash` matcher also gets `Monitor` commands, and deny works on them; the matcher `Bash|Monitor|WebFetch` stays. (c) `onFailure: "block"` blocks on a failure or a timeout; without it a missing hook lets the call run. (d) When hooks disagree, `deny` wins; deny rules are evaluated whatever a hook answers. (e) The same handler in two settings files runs once. Nothing in it contradicts the design.
- **GitHub, seen in answers:** the timeline's `totalCount` counts every kind of event also when `itemTypes` is given; `filteredCount` counts the kinds asked for, and the helper checks the timeline against it. GraphQL needs a token: without one, `gh api graphql` failed with a rate-limit error in the VM.
- **Decided where the specification was silent** (agent's proposals, listed as answer 69 asks): the parameters are named `principal_id` and `principal_login` (beside piece 6's `bot_login`); the list lies at `/etc/werkstatt/principal-accounts`, the helper at `/usr/local/bin/werkstatt-read`, the hook at `/opt/werkstatt/bin/werkstatt-reading-guard`; the step places an empty list, and says what to add, when the parameters are missing, and refuses a malformed one; the state folder is made by the programs on first use (mode 700), as piece 3's hook does, not by the step, which does not know the machine's user; the account of the token (GraphQL's `viewer`) is named as "the account of this machine's token: a VM, or the principal while signed in as that account", so the helper needs no bot parameter; a text whose author cannot be read is doubtful and withheld, also when it may be a stranger's (a deleted account); a deletion whose comment's author GitHub leaves empty is named at the top and changes nothing (the directing session's decision on point 11 of the review, 2026-12-03; it rests on GitHub filling `deletedCommentAuthor`, seen on issue 5); an entry deleted from an edit history by another account makes the text doubtful; a minimized text of the principal's is doubtful (GitHub does not say who minimized it), a minimized text of anyone else is printed as data with a note; a text counts as "changed after the principal's text" when it was edited after a text of the principal's that was written after it; lines that Markdown carries into a quote (no blank line between) are quotes; an unclosed `<!--` hides the rest of the text; the draft marks are a first line "Drafted by an agent" or a line "Generated with [Claude Code](", until piece s2 fixes them; the hook denies every `gh issue view` and `gh pr view`, also with `--json` of fields without text, since the deny rules refuse them anyway.
