# Runbook: a new repository that an agent works on, from creating it to the first session

## For people

You have a project on your workstation and want an agent to work on it through the bot's account. This is the list of steps, in order, from creating the repository on GitHub to the first session in an agent machine. Most steps are yours. Each says who does it, what to look at, and what you should see.

It covers a repository under a personal account. For an organisation, see "Not here, because".

What it adds to the account runbook (`design/runbooks/agent-account.md`): you accept the bot's invitation, the end date of the limit on comments is written down, the label `idea` exists, the history is scanned for private values before it is first published, the base of every pull request is checked, and the first session gets a brief.

You decided two things: the token is one per agent machine, for the one fork only, with an end date; and the scan before the first publication runs in an agent machine, to which you hand the private values. That machine then holds private values, so it is made for this and removed after it (step 12).

What no source settles is in "Open questions" at the end.

## For agents

Not reviewed by a person. No step was run; the scan commands were tried on a scratch repository. A page of GitHub described from memory says "check at the act".

### What you need, and what is named here

- **Principal:** the person who owns the project and directs the agent (in examples `uellue`). **Bot:** the GitHub account the agent acts through (`uellue-bot`). **Workstation:** the principal's own machine. **Agent machine:** a virtual machine made with `devvm`, in which the agent works.
- **Upstream:** the principal's repository `<owner>/<repo>`; its issues are the public tracker. **Fork:** the bot's copy `<bot>/<repo>`; its issues are the working tracker, open to collaborators only. The agent pushes to the fork only. **Base repository:** the repository a pull request goes into. **Ready link:** a link that opens GitHub's form for a pull request with the agent's draft filled in.
- **The bot's account exists before step 1.** `design/runbooks/agent-account.md` in `uellue-bot/werkstatt`, branch `build`, made the first one. What you need from it: the bot's login, its address (variable `BOT_EMAIL` under "Variables" there) and its second factor. Have that file open for step 7: it holds the long command that installs `gh` (its step 2) and the way a token is typed into a machine (its step 4).
- The project as a git repository on the workstation; `devvm` set up (its README, "A VM from a remote"); `gh` logged in as the principal; two browser profiles, one logged in as the principal and one as the bot.
- The project's private values, as exact strings (step 9).

```bash
OWNER=a-lab                   # the principal's GitHub login (personal account)
BOT=uellue-bot                # the bot's GitHub login
REPO=aligner                  # the project's name
BOT_EMAIL=...                 # from agent-account.md, "Variables"
VM="${REPO}-first"            # the agent machine of step 7
```

Commands write `${OWNER:?}` so that an unset name stops them.

### Steps, in order

#### 1. Create the repository (principal, in the browser)

- github.com/new: owner `<owner>`, name `<repo>`, public. Pick the licence on the form. It makes a first commit, "Initial commit" by `GitHub`, unrelated to your local history; step 11 puts the local history on top of it (rebase, not merge). An empty repository would have no commit for devvm to start from.
- Look at: `gh api "repos/${OWNER:?}/${REPO:?}" --jq '.license.spdx_id, .private'`.
- Expect: the licence's identifier (`MIT`, say) and `false`.

#### 2. The fork and the invitation (bot, then principal)

1. As the bot: open `<owner>/<repo>`, Fork. The fork's owner must be the bot.
2. As the bot: fork, Settings, General, Features: Issues on (a fork starts with it off).
3. As the bot: fork, Settings, Collaborators: add `<owner>` with write access. This sends an invitation.
4. As the principal: accept it (mail, notification, or the page it links to). Do this before step 3's limit: with the limit set and the invitation open, your own comments on the fork are shut out too.
- Look at (as the principal): `gh api "repos/${BOT:?}/${REPO:?}" --jq '.has_issues, .permissions.push'`.
- Expect: `true` and `true`; `push` is `false` while the invitation is open.

#### 3. The limit on comments (bot; principal writes down the date)

