# Review of the fifteen specifications and five briefs of the first try-out

Reviewed at `97f06b1` of `/home/dev/werkstatt` (branch `build`), against devvm at `2649ab5` and skills at `a5cecd4`. Written by a reviewing agent (Claude Code, Fable 5.2) that wrote none of the texts. Not reviewed by a person.

## For people

Twenty findings: 2 block the build, 9 should be fixed before the principal reads the tops, 9 can wait for the build.

- **V1** d3's trust question can be passed: the content that is unpacked and run on the workstation is not the content whose id was trusted. Tried and confirmed.
- **V2** Nobody specifies that a project cannot undo the agent mark: d2 hands it to d7, d7 says it is d2's. It cannot be met by restoring settings, because a project's `.devvm/` is shell code. It needs the principal's word on whether an agent machine may be made from a checkout at all.
- **V3** d7 writes `devvm create --agent NAME`, d3 writes `devvm -n VM create --from REMOTE`. The command of the first try-out needs both and is specified nowhere.
- **V4** d3 no longer enforces "a VM is created from the principal's repository, never the bot's fork", and its top does not tell the principal. Pieces 3 and 6 then take the fork as upstream.
- **V5** The agent mark fails open: a `create` that stops between making the VM and writing the mark leaves an ordinary VM.

Verdicts on the three open scope points:

- **d2:** withdraw it; build its one line with d7.
- **"A project's `config.env` cannot undo the mark":** not specified today and not achievable as worded; see V2 for what would hold.
- **`devvm setup`'s "exists, overwrite?":** drop the question (V10); d7's own test of a second run cannot pass while it stays.

Nothing found in: `c-check-script`, `s1-issue-references`, `s2-ready-link`, the briefs `0`, `s1`, `s3`. Brief `d10` and brief `r` each appear in one finding (V17, V6).

## For agents

### What was read

- In full: `design/README.md`, `design/design.md`, `design/plan.md` sections 3 to 7, `openspec/stage-3-answers.md`, `openspec/config.yaml`; every file of all fifteen changes; the five briefs.
- In part: `/home/dev/devvm/devvm` (lines 1 to 320, 386 to 515, 700 to 940, 1085 to 1175, 1340 to 1503), `defaults.env`, `install.sh`; `guest/setup-dev.sh` and `plugins/kaizen/scripts/commit_check.py` of skills by search only. `plan.md` sections 1, 2 and 8 to 12 were not read.
- Line numbers of the changes are per file and were derived from a numbered listing of several files at once; a line may be off by one or two.
- Not verified by me, and stated as checked by their writers: Claude Code's setting names in piece 3 (`crossSessionInbound`, `disableClaudeAiConnectors`, `disableRemoteControl`), the hook key `onFailure: "block"` and the event `InstructionsLoaded` in pieces 3 and 4, GitHub's GraphQL fields in piece 4. `claude --help` (2.1.334) does list `--add-dir`, `--setting-sources`, `--plugin-dir`, `--bare` and `update|upgrade`.
- Line numbers the changes give for devvm's script were spot-checked and hold (d3: 215 to 218, 301 to 304, 836; d7: 732 to 737, 1443 to 1458, 1165, 822 to 824; d4: 296, 475 to 482; d6: 1089 to 1104, 1427; d10's table). One is off by one: `META_URI` is at line 531, d7's design says 530.
- Brief s3's figures hold: `git rev-list --left-right --count origin/main...origin/kaizen-0.6.2` gives `2 24`, head `b1088f9`.

### Blocks the build

