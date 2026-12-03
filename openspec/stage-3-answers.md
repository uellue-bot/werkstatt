# Answers to the first round of questions on the first try-out's specifications

A working paper for the agents that write the specifications; not the design and not a record of rounds. It lists what `uellue-bot/werkstatt` issue 12 settled on 2026-12-02. Written by the build session (Claude Code, Fable 5.2); not reviewed by a person. It is removed once these answers are recorded as rounds and the authoritative files carry them.

**How firm each line is.** Issue 12 has two replies. One is by the session that wrote the design and the plan: it says what the record already decides and gives leans. The other is the principal's, with their own answers. In the chat of the build session the principal then wrote: "Two replies are in, one from the bot that wrote the plan, one from me. I endorse both." So:

- **P** the principal's own words on the issue.
- **E** a lean or reading of the record session, endorsed by the principal with that one sentence. Take it as the basis to build on, and say in the change's `design.md` that it rests on an endorsed lean.
- **R** the record or a fact, as the record session looked it up.
- **O** still open: the reply gave no lean. The specification proposes, marks it as an agent's proposal, and names it in its top.

The question numbers are those of issue 12. The first specifications, which the questions were asked about, were dropped and are being written again; a number may no longer fit a new specification exactly.

## devvm lane

- **1 P** The enrolment replaces `setup-dev`'s own installs: "Yes!" What a machine gets (Claude Code, plugins pinned by commit, tools) is Werkstatt's to say; devvm stays general (round 27; D 50: 127).
- **2 R, E** A Claude token by default, a full login only when warranted (D 15; D 37: 99). The way: a token file per VM, handed over from the workstation, not typed into the VM's window.
- **3 R** No `devvm setup-bot` now. The enrolment is Werkstatt's, behind a hook of devvm (round 27; devvm issue 7). Examples E52 to E57 are worded for `setup-bot`: they become scenarios of the enrolment where they fit, or wait, and the change says which.
- **4 E** The site's lock holds against the environment too, with one named way out: a flag on the one command, never a variable left exported (D 8). devvm's README documents that the environment sets the size limits; whether d2 changes that is part of d2 and is put to the principal in its top.
- **5 E** On a site with a list of trusted remotes, `create` from a checkout is refused for agent machines (D 27, 31, 34). Whether it is also refused for the principal's own VMs made from a checkout is said nowhere: **O**.
- **6 E** A VM keeps its definition for life.
- **7 E** Keep a flag for agent forwarding, with its warning; a site's lock for agent machines can refuse it.
- **8 P** The copy command: "That sounds complicated and we should look how e.g. docker solves it. I'd say follow docker here, as far as practical / applicable." So `docker cp` is the model for syntax and behaviour; look it up, do not recall it. The landing-folder rule of the first specification is not taken.
- **9 R** Piece d6 is only "`reset` and `test` say what is unpushed and ask". The rest of devvm issue 6 stays open there; d6 says `Refs`, not `Closes`.

## Werkstatt lane

- **10 R, O** A second provider reviews the identity pieces (round 26). That a piece waits for that review before use is decided only for the merge command, as a trial (D 94: 237); which others wait is open. The clearance question is deferred by the principal (round 71) and is not put again unasked.
- **11 R** `check.sh` skips `design/record/`; skipping `design/research/` and `design/walkthroughs/` too is safe.
- **12 R** Marks in parentheses are marks and are checked.
- **13 R** The runbook sets the bot's name with the bot's address. A change of that is the principal's.
- **14 R** `uellue/energymanager` pull request 1 was opened by `uellue-bot`. For the runbook this is history: the design has the principal open pull requests from a ready link (D 50: 131; D 53: 134).
- **15 O** Where the private values for the scan before a first publication live.
- **16, 18 E** The list of files that run code follows its sheet (`design/record/debriefs/synthesis/part-4.md`, section 2): a project names its quiet paths and everything else counts as code; two rules by content; binary files, long encoded runs, links and changed file modes count as code. A specification that leaves a rule out says so and why.
- **17 O** A git attribute or a file of Werkstatt's own.
- **19 E** "A merge is not yet a change on the workstation": yes, as the sheet proposes (part-4, section 7).
- **20 E** Whether the update command checks the commit that was read is left to the merge command.
- **21 E** Clones under `~/.local/share/`. Never `~/werkstatt/` on the workstation: that name is taken for the private records the host pulls (D 34: 97).
- **22 P** The trial of the two ways to give a session the checkout without its configuration was run by the principal on 2026-12-02 with `run-settings.sh` on the machine of the record. Output as pasted:

  ```
  == A checkout named in settings, no --add-dir: what is listed
  skill=none
  agent=none
  command=none
  == B checkout named in settings, no --add-dir: can a file be read
  direct=HERON-41
  == C --add-dir, project setting source left out: what is listed
  skill=none
  agent=none
  command=none
  ```

  Both ways keep the checkout's skills, agents and commands out, and with the first a file of the checkout can be read. One run on the smallest model; the probe script is not in this repository. Not shown by it: hooks, MCP servers, plugin keys, and whether a file can be written.
