# Design: `werkstatt init` and `werkstatt create`

Not reviewed by a person. "Proposal" means an agent's proposal in this change. "Answer n" is the principal's answer to point n of `uellue-bot/werkstatt` issue 27, comment of 2026-12-04; "review" and "line comment" are theirs on pull request 24 of the same day; "question n" is one of the seven of this change's first version, answered by the principal on 2026-12-04 (below, "The answers to the seven questions").

## Context

Today the principal sets four `DEVVM_ENROL_…` lines and a parameter file by hand, runs `devvm create --agent --from` and `devvm setup-dev --claude-token-file`, does the fork's settings in the browser as the bot, and types the machine's GitHub token in the machine (README, "Enrolling an agent machine"; `design/runbooks/new-repository.md` on `r-runbook-draft`, steps 2 to 4, 7 and 8). The commands carry those steps. The runbook's steps 1 and 9 to 12 (a new repository, its history, the scan) and step 5 (rules on upstream) are not carried: "Normally one will start with an existing repo" (line comment).

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | One command `bin/werkstatt` with `init` and `create`, Python's standard library, beside `werkstatt-update`. It calls `gh` and `devvm` as programs with argument lists, never through a shell. | review ("`werkstatt init` … `werkstatt create ...`"); the form: proposal | yes |
| 2 | Settings in `~/.config/werkstatt/site.env`, lines `WERKSTATT_NAME='value'` as in devvm's `site.env`, read as text and not run as shell. Only this file is read, not the environment: who the bot is must not come from a variable a project sets. Written by `init`, which offers the file's values on a second run and says which lines changed, as `devvm setup` does. | line comments: "a global config adjacent to current devvm config", "Please prefix all env variables with `WERKSTATT_`"; file only: proposal | yes |
| 3 | The administrative token is a login of `gh` itself, made by `gh auth login --web --insecure-storage` with `GH_CONFIG_DIR=~/.config/werkstatt/gh` (folder mode 700; gh writes `hosts.yml`, mode 600). Werkstatt's code never reads that file and never calls `gh auth token`. Not the keyring: its entries are not kept apart per folder (not verified), so a login there could replace the principal's. Not a second account in the principal's own `gh`: `gh auth switch` would make their next command run as the bot. | answer 1: "Let's keep it similar to how `gh` keeps its key/token for the main account. If it is safe enough for `gh`, it is fine for us."; the folder and the plain file: question 2, decided ("let's run with that!") | yes |
| 4 | Acts as the bot run `gh api` with `GH_CONFIG_DIR` set and `GH_TOKEN`, `GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN` and `GH_HOST` taken out of the child's environment; acts as the principal run `gh` without `GH_CONFIG_DIR`. Before the first act of a run, `GET /user` on each side must give the account numbers of the settings. `devvm` and everything it starts get neither variable. | proposal (security) | yes |
| 5 | Every parameter is shown with its default, Enter keeps it, a typed value replaces it. Every step that makes or changes something says what it will do and as which account, and asks `[y/N]`; only `y` goes on, anything else stops the command, which says what exists so far. A step whose work is found done says so and asks nothing. Each question carries a short name in brackets (`[fork]`, `[limit]`), so that the principal's record of which to fold can cite them. No option answers for the person. | answer 5: "please make every step and parameter with a default, if you can guess one, a possibility to change/adjust, if applicable, and a confirmation. I can then keep record which of these may need adjusting or can be confirmed implicitly with others."; names, `n` stops: proposal | yes |
| 6 | The fork is `BOT/<upstream's name>`. It counts as the fork only when GitHub says it is a fork whose parent has upstream's repository number. Absent: `create` offers to fork (question 5: "we do support creating a fork if needed"). Present and not that: stop. An upstream that GitHub does not know or reports as private is refused (question 5: "We don't handle an upstream that doesn't exist yet"; a private upstream is `uellue-bot/werkstatt#29`). A fork under another name is not looked for: the machine half derives the fork's address from the name (change `6-enrolment-machine-half`). When upstream is the bot's own repository, it is the work repository, with the warning of answer 78 P. | line comment: "`--work` we will be able to derive from existing forks in `uellue-bot`."; the test by number: proposal | yes |
| 7 | The machine's GitHub token: `create` prints a link to GitHub's form with name, description, owner, 30 days and the permissions of `design/runbooks/agent-account.md`, step 0, and names the fork to select by hand. It reads the token at the workstation's prompt without echo, before the machine is made, so that the prompt stands in a window that has shown no machine's output [D 106: 265]. After the enrolment it goes to `gh auth login --with-token` in the machine on standard input, then `gh auth setup-git`. | answer 2: "let's keep the pre-filled link for now"; review: "GitHub automatically with administrative token if possible"; the prompt on the workstation: question 3, decided ("yes sounds good like that!") | yes |
| 8 | The Werkstatt version: `--werkstatt https://github.com/OWNER/REPO@REF`, REF a branch, tag or commit id; default `WERKSTATT_ENROL_SOURCE`. `create` resolves it with `git ls-remote` to a full commit id, shows the id, and says when the owner is the bot's account, whose branches agents write. | line comment: "That should be a separate argument pointing to somewhere on GitHub?"; the spelling: proposal | yes |
| 9 | `create` runs `devvm -n NAME create --agent --from UPSTREAM` and `devvm -n NAME setup-dev --enrol-remote … --enrol-commit … --enrol-script enrolment/enrol --enrol-params ~/.config/werkstatt/enrol-params [--claude-token-file FILE]`, with the terminal passed through, so devvm's own question about a definition is answered by the principal. `init` writes the parameter file from the settings. | answer 4: "I'd say we wrap them and see where that goes!"; the options: question 6, decided ("sounds reasonable, let's try it that way!") | yes |
| 10 | Nothing is deleted or undone, on GitHub or on the workstation. After a stop the same command is started again and goes on: steps on GitHub find their work done, an existing agent machine of that name is used after a question. A token made in vain is named with the page where the bot deletes it. | proposal; E56 for the second run | yes |
| 11 | The Claude token is a file named with `--claude-token-file`, as today; without one `create` goes on and the enrolment says how to hand one over. | review asks for "the Claude auth flow"; kept as today: question 4, decided ("Ok let's try that for now."); `uellue-bot/devvm#15`, issue 22 | yes |
| 13 | No list of the principal's repositories is kept, written or placed: not by `init`, not in the parameter file, not in the instruction text. Who needs to know the repositories lists the bot's. This changes the design's "a 'what is what' list in the template and site file" (task 4.3). | the principal, 2026-12-04, answering w2's question 2: "Let's just drop the 'what-is-what' for the time being, I think that just complicates. It was an older idea that somehow started to dangle. Repo list is redundant with listing the repos owned by the bot account. We just do that when we need that info. We add a map/misc repo if and when we need it." (in place of question 7's answer of the same morning) | yes |
| 14 | Several machines may work on one upstream and fork, each with its own name (`-n`) and its own token. When the fork exists and another machine already works on it, `create` finds the steps on GitHub done, reuses the fork, and makes the new machine's token from the link as always; the fork is selected in both tokens. Only the machine's name tells them apart: with the default name a second `create` finds the first machine and asks to go on with it (decision 10), so the README says to give `-n`. | the principal, 2026-12-04, answering w2's question 5: "on the host one can create several VMs per upstream repo + fork I'd say. One just has to specify a VM name in that case."; the reuse: proposal | yes |
| 12 | Per machine nothing is stored by Werkstatt on the workstation. What a machine works on is devvm's stored definition and D2 below, shown by `devvm status`. | line comment: "Ideally we can just pull that info from a VM e.g. with `devvm ls`." | yes |

## Requirements on devvm (`uellue-bot/devvm#7`)

They change the table of `enrolment-interface` first, then devvm; devvm's own change cites them. D1 and D2 are decided (question 6, 2026-12-04: "sounds reasonable, let's try it that way!").
- **D1** `setup-dev` on an agent machine takes `--enrol-remote`, `--enrol-commit`, `--enrol-script` and `--enrol-params`; each wins over its `DEVVM_ENROL_…` line. Row I1 becomes "from `site.env` or the command line, neither from a project's `config.env` nor from the environment". The reason for I1 holds: a command line is the workstation user's word.
- **D2** `setup-dev` stores the four values it used with the machine's definition in the pool; a later `setup-dev` without the options uses them before `site.env`, and `status` shows them. Without it, the README's "run `devvm -n VM setup-dev` again" after a reset stops for want of an enrolment.
- **D3** `devvm -n NAME ssh COMMAND` passes its standard input to the command (to verify; a requirement only if it does not).

## Several repositories per machine (piece w2, the change `w2-several-repositories`)

"we will usually work on several repositories at once in a VM" (line comment); "This should be a normal case."; answer 3. Its first version: one machine, several checkouts, each with its own upstream and fork, checked one by one. The order is decided (question 1, 2026-12-04): "we can implement it in that order, but I'd like to only start testing once we also have several in place. In practice that will be the case more often than not, incl. for th crawler that we are targeting: Modama is already spread over submodules, and we will add a few more in the next steps." The table below is where w2 starts; its change specifies it.

| Part | Today | With w2 |
|---|---|---|
| `werkstatt create` | one `--from`; a second is refused | `--from` for the primary repository, `--add-repo` for each further one: the steps on GitHub per upstream, one token for all the forks |
| `werkstatt add -n NAME --from URL` | does not exist | the steps on GitHub, the token's page to add the fork, the clone, the enrolment again |
| devvm `create --from` | one remote: definition and clone | **D4** a way to clone a further work repository into an existing agent machine, stored and shown in `status`; **D5** row I3 names every checkout with its upstream |
| `/etc/werkstatt/enrolment` | one upstream, fork, checkout | one entry per checkout |
| `werkstatt-incoming` | the record's one upstream | the entry of the checkout it runs in; none: status 2 |
| `werkstatt-done` | one pair of pushes | a pair per checkout, each line naming it |
| the placed instruction file | one repository's `CLAUDE.md` as the last part, to the end of the file | a part per repository; how a part ends is a guard's question and the reason this is a piece of its own |
| `werkstatt-claude` | `--add-dir` one checkout; "the placed rules are behind" for one | every checkout |
| the machine's token | one fork | every fork the machine works on |

## Security

- **The administrative token** can do what gh's scopes allow on everything the bot reaches. It lies in one file (decision 3), is read only by `gh` children of `init` and of the steps of `create` that act as the bot, and reaches no argument, no output, no machine, and no environment. A token that is in the principal's environment by chance is kept from those children (decision 4). The remedy if it leaks: as the bot, Settings, Applications, Authorized OAuth Apps, revoke "GitHub CLI"; then `werkstatt init` again.
- **The wrong account at `init`:** the browser's profile decides who logs in. `init` compares the login's account number with the principal's own and refuses and logs out when they are equal.
- **Hostile names and answers.** An upstream is taken only as `https://github.com/OWNER/REPO` (the canonical form of the machine half), OWNER and REPO in letters, digits, `.`, `_`, `-`, not starting with `-` or `.`; a machine name by devvm's rule. API paths and the link are built from such values only, the link's values URL-encoded. Everything GitHub or the machine returns is data: printed as printable ASCII, compared, never run or used as a path. Accounts and repositories are compared by number, not by name.
- **The link** holds the machine's name, a description, the bot's login, 30 and the permission names. No secret.
- **Asked before:** every act on GitHub and the making of the machine (decision 5). Nothing is deleted (decision 10).
- **The machine's token** is checked before it is sent: fine-grained, the bot's, write on the fork. Its reach beyond the fork is set on GitHub's form by the principal and is not checked here; `werkstatt-done` checks the push to upstream.
- **Several machines on one fork** (decision 14): each can push to the fork's branches, so one machine's commits reach another's checkout when it fetches; `werkstatt-incoming` reports them as foreign unless signed with its own key or accepted. Each token is deleted on its own; deleting one machine's token leaves the other's working.

## Checked, and not

Checked in GitHub's documentation, docs.github.com, 2026-12-04:

- "Managing your personal access tokens": the form at `https://github.com/settings/personal-access-tokens/new` takes `name` (40 characters), `description`, `target_name`, `expires_in` (1 to 366 or `none`) and permission names, among them `contents`, `issues`, `pull_requests`, `workflows`, `actions`, `code_quality`, `statuses`, `vulnerability_alerts`, `deployments`, `security_events`, `repository_advisories`, `metadata`. No parameter selects repositories. "Each token is limited to access resources owned by a single user or organization."
- REST API, "Forks": `POST /repos/{owner}/{repo}/forks`, answer 202, "Forking a Repository happens asynchronously". "Repositories": `PATCH /repos/{owner}/{repo}` with `has_issues`; "The parent and source objects are present when the repository is a fork." "Collaborators": `PUT /repos/{owner}/{repo}/collaborators/{username}`, 201 for a new invitation, 204 otherwise. "Repository invitations": `GET /user/repository_invitations`, `PATCH /user/repository_invitations/{invitation_id}`, 204. "Repository interactions": `PUT /repos/{owner}/{repo}/interaction-limits` with `limit` `collaborators_only` and `expiry` `six_months`; the answer holds `expires_at`; 409 when the owner has a limit. "Labels": `POST /repos/{owner}/{repo}/labels`.
- "Permissions required for fine-grained personal access tokens": the acts above need Administration (write), which also allows `DELETE /repos/{owner}/{repo}`; the `PATCH` of an invitation is not listed.
- "Scopes for OAuth apps": `delete_repo` is a scope of its own beside `repo`.
- Checked in gh's own help (`gh auth login --help` and `gh help environment` of gh 2.46.0) and manual (cli.github.com, `gh auth login`, 2026-12-04): the browser flow is the default; "If a credential store is not found or there is an issue using it gh will fallback to writing the token to a plain text file."; `--insecure-storage`; `GH_CONFIG_DIR`; "The minimum required scopes for the token are: `repo`, `read:org`, and `gist`." The current manual names a classic token for `--with-token` and `GH_TOKEN` for a fine-grained one.

Not verified: the premises of `proposal.md`; what GitHub answers when a label exists; which scopes gh's browser flow asks for.

## The counts and the impatient probe

The principal, 2026-12-04, as passed on by the directing session: "yes, please add them! At least as a probe to generate feedback -- as you said, it is only a poor proxy for human behavior."

- **The counts:** per command in the usual case, what a person types, pastes, decides, how often they change between browser, workstation and machine, and the minutes of waiting, beside the same counts for the runbook's way by hand.
- **The impatient probe:** the hallway-test skill of the kaizen plugin (0.6.1-dev.2) has the mode "Hint-following (the impatient user)" with its brief `references/impatient-brief.md`. The probe is that mode with a rule set on top, which is an agent's proposal: no README at all, Enter on every default, three injected slips (a typo in a repository's name, an interrupt in the middle of `werkstatt create` followed by a second start, a wrong answer at one confirmation). It does not replace the principal's field test.