- Page (check at the act): fork, Settings, Moderation options, Interaction limits: "Limit to repository collaborators", 6 months. It stops everyone without write access from commenting and from opening issues and pull requests on the fork, and it lapses after 6 months.
- Write down: `<fork> limit until <date>`, six months from today. The list meant for this is not built (open question 1). As a stopgap of this runbook, put a reminder five months ahead in the calendar you use.
- Look at: the same page, in the browser. The bot's token cannot read this setting (HTTP 403), so no command checks it.
- Expect: the limit with its end date; you can still comment on the fork.

#### 4. The label `idea` (bot)

- Page (check at the act): fork, Issues, Labels, New label, `idea`. It marks a note not yet actionable; Discussions stay off. Later `gh label create idea --repo "${BOT:?}/${REPO:?}"` does the same.
- Look at: `gh label list --repo "${BOT:?}/${REPO:?}"`.
- Expect: `idea` beside GitHub's defaults. Other names are open (open question 6).

#### 5. Rules on `main` and the Actions settings (principal, on upstream)

Do these now, before any history is merged.
- **Rules** (Settings, Rules; a "ruleset" is a set of rules for chosen branches; check at the act): a branch ruleset for `main` with no force push (nobody can rewrite published history), no deletion, and linear history (no merge commits: the history stays a straight line), nobody on the bypass list, no required pull request. With these on and nobody exempt, not even an administrator can rename `main`. `stable` and release tags get rules when the repository has a release (open question 3).
- **Actions** (Settings, Actions; open question 2): read the settings on upstream and on the fork once and write down what each shows.
- Look at: `gh api "repos/${OWNER:?}/${REPO:?}/rulesets" --jq 'length'`.
- Expect: `1`.

#### 6. The bot's identity (principal decides; run in the machine in step 7)

- Commits the agent makes carry the bot's login as name and `${BOT_EMAIL}` as address. A change of that is yours. In the machine:
  ```bash
  git config --global user.name "${BOT:?}"
  git config --global user.email "${BOT_EMAIL:?}"
  git config --global --list | grep '^user\.'
  ```
- Expect: two lines, the bot's name and address (the machine starts with yours, copied by `setup-dev`).

#### 7. The agent machine and its token (principal; token as the bot)

