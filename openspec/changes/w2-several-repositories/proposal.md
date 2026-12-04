# Several repositories per agent machine (piece w2)

## For people

**Built:** `werkstatt create` takes `--from` several times, and `werkstatt add -n NAME --from URL` adds a repository to an existing machine. Each repository gets its own fork, its own checkout in the machine and its own upstream; the machine's one GitHub token reaches all of the machine's forks and nothing else. The commands in the machine (`werkstatt-incoming`, `werkstatt-done`, `werkstatt-claude`) and the placed instruction file work per checkout.

**Changes for you:** one machine for work that spans repositories (Werkstatt's three, a project and its upstream library, Modama). On GitHub's token form you select every fork `create` names. When `add` finds that the machine's token does not reach the new fork, you make a new token from the same pre-filled link for all the machine's forks and paste it once; the old one is named with the page where you delete it.

**What gets weaker:** a machine that is turned reaches every fork it works on, not one. That replaces "one token per VM limits a turned VM to one fork" (`design/plan.md`, section 9), as your answer 3 on issue 27 asks.

**Testing:** after this piece is built, w1 and w2 are tested together: the hallway test, the impatient probe, the counts and your field test (your answer to question 1 of w1).

**To decide:**

- **1** A repository with submodules: a submodule the work changes is chosen at `create` or `add` (`[submodule]`, default no) and becomes a repository of the machine in the submodule's folder of the superproject's checkout, with its own fork, remotes and checks. Others stay as git leaves them (not fetched by devvm today), read-only. Lean: yes. The build can start on everything else; the submodule part waits for your answer.
- **2** Whose `CLAUDE.md` goes into the instruction file: each repository's, as a part of its own in the order given, each saying it holds for its checkout only. For an upstream that is not yours (a library you fix), its `CLAUDE.md` is a stranger's text: `create` asks `[rules]`, default no; at no, the part says the file exists and is material, not rules. Lean: yes. The build can start.
- **3** The machine's definition (devvm's trust question, `.devvm/`) comes from the first `--from` only; the others' `.devvm/` is never run. Lean: yes. The build can start.
- **4** When the token does not reach a new fork: a new token from the link for all the machine's forks, replacing the old one. Editing the old token's repositories on GitHub may work, but GitHub's documentation does not describe it; a trial first. Lean: yes. The build can start.
- **5** Two repositories with the same name in one machine (`me/utils` and `other/utils`) are refused: the fork `egg-bot/utils` and the checkout `~/utils` would collide. Lean: yes. The build can start.
- **6** devvm gets `devvm -n NAME add-work REMOTE [--path P]` (clone a further repository, or initialise a submodule, and remember it) and calls the enrolment with one `--checkout`/`--upstream` pair per repository (row I3). Lean: yes. devvm's part cannot start without it.
- **7** Your field test uses a repository with submodules, Modama's, with one submodule chosen. Lean: yes. Nothing waits on it.

## For agents

Not reviewed by a person. Written 2026-12-04 by an agent (Claude Code, Opus 5.5). Code in Werkstatt; two requirements on devvm. `Refs uellue-bot/werkstatt#27`, `Refs uellue-bot/devvm#7`.

**Persona.** The manager (`design/stakeholders.md`), working on a project spread over repositories.

**What the request named.** The principal's review of pull request 24 (2026-12-04): "Command to add another upstream and fork to a VM since that happens quite often -- discover that the work requires also fixes somewhereelse"; line comments: "we will usually work on several repositories at once in a VM", "This should be a normal case.", "We should allow multiple `--from`"; issue 27, answer 3: "Yes, we should adjust that -- see how we are developing `werkstatt` already on three repos at once!"; w1's question 1 (2026-12-04): "Modama is already spread over submodules, and we will add a few more in the next steps." That is the need of `design/requirements.md`, section 4, for the usual case.

**Builds on** the change `w1-werkstatt-commands` (its decisions are cited as "w1 decision n"), the change `6-enrolment-machine-half`, the change `3-claudes-home` and the interface `d7-6-enrolment-interface`.

**What changes towards the user.** Several `--from` at `create`; the command `werkstatt add`; `devvm add-work`; `devvm status` lists every checkout; in the machine, every command works in each checkout, and the instruction file holds a part per repository.

**Premises nobody confirmed** (an agent's proposal unless marked):

- The names `werkstatt add`, `devvm add-work`, `[submodule]`, `[rules]`; the record's format.
- A fine-grained token can select every fork a machine needs: GitHub's page names a limit of 50 tokens per account and no limit of repositories per token (read 2026-12-04; absence is not proof).
- GitHub keeps a fine-grained token's value when its repositories are edited (not described on the page; trial 2.1).
- `GET /repos/{owner}/{repo}` with the machine's token reports `permissions.push` for a selected fork and not for another (w1, trial 2.3).
- A second `devvm setup-dev` without `--claude-token-file` keeps the stored Claude token (change `6-enrolment-machine-half` says it is replaced when given; trial 2.2).
- `git config --file F --no-includes` reads `.gitmodules` without following includes or running anything (git's manual: includes are followed by `--includes`, which `--file` leaves off by default; trial 2.3).

**Must-examples.** E53 (the token pasted once) holds for a replaced token too: the scenario "A new token for all forks". E55 (the last step is `werkstatt-done`): "A pair of pushes per checkout". E56 (a second start goes on): "`add` started again".

**The guard and its harmless input.** `werkstatt-incoming` stays a safeguard and is now chosen per checkout; the new risk is a commit of one repository's upstream taken as "from upstream" in another's checkout. Harmless input: in the sandbox, a machine with two repositories; on the second's upstream a commit "egg: other upstream", fetched into the first checkout as a remote and merged on a branch; `werkstatt-incoming` in the first checkout must list it as foreign and end with status 1. Noted in the field test's log and on the issue "Guard drills". **What holds when the check misses:** the token reaches only the machine's forks, and the principal merges.
