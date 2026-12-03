# Runbook: a new repository that an agent works on, from creating it to the first session

## For people

You have a project on your workstation and want an agent to work on it through the bot's account. This runbook is the list of steps, in order, from creating the repository on GitHub to the first session in an agent machine. Most steps are yours. Each says who does it, what to look at when it is done, and what you should see.

What it adds to the first run, `design/runbooks/agent-account.md`: you accept the bot's invitation, the end date of the limit on comments is written down, the label `idea` exists, the history is scanned for private values before it is first published, the base of every pull request is checked, and the first session gets a brief.

The decisions in it are yours: the token is one per agent machine, for the one fork only, with an end date; the scan before the first publication runs in an agent machine, and you hand it the private values (answer 71 in `openspec/stage-3-answers.md`). That makes the machine a place that holds private values: it is made for this step and removed after it (step 10).

Where something is not settled, the step says so and the question is in the list at the end ("Open questions").

## For agents

Not reviewed by a person. Written for piece r of `design/plan.md`, section 3, after `openspec/briefs/r.md` and `uellue-bot/skills#3`. No step was run; where a page of GitHub is described from the first runbook or from memory it says "from memory, check at the act".

### Words and names

- **Principal:** the person who owns the project and directs the agent (in the examples `uellue`). **Bot:** the GitHub account the agent acts through (`uellue-bot`). **Workstation:** the principal's own machine. **Agent machine:** a virtual machine made with `devvm` in which the agent works.
- **Upstream:** the principal's repository, `<owner>/<repo>`; its issues are the public tracker. **Fork:** the bot's copy, `<bot>/<repo>`; its issues are the working tracker, open to collaborators only. The agent pushes branches to the fork only.
- **Base repository:** the repository a pull request goes into. **Ready link:** the link that opens GitHub's form for a pull request with the agent's draft filled in (`plugins/kaizen/scripts/pr_link.py` of `uellue-bot/skills`, branch `build`).
- **Dated list:** the list on the workstation of limits and tokens that end, with a warning before each (`design/plan.md`, section 7, last row). It is not built yet (open question 1).
- In a step, "as the bot" means in the browser, logged in as the bot (another browser profile than the principal's), or in the agent machine with the bot's token.

### What you need before step 1

- The project as a local git repository on the workstation, with its private values as exact strings (a token, coordinates, addresses, host names, the values of `.env`), and a private data check if it has one.
- The bot's account and the principal's, both logged in, each in its own browser profile.
- `devvm` set up on the workstation (its README, "A VM from a remote"), and `gh` logged in as the principal.
- The files `agent-account.md` and this one, read once.

Set these names in your head, or in the shell of whoever runs a command; the commands below write them as `${OWNER:?}` so that an unset one stops the command:

```bash
OWNER=uellue                  # the principal's GitHub login
BOT=uellue-bot                # the bot's GitHub login
REPO=energymanager            # the project's name (an invented example: use yours)
BOT_EMAIL=...                 # the bot's address: the value of BOT_EMAIL in agent-account.md, "Variables"
VM="${REPO}-first"            # the name of the agent machine of step 6
```

### Steps

#### 1. Create the repository (the principal, in the browser)

- Page: github.com/new. Owner `<owner>`, name `<repo>`, public. Pick the licence on the form (the principal likes picking it there; `uellue-bot/skills#3`, open points).
- Why this matters: the licence makes a first commit, "Initial commit" by `GitHub`, that is unrelated to your local history. The local history is later rebased onto it, not merged (step 9). An empty repository has no commit for devvm to start from.
- Look at: `gh api "repos/${OWNER:?}/${REPO:?}" --jq '.license.spdx_id, .private'`.
- Expect: your licence's identifier (for example `MIT`) and `false`. `gh api "repos/${OWNER:?}/${REPO:?}/commits" --jq 'length'` prints `1`.

#### 2. The fork, with the invitation (as the bot, then the principal)

1. As the bot: open `<owner>/<repo>`, Fork. The owner of the fork must be the bot.
2. As the bot: fork, Settings, General, Features: turn Issues on (a fork starts with Issues off).
3. As the bot: fork, Settings, Collaborators: add `<owner>` with write access.
4. As the principal: accept the invitation (the mail, a notification, or the page the invitation links to). This must happen before step 3's limit; with the limit set and the invitation open, the principal's own comments are shut out too (the first runbook, step 0, run of 2026-11-26).
- Look at (as the principal): `gh api "repos/${BOT:?}/${REPO:?}" --jq '.has_issues, .permissions.push'`.
- Expect: `true` and `true`. `push` is `false` while the invitation is open.

#### 3. The limit on comments (as the bot; the principal writes down the date)

- Page (from memory, check at the act; the first runbook's words): fork, Settings, Moderation options, Interaction limits: "Limit to repository collaborators", 6 months. It lapses after that and has to be renewed. It stops everyone without write access from commenting and from opening issues and pull requests on the fork.
- The principal writes `<fork> limit until <date>` into the dated list: the date is six months after today. Open question 1 says where, until the list exists.
- Look at: the same page, in the browser. The bot's token cannot read this setting (HTTP 403), so there is no command that checks it.
- Expect: the limit shown with its end date, and the principal still able to comment on the fork (step 2 done).

#### 4. The label `idea` (as the bot)

- Page (from memory, check at the act): fork, Issues, Labels, New label, name `idea`. It marks a note that is not yet actionable; Discussions stay off. Later, `gh label create idea --repo "${BOT:?}/${REPO:?}"` does the same with a token that has Issues write.
- Look at: `gh label list --repo "${BOT:?}/${REPO:?}"`.
- Expect: `idea` in the list beside GitHub's defaults. Further label names are not decided (open question 6).

#### 5. The bot's identity (the principal decides; the agent uses it)

- The commits the agent makes carry the bot's login as name and `${BOT_EMAIL}` as address (answer 13). A change of that is the principal's. The first runbook, step 3, sets it in a machine.
- Existing commits of the local history keep the author name; only their address is replaced (step 9).
- Look at: nothing to check yet; the agent states both values back in the first session's brief (step 8).

#### 6. The agent machine and its token (the principal; the token as the bot)

For one machine: a token for the fork only, with an end date. The first runbook gives a token for all repositories and no end date, and stays as the record of its run 0.

1. On the workstation, make the machine from the upstream's definition with the fork as its work repository (devvm's README, "A VM from a remote"):
   ```bash
   devvm -n "${VM:?}" create --from "https://github.com/${OWNER:?}/${REPO:?}" --work "https://github.com/${BOT:?}/${REPO:?}"
   devvm -n "${VM:?}" setup-dev
   ```
   Expect the question "Trust this definition and run it on this workstation? [y/N]". A new repository has no `.devvm/` yet, so the definition is empty: devvm's defaults and the site's settings. Answer `y` after reading what it shows. The VM shares nothing with the workstation. The fork is cloned in the VM's home as `~/<repo>`. Do not take a snapshot after step 8; only the machine's disk may hold the private values.
2. As the bot, in the browser: Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token (from memory, check at the act):
   - resource owner: the bot; expiration: 30 days (the design's period, a trial: `design/design.md`, section 2, "Per VM"; for a machine that lives a few hours, the end date is the longest it can be misused);
   - repository access: "Only select repositories", the fork `<bot>/<repo>`, nothing else;
   - repository permissions as in the first runbook, step 0, as narrowed on 2026-11-30: read and write for Contents, Issues, Pull requests and Workflows; read for Actions, Code quality, Commit statuses, Dependabot alerts, Deployments, Metadata, Repository advisories, Repository license policy and Security events; everything else off; account permissions none. The reasons are in that step.
3. The principal types the token into the machine as the first runbook's steps 2 to 4 do (tools, identity from step 5 here, `gh auth login`), until the enrolment replaces them (pieces d7 and 6, not merged). That runbook pastes a secret into a machine's window, which the design wants to end; it is the way until the enrolment exists. Never put the token into a chat or a file of a repository.
4. In the machine, add the principal's repository as `upstream` and aim `gh` at the fork (`gh repo clone` does this itself; the plain clone of step 1 does not):
   ```bash
   cd "$HOME/${REPO:?}" && git remote add upstream "https://github.com/${OWNER:?}/${REPO:?}.git"
   ```
- Look at: in the machine, `gh api user --jq .login` and `git -C "$HOME/${REPO:?}" remote -v`.
- Expect: the bot's login; `origin` the fork and `upstream` the principal's repository.

#### 7. The checks of reach (the agent, in the machine; the principal reads the output)

`skills#3`, point 4, and the first runbook's step 6:

```bash
cd "$HOME/${REPO:?}"
git remote set-url --push upstream DISABLED-push-to-fork-instead
gh repo set-default "${BOT:?}/${REPO:?}"
git push --dry-run "https://github.com/${OWNER:?}/${REPO:?}.git" HEAD:refs/heads/reach-check
gh api "repos/${OWNER:?}/${REPO:?}" --jq .permissions
gh api "repos/${BOT:?}/${REPO:?}" --jq .permissions
```

- Look at: the three outputs.
- Expect: the dry-run push refused (403, "Permission to ... denied to <bot>"); upstream `push` and `admin` both `false`; the fork `push` `true` (`admin` is `true` too, as the owner; the token has no Administration right).

#### 8. The values and the brief (the principal, then the agent)

The scan of step 9 needs the private values themselves. The principal decided to hand them to the machine (answer 71: "I think we can hand these to a VM -- at some point we have to check, and better in a VM! In the end its the person's problem that put the info there in the first place."). The way is an agent's proposal that follows from that: a file copied in, since the design keeps secrets out of a machine's window (`design/design.md`, section 2, "No flow asks for the principal's secrets", a trial).

1. **What the machine is told:** the exact strings to look for, one per line, in a file on the workstation outside every repository, for example `~/scan-values-<repo>.txt`, mode 600. In the second run these were: the values of `.env`, a token of a home service, coordinates, the public address and place name, addresses of the local network, e-mail addresses, home paths, host names, MAC addresses. Never as text in the chat or in a repository.
2. Copy it in (devvm's `cp`, README "devvm cp"):
   ```bash
   devvm -n "${VM:?}" cp ~/scan-values-"${REPO:?}".txt :scan-values.txt
   devvm -n "${VM:?}" ssh 'chmod 600 ~/scan-values.txt'
   ```
3. **What then holds the values:** the machine's disk and every later snapshot of it, and the session's transcript wherever the session reads or prints a value. So the machine is the one made in step 6 for this purpose, it gets no snapshot from here on, and it is removed in step 10 with its snapshots. If a credential is among the values and the principal wants it out of reach afterwards, replace it then.
4. **What the session does with them:** it uses the file only through the commands of step 9, which print where a value was found (commit, path, line) and never the value; it does not print or read the file otherwise, and it does not repeat a value in what it posts or commits.
5. The principal pastes this brief into the first session (start it as the first runbook's step 8 does, until `werkstatt-claude` is placed by the enrolment). Fill in the names:
   ```text
   This repository is new and its history is not public yet. Nothing from it is pushed anywhere until I say so.
   Repository: <owner>/<repo> (upstream), your fork: <bot>/<repo>. Open no pull request; I open it from a link you give me.
   Your name for commits: <bot>. Your address: <bot address>.
   The local history is in ~/history.bundle. Rebase it onto the fork's main (the licence commit); do not merge.
   The values to look for are in ~/scan-values.txt. Never print the file or a value; report only commit, path and line.
   Do step 9 of design/runbooks/new-repository.md in its order and tell me after each part what you found.
   ```
- Look at: the session's first answer.
- Expect: it names the repository, the name and address, "rebase, not merge", and that the scan has not run yet.

#### 9. Before the first publication (the agent, in the machine; the principal reads)

The principal first makes the bundle on the workstation, as the way back, and copies it in: `git bundle create ~/history.bundle --all` in the project, then `devvm -n "${VM:?}" cp ~/history.bundle :history.bundle`. The bundle is also the principal's copy if the machine is lost. Then the agent, in order, in a clone of the bundle (`git clone ~/history.bundle ~/work-history`):

1. **Rebase onto the licence commit:** add the fork's `main` as a remote and replay the history on it: `git rebase --onto origin/main --root <branch>`. A conflict stops the step; the agent reports it and does not resolve it by guess.
2. **The commit address:** every commit's author and committer address becomes `${BOT_EMAIL}`; the author name stays (`git filter-branch --env-filter`, as in `skills#3`, point 3).
3. **Stray files:** found by `git log --all --name-only --format= | sort -u`, and removed from every commit (`git filter-branch --index-filter`): editor lock files, `__pycache__`, anything the principal names. `.gitignore` is extended so they do not return. In the second run: a lock file of `.env` that held a user and host name, and `.pyc` files.
4. **The scan of the whole history, messages included:** for each of the three commands, no output means no finding.
   ```bash
   # file contents of every commit: prints commit:path:line only
   git grep -n -a -F -f ~/scan-values.txt $(git rev-list --all) | cut -d: -f1-3
   # author and committer name and address, and message, of every commit: prints the commit
   for c in $(git rev-list --all); do git show -s --format='%an%n%ae%n%cn%n%ce%n%B' "$c" | grep -q -F -f ~/scan-values.txt && echo "$c"; done
   # file names: prints a line only if a path holds a value
   git log --all --name-only --format= | sort -u | grep -q -F -f ~/scan-values.txt && echo "a path holds a value"
   ```
   Run before step 3 to know what must go, and again on the branch to be pushed after step 4; only the second run counts. The project's own private data check runs too, if it has one. These commands search the exact strings; a value in another form (encoded, split over lines) is not found.
5. **Rebuild by area:** the small commits become one per area (in the second run: setup, requirements, plan, private-data check, archive, stack, README), so that the first review reads areas, not 28 steps. The author name of the rebuilt commits is open question 5.
6. **Push** the branch to the fork only: `git push -u origin <branch>`. The fork is public: this is the first publication.
- Look at: the three scan outputs on the final branch; `git log --oneline upstream/main..HEAD` in the clone (after `git fetch upstream`); on the fork, the branch's commits in the browser.
- Expect: empty scan output; the rebuilt commits on top of the licence commit with no merge commit; the bot's address on each. The principal reads the fork's branch before step 10.

#### 10. Remove the machine (the principal, on the workstation)

- After the push is read and the principal is content: `devvm -n "${VM:?}" destroy -y` (removes the disk and its snapshots), and delete the bot's token of step 6 at Developer settings, Fine-grained tokens, if it should not wait for its end date (from memory, check at the act). Remove the values file and the bundle from the workstation if they are not wanted: `rm -- ~/scan-values-"${REPO:?}".txt`.
- Why: a machine that held private values, or is suspect or spent, is rebuilt, not cleaned (`design/design.md`, section 2, "Per VM"). The next session works in a new machine with a token of its own (steps 6 and 7 again, without the values).
- Look at: `devvm ls -a`; the bot's token list.
- Expect: no machine named `<repo>-first`; the token gone or showing its end date.

#### 11. Pull requests (the principal opens them; the agent prepares)

- A pull request into the principal's repository has its head on the fork. The bot's token cannot open one there (`GraphQL: Resource not accessible by personal access token (createPullRequest)`, `skills#3`, 2026-11-22), and the design has the principal open them from a ready link (answer 14; `uellue/energymanager` pull request 1 shows the bot as author, which is history).
- The agent gives the link made by `pr_link.py` with `--base <owner>/<repo> --base-branch main --head-owner <bot> --head-branch <branch>`, which prints the link and, apart, `Repository:`, `Base:` and `Head:`. The hand-over message names the base in words: "base: `<owner>/<repo>`, `main`".
- The principal, before pressing Create, compares the base repository on GitHub's form with the message. GitHub's form can offer the fork as base; on 2026-11-22 a pull request was merged into the fork's `main` that way.
- After the principal reports the merge, the agent checks that the commits are on the principal's `main` before it deletes the branch:
  ```bash
  git fetch upstream
  git cherry upstream/main <branch>
  ```
  Expect every line to start with `-` (or no output): each commit has its equivalent upstream. A line starting with `+` means a commit is not there; keep the branch. A watcher event "new pull request by the principal" on the fork is another sign that the base was wrong.
- Undo a merge into the fork (the comment of 2026-11-22, not run since): reopen the pull request against the principal's repository from the same branch. After it is merged there, check that the trees are equal, then reset the fork's `main`:
  ```bash
  git fetch origin upstream
  test "$(git rev-parse origin/main^{tree})" = "$(git rev-parse upstream/main^{tree})" && git push --force-with-lease=main:"$(git rev-parse origin/main)" origin upstream/main:main
  ```
  The fork's `main` follows upstream and nothing else.
- Look at: the pull request's "base repository" on GitHub.
- Expect: `<owner>/<repo>`.

#### 12. Lists on the workstation (nothing to add; one question to expect)

- None of the lists W10-8 names has to be edited by hand for now. devvm keeps no list of trusted remotes: at the first `create --from` it asks whether the remote's `.devvm/` is trusted, and remembers the answer for that content (answer 75, a trial; step 6 shows the question). Expect it again when `.devvm/` changes.
- The what-is-what list of the template and the watcher's forks are later.

#### 13. Left to the principal, with a line for the result

Write each result as a line with the date in the place the principal keeps such notes (open question 1).

1. **Rules on upstream `main`** (Settings, Rules, New branch ruleset; from memory, check at the act): no force push, no deletion, linear history, nobody on the bypass list, no required pull request (`design/record/debriefs/synthesis/part-4.md`, section 3). Done before the history is merged, they are easy; with them on and nobody exempt, not even an administrator can rename the default branch. `stable` and release tags get theirs when the repository has a release (`design/plan.md`, section 9; open question 3). Result line: `<repo> rules on main: <date>`.
2. **The Actions settings**, read once on upstream and on the fork and written down (`design/plan.md`, section 8; open question 2). Result line: what each page showed.
3. The check that it is done, as anyone: `gh api "repos/${OWNER:?}/${REPO:?}/rulesets"`, `gh label list --repo "${BOT:?}/${REPO:?}"`, `gh api "repos/${BOT:?}/${REPO:?}" --jq .has_issues`. It does not cover the invitation, the limit, the notifications or the Actions settings: those are the principal's word with a date.

### Not here, because

- **A fork made minutes ago has nothing to sync** (first runbook, step 0, "Sync fork"). For a repository forked long ago: `gh repo sync "${BOT:?}/${REPO:?}" --source "${OWNER:?}/${REPO:?}"`.
- **The bot's notifications** (first runbook, step 0, last bullet) are unchanged: the bot's part once per account, the principal's Watch on "Participating and @mentions" once per fork. Not repeated, so that the two do not drift apart.
- **The second half of wt-10** (the enrolment in a machine made from the remote, the signing key and key list line, the Claude token, the record and the watcher) belongs to the enrolment, pieces d7 (`create --agent`) and 6, not merged. Until then `agent-account.md` holds the steps inside a machine, and this runbook does not repeat them. Signing the rebuilt history and a key list's start date (W10-21) wait for the same pieces; it is an owed trial (`design/plan.md`, section 8).
- **A deployment host** (`skills#3`, point 6, "only merged code runs on it"): the design lets the agent test-deploy (`design/design.md`, section 4), and the two do not agree.
- **A colleague's variants** (an organisation, a co-maintained project): later (I2-g in `design/open-items.md`).
- **`gh` from GitHub's own package source** is the enrolment's (answer 1); the first runbook's step 2 still has it.
- **Points 7 to 12 of `skills#3`** (trust rule, the hook that labels texts, the issue watcher, text posted by the bot) are the reading helper's and the session instructions' (piece 4, not merged); the one thing of them a new repository needs, no value in posted text, is a line of the brief in step 8. **Points 13 to 20** are about several threads in one chat and a watch's lifetime, not about setting up a repository.
- **The agent on the principal's own machine under the principal's user** (`skills#3`, point 1) is not a way this runbook takes; the agent works in a machine.

### Open questions

- **1. Where the dates are written.** The dated list is not built (`design/plan.md`, section 7). Until it is, the end date of the limit (step 3) and the result lines (step 13) have no named place. For the three existing forks the date is 2027-05-26.
- **2. Which Actions setting is wanted.** "Limited or off" for the fork and three choices for first-time contributors on upstream (W10-4; wt-10, step 10); no source says which.
- **3. The pattern of the released branch and of release tags** for the rules of step 13, in a repository with no release yet (W10-5). The plan names `stable` and release tags without a pattern.
- **4. The first `.devvm/` of a project that has none** (W10-9): by a pull request from the first machine and a second machine after the merge, or committed in the browser before the rules. Until decided, the first machine runs on devvm's defaults.
- **5. The author name of commits rebuilt by area** (step 9): the principal's name, as in the second run, or the bot's, as answer 13 says for the runbook's identity.
- **6. The label names beyond `idea`** (W10-6): open until the label command of piece 11.
- **7. The way for a long history in the scan.** the first command of step 9 puts every commit on one command line, which a long history may exceed (the shell's limit on argument length). Tried only on a two-commit scratch repository; a long history needs another form.