**V1. d3: the unpacked definition is not the trusted content.**
- Where: `d3-create-from-remote/design.md`, decisions 1a and 3 (lines 16 and 24); spec, "a remembered answer holds for one content of one remote".
- What is wrong: trust is tied to git's tree id of `.devvm/`, and the files are produced by `git archive REV .devvm`. `git archive` of a commit applies `export-subst` and `export-ignore` from `.gitattributes`, also from the one at the repository's root, which is outside the tree id; `export-subst` fills `$Format:…$` with fields of the commit, such as its message. So the commit, which the specification says does not matter ("whatever the commit"), decides what is sourced.
- Example: the trusted `.devvm/commands.sh` holds the comment `# stamp: $Format:%b$`, and the root `.gitattributes` holds `.devvm/commands.sh export-subst`. A later commit changes no file of `.devvm/`; its message body is a line of text and then `echo INJECTED-ON-WORKSTATION`. `create --from` asks nothing, and the unpacked `commands.sh` holds the injected line as code. A remote the person once said "yes" to (a fork included, see V4) then runs code on the workstation with any later commit message.
- Verified in the scratchpad (git 2.47.3):
  ```
  tree ids: c03255553d95d8cfc855b4fe0879dd68f28939cb c03255553d95d8cfc855b4fe0879dd68f28939cb
  --- git archive HEAD .devvm:
  # stamp: harmless
  echo INJECTED-ON-WORKSTATION
  --- git archive <tree id of .devvm>:
  # stamp: $Format:%b$
  ```
  The same output came from a bare clone.
- Fix: unpack the trusted tree by its id (`git archive <tree id>`: no commit, so no substitution, and only attributes inside the tree apply, which the id covers), then check the result against the tree id before anything is sourced. Add the case above as a harmless input and a scenario. Also refuse entries of `.devvm/` that are not regular files or folders (a link `commands.sh -> /some/host/path` is covered by the id only as a path, not as content), or show them in the question as links.

**V2. d7, d2, d3: nobody specifies that a project cannot undo or fake the agent mark, and it cannot hold as worded.**
- Where: `d2-site-lock/design.md`, "Seam with d7" (line 29) and proposal line 48 hand it to d7; `d7-devvm-agent-machine/proposal.md` line 23 says "The lock that keeps a project's `config.env` from setting `DEVVM_AGENT_DEFAULT` is piece d2's"; d7's spec, scenario "Both options, or the default from elsewhere" (lines 17 to 20) says the line "is ignored and devvm says so" without a way. `d3-create-from-remote/design.md` line 48 asks d7 "whether `create --agent` without `--from` is refused"; d7 does not answer. Answer 5 E (an agent machine is not made from a checkout) is taken up by no specification.
- What is wrong: `config.env` and `commands.sh` are sourced as shell code in devvm's own process (script lines 215 to 218, 301 to 304; read). Saving a value after `site.env` and restoring it later, as lines 214 and 219 do for the limits, holds against an honest file only. A sourced file can define a function `virsh` that answers the mark's query, set `DEVVM_LIBVIRT_URI` so that the mark is read from another libvirt, or change `DEVVM_MOUNTS` after any check.
- Example: an agent machine is made in a checkout of the bot's branch, as d7 allows today. That branch's `.devvm/commands.sh` defines `virsh() { … }` so that `devvm ssh -A` finds no mark and forwards the agent, or `setup-dev` copies the principal's identity and the shared token.
- Fix (needs the principal's word, since it changes d7's approach): `create --agent` requires `--from`, so that an agent machine always has a stored definition whose content was trusted (d3, decision 6); the mark is read right after the name is known and before any project file; for a marked VM the current folder's `.devvm/` is never sourced. The texts then say plainly what holds: a trusted definition is code on the workstation and can do anything, so the guard is d3's question, not a restore of settings. The same holds for the `DEVVM_ENROL_*` lines (d7 spec lines 107 to 110): d7 covers a project, d4 covers a project and the environment for its line; make both the same.
- Inferred from the code read; nothing was run.

### Fix before the principal reads

