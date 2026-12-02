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
- **50, 51, 52, 54, 55** and the rest: asked again with context ("All of these lack context for me").

## Cost, model, merging

- **41 P** The ceiling stays at $300: "Yes, let's keep for now." It is estimated again after three built pieces.
- **42 P** The directing session runs on Fable 5.2: "Yes, absolutely Fable." The specifications are written again on that model.
- **43 P** "I approve merging within the fork as a way to orchestrate work. We should adjust specs and requirements to always allow this. No merging upstream, but merging in uellue-bot repos by uellue-bot is fine." Recorded as round 115, item 294, and taken into `design.md`, section 4, `plan.md` and `requirements.md` [D 115: 294]. The fork's `main` is not included and keeps following upstream [D 116: 295].