- **23 E, O** `build-machine-instructions.md` is a stand-in for the build machine only. For agent machines, a repository's own rules reach a session as they stand on the principal's `main`, placed in Claude's home at the enrolment. How they are brought up to date after a merge is worked out nowhere: piece 3 proposes, the principal decides.
- **24 E** The command sandbox stays out of the first try-out.
- **25 O** The path and the name of Claude's home and of the starter command. The sheet asks only for a folder owned by root.
- **26 E** The principal's account ids are a parameter of the enrolment until the site file exists.
- **27 O** Whether the builder may take energymanager's `gh_thread.py`. Fact: `uellue-bot/energymanager` is a public fork.
- **28 O** Where the first-seen copies of a thread are kept.
- **29 R** The machine half is fetched at a named commit now, a signed tag once it settles (a sheet's proposal that the step back made consistent, not the principal's words).
- **30 E** The check of incoming commits is a command first, not a git hook.
- **31 E** In the first try-out the GitHub token is typed by hand in the VM, as the runbook has it until piece 7. A Claude login is not typed there: a Claude token made on the workstation is handed over as a file.

## Skills lane

- **32 O** The release check as a script or as lines of the runbook.
- **33 O** The wording of the instruction lines; their sources are round 79 (186) and round 89 (220).
- **34 R** No issue exists for s1; filing one on `uellue-bot/skills` is among the acts approved in advance.
- **35, 36, 37 E** One script in skills that Werkstatt uses; no line in the standing instructions yet; over the length limit the script stops and says so. The hand-over as a ready link is decided (D 53: 134).
- **38 E** Werkstatt's own words move to Werkstatt's glossary, shared ones stay in the plugin's.
- **39 R** The ledger stays with the kaizen plugin (the plan's reading of round 87).
- **40 R** Draft pull request 2 on `uellue-bot/skills` is withdrawn and a new draft opened from the clean branch; the old branch stays beside it (D 78: 184; L 77).

## Said in the chat of the build session while the specifications were written again

All **P**, the principal's own words, 2026-12-02. Not recorded as rounds.

- **The checkout of a session:** "Yes, checkouts should go in with --add-dir". It confirms `design.md`, section 1 [D 15, 16]. Piece 3 uses the second probed way of answer 22: `--add-dir` with the project setting source left out.
- **A try-out before the merge upstream:** "we did discuss the merge vs try out question before. IMO a local try-out before merging upstream is good, but the checks we are planning should have run first." It agrees with [D 79: 189] and [D 94: 235]. So the first try-out on the workstation installs a candidate from the bot's fork, after the planned checks ran on it; the update command's rule for merged code stays.
- **The principal's account ids** (answer 26): "My GitHub account is no secret, if that was the concern. If it is a config value, it should of course be set per user, not global." A value set per user of Werkstatt, never a constant in the repository; a specification shows a placeholder.
- **The size of a specification:** "They need to be the 'right size' for what they need to do -- right level of detail. I wouldn't get hung up on numbers here." No page limit.

## Answers to the second round of questions (48 to 73)

The questions were put with the tops of the second set of specifications (a comment on issue 12) and again, with context, as an issue of their own. All **P**, the principal's words in the chat of the build session, 2026-12-02. Not recorded as rounds. The specifications are revised when the remaining answers are in.

- **48** `reset` and `test` ask for every user of devvm: "yes your lean makes sense!"
- **49** Agent forwarding: "I don't understand what difference that makes, as long as a plain `devvm ssh` doesn't forward an agent. Warning on `-A` would be enough IMO. If people want to forward, they will forward, no matter what we call it". So: a plain `devvm ssh` never forwards, also against `~/.ssh/config`; `-A` forwards with a warning; no second option name. Whether a site may refuse `-A` is asked again.
- **53** The tree is sent from the workstation: "As long as it is smooth, I don't mind!"
- **56** The signing key is made now: "yes!"
- **57** One `--accept` per commit: "sounds tedious TBH. We should look more closely in which scenarios this will happen. No unnecessary noise, please!" Not taken as written; the scenarios are put to the principal.
- **58** How a repository's rules are brought up to date: "sounds about right, let's try that!" A trial.
- **59** A session working on a repository's own `CLAUDE.md` is steered by `main`'s version: "yes let's try your lean, esp in skills we'll see how that goes." A trial.
- **50, 51, 52, 54, 55** and the rest: asked again with context ("All of these lack context for me"), as `uellue-bot/werkstatt` issue 14.

## The principal's reply on issue 14

All **P**: one comment by the account `uellue` on `uellue-bot/werkstatt` issue 14, 2026-12-02, not edited; the principal said in the chat that they had replied. Their words are quoted; what follows a quote is the build session's reading. Not recorded as rounds.

- **49a** Agent forwarding: "Good idea. Make the state off, refused the default, and say how to enable when refused, and short reference why that is maybe not the best idea." This is later than the chat's "Warning on `-A` would be enough" and holds: a plain `devvm ssh` never forwards; `devvm ssh -A` is refused unless the workstation's settings allow it; the refusal says which line allows it and, in a sentence, why that is seldom a good idea. There is no second option name.
- **50** The lock: "OK that makes sense. So defaults, not changeable, but user can override, and also make the override the default. I guess we'll have documentation why the default is no sharing?" The size limits stay as documented: "Yes, we let people do what they want to do." **Open:** devvm's default today is a shared checkout (`DEVVM_SHARE_WORKSPACE=1` in `defaults.env`); the principal's sentence takes "no sharing" as the default. Put to the principal.
- **51** Trusted remotes: "So without the line is the default, and we can enable that to prevent underhanded code? I'm not sure this is even needed, I'm too lazy to maintain sth like that. If I want to add a devvm, I want to add a devvm. Maybe instead add a "do you trust this folder / remote" question like Claude does it? and `-y` to override?" A list kept by hand is not wanted. The question in its place is put as a question and changes d3's approach: **open**, put to the principal with a reading.
- **52** Copy out of a VM: (a) merge as docker does and stop at a link in the way: "Yes that makes sense!" On the finding: "wow nice catch".
- **54** A left-over shared-token line stops `setup-dev` for an agent machine: "Ok that sounds good".
- **55** "One switch sounds good. I don't like these long env vars, I'd prefer sth like `devvm --agent create` -- does that make sense?" One switch is decided; its form is asked as a question: **open**, answered and put back.
- **57** An accepted branch tip: "yes that sounds alright." Choice (a); (b), the successor at the enrolment, is not taken.
- **60** The names: "Does tab completion work? If yes that's OK, otherwise too long." Checked on the build machine: bash completes any command on the path (`compgen -c devv` gives `devvm`), so the `werkstatt-…` commands complete once they are on the path. The names stay.
- **61** The plugin exception: "Yes let's try! IMO a special case, so extra option is OK, if we can point the user towards that." The starter's help and the README point to it.
- **62** Start from energymanager's two scripts: "Ok sounds good! I think that's where some of the ideas in werkstatt came from."
- **63** A deleted comment: the reply stands under (c), "That sounds about right." A thread becomes doubtful only when someone other than the principal deleted a comment of theirs.
- **64** First-seen copies in the VM: "yes!" No wait for the second provider: "Ok let's run with that for now!"
- **65** The git attribute: "I like it, let's try!" The version-only rule left out: "yes!"
- **66** Marked files: "ok!"
- **67** "Yes, that was sometimes a bit annoying when trying dev versions vs released versions. My requirement s are that updating from release to release is a plain `update` without ceremony, like `apt upgrade` (btw, nice name collision there -- what would be more common, I think it is `claude update`, not upgrade?" A new requirement on piece 2: from release to release, a plain `update` without an argument. What a release of Werkstatt or devvm is, is said nowhere: **open**, put to the principal. The word is `update` (`claude --help` lists `update|upgrade`; devvm has `update`).
- **68** Pieces 1 and 2 built as guards: "Ok!"
- **69** "No idea, sounds rather detailed. No unnecessary noise, please." The leans stand. For the build session: a question at this level of detail is decided by the agent and listed, not asked.
- **70** No reply; the lean stands (no piece of the first try-out waits).
- **71** The token follows the design: "Yes!" The scan: "Sounds like a recursive issue. I think we can hand these to a VM -- at some point we have to check, and better in a VM! In the end its the person's problem that put the info there in the first place." So the scan may run in a VM, with the values handed to it; the lean (on the workstation) is not taken.
- **72** "No idea -- main thing is that they are closed, no noise. Not important, we fix wrong behavior there in tests." The leans stand.
- **73** "Review was always helpful, let's do that." The reply stands under choice (b), all fifteen; read as (b).

## The principal's reply on issue 15

Four follow-ups to the reply on issue 14, answered inline on `uellue-bot/werkstatt` issue 15 on 2026-12-02. Each reply stands under the choice it answers.

- **74** (from 50) devvm's default for sharing stays as it is; only the agent switch turns sharing off: "That sounds like agood idea!" Choice (a).
- **75** (from 51) A question "do you trust this remote?" at first use in place of `DEVVM_TRUSTED_REMOTES`; the remembered answer is tied to the content of `.devvm/` at that commit, so a changed definition asks again and shows what changed; `-y` skips the question only for content already trusted, and a separate, longer option stands for "trust whatever is there": "Let's try that!" A trial.
- **76** (from 55) `devvm create --agent NAME`, stored with the VM for its life, and one short line in the workstation's settings that makes `--agent` the default there, with `--no-agent` for the other kind: "sounds good!" Choice (a). The enrolment's own values stay in `site.env`. The question's context sentence, to which the reply was given: "one switch marks a VM as an agent machine. It implies nothing shared, no forwarded SSH agent, a token of its own and the enrolment."
- **77** (from 67) A release is the tip of a `stable` branch per repository, moved only by the principal; a plain `update` goes there; `update --candidate` stays: "yes let's do that!" Choice (a).

In the chat, after the reply: "Btw, `devvm setup` would be a good place to settle the defaults with the user, no?" Put as a question; answered yes and taken into d7: `devvm setup` asks whether VMs on this workstation are agent machines by default. Proposals of the directing session, not the principal's: on a second run `setup` keeps the lines it does not ask about (today it overwrites `site.env` whole, which would wipe the `DEVVM_ENROL_*` lines), and the line that allows `-A` is not asked there.

## The principal's reply on issue 16

After the review (`openspec/reviews/2026-12-02-specifications.md`). One comment by `uellue` on `uellue-bot/werkstatt` issue 16, 2026-12-03, not edited. Recorded as round 117.

- **78** (finding V4) The bot's fork as the source of an agent machine: choice (b), no refusal; the trust question says in plain words when the remote belongs to the bot's account. "That is my preference. Warn, say what is what, but no refusal. Especially for testing this will be legitimate. And no matter who created the repository, I have to think and check that it is safe. Also, we have these monitoring scripts as an additional safeguard, and also general monitoring of bot activities." [D 117: 296]
- **79** (finding V11) Piece d2 is withdrawn; d7 takes its one line: "Yes sounds reasonable. KISS" [D 117: 297]
- **80** (the ceiling), in a second comment on the same issue, under choice (b): "Let's go with a $400 ceiling then. Cost of doing business, and in particular hallway tests will be important." The ceiling is $400; the review mark is $300. [D 118: 298]

## The read of the tops

The tops after the review were put to the principal on `uellue-bot/werkstatt` issue 17 with the question 81, "may the build start?". In the chat of the build session, 2026-12-03: "81 a: yes, go ahead and build according to your plan!" Choice (a): the build starts in the plan's order with c, d6 and d10. The principal objected to none of the lines listed there as decided or proposed by an agent; that is silence, not a decision on each.

## During the build

- **d6, loose files.** The hallway test found that a file outside any repository is lost by `reset` without a question when no repository has unpushed work. Put to the principal as "documented, not built; say so if you want loose files looked at too". In the chat, 2026-12-03: "Loose files: document only, as you did".
- **d4, socket forwards and plain `ssh`.** The review found that `devvm ssh -R /tmp/a.sock:$SSH_AUTH_SOCK` does what `-A` does and is not refused; put to the principal as documented, not refused. In the chat, 2026-12-03: "Socket forwards: document only, as you did. Also, if users use SSH on the VM's IP address as opposed to `devvm ssh`, I think we just let them". So devvm guards its own connections only; a person's own `ssh` to the VM's address is theirs.
- **s1, the word limit of the standing instructions.** The two new lines took the text over the lint's limit of 1000 words; the builder raised the limit to 1100. Put to the principal as theirs to decide (raise or trim). In the chat, 2026-12-03: "Word limit: keep organic size, "as big as it needs to be", no hard trimming". Added right after: "...but of course also not overly verbose, irrelevant, ..." So the text is not trimmed to fit a number, and it is not padded either: each line has to earn its place; the limit in the lint follows the text.
- **82, s1's two instruction lines** (`uellue-bot/werkstatt` issue 18, the principal's comment of 2026-12-03, under the question): "Yes, they sound good like that! We will adjust in testing how effective they are, the intent sounds right." Choice (a).
- **83, Claude Code's auto memory** (issue 19, the principal's comment of 2026-12-03, edited by them; under choice (b)): "We may want to hold info across sessions in a VM. We also need a place for VM specific as hoc adjustments. Example: This work, across three repos. I'd leave it on, track/monitor it, and route instructions and info in it to proper places like the VMs CLAUDE.md, Werkstatt project documentation etc. Sync and debrief will be good places to review MEMORY.md". So auto memory stays on; `werkstatt-loaded` shows the memory file; reviewing and routing its content belongs to the kaizen plugin's sync and debrief (a proposal for that plugin, not built here).
- **84, settings served by claude.ai** (same comment, under choice (a)): "I'd say "works as designed"! Documenting it properly and making it visible, understandable and adjustable for the user would be my goal." Nothing is built against it; it is documented where the settings are explained.
- **85, the VM user's own `~/.claude/`** (issue 19, a second comment of 2026-12-03, edited by them; under choice (a)): "I'd say we tighten what we reasonably can there while meeting requirements for the beginning, and lift restrictions that turn out problematic in tests. Btw, a positive side effect of these restrictions can be to reduce the complexity. I find it hard to understand what is loaded from where, what runs what etc. Trimming this down without blocking or complicating work will be positive." So the placed settings take `strictPluginOnlyCustomization` (tried in a VM: it stops the user's own hooks, skills, agents and commands and keeps the installed plugins and Werkstatt's hooks), as a trial that is lifted where it gets in the way; and the documentation says in one place what a session loads and from where.

## Cost, model, merging

- **41 P** The ceiling stays at $300: "Yes, let's keep for now." It is estimated again after three built pieces.
- **42 P** The directing session runs on Fable 5.2: "Yes, absolutely Fable." The specifications are written again on that model.
- **43 P** "I approve merging within the fork as a way to orchestrate work. We should adjust specs and requirements to always allow this. No merging upstream, but merging in uellue-bot repos by uellue-bot is fine." Recorded as round 115, item 294, and taken into `design.md`, section 4, `plan.md` and `requirements.md` [D 115: 294]. The fork's `main` is not included and keeps following upstream [D 116: 295].