**V3. d7 and d3: two forms of the same command.**
- Where: `d7-devvm-agent-machine/specs/…/spec.md` line 5 (`devvm create --agent NAME`, `devvm create NAME`); `d3-create-from-remote/specs/…/spec.md` line 11 and design decision 8 (`devvm -n VM create --from REMOTE`, "`-n VM` is required"); `6-enrolment-machine-half/tasks.md` line 6 uses "`devvm create --agent` from the sandbox's remote".
- What is wrong: d7 makes the VM's name an argument of `create`; devvm today takes it only by `-n` before the command (script lines 158 to 166, 836 to 840), and d3's start-up order (decision 6) needs the name before the command is parsed. The command the first try-out starts with, an agent machine from a remote, is written in neither form.
- Example: the "try this" page cannot say whether to type `devvm -n w1 create --agent --from URL` or `devvm create --agent w1 --from URL`; two builders in two worktrees will build both.
- Fix: one form in both changes. `-n VM create --agent --from REMOTE` keeps devvm's convention and d3's start-up order; answer 76's `NAME` reads as the VM's name, not as a new argument. Add one scenario with both options together.
- Verified by reading both specs and the script.

**V4. d3: a decided line of the design is dropped, and the top does not say so; pieces 3 and 6 inherit it.**
- Where: `d3-create-from-remote/design.md`, "Not solved here" (line 37): "A VM is created from the principal's repository, never the bot's fork" (D 27, 31, 34) "is no longer enforced by devvm". The proposal's part for people (lines 5 to 7) says only "no list of remotes". `d7-6-enrolment-interface` spec line 16: `--upstream` is "the remote the machine was created from". `3-claudes-home` spec line 23: the repository's rules come from "the upstream repository at the head of its default branch". `6-enrolment-machine-half` spec lines 88 to 91: a commit is "from upstream" if a remote-tracking ref of that remote reaches it.
- What is wrong: answer 51 and 75 replaced the list by a question; they do not say that a fork may be the source. d3's own "Why" names the case in which a person will type the fork ("the command that continues unfinished work names the fork").
- Example: `create --from https://github.com/uellue-bot/x` and a "y". The fork's `main` now supplies the session's `CLAUDE.md`, and `werkstatt-incoming` passes every commit on the fork as "from upstream" with status 0.
- Fix: put it to the principal in d3's top, with the choices: accept as part of the trial; or the question says in words when the remote's owner is not one the workstation has trusted before; or the enrolment's upstream is given apart from `--from`. Whatever is chosen, d7-6's I3 says where `--upstream` comes from, and piece 6 gets a scenario "upstream is the fork".
- Inferred by reading the four texts together.