Both, the hallway test and the field test run after w2, over w1 and w2 together (question 1); the tasks of the change `w2-several-repositories` carry them.

## The answers to the seven questions

The principal, 2026-12-04, in reply to the first version's questions (passed on by the directing session; read back on pull request 28):

- **1** The cut: "we can implement it in that order, but I'd like to only start testing once we also have several in place." w1 is built and reviewed; its testing moves to w2.
- **2** The administrative token in gh's own login in `~/.config/werkstatt/gh/`: "let's run with that!" (decision 3).
- **3** The token pasted at the workstation's prompt: "yes sounds good like that!" (decision 7).
- **4** The Claude token stays a file: "Ok let's try that for now." (decision 11).
- **5** "private upstream: Ok, create an issue to implement that some time after we have it working smoothly with public ones! We don't handle an upstream that doesn't exist yet, but we do support creating a fork if needed, I'd say". The issue is `uellue-bot/werkstatt#29` (decision 6).
- **6** devvm's options: "sounds reasonable, let's try it that way!" (D1, D2).
- **7** "yes exactly, the what-is-what list. We should check for that and possibly create it in `werkstatt init`, i.e. in scope here -- unless we don't want a portfolio at all." Withdrawn the same day, answering w2's question 2: "Let's just drop the 'what-is-what' for the time being, I think that just complicates." (decision 13).

Later on 2026-12-04 the principal answered w2's questions; two touch w1: question 2 drops the list (decision 13), question 5 allows several machines per fork (decision 14). They are quoted in the design of `w2-several-repositories`.

## Who builds, who reviews

`design/plan.md`, section 5: code that handles the administrative token and checks what becomes a machine's fork is built as a piece that guards. Opus 5.5 builds; the review is on Fable 5.2, by an agent that did not write it. D1 to D3 are devvm's own change, built and reviewed there.
