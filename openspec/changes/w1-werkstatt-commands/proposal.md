# The commands `werkstatt init` and `werkstatt create` (piece w1)

## For people

**Built:** two commands on the workstation. `werkstatt init` logs in once as the bot and writes Werkstatt's settings. `werkstatt create -n NAME --from URL` prepares the bot's fork of an existing public repository (fork, Issues on, your invitation and its acceptance, the limit on comments, the label `idea`), makes the agent machine with devvm, runs the enrolment at the Werkstatt version you name, puts the machine's GitHub token in, and ends with `werkstatt-done`. Every parameter shows its default and can be changed; every step asks first.

**Changes for you:** no `DEVVM_ENROL_…` lines and no parameter file by hand; nothing is typed in the machine. Per machine you open one link as the bot, choose the fork under "Only select repositories" (GitHub's link cannot fill that in), and paste the token once at the workstation's prompt.

**Decided by you (2026-12-04, issue 27):** the bot's administrative token is kept as `gh` keeps one; the machine's token comes from a pre-filled link; `create` wraps devvm's `create --agent --from` and `setup-dev`; settings are named `WERKSTATT_…`; the Werkstatt version is an argument; the fork is derived from the bot's forks; the runbook becomes the README's description.

**Not in this piece:** several repositories per machine and the command that adds one. They change merged guards in the machine (`werkstatt-incoming`, `werkstatt-done`, the placed instruction file) and devvm's `create`, and become piece w2; `design.md` says per command what changes. Until then a second `--from` is refused.

**To decide:**

- **1** The cut above: w1 is one machine with one upstream; w2 follows with several repositories and `werkstatt add`. Lean: yes. The build can start on it.
- **2** Where the administrative token lies: the login of `gh`'s own browser flow, kept by `gh` in a folder of Werkstatt's, `~/.config/werkstatt/gh/`, in gh's plain file of mode 600, not in the keyring and not as a second account of your own `gh`. That way no command of yours ever runs as the bot by mistake. Lean: yes. The build can start.
- **3** You paste the machine's token at the workstation's prompt (no echo) and `create` sends it into the machine; today you type it in the machine. Lean: yes. The build can start.
- **4** The Claude token stays a file you make with `claude setup-token` and name to `create`; running that flow from `create` is left for later, because it prints the token on the terminal. Lean: yes. The build can start.
- **5** A private upstream and a repository that does not exist yet are refused with a message in this piece. Lean: yes. The build can start.
- **6** devvm's `setup-dev` gets options that name the enrolment, and remembers them per machine; so far only `site.env` could name it, a rule marked as not reversible. Lean: yes, it follows from "a separate argument". The build cannot start without it.
- **7** "portfolio if not there yet" in your review: I read it as the what-is-what list of the design, which is not built, and left it out. Lean: later. The build can start.

## For agents

Not reviewed by a person. Written 2026-12-04 by an agent (Claude Code, Fable 5.2). Code in Werkstatt; three requirements on devvm. `Refs uellue-bot/werkstatt#27`, `Refs uellue-bot/devvm#7`.

**Persona.** The manager (`design/stakeholders.md`); the colleague enrolling an agent account for E53 and E55.

**What the request named.** The principal's review of pull request 24 (2026-12-04): "this is too complex and tedious for daily work of humans. IMO many of the steps that are listed here as individual commands should actually be scripts", wrapped "into sth like: `werkstatt init` to set up bot account identity and administrative token; `werkstatt create ...` to set up a VM, forks if needed, portfolio if not there yet, correct default settings, tokens (GitHub automatically with administrative token if possible; Claude token with the Claude auth flow); Command to add another upstream and fork to a VM". That is one solution, named by the principal, to the need of `design/requirements.md`, section 4 ("The enrollment is automated now, not later"). Their six answers on issue 27 (2026-12-04) are the decisions; `design.md` quotes them.

**The pieces.** w1, this change, specified in full: `init`, `create` with one upstream, Werkstatt's settings, devvm's requirements D1 to D3. w2, described in `design.md` only: several repositories per machine, `werkstatt add`. Later, each with its reason in `design.md`: a new repository and its history scan, a private upstream, the Claude login flow, rules on upstream's `main`, the consistency checks, a GitHub App or deploy keys.

**What the answers change in decided text.** Answer 1 ("Let's keep it similar to how `gh` keeps its key/token for the main account. If it is safe enough for `gh`, it is fine for us.") adds a second token of the bot on the workstation beside the one of `design/design.md`, section 2, "a token there that only adds signing keys" [D 37: 100; D 39: 107], and beside `GLOSSARY.md`, "Key-adding token", which lists "admin token" as a word to avoid. Answer 3 ("Yes, we should adjust that -- see how we are developing `werkstatt` already on three repos at once!") changes `design/plan.md`, section 9, "one token per VM limits a turned VM to one fork", the README's "so that a machine that is turned reaches no other", and the barrier named in the change `6-enrolment-machine-half`; it takes effect with w2. Row I1 of `enrolment-interface` changes with question 6. The edits to those texts are tasks, not made here.

**What changes towards the user.** The command `werkstatt` with `init` and `create`; the file `~/.config/werkstatt/site.env`; three options of `devvm setup-dev`.

**Premises nobody confirmed** (an agent's proposal unless marked; what was checked is in `design.md`):

- Names, paths and option spellings; the list and order of confirmations; that `n` stops the command.
- `gh` keeps a login under `GH_CONFIG_DIR` apart from the principal's only without the keyring, and `gh auth login` there leaves `~/.gitconfig` alone (from memory of gh's code; trial 2.1).
- The token of gh's browser flow carries the scopes `repo`, `read:org`, `gist`, enough for the five acts as the bot and not enough to delete a repository (GitHub lists `delete_repo` apart; trial 2.1).
- `gh auth login --with-token` in the machine takes a fine-grained token (gh's manual names classic tokens there), and `devvm ssh COMMAND` passes standard input (trial 2.2).
- A fine-grained token starts with `github_pat_`; GitHub's answer names its end date in a header. The link's permission "Repository license policy" has no parameter in the documentation and is left out.
- Accepting an invitation works with the principal's `gh` login (the endpoint is not listed for fine-grained tokens).
- The bot's default address for commits is taken from GitHub's answer for the account; the principal can change it at `init`.

**Must-examples.** E53: the scenario "The token is pasted once". E55: the scenario "The last step is werkstatt-done". E52, E54, E56 and E57 (should) are worded for `setup-bot`; E56 is met by "A second start goes on", E57 by the token link.

**The guard and its harmless input.** Two checks of `create` guard against a mistake, on the workstation and out of a machine's reach: that the repository taken as the fork is the bot's fork of this upstream, and that the pasted token is a fine-grained token of the bot. Harmless input: in the sandbox, a repository of the bot's that carries the upstream's name and is not its fork, description "egg: not a fork"; `werkstatt create --from` that upstream must stop before it makes anything and name it. The outcome is noted in the log of the field test of task 5.4 and, in real use, on the issue "Guard drills" of `uellue-bot/werkstatt` (a proposal, as in piece 6). **What holds when a check misses:** the machine's token reaches only what the principal selected on GitHub's form, and `werkstatt-done` shows a push to upstream refused.