**V5. d7: the mark fails open, and d7 calls itself "not a guard".**
- Where: `d7-devvm-agent-machine/design.md`, decision 9 (line 20); spec lines 22 to 25 ("A VM without it is an ordinary VM"); proposal line 30 ("Not a guard"); design line 44 (Sonnet builds).
- What is wrong: today `create` writes its metadata after `virt-install` has started the VM (script lines 896 to 909), and `vm_workspace` reads metadata with errors hidden (`2> /dev/null`, lines 804 to 807). Built the same way, a `create --agent` that is interrupted or whose `virsh metadata` fails leaves a running VM without a mark, and a read that fails looks like "no mark". Both mean an ordinary VM: `ssh -A` allowed, identity and shared token placed by `setup-dev`.
- Also: since d2 handed over "an agent machine shares nothing", d7 is the piece that keeps the principal's identity, token and folders out. By `plan.md`, section 5, that is code of a piece that guards (Opus, review on Fable), and the proposal owes a harmless input for sharing, not only for `DEVVM_ENROL_SCRIPT`.
- Fix: requirements and scenarios: if the mark cannot be written, `create` removes what it made and fails; a mark that cannot be read stops the command, it is not "ordinary"; after `reset` the mark is still there (libvirt restores the domain's definition from the snapshot; one e2e step). Change the model class.
- Inferred from the code read; nothing was run.

**V6. "A remote the workstation trusts (piece d3)" means nothing any more.**
- Where: `d7-6-enrolment-interface/specs/…/spec.md` line 14 (row I1); `d7-devvm-agent-machine/specs/…/spec.md` lines 102 to 104; `d7-devvm-agent-machine/proposal.md` line 30 ("`.devvm/` is read from a trusted remote only (piece d3)"); `briefs/r.md` line 36 ("devvm's trusted remotes (pieces d2, d3)"). d3's design line 48 already says so.
- What is wrong: d3 has no list; its trust is an answer for one content of one remote's `.devvm/`. The scenario "A remote that is not trusted … `setup-dev` stops before it fetches" cannot be built or tested. The proposal's sentence is also wrong for a checkout, whose `.devvm/` runs unasked (d3-c).
- Fix: I1 and d7 say what holds: `DEVVM_ENROL_REMOTE` is the site's own line and the commit is a full id, so the content is fixed by the id; drop "trusts". Brief r drops step 10's first list.
- Verified by search: `grep -rn 'trusted remotes\|workstation trusts' openspec/changes openspec/briefs`.

**V7. d4: a quotation of the principal that is not in the answers.**
- Where: `d4-ssh-options/design.md` line 33, decision 7: the principal ("a one-line warning is fine").
- Verified: `grep -rn "one-line warning is fine" /home/dev/werkstatt --include=*.md` finds only this line. The answers file has "Warning on `-A` would be enough IMO." (49).
- Fix: quote answer 49, or mark the line as the agent's.

**V8. Piece 4: the standing of a title is not specified.**
- Where: `4-reading-helper/specs/tracker-reading/spec.md`, lines 10 and 26: every text gets one of three marks; a text is the principal's when author and every entry of its edit history are theirs. The design (line 12 of `design.md`) notes that a title's changes are `RenamedTitleEvent`s of the timeline, not entries of an edit history.
- Example: the principal opens an issue "Do not deploy to the PC yet". The bot's account, owner of the working tracker, renames it to "Deploy to the PC". Author and text are unchanged, so an implementer following the requirement prints the title as the principal's.
- Fix: a requirement and a scenario: a title is the principal's only if they opened the issue and every rename is theirs; otherwise it is doubtful, with who renamed it. Worth adding beside it: a text whose `lastEditedAt` is set while its history is empty is doubtful.
- Inferred from the specification and the fields its design lists.

**V9. Pieces 3 and 4 do not agree on who writes the settings and the instruction text.**
- Where: `3-claudes-home/specs/claudes-home/spec.md` lines 12 to 19 ("the template SHALL hold exactly the keys of the scenario"), line 23 (the text is assembled "from three parts") and tasks 1.6 ("the placed settings equal the template"); `4-reading-helper/design.md` lines 38 to 46: the hook's registration, four deny rules and six lines of instruction text go into the same settings and text, "piece 3 carries" them; `6-enrolment-machine-half` has piece 4 as a placing step of its own.
- Example: piece 4's step adds a `PreToolUse` hook to `managed-settings.json`; piece 3's test that the file equals its template fails, or piece 3's step, run later, removes the hook without a word.
- Fix: say once how a later piece adds settings and lines (a fragment per piece that piece 3's step assembles, or a drop-in file if Claude Code has one: look it up), and word piece 3's requirement as "the keys of its own fragment".
- Inferred by reading the three changes.

**V10. d7: `devvm setup`'s "exists, overwrite?" is not specified, and d7's own test cannot pass while it stays.**
- Where: `d7-devvm-agent-machine/design.md` decision 11 (line 22); spec lines 36 to 39; tasks line 3 ("for `devvm setup` with its answers on standard input: … a second run").
- Verified in the code: `cmd_setup` calls `confirm` when `site.env` exists (script line 69), and `confirm` exits with status 1 when standard input is no terminal (lines 51 to 54). A second run with answers on standard input stops there.
- Verdict: drop the question. It guarded against replacing the file whole; with every value offered as its default and the other lines kept, each prompt is the confirmation. Strongest argument against: it is the one place that tells a person they are about to change a working configuration. Answer to that: `setup` writes once at the end, and says which lines changed. Specify it either way, with the scenario "a second run, no line changed, file identical".

**V11. d2: verdict on withdrawing it.**
- Verdict: withdraw `d2-site-lock` and build "`create` says what it shares before it creates" with d7, with `Refs uellue-bot/devvm#2` there. Reasons: both change the same lines of `cmd_create` (847 to 919) in parallel worktrees; d7's `create --agent` prints the same lines; the capability would keep the name `devvm-site-lock` for a requirement about a printout; d2's hallway test already says "with d7's, not alone". Strongest argument against: d7 is already the largest devvm piece, and a line that serves every user may get less care inside a security review. Answer: it is one requirement with two scenarios.
- To do with it: the plan's rows for d2 and d3 ("needs first: d2"), d7-6's design line 7 (it still reads "the lock … of pieces d2 and d3"), and the note in d2's "Not verified" that the trial of a read-only mount has no piece any more.

### Can wait for the build

**V12. A private repository cannot be enrolled in the order specified.** `d3` decision 9 (design line 30): the clone in the VM runs without credentials and fails for a private remote. `6` then needs the checkout (spec lines 47 to 49; row I3's `--checkout`), and piece 3 fetches upstream's `CLAUDE.md`; the GitHub token is typed after the enrolment (answer 31). No text says what devvm passes as `--checkout` when there is none, or what the machine half does then. The first try-out is not hit: `gh repo view werkstatt-sandbox/sandbox --json visibility` gives `PUBLIC`, and so does `uellue-bot/sandbox`. Fix: one scenario in piece 6, "no checkout yet", and a line in the README.

**V13. d3: smaller points for the review task 4.2.** (a) `--commit REV` and the default branch name that `git ls-remote --symref` returns (a string the remote chooses) reach `git fetch` and `git rev-parse`; only `--work` and `--branch` are checked (decision 9). Check both and pass them after `--`; set `GIT_ALLOW_PROTOCOL` on the workstation's git calls in place of a pattern of d3's own. (b) Resolve the commit id once and use the id in every later step, since the pool's bare repository is shared by concurrent `create`s. (c) For a commit without `.devvm/`, the spec (line 50, scenario line 56) does not say that a definition is still stored; if none is, later commands in a checkout source that checkout's `.devvm/` for this VM. Add the scenario of line 53 for that case. (d) The scenario at spec lines 6 to 8 ("it behaves as at `2649ab5`") has nothing to observe. All inferred.

**V14. d5.** (a) Tried: GNU tar 1.35 as a non-root user drops a setuid bit (mode 4755 arrives as 755) but unpacks a FIFO, and `cp -a` copies it into the destination; a FIFO in a folder makes the next recursive read hang. Require: only regular files, folders and links are taken from a VM. (b) No requirement that text from the VM (the link's name in the stop message, tar's and the far side's messages) is printed with control characters removed; d6 has one (its spec, "what the VM reports is printed as data"). (c) Decision 4c (design line 34), "a VM cannot" change the destination between check and merge: true for an agent machine, not for an ordinary VM when the destination lies in a folder shared with it; say so. (d) A DEST that is itself a link to a folder: 4c follows it, the spec's "A link as the last component" stops; the case `VM:out/. ./x` with `./x` a link has no scenario. (e) Answer 8 says "look it up, do not recall it"; Docker 26.1.5 is on the build machine and `docker cp` was not run (design line 7): add a task that runs the six rules once.

**V15. d6.** Decision 4 (design line 16): branch heads reported by the VM are given to `git cat-file -e` in the host repository. Require that each is 40 hexadecimal digits before git sees it. Inferred.

**V16. Piece 6, the accepted tip.** (a) The example and the scenario (spec lines 103 to 106) accept an abbreviated id, refused only when "not unique". Another machine with the bot's token can push a commit whose id starts with the same six or seven digits (cheap to compute) on a rewritten branch; in a repository that never fetched the original it is unique. Require the full id on `--accept`, or that the id is the present tip of the named ref. (b) The scenario "Only the principal's sentence accepts" (lines 123 to 126) tests argument checks; nothing can test its title, since any session can run `--accept`. Rename it. (c) The scenario at lines 42 to 45 searches the tree for values the test does not know; it cannot fail.

**V17. Piece 2 and brief d10.** (a) First install, step 4 (`proposal.md` line 48) runs devvm's `install.sh`, which runs `git pull --ff-only` (read: `install.sh` line 25), so devvm lands on `main`, not on the release; add `checkout --detach origin/stable` or leave `install.sh` out. (b) Piece 2 relies on `devvm update` failing on a detached clone (proposal line 84, design decision 10); brief d10's "neighbour" of defect 1 (its line 25) proposes that `cmd_update` skips the pull when `HEAD` is detached. Decide which; then both texts say the same. (c) The harmless input (proposal line 77, spec lines 38 to 41) is refused because the plain command takes no argument at all; it tests argument parsing. A better one: `--candidate` with a full id that is on no branch of `origin` or `candidate`.

**V18. Piece 1.** A submodule entry (mode 160000) added or moved under a quiet path is neither a mode change, a link nor binary (spec line 30), yet it decides where code comes from. Add it to "by kind", with a scenario. Inferred.

**V19. Piece 4, smaller.** (a) The principal's account number has two sources: the parameter file of d7-6 (design decision 4 there: `<principal-id>` "for piece 4") and a lookup by login at the enrolment (`4-reading-helper/design.md` line 41). Take one. (b) The guard's first requirement (guard spec line 10) lists `curl`, `wget`, a GraphQL query, `gh` output with text fields and commit comments; scenarios exist for three plain forms only.

**V20. Small.** d7's design gives `META_URI` at line 530; it is 531. `stage-3-answers.md`, 76, leaves out the context sentence of the question it answers ("It implies nothing shared, no forwarded SSH agent, a token of its own and the enrolment", read from `uellue-bot/werkstatt` issue 15 with `gh api`), on which d4's decision 4c and d7's decision 4 rest; add it to the answers file so that the two citations can be checked there.

### Per change

| Change or brief | Result |
|---|---|
| d2-site-lock | V2, V11 |
| d3-create-from-remote | V1, V2, V3, V4, V13 |
| d4-ssh-options | V7; otherwise nothing found |
| d5-copy | V14 |
| d6-reset-asks | V15 |
| d7-devvm-agent-machine | V2, V3, V5, V6, V10 |
| d7-6-enrolment-interface | V4, V6, V19 |
| 1-code-running-files | V18 |
| 2-update-command | V17 |
| 3-claudes-home | V4, V9 |
| 4-reading-helper | V8, V9, V19 |
| 6-enrolment-machine-half | V4, V12, V16 |
| c-check-script | nothing found |
| s1-issue-references | nothing found |
| s2-ready-link | nothing found |
| briefs 0, s1, s3 | nothing found |
| brief d10 | V17 |
| brief r | V6 |

Names checked across the changes: `DEVVM_AGENT_DEFAULT`, `DEVVM_SSH_FORWARD_AGENT`, `DEVVM_ENROL_*`, `--agent`, `--no-agent`, `werkstatt-claude`, `werkstatt-update`, `werkstatt-incoming` and rows I1 to I9 are spelled one way. `DEVVM_AGENT_MACHINE`, `DEVVM_TRUSTED_REMOTES`, `DEVVM_SITE_LOCKED`, `--unlock` and `--forward-agent` appear only where a text says they were dropped.