One token per machine, for the fork only, with an end date.
1. On the workstation:
   ```bash
   devvm -n "${VM:?}" create --from "https://github.com/${OWNER:?}/${REPO:?}" --work "https://github.com/${BOT:?}/${REPO:?}"
   devvm -n "${VM:?}" setup-dev
   devvm -n "${VM:?}" ssh 'claude --version'
   ```
   `create` asks "Trust this definition and run it on this workstation? [y/N]". A new repository has no `.devvm/`, so the definition is empty (devvm's defaults); answer `y` after reading what it shows. Expect a version number from the last command. The fork is cloned as `~/<repo>` in the machine. The machine shares nothing with the workstation. Take no snapshot from step 9 on.
2. As the bot (check at the act): Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token. Resource owner the bot; expiration 30 days (the design's period, a trial); repository access "Only select repositories", the fork only; permissions as in `agent-account.md`, step 0, "repository permissions (narrowed 2026-11-30)": read and write for Contents, Issues, Pull requests and Workflows; read for Actions, Code quality, Commit statuses, Dependabot alerts, Deployments, Metadata, Repository advisories, Repository license policy and Security events; the rest off; no account permissions.
3. In the machine (`devvm -n "${VM:?}" ssh`): install `gh` from GitHub's own repository (`agent-account.md`, step 2), do step 6, then log in as that file's step 4 does: `gh auth login --hostname github.com --git-protocol https` ("Paste an authentication token"), then `gh auth setup-git`. The principal types the token; it never goes into a chat or a repository. (Pasting a secret into a machine's window is what the enrolment, pieces d7 and 6, not merged, will replace.)
4. In the machine:
   ```bash
   cd "$HOME/${REPO:?}"
   git remote add upstream "https://github.com/${OWNER:?}/${REPO:?}.git"
   gh repo set-default "${BOT:?}/${REPO:?}"
   ```
- Look at: `gh api user --jq .login`; `git remote -v`; `gh repo set-default --view`.
- Expect: the bot's login; `origin` the fork and `upstream` the principal's repository; the fork named.

#### 8. The checks of reach (agent, in the machine; principal reads)

```bash
cd "$HOME/${REPO:?}"
git remote set-url --push upstream DISABLED-push-to-fork-instead
git push --dry-run "https://github.com/${OWNER:?}/${REPO:?}.git" HEAD:refs/heads/reach-check
gh api "repos/${OWNER:?}/${REPO:?}" --jq .permissions
gh api "repos/${BOT:?}/${REPO:?}" --jq .permissions
```
- Expect: the push refused (403, "denied to <bot>"); upstream `push` and `admin` `false`; the fork `push` `true` (`admin` too, as owner; the token has no Administration right).

#### 9. The history, the private values and this runbook into the machine (principal, on the workstation)

1. **The way back:** in the project, `git branch --show-current` (say `main` or `master`: this is `<local-branch>`), then `git bundle create ~/history.bundle --all`. A bundle is one file holding the whole history.
2. **The private values:** exact strings, one per line, in a file only you can read:
   ```bash
   touch ~/scan-values-"${REPO:?}".txt && chmod 600 ~/scan-values-"${REPO:?}".txt
   ```
   then edit it. Name what you know is private: values of `.env` files, tokens of services, site coordinates, the public address and place name from stored responses, addresses of your local network, e-mail addresses, home paths, host names, MAC addresses. The scan finds exactly these strings and nothing else (open question 8). Never type them into a chat or a repository.
3. Copy the three files in:
   ```bash
   devvm -n "${VM:?}" cp ~/history.bundle :history.bundle
   devvm -n "${VM:?}" cp ~/scan-values-"${REPO:?}".txt :scan-values.txt
   devvm -n "${VM:?}" cp <path of this runbook> :new-repository.md
   devvm -n "${VM:?}" ssh 'chmod 600 ~/scan-values.txt'
   ```
- **What then holds the values:** the machine's disk and every later snapshot of it, and the session's transcript wherever the session reads or prints a value. Hence: no snapshot, and step 12.
- **What the session does with them:** it uses the file only through the commands of step 11, which print commit, path and line, never the value, and it repeats no value in what it posts or commits. A credential among the values can be replaced afterwards if you want it out of reach.
- Look at: `devvm -n "${VM:?}" ssh 'ls -l ~/history.bundle ~/scan-values.txt ~/new-repository.md'`.
- Expect: three files; the values file with `-rw-------`.

#### 10. The brief for the first session (principal)

Start `claude` in the machine, in `~/<repo>`, and paste this with the names filled in:
```text
This repository is new and its history is not public yet. Nothing from it is pushed until I say so.
Repository: <owner>/<repo> (upstream); your fork: <bot>/<repo>. Open no pull request; I open it from a link you give me.
Your name for commits: <bot>; your address: <bot address>.
The old history is in ~/history.bundle, branch <local-branch>. Put it on the fork's main (the licence commit) by rebase, not merge.
The values to look for are in ~/scan-values.txt. Never print the file or a value; report only commit, path and line.
Do step 11 of ~/new-repository.md in its order and tell me after each part what you found.
```
- Expect: the first answer names the repository, the name and address, "rebase, not merge", and that no scan has run.

#### 11. Before the first publication (agent, in the machine; principal reads)

The fork is public, so the first push publishes. In `~/<repo>`, in this order:
1. **Bring the history in and rebase:** `git fetch origin && git fetch ~/history.bundle <local-branch>:local-history && git switch -c publish-history local-history && git rebase --onto origin/main --root`. A conflict stops the step; report it, do not resolve it by guess.
2. **The commit address:** `BOT_EMAIL=<bot address> git filter-branch -f --env-filter 'export GIT_AUTHOR_EMAIL="$BOT_EMAIL" GIT_COMMITTER_EMAIL="$BOT_EMAIL"' -- publish-history`. Author names stay.
3. **First scan,** to see what must go (a clean history prints nothing):
   ```bash
   git grep -n -a -F -f ~/scan-values.txt $(git rev-list publish-history) | cut -d: -f1-3
   for c in $(git rev-list publish-history); do git show -s --format='%an%n%ae%n%cn%n%ce%n%B' "$c" | grep -q -F -f ~/scan-values.txt && echo "$c"; done
   git log publish-history --name-only --format= | sort -u | grep -q -F -f ~/scan-values.txt && echo "a path holds a value"
   ```
   The first prints commit:path:line of a value in a file, the second the commits whose name, address or message holds one, the third says if a path does. Run the project's own private data check too, if it has one. A finding in a file is removed from every commit (`git filter-branch --index-filter`) or its line rewritten; a finding in a message is reworded; then repeat this step until it prints nothing.
4. **Stray files:** list them with `git log publish-history --name-only --format= | sort -u` and remove from every commit (`git filter-branch -f --index-filter 'git rm -q --cached --ignore-unmatch <file>' -- publish-history`): editor lock files, `__pycache__`, what the principal names. Extend `.gitignore`.
5. **Rebuild by area:** the small commits become one per area (setup, requirements, plan, tests, README, ...), so that a review reads areas, not every step. The author name of these commits is open question 5.
6. **Final scan:** the three commands of part 3 again, on the rebuilt `publish-history`. Only this run counts. If it finds something, return to part 3.
7. **Push:** `git push -u origin publish-history`.
- Look at: the final scan's output; `git log --oneline origin/main..publish-history`; the branch on the fork in the browser.
- Expect: empty scan output; the rebuilt commits on top of the licence commit, no merge commit, the bot's address on each. Read the branch on the fork before step 12.

#### 12. Remove the machine (principal, on the workstation)

- After you have read the pushed branch: `devvm -n "${VM:?}" destroy -y` (removes the disk and its snapshots), and `rm -- ~/scan-values-"${REPO:?}".txt`. Delete the bot's token (Developer settings, Fine-grained tokens; check at the act) if it should not wait for its end date.
- **Keep `~/history.bundle`** until the pull request of step 13 is merged: besides your project folder it is the only copy of the old history. Then `rm -- ~/history.bundle`.
- Why: a machine that held private values is rebuilt, not cleaned. The next session uses a new machine and a new token (steps 7 and 8, without the values).
- Look at: `devvm ls -a`.
- Expect: no machine `<repo>-first`.

#### 13. Pull requests (principal opens; agent prepares)

- A pull request into your repository has its head on the fork. The bot's token cannot open one there ("Resource not accessible by personal access token (createPullRequest)"); you open it from a ready link. (In the first run, `uellue/energymanager` pull request 1 shows the bot as author: history, not the way.)
- The link is made in the machine by `pr_link.py` of the kaizen plugin (`plugins/kaizen/scripts/pr_link.py`, installed by `setup-dev`; the installed version may predate it, then the agent writes the link `https://github.com/<owner>/<repo>/compare/main...<bot>:<branch>?quick_pull=1` by hand): `--base <owner>/<repo> --base-branch main --head-owner <bot> --head-branch publish-history --title ... --description-file ...`. It prints the link and, apart, `Repository:`, `Base:`, `Head:`. The hand-over names the base in words: "base: `<owner>/<repo>`, `main`".
- Before Create, compare the base repository on GitHub's form with that message. The form can offer the fork as base; once a pull request was merged into the fork's `main` that way.
- After you report the merge, the agent checks, before deleting the branch:
  ```bash
  git fetch upstream
  git cherry upstream/main publish-history
  ```
  Expect no `+` line (each commit has its equivalent upstream); a `+` line means keep the branch.
- Undo a merge into the fork (not run since): reopen the pull request against your repository from the same branch; after it is merged there:
  ```bash
  git fetch origin upstream
  test "$(git rev-parse origin/main^{tree})" = "$(git rev-parse upstream/main^{tree})" && git push --force-with-lease=main:"$(git rev-parse origin/main)" origin upstream/main:main
  ```
  The fork's `main` follows upstream and nothing else.
- Expect on the form: base repository `<owner>/<repo>`.

#### 14. Lists on the workstation, and the check that it is done (principal)

- No list needs a hand edit for now. devvm keeps no list of trusted remotes: it asked in step 7 and remembers the answer for that content of `.devvm/`; expect the question again when `.devvm/` changes. The what-is-what list and the watcher's forks are later.
- Check, as anyone: `gh api "repos/${OWNER:?}/${REPO:?}/rulesets" --jq length`, `gh label list --repo "${BOT:?}/${REPO:?}"`, `gh api "repos/${BOT:?}/${REPO:?}" --jq .has_issues`. Expect `1`, `idea` in the list, `true`. It does not cover the invitation, the limit, the notifications or the Actions settings: those are your word, with a date.

### Not here, because

- **An organisation as owner:** it has no invitation to accept, and the rules and Actions settings become a request to its owners (W10-27); not covered.
- **Sync fork:** a fork made minutes ago has nothing to sync; for an old fork `gh repo sync "${BOT:?}/${REPO:?}" --source "${OWNER:?}/${REPO:?}"`.
- **The bot's notifications:** unchanged, `agent-account.md`, step 0, last bullet.
- **The enrolment in a machine made from the remote** (signing key, key list, Claude token, watcher; second half of wt-10) and signing the rebuilt history (W10-21): pieces d7 and 6, not merged.
- **A deployment host**, **a colleague's variants**, **`gh` from GitHub's package source** (the enrolment's), **points 7 to 20 of skills#3** (reading helper, session instructions, parallel threads), **the agent on the principal's own machine**.

### Open questions

- **1.** Where dates and results are written: the dated list is not built (`design/plan.md`, section 7). The calendar reminder is a stopgap. For the three existing forks the date is 2027-05-26.
- **2.** Which Actions setting is wanted: limited or off on the fork, three choices for first-time contributors on upstream (W10-4).
- **3.** Patterns of the released branch and release tags for the rules (W10-5).
- **4.** The first `.devvm/` of a project without one (W10-9): by pull request from the first machine, or committed in the browser before the rules. Until decided, the first machine runs on devvm's defaults.
- **5.** The author name of commits rebuilt by area: the principal's, as in the second run of `skills#3`, or the bot's.
- **6.** Label names beyond `idea` (W10-6), until the label command of piece 11.
- **7.** A scan form for a long history: step 11 puts every commit on one command line, which may exceed the shell's limit.
- **8.** How to find private values nobody named; a scanner would be a new dependency.

### Where each step comes from

- 1 to 4, 7, 8: `uellue-bot/skills#3` (points 2 and 4; comments of 2026-11-22), `agent-account.md`, and walk-through wt-10 (`design/record/debriefs/synthesis/walkthroughs/wt-10-new-repository-first-set-up.md`), findings W10-1 to W10-4.
- 3: `design/plan.md`, section 7. 5: `design/record/debriefs/synthesis/part-4.md`, section 3; `design/plan.md`, sections 8 and 9. 6: answer 13 (`openspec/stage-3-answers.md`). 7: `design/design.md`, section 2; answers 71 and 75.
- 9 to 11: `skills#3`, point 3; answer 71 (the principal's decision to hand the values to a machine); W10-19, W10-20; devvm's README ("devvm cp", "A VM from a remote"). 13: answer 14; `skills#3`, comments of 2026-11-22; `pr_link.py`. 14: W10-7, W10-8.
