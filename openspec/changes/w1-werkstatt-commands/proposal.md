# The commands `werkstatt init` and `werkstatt create` (piece w1)

## For people

**Built:** two commands on the workstation. `werkstatt init` logs in once as the bot and writes Werkstatt's settings. `werkstatt create -n NAME --from URL` prepares the bot's fork of an existing public repository (fork, Issues on, your invitation and its acceptance, the limit on comments, the label `idea`), makes the agent machine with devvm, runs the enrolment at the Werkstatt version you name, puts the machine's GitHub token in, and ends with `werkstatt-done`. Every parameter shows its default and can be changed; every step asks first.

**Also built:** the what-is-what list. `init` looks for `~/.config/werkstatt/what-is-what` and offers to make it from your public repositories as `gh` lists them; `create` hands it to the enrolment, which places it in each machine as a part of the instruction text.

**Changes for you:** no `DEVVM_ENROL_…` lines and no parameter file by hand; nothing is typed in the machine. Per machine you open one link as the bot, choose the fork under "Only select repositories" (GitHub's link cannot fill that in), and paste the token once at the workstation's prompt.

**Decided by you (2026-12-04, issue 27 and pull request 28):** the bot's administrative token is gh's own browser login in `~/.config/werkstatt/gh/`; you paste the machine's token at the workstation, which sends it in; the Claude token stays a file made with `claude setup-token`; devvm's `setup-dev` gets options that name the enrolment and remembers them per machine; a private upstream is refused for now (`uellue-bot/werkstatt#29`), a repository that does not exist is refused, a missing fork is made; "portfolio" is the what-is-what list, in scope. Earlier: the pre-filled link, `create` wraps devvm, `WERKSTATT_…` names, the Werkstatt version as an argument, the fork derived, the runbook as the README's description.

**The order:** w1 (one upstream) is built and reviewed first; w2 (several repositories, `werkstatt add`, change `w2-several-repositories`) follows. The hallway test, the impatient probe, the counts and your field test run once w2 is in place, over both: "I'd like to only start testing once we also have several in place."

**To decide:** nothing. The build can start; devvm's options (D1, D2) are devvm's change, built first.

## For agents

Not reviewed by a person. Written 2026-12-04 by an agent (Claude Code, Fable 5.2); updated the same day by an agent (Claude Code, Opus 5.5) for the principal's answers to the seven questions, quoted in `design.md`, "The answers to the seven questions". Code in Werkstatt; three requirements on devvm. `Refs uellue-bot/werkstatt#27`, `Refs uellue-bot/devvm#7`.

**Persona.** The manager (`design/stakeholders.md`); the colleague enrolling an agent account for E53 and E55.

**What the request named.** The principal's review of pull request 24 (2026-12-04): "this is too complex and tedious for daily work of humans. IMO many of the steps that are listed here as individual commands should actually be scripts", wrapped "into sth like: `werkstatt init` to set up bot account identity and administrative token; `werkstatt create ...` to set up a VM, forks if needed, portfolio if not there yet, correct default settings, tokens (GitHub automatically with administrative token if possible; Claude token with the Claude auth flow); Command to add another upstream and fork to a VM". That is one solution, named by the principal, to the need of `design/requirements.md`, section 4 ("The enrollment is automated now, not later"). Their six answers on issue 27 (2026-12-04) are the decisions; `design.md` quotes them.

**The pieces.** w1, this change, specified in full: `init`, `create` with one upstream, Werkstatt's settings, the what-is-what list and its placing, devvm's requirements D1 to D3. w2, the change `w2-several-repositories`: several repositories per machine, `werkstatt add`, and the testing of both. Later, each with its reason in `design.md`: a new repository and its history scan, a private upstream (`uellue-bot/werkstatt#29`), the Claude login flow, rules on upstream's `main`, the consistency checks, a GitHub App or deploy keys, a template and a site file beyond the list.

**What the answers change in decided text.** Answer 1 ("Let's keep it similar to how `gh` keeps its key/token for the main account. If it is safe enough for `gh`, it is fine for us.") adds a second token of the bot on the workstation beside the one of `design/design.md`, section 2, "a token there that only adds signing keys" [D 37: 100; D 39: 107], and beside `GLOSSARY.md`, "Key-adding token", which lists "admin token" as a word to avoid. Answer 3 ("Yes, we should adjust that -- see how we are developing `werkstatt` already on three repos at once!") changes `design/plan.md`, section 9, "one token per VM limits a turned VM to one fork", the README's "so that a machine that is turned reaches no other", and the barrier named in the change `6-enrolment-machine-half`; it takes effect with w2. Row I1 of `enrolment-interface` changes with question 6. The edits to those texts are tasks, not made here.

**What changes towards the user.** The command `werkstatt` with `init` and `create`; the files `~/.config/werkstatt/site.env` and `~/.config/werkstatt/what-is-what`; four options of `devvm setup-dev`; in each machine a part "The principal's repositories" in `/etc/claude-code/CLAUDE.md`.

**Premises nobody confirmed** (an agent's proposal unless marked; what was checked is in `design.md`):

- Names, paths and option spellings; the list and order of confirmations; that `n` stops the command.
- `gh` keeps a login under `GH_CONFIG_DIR` apart from the principal's only without the keyring, and `gh auth login` there leaves `~/.gitconfig` alone (from memory of gh's code; trial 2.1).
- The token of gh's browser flow carries the scopes `repo`, `read:org`, `gist`, enough for the five acts as the bot and not enough to delete a repository (GitHub lists `delete_repo` apart; trial 2.1).
- `gh auth login --with-token` in the machine takes a fine-grained token (gh's manual names classic tokens there), and `devvm ssh COMMAND` passes standard input (trial 2.2).
- A fine-grained token starts with `github_pat_`; GitHub's answer names its end date in a header. The link's permission "Repository license policy" has no parameter in the documentation and is left out.
- Accepting an invitation works with the principal's `gh` login (the endpoint is not listed for fine-grained tokens).
- The bot's default address for commits is taken from GitHub's answer for the account; the principal can change it at `init`.
- The what-is-what list: its path, its line format, its limits (100 entries, 200 characters a line), that `init`'s default holds only the principal's public repositories that are not forks or archived, that it rides in the parameter file as numbered lines `what_is_what_<n>`, and that its part stands before the repository's rules (decision 13).

**Must-examples.** E53: the scenario "The token is pasted once". E55: the scenario "The last step is werkstatt-done". E52, E54, E56 and E57 (should) are worded for `setup-bot`; E56 is met by "A second start goes on", E57 by the token link.

**The guard and its harmless input.** Two checks of `create` guard against a mistake, on the workstation and out of a machine's reach: that the repository taken as the fork is the bot's fork of this upstream, and that the pasted token is a fine-grained token of the bot. Harmless input: in the sandbox, a repository of the bot's that carries the upstream's name and is not its fork, description "egg: not a fork"; `werkstatt create --from` that upstream must stop before it makes anything and name it. The outcome is noted in the log of the field test, task 5.4 of the change `w2-several-repositories`, and, in real use, on the issue "Guard drills" of `uellue-bot/werkstatt` (a proposal, as in piece 6). **What holds when a check misses:** the machine's token reaches only what the principal selected on GitHub's form, and `werkstatt-done` shows a push to upstream refused.
