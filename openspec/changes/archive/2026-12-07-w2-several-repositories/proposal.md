# Several repositories per agent machine (piece w2)

## For people

**Built:** `werkstatt create -n NAME --from URL --add-repo URL …` makes a machine with a primary repository, whose `.devvm/` defines the machine, and further repositories, named like Claude Code's `--add-dir`. `werkstatt add -n NAME --add-repo URL` adds one to an existing machine. Each repository gets its own fork, checkout and upstream; the machine's one GitHub token reaches all of the machine's forks and nothing else. The commands in the machine (`werkstatt-incoming`, `werkstatt-done`, `werkstatt-claude`) and the placed instruction file work per checkout.

**Submodules:** checked out as the outer repository records them. To change one, add its project with `--add-repo` like any other; the enrolment then points the submodule at that checkout (a remote `local` and the checkout's current commit), so the outer repository shows the submodule as changed. Undo: `git submodule update -- PATH` in the outer repository. The session takes the change to the submodule's upstream, then moves the submodule to the new upstream commit.

**Changes for you:** one machine for work that spans repositories (Werkstatt's three, Modama). On GitHub's token form you select every fork `create` names. When `add` finds that the machine's token does not reach the new fork, you make a new token from the same pre-filled link for all the machine's forks and paste it once; the old one is named with the page where you delete it.

**What gets weaker:** a machine that is turned reaches every fork it works on, not one. That replaces "one token per VM limits a turned VM to one fork" (`design/plan.md`, section 9), as your answer 3 on issue 27 asks.

**Testing:** after this piece is built, w1 and w2 are tested together: the hallway test, the impatient probe, the counts and your field test (your answer to question 1 of w1).

**Decided by you (2026-12-04):** submodules as above, the commands pointing a submodule at its added project (1); one part per repository in the instruction file, and another owner's `CLAUDE.md` only on your word at `[rules]`, default no: "Go with your lean on 57. We refine if necessary" (2); `--from` for the primary repository and `--add-repo` for the others, documented (3); a new token for all forks when one is missing, "do the needful" (4); two repositories of one name in a machine refused, several machines per upstream and fork allowed, each with its own name (5); devvm's `add-work` and one pair per repository (6); the field test with at least one submodule and at least two repositories (7). The what-is-what list is dropped from w1 and here.

**To decide:** nothing. The build can start; devvm's `add-work` and the pairs (D4, D5) are devvm's change, built first.

## For agents

Not reviewed by a person. Written 2026-12-04 by an agent (Claude Code, Opus 5.5), and updated the same day for the principal's answers to its seven questions, quoted in `design.md`. Code in Werkstatt; two requirements on devvm. `Refs uellue-bot/werkstatt#27`, `Refs uellue-bot/devvm#7`.

**Persona.** The manager (`design/stakeholders.md`), working on a project spread over repositories.

**What the request named.** The principal's review of pull request 24 (2026-12-04): "Command to add another upstream and fork to a VM since that happens quite often -- discover that the work requires also fixes somewhereelse"; line comments: "we will usually work on several repositories at once in a VM", "This should be a normal case.", "We should allow multiple `--from`"; issue 27, answer 3: "Yes, we should adjust that -- see how we are developing `werkstatt` already on three repos at once!"; w1's question 1 (2026-12-04): "Modama is already spread over submodules, and we will add a few more in the next steps." That is the need of `design/requirements.md`, section 4, for the usual case.

**Builds on** the change `w1-werkstatt-commands` (its decisions are cited as "w1 decision n"), the change `6-enrolment-machine-half`, the change `3-claudes-home` and the interface `d7-6-enrolment-interface`.

**What changes towards the user.** `--add-repo` at `create`; the command `werkstatt add`; `devvm add-work`; `devvm status` lists every checkout; in the machine, every command works in each checkout, submodules are initialised, a submodule whose project is a repository of the machine has a remote `local`, and the instruction file holds a part per repository.

**Premises nobody confirmed** (an agent's proposal unless marked):

- The names `--add-repo` (the principal asked for a separate name, "See `--add-dir` of Claude"), `werkstatt add`, `devvm add-work`, the remote `local`, `[rules]`; the record's format.
- What counts as the principal's own upstream for the default of `[rules]`: GitHub names the principal's account (`principal_id`, `principal_login`) as its owner. To refine: organisations of the principal's, such as `modama-rdm`, named once in `werkstatt init`.
- A fine-grained token can select every fork a machine needs: GitHub's page names a limit of 50 tokens per account and no limit of repositories per token (read 2026-12-04; absence is not proof).
- GitHub keeps a fine-grained token's value when its repositories are edited (not described on the page; trial 2.1).
- `GET /repos/{owner}/{repo}` with the machine's token reports `permissions.push` for a selected fork and not for another (w1, trial 2.3).
- A second `devvm setup-dev` without `--claude-token-file` keeps the stored Claude token (change `6-enrolment-machine-half` says it is replaced when given; trial 2.2).
- `git -c protocol.allow=never -c protocol.https.allow=always submodule update --init --recursive -- PATH…` fetches a submodule only over HTTPS and refuses `ext::`, `file://` and SSH addresses (from memory of git's `protocol.allow`; trial 2.3).

**Must-examples.** E53 (the token pasted once) holds for a replaced token too: the scenario "A new token for all forks". E55 (the last step is `werkstatt-done`): "A pair of pushes per checkout". E56 (a second start goes on): "`add` started again".

**The guard and its harmless input.** `werkstatt-incoming` stays a safeguard and is now chosen per checkout; the new risk is a commit of one repository's upstream taken as "from upstream" in another's checkout. Harmless input: in the sandbox, a machine with two repositories; on the second's upstream a commit "egg: other upstream", fetched into the first checkout as a remote and merged on a branch; `werkstatt-incoming` in the first checkout must list it as foreign and end with status 1. Noted in the field test's log and on the issue "Guard drills". **What holds when the check misses:** the token reaches only the machine's forks, and the principal merges.
