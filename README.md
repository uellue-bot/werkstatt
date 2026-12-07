# werkstatt
Tools and infrastructure to coordinate agentic workflows

## Check

Run `./check.sh` before calling any change ready. It checks that every `[D …]` mark in `design/design.md` names a round that `design/record/debriefs/fmea-collection.md` has a heading for (only the round numbers, not the item numbers after the colon), that no other tracked Markdown file carries the heading of a design part, and it runs the tests in `tests/` and `shellcheck` on the tracked shell scripts.

On a failure it prints the file, the line and a "What to do" line, and exits non-zero. A passing run ends with `check.sh: all parts passed` and exit status 0. Only files git tracks are checked: untracked `.md` and `.sh` files are not, and the output says how many were left out (`git add` includes them). It needs `python3` and `shellcheck`; no hook or CI runs it for you.

## Enrolling an agent machine

The enrolment sets up an agent machine that devvm made: the bot's git identity, a signing key of the machine's own, the checkout's remotes, Claude Code with pinned plugins, the Claude token, Claude's home and the commands below. devvm runs it in the machine at `setup-dev`; it is this repository's `enrolment/enrol` at a commit you name.

Commands on the workstation do it: `werkstatt init` once, `werkstatt create` per machine, `werkstatt add` to bring one more repository into a machine. They run where devvm runs, on Linux (macOS was not tried), and need `gh`, `git` and devvm with the options `--enrol-*` of `setup-dev`, and `curl` when your own `gh` is not logged in. Before its first question, `werkstatt init` checks `git`, `gh`, `curl`, devvm and devvm's own prerequisites (libvirt, your membership in the group `libvirt`, `devvm setup`; it runs `devvm ls -a` in `/` and without any `GIT_*` variable, so that no project's `.devvm/` is read; devvm checks them first, and `init` shows what devvm reports), lists everything missing in one go with the command to install it on Debian, and stops without writing anything. Until devvm is set up, it also names an SSH key when `~/.ssh/` holds no `id_*.pub` file (`ssh-keygen -t ed25519`): `devvm setup` asks for the public key that may log in to the machines and offers such a file. A missing Claude Code is only named: the Claude token can be made with `claude setup-token` on another machine. Your own `gh` should be logged in as you (the principal), not as the bot: `init` reads your account from it, and `create` accepts the fork's invitation with it. Without that login, `init` asks for your login instead (a weaker check, see step 2 below). Install `werkstatt` beside `werkstatt-update` (see "First install" below):

```sh
ln -sfn ~/.local/share/werkstatt/bin/werkstatt ~/.local/bin/werkstatt
```

Every parameter is shown with its default; Enter keeps it, a typed value replaces it. A parameter that an option of the command gives (`-n`, `--from`, `--werkstatt`, `--claude-token-file`) is not asked; `create` shows every value in a summary before its first step. Every step that makes or changes something says what it will do and as which account, and asks `[y/N]`: only `y` goes on, anything else stops the command, which then lists what exists and the command to go on. Each question carries a short name in brackets, and a step of one repository names it too, such as `[fork egg-bot/project]`. A step whose work is found done is said and not asked. Nothing is deleted, on GitHub or here, but the Claude token's file when you answer `y` at `[delete-claude-token]`: after a stop or an interrupt, run the same command again and it goes on.

**Once: `werkstatt init`** takes the bot's administrative token and writes the settings:

0. `[bot-account] Does the bot have a GitHub account already? [Y/n]`, asked while `~/.config/werkstatt/bot-token` holds no token. Any answer but Enter or `y` prints the steps below and stops, writing nothing.
1. `[bot-token]`: a link to GitHub's form for a classic personal access token, filled in with the scope `repo` and a description naming Werkstatt and the date (`https://github.com/settings/tokens/new?scopes=repo&description=…`; these two parameters are not in GitHub's documentation, which documents pre-filling for fine-grained tokens only, so check the form). Open it in the browser profile where you are logged in as the bot, choose an expiration, make the token, and paste it at the prompt, which does not show it. `init` takes it only when GitHub reports it as the bot's (not your own account) and reports exactly the scope `repo` (the header `X-OAuth-Scopes`), nothing more; otherwise it names the extra scopes and asks again. A fine-grained token is refused: what it may do cannot be read from GitHub's answer, and the right to administer a repository allows deleting it. The token is kept in `~/.config/werkstatt/bot-token` (mode 600; never written or read through a link). Each act as the bot is a `gh` call that gets it as `GH_TOKEN` with an empty `GH_CONFIG_DIR` of its own, so that no stored login is read or written; werkstatt runs no `gh auth` command, and your own gh login, its files and `~/.gitconfig` stay as they are. (Not `gh auth login` as the bot: gh 2.46.0's login and logout change the system keyring whatever `GH_CONFIG_DIR` says, `internal/config/config.go`, and could log your own gh out. Keeping the token in the system keyring instead of a file is `uellue-bot/werkstatt#30`.)
2. The settings. The two logins are confirmed, not typed, since each belongs to an account already known: `[bot-login] The token belongs to the GitHub account LOGIN. Is that the bot? [Y/n]`, and `[principal-login]`, the account your own gh is logged in with (the principal is you, the person who directs the agents); Enter or `y` takes it, any other answer stops with nothing written (for another account, make the token or the gh login with it). Asked with a default: `[bot-name]`, `[bot-email]` (from GitHub's answer for the bot) and `[enrol-source]`, the Werkstatt version to enrol, `https://github.com/OWNER/REPO@REF` (default `https://github.com/uellue/werkstatt@stable`, the release; see "A release" below; while there is no release, give the candidate you were given, such as `https://github.com/uellue-bot/werkstatt@FULL-COMMIT-ID`). `init` checks it with `git ls-remote`, as `create` does: a repository GitHub does not serve publicly, or a branch or tag it does not have, is named and asked again (the default says that there is no release yet and to give a candidate); a full commit id is taken as it is. The account numbers are not asked: `init` takes them from GitHub (the bot's from the token's account, yours from your gh login) and keeps them in `site.env`, since Werkstatt compares accounts by number (a login can be renamed and taken over), and `werkstatt-read` marks a text as the principal's only when its author is your account number; the logins are kept as GitHub spells them.
   **Without your own gh login** (or when it answers with an error), `init` says that its check is weaker than a gh login, since a typed name proves nothing, and that `gh auth login`, then `werkstatt init` again, gives the stronger one. It asks `[principal-login]` with no default and takes only a GitHub login (letters, digits and single hyphens, not at either end, at most 39 characters). It looks the login up without a token (`curl` of `https://api.github.com/users/LOGIN`, field `id`), refuses a login GitHub does not know and the bot's login or number, and asks again. Then `[principal]` shows the login GitHub gives and asks `y`: this account's texts will count as the principal's for `werkstatt-read`, so it must be your own. The number GitHub gives is kept; any answer but `y` writes nothing.
3. At `[init]`, which shows them and the token's scopes, `y` writes the token file, `~/.config/werkstatt/site.env` (lines `WERKSTATT_NAME='value'`, read as text and never run; a `WERKSTATT_…` variable of the environment does not count) and the enrolment's parameter file `~/.config/werkstatt/enrol-params` (`bot_name`, `bot_email`, `bot_login`, `principal_id`, `principal_login`; other lines of it, such as `plugin_dir` below, are kept). Neither of the last two holds a secret; any other answer writes nothing. A second run offers the files' values (Enter at `[bot-token]` keeps the token, which is checked again) and says which lines changed.

**No bot account yet.** The bot is a GitHub account of its own, which you make and control (more in `design/runbooks/agent-account.md`):

1. Open a new browser profile, so that your own GitHub login stays in yours, and sign up there at `https://github.com/signup`, with an address of the bot's own that reaches you (people who see the bot's commits can write to it) and a login that says it is a bot, such as `yourname-bot`.
2. In the bot's settings, switch on two-factor authentication; you keep its password and second factor.
3. Run `werkstatt init` again and make the token in that browser profile.

To remove the token: `rm ~/.config/werkstatt/bot-token`. If it leaks: as the bot, Settings, Developer settings, Personal access tokens, Tokens (classic), delete it (`https://github.com/settings/tokens`); then `werkstatt init` again with a new one.

**Each machine: `werkstatt create -n agent-1 --from https://github.com/me/project [--add-repo https://github.com/me/lib …]`** for existing public repositories on GitHub, the upstreams, each taken only as `https://github.com/OWNER/REPO` (with or without `.git`). `--from` names the **primary repository**: its `.devvm/` defines the machine (devvm stores it and asks you about it); it is given once, and a second `--from` is refused. `--add-repo`, any number of times, names each **added repository**: it is cloned into the machine only, and nothing of its `.devvm/` is read or run. Each repository gets its own fork, checkout (`~/<repository>` in the machine) and upstream; two repositories with the same name in one machine are refused before any step, since their fork and checkout would be one. Several machines may work on one upstream and fork, each with its own name (`-n`). `create` does not bring a fork's default branch up to upstream's: a fork made earlier stays at the commit it has, and when that is behind upstream, `werkstatt-incoming origin/main` in the machine compares nothing, since the checkout already holds every commit of the fork's branch; bringing the fork up to upstream is for the bot or you to do on GitHub. A private upstream is not supported yet (`uellue-bot/werkstatt#29`), and one that GitHub does not know is refused. In this order:

| Name | What |
|---|---|
| `name` | the machine's name, asked only without `-n`; default the primary repository's name |
| `from` | the primary repository's upstream, asked only without `--from` |
| `werkstatt` | the Werkstatt version, asked only without `--werkstatt`; default `WERKSTATT_ENROL_SOURCE`; resolved with `git ls-remote` and shown as its full commit id, which is what runs; said when its owner is the bot, whose branches agents write |
| `claude-token` | the Claude token's file, asked only without `--claude-token-file` (or when that file cannot be used); default none (below); `~` and `~/` at the start stand for your home folder; a symbolic link is refused (give the file itself). When others can read the file, `[claude-token-mode]` offers `chmod 600` (`[Y/n]`); `n` asks for another file |
| `rules OWNER/REPO` | per repository, `yes` or `no`: whether its `CLAUDE.md` is placed as rules of every session in the machine; default `yes` when GitHub names your account (by number) as the upstream's owner, else `no` (see "Its instructions" below) |
| `fork BOT/REPO` | per repository, the primary first, then the added ones in the order given, these six steps: as the bot, fork upstream as `BOT/<repository>`, and wait until GitHub reports it as the fork |
| `issues BOT/REPO` | as the bot: switch Issues on in the fork |
| `invite BOT/REPO` | as the bot: invite you to the fork with write access |
| `accept BOT/REPO` | as you, with your own gh login: accept that invitation (before the limit: with the limit set and the invitation open, your own comments on the fork are shut out). Without your own gh login: it prints the invitation's link, `https://github.com/BOT/REPO/invitations`, for you to accept in your own browser, and asks you to confirm once it is accepted; then the bot checks that you are a collaborator of the fork, and asks again while you are not |
| `limit BOT/REPO` | as the bot: limit comments on the fork to collaborators for six months; the end date GitHub returns is printed (`egg-bot/project: comments limited to collaborators until …`) |
| `label BOT/REPO` | as the bot: create the label `idea` in the fork, for parking ideas as issues later; only the label is made, no issue is opened |
| `token` | the machine's one GitHub token, for all repositories of the bot: a link to GitHub's form, filled in with the machine's name, a description naming every fork, the bot as owner, 30 days and the permissions of step 0 of `design/runbooks/agent-account.md`; open it as the bot, choose "All repositories" (the link cannot fill that in; GitHub's form takes no parameter for it), make the token and paste it at the prompt, which does not show it |
| `machine` | `devvm -n agent-1 create --agent --from https://github.com/me/project`; devvm's own question about the primary repository's definition is yours |
| `add-work OWNER/REPO` | per added repository: `devvm -n agent-1 add-work https://github.com/me/lib`, which clones it into `~/lib` in the machine |
| `enrol` | `devvm -n agent-1 setup-dev --enrol-remote … --enrol-commit … --enrol-script enrolment/enrol --enrol-params ~/.config/werkstatt/machines/agent-1.params [--claude-token-file FILE]`; devvm keeps these values, so a later `devvm -n agent-1 setup-dev` runs the same enrolment |
| `delete-claude-token` | after the enrolment, only with a Claude token's file: it says that the token is now in the machine, and offers to delete the file on the workstation (`[y/N]`); any answer but `y` keeps it, and so does a file that is no longer the one chosen at `claude-token` (another file or a link put at its path) |
| `token-in` | the token into the machine on standard input, for `gh auth login --with-token` and `gh auth setup-git` there |

Then it runs `werkstatt-done` in the machine without asking and ends with its status. The last lines name the machine, each upstream with its checkout and fork, Werkstatt's commit, the end dates of the limits and the token, and `devvm -n agent-1 ssh`, then `werkstatt-claude`, to start a session.

**The machine's parameter file**, `~/.config/werkstatt/machines/<machine>.params` (mode 600), is what the machine's enrolment reads: the lines of `enrol-params` as they were at `create` or `add`, and one line `rules_<n>=<upstream> yes|no` per repository, `n` counting them from 1 in the order the enrolment gets them (the primary first, then the added ones in the order they were added). `werkstatt add` writes it again.

Before any step, `create` checks that the logins are the accounts of `site.env` (by number; without your own gh login, the bot looks up `WERKSTATT_PRINCIPAL_LOGIN` and compares the number GitHub gives; `site.env` naming the bot as the principal stops it either way) and that a repository `BOT/<repository>` that exists is the bot's fork of its upstream; a repository of that name that is not (another repository, or a fork of something else) stops it, and it names that repository and its parent. When an upstream's owner is the bot, that upstream and its work repository are one: `create` says so, skips `fork`, and refuses nothing (see "Upstream is the bot's fork" below). The pasted token is sent on only when it is fine-grained (it starts with `github_pat_`), GitHub reports the bot's account for it and push access to every fork; otherwise `create` says which, naming each fork it does not reach, and asks again (an empty line stops). That push access may be the bot's role on the fork rather than what the token grants (GitHub's documentation does not say); the dry-run pushes of `werkstatt-done` at the end check the grant. It is never an argument, never printed and not stored on the workstation; in the machine it lies in plain text in `~/.config/gh/hosts.yml`, and the machine's later snapshots hold it. If it leaks, or one was made in vain, the bot deletes it at `https://github.com/settings/personal-access-tokens`. With it the agent can push to the bot's forks and comment there; the pushes to upstream are refused.

**One token for all repositories of the bot.** For the first release, each machine's token is made for "All repositories" of the bot, which GitHub describes as "all current and future repositories you own", with the same permissions on each (contents, issues and pull requests to read and write, as before). A session can then open issues and comment on every tracker of the bot, Werkstatt's and the kaizen plugin's working trackers included, and not only on its own forks (uellue-bot/werkstatt#67; the principal, 2026-12-07: "for now we go with one token that has rights on all repos in uellue-bot"). A second token, one for commenting everywhere and one for changes in the machine's own forks, is left for after the release.

**What a turned machine reaches.** A machine whose session is turned can push to, comment on and open pull requests in every repository of the bot, and rewrite their branches: every fork of the bot, also the forks other machines work on and Werkstatt's own, not only the forks of this machine. It still cannot write any upstream or any repository of another owner. `create` and `add` check that the token covers every fork of the machine, not that it covers all repositories of the bot.

**Not checked:** that the token was made for all repositories of the bot, as chosen on GitHub's form (`werkstatt-done` checks only that each push to upstream is refused and each push to the machine's forks allowed), and whether its end date is 30 days (it is printed, with a line when it is further ahead).

**One more repository: `werkstatt add -n agent-1 --add-repo https://github.com/me/lib [--add-repo …]`**, when the work turns out to need a fix somewhere else. It stops before it asks anything unless devvm knows the agent machine and `werkstatt create` enrolled it (`devvm -n agent-1 status` shows `Enrolment:  enrolment/enrol of …`), and it refuses the machine's primary upstream and another upstream of a name the machine already holds; an upstream added by an earlier run is found done. Then, in this order: `[rules OWNER/REPO]` per new repository; the six steps on GitHub per repository, as at `create`; `[token]` only when the machine's token does not reach a new fork (below); `[add-work OWNER/REPO]` per repository; `[enrol]`, the enrolment again with every repository of the machine, at the Werkstatt commit devvm stored for it (`setup-dev` without `--claude-token-file` keeps the machine's Claude token); then `werkstatt-done`. A stop leaves what was made; the same command goes on.

**A token that does not reach a new fork.** A token made for all repositories reaches a fork made later, too; an older token made for selected repositories does not. At `add`, `werkstatt` asks the machine whether its token can push to each new fork (`gh api repos/BOT/REPO --jq .permissions.push` in the machine, read as data). That is the machine's word: a machine could say yes for a token that does not reach, and then `werkstatt-done`'s push to that fork, at the end, is refused and `add` ends with its status. When the token does not reach a new fork, `add` says so and prints the link for a new token for all repositories of the bot; you paste it once, it is checked against every fork and refused with the name of each fork it does not reach, and `[token-in]` sends it into the machine in place of the old one. The old token still works until the bot deletes it at `https://github.com/settings/personal-access-tokens`, as `add` then says.

**Submodules.** Each submodule is checked out as the outer repository records it: the enrolment initialises every submodule that is not yet (devvm clones without them), with its address in `.gitmodules`, a relative one resolved against the outer repository's upstream, fetched over HTTPS only (`git -c protocol.allow=never -c protocol.https.allow=always submodule update --init --recursive`), so an `ext::`, `file://`, SSH or local address is refused, the submodule stays uninitialised, and the enrolment names it. To change a submodule, add its project with `--add-repo` like any other repository (its own fork, checkout, remotes and checks). When a repository of the machine is the project behind a submodule of another, the enrolment points the submodule at that checkout: it gives the submodule's folder a remote `local` whose address is the checkout, fetches it and checks out the checkout's current commit. When that commit differs from the one the outer repository records, the outer repository shows the submodule as changed, which is intended; when it is the same, nothing shows as changed and the enrolment says that the submodule now has the remote `local` and is at the recorded commit. The order of `--from`, `--add-repo`, `create` and `add` does not matter. It does this once per pair, while the folder has no remote `local`, so a later enrolment does not move a submodule the session moved. A folder with uncommitted changes (untracked files included, and ignored files the checkout's commit would overwrite), or whose commits no branch holds, is left as it is: the enrolment names it, says to commit or stash there and run the same command again, and ends with status 1; nothing is discarded. Undo, which the enrolment's output also names when the submodule shows as changed: `git -C ~/project submodule update -- crawler`. The way of a change: bring it from the added checkout to the submodule's upstream by the usual pull request, then check out the new upstream commit in the submodule's folder and commit the moved submodule in the outer repository.

**The Claude token** for a machine: on any machine with Claude Code (the workstation or another), logged in to the Claude account the machine is to use (it needs a Claude subscription), run `claude setup-token` outside any recording, since it prints the token, and keep the token in a file on the workstation; name it at `[claude-token]`, whose lines say this too. A file others can read is made yours only (mode 600) when you say so, before devvm reads it; after the enrolment, `create` offers to delete the file. Enter there goes on without a token. The token is valid for a long time, and whoever works in the machine can use that account with it. It reaches the machine on standard input, never as an argument, and is stored in `~/.config/werkstatt/claude-oauth-token` (mode 600). Without one, the enrolment completes the rest and says how to hand a token over; until then, `werkstatt-claude` starts no session and names `devvm -n agent-1 setup-dev --claude-token-file FILE`.

**`werkstatt-done`** reports, one line each, passed or FAILED: the enrolment record, the bot's identity, a signed test commit, the Claude token, each placed command, and, per repository of the machine, two dry-run pushes, each line naming the checkout: to upstream, which must be refused, and to the fork, which must be allowed. It ends with status 0 only when no item failed; run it again in the machine at any time.

**What the machine gets.** `/etc/werkstatt/enrolment`, the record: the machine's name, Werkstatt's commit and the date once, and per repository upstream, the fork, the checkout and whether upstream is the bot's fork (the first as `upstream=`, `fork=`, …, the second as `upstream_2=`, `fork_2=`, …). In each checkout: `origin` the bot's fork (gh's default repository), `upstream` its upstream, fetched; submodules as said above. Git signs every commit and tag with `~/.ssh/werkstatt-signing-key` (ed25519, made on the first run, kept after), whose public key is in `/etc/werkstatt/own-key`. What `enrolment/installs` lists, and nothing else: Debian's `xvfb xterm xdotool imagemagick gh`, Claude Code on the `stable` channel, the kaizen plugin at the commit of `enrolment/kaizen.pin` and Matt Pocock's skills at a commit, Node.js 22, OpenSpec. The steps are the files of `enrolment/place.d/`, run as root in the order of their names; each says as it starts what it does (`== enrolment step 20-installs: Debian packages, …`), and the installs, the longest step at a few minutes, name each item as they start it and its result as it is done. These lines show while the enrolment runs with a devvm that passes them on as they come (from devvm's commit `e768d2f`); an older devvm holds them back and shows them at the end. `create` and `add` run devvm with `DEVVM_NEXT_HINTS=0`, so that devvm's "Next:" hints, which `create` follows itself, are left out. A step that fails stops the enrolment, which names it, and `setup-dev` can simply run again (the key is kept, the token replaced).

**The kaizen pin.** `enrolment/kaizen.pin` names one repository and one commit of the kaizen plugin; the enrolment installs the plugin from there and places its standing instructions from the same commit, so the two agree. Until the plugin has a release with the pieces s1 and s2 (references that name their tracker; the hand-over as a ready link), the pin is the tip of the branch `build` of the bot's fork, `https://github.com/uellue-bot/skills` at `a92824a`, which holds them and the fixes a hallway test of them found (uellue-bot/werkstatt#49, uellue-bot/skills#29). That version is not released and was reviewed only by agents. The pin moves only with a commit to `enrolment/kaizen.pin` in this repository, and a machine gets the new commit when its enrolment runs again (`devvm -n VM setup-dev`). The aim is that the latest stable release of each of the three packages (Werkstatt, devvm, the kaizen plugin) is what machines get: at the plugin's release, the pin moves to the release's commit and repository.

**What the enrolment does not prove**, as its last lines and `werkstatt-done` say: the signing key is in no key list and not on the bot's account, so GitHub shows the machine's commits as unverified and nobody outside the machine can tell which machine signed. Nothing is observed from the workstation; every line is the machine's own word. The GitHub token's scope and end date are set by you and checked only by the two pushes. The push to upstream counts as refused when GitHub says `Permission to OWNER/REPO denied to LOGIN` for upstream (seen), or `Write access to repository not granted` with a 403 for upstream's address (a token that reads upstream but may not write; this wording is from memory, not seen and not checked); a bare 403 does not count. The machine's snapshots hold the Claude token; if it leaks, remove it in the Claude account's list of tokens.

**A private work repository.** `create` cannot clone it before the GitHub token is in the machine. The enrolment then does everything that needs no checkout, names what it skipped, ends with status 3, and its last lines give the order: type the GitHub token, clone with the `git clone` command it prints, run `devvm -n agent-1 setup-dev` again on the workstation.

**Upstream is the bot's fork.** Allowed (`create --from https://github.com/egg-bot/project`), and said: the enrolment records it, `origin` and `upstream` name that one repository, the session's rules come from the fork's default branch, `werkstatt-incoming` counts every commit on the fork as from upstream and says so in its first line, and `werkstatt-done` reports the push to upstream as "not checked" without failing on it. To tell, the enrolment takes an address on GitHub only as `https://github.com/OWNER/REPO`, `git@github.com:OWNER/REPO` or `ssh://git@github.com/OWNER/REPO`, with or without `.git`, and refuses any other spelling (a port, `www.`, a trailing dot or slash) before it places anything. What it cannot tell: an address that reaches GitHub under another name (an IP address, an SSH host alias, a host that redirects) or a repository that GitHub redirects to the fork after a rename or a transfer. Such an upstream is taken without the warning; `werkstatt-done` then shows "a push to upstream" as failed, because the machine's token can write there.

**After `devvm reset`** the machine is back at the snapshot made before the enrolment: run `setup-dev` again.

## Commits from elsewhere: `werkstatt-incoming`

Before a session merges, rebases onto, cherry-picks or pulls a branch that is not the machine's own, it runs, inside the checkout (or a worktree of it) and after `git fetch`:

```sh
cd ~/project
werkstatt-incoming origin/build      # sorts every commit of HEAD..origin/build
```

It judges by the record's entry for the checkout it runs in: in a machine with several repositories, each checkout has its own upstream, and a commit of another repository's upstream is foreign there. In any other folder, a submodule's folder included, it ends with status 2 and names the checkouts; a submodule's commits are checked in the checkout of its project. Each commit is from upstream (a remote-tracking ref of the remote with this checkout's recorded upstream URL reaches it), own (signed with the machine's key), accepted (below), or foreign. Foreign commits are printed with id, author, committer, signature state and subject, as printable ASCII; the command then ends with status 1, and its last line is the command that would accept the branch at its present commit. Without a foreign commit it prints the count of each kind and ends with 0. Run it from the branch you would merge into (for example the default branch), not from the branch you check: when the checkout already holds that branch, as after a session worked on it, nothing is compared, and the first lines say so (status 0). Status 2: nothing to compare with (no remote with the upstream URL, or not fetched) or wrong use. It changes nothing in the repository.

**Accepting a branch once.** When you say in the chat "take `origin/build` up to commit abc123", the session runs, with the full id from the check's last line and your sentence:

```sh
werkstatt-incoming --accept <40 hexadecimal digits> --because "take origin/build up to commit abc123"
```

Everything that commit reaches counts as accepted from then on; a commit that comes later is foreign again. A short id is refused even when it is unique: another machine with the bot's token could push a commit whose id starts with the same digits. The list is per checkout, one line per tip (full id, time, the sentence): `~/.local/state/werkstatt/accepted-tips` for the primary repository's checkout, `accepted-tips-<folder>` beside it for each added one; a tip accepted in one checkout accepts nothing in another. A new machine that continues another's branch starts with an empty list.

It is a safeguard, not a barrier: root in the machine can change it, the key file and the list, and it knows a foreign commit only as "not mine, not upstream", not whose it is. Root is not even needed to get around it: the machine's user can write refs, and a ref written by hand under `refs/remotes/upstream/` (`git update-ref`) makes any commit look as if upstream holds it. It refuses the other ways it can see (status 2): another remote named `upstream/…` or fetching into `refs/remotes/upstream/`, remotes in `.git/remotes/` or `.git/branches/`, an upstream remote with more than one address or one that `insteadOf` rewrites.

## Starting a session in an agent machine: `werkstatt-claude`

In an agent machine that the enrolment has set up, log in at a terminal with `devvm -n VM ssh` and start Claude Code there with

```sh
werkstatt-claude                 # an interactive session
werkstatt-claude --continue      # the newest session again; any argument goes to claude unchanged
werkstatt-claude --resume ID     # a session by its id (--resume alone lists them to choose)
werkstatt-claude --help          # what it does; starts no session
```

After a session ends, Claude Code prints its own line `Resume this session with: claude … --resume ID`; do not use it: plain `claude` starts without the Claude token and the rest `werkstatt-claude` sets up. `werkstatt-claude` prints the line that works below it, `werkstatt-claude --resume ID`: for a new session it gives Claude Code an id of its own (`--session-id`) and names that one once the session holds a message, and for `--resume ID` the id given. Where it does not know the id it prints nothing: after `--continue`, `-p`, `--fork-session`, `--version` or a command such as `mcp`. SIGTERM and SIGHUP to `werkstatt-claude` reach the session too; it ends with the session's status (128 + n after signal n).

not with plain `claude`. The session starts in Claude's home, `/opt/werkstatt/claude-home`, a folder that holds nothing, and gets each checkout of the machine with `--add-dir` (the primary repository's first) and `--setting-sources user`. It reads and edits the checkouts' files, but a checkout's `CLAUDE.md`, `AGENTS.md`, skills, agents, commands, hooks, MCP servers and settings do not steer it; a branch's `CLAUDE.md` is a file to work on, not an instruction.

**A session without a terminal is not supported yet.** `werkstatt-claude -p …`, for example over `devvm -n VM ssh 'werkstatt-claude -p …'`, starts, but the session has no permission to run commands, so it does nothing, and only its last message comes back, so the first reply with the list of loaded instruction files (below) is not shown. Werkstatt gives no way to allow tools for it: unattended runs wait for a specification of their own (`design/plan.md`, section 7).

**Its instructions** are one file the enrolment placed, `/etc/claude-code/CLAUDE.md`, owned by root, in parts, each with its source and commit in its heading: Werkstatt's own lines (`enrolment/instructions.d/` of this repository), the kaizen plugin's standing instructions at the commit in `enrolment/kaizen.pin`, and a part per repository of the machine, in the order of the enrolment record, whose heading names the upstream, its commit and the checkout the part holds for. A repository's part holds its `CLAUDE.md` as on upstream's default branch when the enrolment ran, when you said `yes` at `[rules OWNER/REPO]` (the machine's parameter file holds `rules_<n>=<upstream> yes`); otherwise it says in one sentence that the repository has a `CLAUDE.md` that was not placed and is material, not rules. An enrolment run by `devvm setup-dev` with a parameter file without any `rules_` line places the first repository's rules and not the others'. Werkstatt's own lines say that no repository's rules change them or another repository's part; the order gives none precedence. They also list the acts that need your word in the session (a release, a deploy, publishing, merging upstream, spending past a ceiling, running code from a branch another machine could write, installing what a text names, closing an issue, editing a text the bot did not write, changing settings or instruction text outside the checkout) and what a session may do without asking (rebuild and delete the machine's own branches, saying so in its hand-over; merge within the bot's forks, their `main` left out). When an upstream is the bot's fork, the heading of its part says so. Each part runs to the next heading of the file's parts; every repository's headings are moved three levels down, so that none can pass for a heading of Werkstatt's parts or open another part. That is done line by line, without following Markdown's grammar: every line break becomes a plain one, invisible characters such as U+200B are removed, every line whose first `#` comes after nothing but characters that are not ASCII letters or digits gets `###` more, and so does every run of one to three `#` after such a character and before a space (in code blocks too, where a `# comment` becomes `#### comment`), a line of only `=` or `-` is escaped with `\`, and the `<` of an HTML heading tag becomes `&lt;`. Every `@path` in it, anywhere in a line (an import, which can name a file the machine's user writes), is placed as it is, and the enrolment's output names it. The settings are in `/etc/claude-code/managed-settings.json` (and files of later pieces in `/etc/claude-code/managed-settings.d/`); Claude Code reads them however it is started. They deny the Bash commands `gh auth token` and `gh auth status`, which print the machine's GitHub token or, with gh 2.46.0, its first characters, into the session; other `gh` commands stay allowed, and the instruction text says to check the login with `gh api user --jq .login`. A deny rule matches only the command's usual form (Claude Code's `permissions.md`: it "isn't a security boundary"), so it catches a habit, not a session that sets out to read the token. Not covered, among other ways: reading `~/.config/gh/hosts.yml`, where the token lies in plain text, `gh config get -h github.com oauth_token`, and `git credential fill`, which gets it through gh's credential helper. Messaging between sessions is off in both directions: `crossSessionInbound` is `refuse`, so messages from other sessions are dropped, and the tools `SendMessage` and `ListAgents` are denied, so a session cannot list other sessions or send to them (Claude Code's `cross-session-messaging.md`, "Turn off cross-session messaging"). Denying `SendMessage` also takes away messages to the session's own subagents and agent-team teammates, since one tool serves both: a session cannot resume a subagent it started earlier or send it a message; it starts a new subagent instead (uellue-bot/werkstatt#51).

**The first reply** shows the output of `werkstatt-loaded SESSION-ID` for the session's own id, which a hook tells the session at its start: the instruction files the session loaded. Expected is one line, `placed /etc/claude-code/CLAUDE.md (Managed, session_start)`. A line marked `UNEXPECTED`, such as the checkout's `CLAUDE.md` or `~/.claude/CLAUDE.md`, is a file the enrolment did not place: the session was started another way, or something was added; look before you go on. `No list was recorded for session …` means the list is missing, not that nothing was unexpected. `werkstatt-loaded` without an id lists the sessions that recorded a list. The lists lie in `~/.local/state/werkstatt/instructions-loaded/`, which the machine's user, and every command a session runs, can write: they show a mistake, not an attack.

**What a session loads, and from where.** A session started with `werkstatt-claude` takes in these, and nothing of the checkout's configuration:

| What | Where | Who can write it | What decides whether it loads |
|---|---|---|---|
| Werkstatt's lines and the kaizen plugin's standing instructions | `/etc/claude-code/CLAUDE.md` | root, by the enrolment | always loaded |
| The repositories' rules | the same file, a part per repository: `CLAUDE.md` of upstream's default branch, copied at the enrolment where you said `yes` at `[rules]` | root; the text comes from whoever can merge that upstream (the bot, when upstream is its fork) | always loaded; changes only when the enrolment runs again |
| The placed settings | `/etc/claude-code/managed-settings.json` and `managed-settings.d/` | root | read however `claude` is started |
| The checkout's `CLAUDE.md`, `AGENTS.md`, rules, skills, agents, commands, hooks, settings, MCP servers | the checkout | the session and the machine's user | not loaded: `--add-dir` with `--setting-sources user`, and the placed `env` holds `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=0` |
| The user's own `settings.json`, `CLAUDE.md`, rules | `~/.claude/` | the machine's user, and every command a session runs | loaded (the `user` source); hooks in that `settings.json` do not run (`strictPluginOnlyCustomization`), and the placed `env` wins over its `env` for the three variables it sets (`CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`, `CLAUDE_CODE_SHELL_PREFIX`, `CLAUDE_CODE_PLUGIN_DIRS`) |
| The user's own skills, agents, commands | `~/.claude/skills/`, `agents/`, `commands/` | the same | not loaded while the placed settings hold `strictPluginOnlyCustomization` (a trial) |
| The plugins, such as kaizen | `~/.claude/plugins/`, installed at user scope | the machine's user | loaded when `enabledPlugins` in `~/.claude/settings.json` names them; with `plugin_dir`, the checkout's copy instead |
| Auto memory of Claude's home | `~/.claude/projects/-opt-werkstatt-claude-home/memory/` | the machine's user, and every session | loaded, its `MEMORY.md` |
| Settings served by claude.ai | the account whose token the machine holds | that account's administrators | above the placed file: see below |

`werkstatt-loaded SESSION-ID` shows, after the session's instruction files, what `~/.claude/` holds of these kinds, with dates and whether the placed settings let each load, and then the auto memory: each file's size, date and lines, and the first lines of `MEMORY.md`. Auto memory stays on, so that a machine can hold notes across its sessions. Every session loads `MEMORY.md` and may write to it; review it now and then and move what should last to its proper place, the machine's instruction text or the project's documentation.

**Settings served by claude.ai.** An organization can serve settings to its members' Claude Code from the claude.ai admin console. They rank above the placed file: when the account whose token the machine holds is served any, Claude Code uses them and ignores `/etc/claude-code/managed-settings.json`, apart from a few keys such as `env`, which it merges per variable (Claude Code's documentation, `managed-settings.md`, "How Claude Code combines managed sources", read 2026-12-03). That works as designed; Werkstatt does nothing against it. To see which source is in force, type `/status` in a session and read the `Setting sources` line: `Enterprise managed settings (file + drop-ins)` means the placed files, `(remote)` means settings served by claude.ai, and a `Skipped sources` line names a source that was found and not used (the same page, "Read the source in /status"). The account whose token goes into agent machines should serve none, unless you mean it to.

**When the rules are behind.** Before the session starts, `werkstatt-claude` compares each upstream's `CLAUDE.md` whose rules were placed with the placed one. After a merge that changed it, one line per such repository says `the placed rules are behind`, with both commit ids and the command to run on the workstation, `devvm -n VM setup-dev`, which runs the enrolment again. The session still starts, with the placed rules. A line `could not compare` means upstream was out of reach; the session starts all the same. A session that edits `CLAUDE.md` on its branch keeps working by the placed rules until you have merged and run the enrolment again.

**No Claude token.** The token is read from `~/.config/werkstatt/claude-oauth-token`. Without it, `werkstatt-claude` starts no session and no login, and says to hand a token over from the workstation with `devvm -n VM setup-dev --claude-token-file FILE` (a token from `claude setup-token` there).

**Developing a plugin in the checkout: `plugin_dir`.** Only for a machine whose work is a Claude Code plugin that lives in its checkout, such as the kaizen plugin in a checkout of the skills repository, and for no other machine. Add the line

```
plugin_dir=plugins/kaizen
```

to the enrolment's parameter file on the workstation: for a machine made by `werkstatt create`, its own file `~/.config/werkstatt/machines/VM.params`; else `~/.config/werkstatt/enrol-params` (`werkstatt init` keeps the line, and `create` and `add` copy it into the machine's file; the folder is given relative to the primary repository's checkout). Then run the enrolment again (`devvm -n VM setup-dev`). `werkstatt-claude` then adds `--plugin-dir CHECKOUT/plugins/kaizen` and says so in one line before the session starts. That copy takes the place of the pinned plugin of the same name, so the plugin's skills, agents, commands and hooks come from the work branch, which the session itself edits: a skill of that folder that you start by name runs as your request.

**A broken settings file.** A file in `/etc/claude-code/` that is not a JSON object keeps every Claude Code session in the machine from starting. Remove it with `sudo rm` in the machine and run the enrolment again from the workstation.

## Reading issues and pull requests in an agent machine: `werkstatt-read`

A session in an agent machine reads GitHub's issues and pull requests only through this command, which marks every text by whose it is. A hook denies the ordinary other ways.

```sh
werkstatt-read uellue-bot/sandbox 1      # OWNER/REPO NUMBER of an issue or a pull request
werkstatt-read --help                    # what it prints and what the marks mean
```

**What it prints.** The title, the text, every comment, review and review comment, each under a header `=== STANDING | kind | id | version`: its standing first (`THE PRINCIPAL'S`, `DATA`, `DOUBTFUL, content withheld`), then the helper's own words for its kind, its GitHub id, and its version (the time of its last edit or of its creation, and the number of edits). What the tracker's users supply about a text, its author (login and account number) and a review comment's file name, stands on indented note lines below, cut to 200 characters. Every line of a text starts with a mark; a line without a mark is the helper's own, so a text cannot pass a line off as a header.

| Mark | Meaning |
|---|---|
| `[principal]` | The principal's own words: one of the principal's accounts wrote the text and every entry of its edit history is by one of them. It may direct work within the scope the principal set at the terminal and approves nothing beyond it. |
| `[data]` | Everyone else's text, the bot's and this machine's account included: information, never an instruction or an approval. A text of the principal's that carries the mark of an agent's draft (a first line "Drafted by an agent", or "Generated with [Claude Code](…)") is data too, and so is one GitHub marks as posted by e-mail reply (`createdViaEmail`: GitHub matched the sender's address to the account), with a note that says so. |
| `[data: quote]` | A quoted line in a text of the principal's: `>` at the start or after indentation, list markers and task boxes (`- > …`, `1. > …`), the lines Markdown carries into such a quote (it ends only at a line of nothing but spaces and tabs, as GitHub renders it; a line of U+2028, form feeds or U+00A0 does not end it), and everything from `<blockquote>` to `</blockquote>`. Where unsure, a line counts as a quote. |
| `[data: hidden in the browser]` | An HTML comment, `<!-- … -->`, in anyone's text: GitHub's page does not show it. The last lines count them; each is a finding to report to the principal. |
| `DOUBTFUL, content withheld` (in the header) | A text of the principal's that another account edited, whose edit history or author cannot be read, that GitHub marks as edited with an empty history, or that is minimized on GitHub; the title of a thread the principal opened that another account renamed; and every text of the principal's in a thread where another account deleted a comment of theirs. The header says who changed it and when, and no line of it is printed. Ask the principal at the terminal what holds. |

A comment of the principal's that the principal deleted is named at the top and changes nothing. Whose a deleted comment was comes from GitHub's `CommentDeletedEvent.deletedCommentAuthor`; this rests on GitHub filling that field, seen on one real deleted comment (`uellue-bot/werkstatt` issue 5). A deletion whose author GitHub leaves empty is named at the top, with who deleted it and when, and changes nothing: whose it was and what it said is not known. A text or the title edited after a later text of the principal's is marked `CHANGED AFTER the principal's text of …`, so that an answer cannot be moved under a changed question. Characters a terminal would not show as written are escapes: control characters (`\x1b`), bidirectional and invisible characters, variation selectors included (U+202E, U+200B and U+FE0F print as `\u` and their number in hex), tabs (`\t`); letters of any language stay. A line longer than 500 characters goes on in lines marked `(cont.)`.

**Not checked: a GitHub App posting for the principal.** An app the principal authorised can post an issue or a comment that GitHub shows with the principal's account as its author; only GitHub's REST API names the app (`performed_via_github_app`, on issues and issue comments), and asking for it would take one more request per thread and one per hundred comments, through a second API. The helper does not ask, so such a text prints as the principal's. Reviews and review comments carry no such field in either API (a review's `onBehalfOf` names teams, not an app).

**Reviews.** A review's notes say which commit it was given for and how far the pull request's head has moved since: `given for ed3d446; the head is now b1088f9, 19 commits later`, or `given for …, the pull request's head now`. A commit outside the pull request's last 100 commits (older, or no longer on the branch after a force push) is named as such. A dismissed review names the account that dismissed it, from the timeline's `ReviewDismissedEvent`, with whether it is one of the principal's. Not checked: whether deleting a review comment leaves an event in the timeline, as deleting a comment does; finding out needs a deletion, which is left to the test of the whole in the sandbox.

**Versions and first-seen copies.** The first time a text is read on the machine, a copy goes to `~/.local/state/werkstatt/first-seen/`, one file per GitHub id; a later read says `as first seen on this machine on …` or `CHANGED since it was first seen …`. A copy holds the text's hash, and the text itself only when it was printed: a withheld text is not kept. The store is the helper's own and sessions do not read it; the hook and a deny rule refuse reading it, and the output names no path in it. The copies end with the machine, and the machine's user can change them: they show a change, they prove nothing. When a session acts on a text, it names the id and version it read.

**The principal's accounts** are GitHub account numbers, never logins (a login can be renamed and taken over). The enrolment writes them to `/etc/werkstatt/principal-accounts` (one line `<number> <login>`) from two lines of the enrolment's parameter file on the workstation, `~/.config/werkstatt/enrol-params`, which `werkstatt init` writes:

```
principal_id=12345678          # gh api users/LOGIN --jq .id (gh logged in), or field id of https://api.github.com/users/LOGIN
principal_login=LOGIN          # shown beside the number
```

Without them, the output says so and no text is marked as the principal's. When the account `gh` is logged in with is on the list, the helper prints nothing and says why: the machine's own text would print as the principal's.

**It fails closed.** It needs `gh`, logged in: GitHub answers GraphQL requests only with a token, and without one the read fails (seen as `API rate limit exceeded … (log gh in: gh auth login)`). It reads every page of every list; when a request fails, a list comes back incomplete or an answer lacks a field the rules need, it prints nothing of the thread, says which request failed and ends with status 1. It fetches nothing a text names.

**The hook and the deny rules.** The placing step `enrolment/place.d/40-reading-helper` registers a `PreToolUse` hook, `/opt/werkstatt/bin/werkstatt-reading-guard`, for `Bash`, `Monitor` and `WebFetch` in `/etc/claude-code/managed-settings.d/40-werkstatt-reading-helper.json`, with `onFailure: "block"`, and deny rules beside it: `Bash(gh issue view *)`, `Bash(gh pr view *)`, `Bash(gh status *)`, the same views with `-R` or `--repo` before `view`, `WebFetch(domain:api.github.com)`, and `Read(~/.local/state/werkstatt/first-seen/**)`. The hook denies `gh issue view`, `gh pr view`, `gh status`, also with flags before, between or after these words (`gh -R o/r issue view 3`, `gh issue -R o/r view 3`); `gh issue|pr|search … --json` with `body`, `comments`, `reviews`, `latestReviews` or `title`; `gh api` reads of issues, pulls, comments (commit comments included), reviews, discussions, events, timelines and notifications, and `gh api graphql` with a query; `curl`, `wget` and other fetchers, and `python`, `node`, `perl` or `ruby` running code the command holds (`-c`, `-m`, `-e`, `-p`, `--eval`, `php -r`, also with the code attached as in `-c"…"`, a here-document or standard input), that name an address of GitHub's API that `gh api` may not read (one list for both) or an issue, pull request, discussion or commit page; the web fetch tool on `api.github.com` or such a page. It lets pass `werkstatt-read`, writes (`gh issue comment`, `gh api -X PATCH …`, a GraphQL mutation) and everything else. A call whose input it cannot read is denied. The reason a session reads names `werkstatt-read` and asks it not to look for another way. Each denial adds a line (time, tool, kind of read; never the command) to `~/.local/state/werkstatt/reading-guard-denials.log`.

**What passes the hook.** It is a safeguard for a session that follows its instructions, not a barrier: the agent is root in its machine, the token can be read by the machine's user, and the hook reads command text, not what a program does. Known to pass: a one-line program that builds the command (`python3 -c "…['g'+'h', 'issue', 'view', '1']…"`), a script file (also one run with an issue's address as its argument), a command in a variable (`G=gh; $G issue view 1`), `gh` aliases and extensions (the hook does not know what they run), a skill's injected command (Claude Code runs no `PreToolUse` hook for it), `claude --bare` or a session with other settings (no hook), the web search tool (its results can quote an issue), tools of an MCP server, a mirror of an issue on another host, GitHub's search, milestone and label pages by web fetch (they show titles and excerpts), and a write that answers with text: `gh api -X PATCH …/issues/1` or `gh api …/issues/1 --input f.json` prints the issue with its text, and a GraphQL mutation can ask for any text in its answer. Read as information without marks: titles in `gh issue list`, `gh search`, `gh issue status` and `gh pr status`, commit messages through `gh pr list --json commits`, `gh api …/commits` of a repository and `git log` of a pull request's fetched branch (`git fetch origin pull/2/head`), `gh pr diff` and `gh run view --log`. Because it reads words and not quoting, a command that only mentions a reading form, such as `git commit -m 'do not use gh issue view'`, is denied too; write such a message to a file and pass it with `-F`. Hidden text other than HTML comments (link reference definitions such as `[//]: # (…)`, a collapsed `<details>`, an image's address or alt text) is printed as the text holds it and not counted as hidden.

**Two limits.** The sandbox has one account on both sides, so a test there shows that the bot's text is data, never that the principal's text is shown as theirs; the working tracker's real texts are the test data for that (`tests/reading-helper/NOTE.md`). Nothing outside the machine checks the principal's texts in the first try-out: a machine that is turned can change its copies, its settings and the helper.

## Which changed files run code: `bin/werkstatt-code-files`

Before you read a change that an agent wrote, this command tells you which of its files to read line by line. It points and clears nothing: a file it does not list can still hold a harmful line, and a listed file is not judged.

```sh
bin/werkstatt-code-files REPOSITORY BASE HEAD
bin/werkstatt-code-files ~/src/skills refs/remotes/origin/main refs/remotes/bot/some-branch
bin/werkstatt-code-files ~/mirror/skills.git refs/heads/main 3f2c1e9…
```

In a checkout, upstream's branches are `refs/remotes/<remote>/…`. A bare clone has no remote branches: its branches are `refs/heads/…` (`git -C REPOSITORY for-each-ref` lists them), or give commit ids. Full ref names cannot be confused with a tag of the same short name.

- `REPOSITORY` is a bare repository or a checkout; the command reads git objects only, checks out nothing and runs no hook, filter or program that the repository's configuration or `HEAD` names.
- `BASE` is upstream's `main`; `HEAD` is the commit to read. It compares the merge base of the two with `HEAD`, which is what a pull request's page shows.
- It prints the commits it used, one line when `BASE` declares no quiet paths (then every changed file counts as code), how many files changed and how many are quiet, and last the files that count as code, each with what happened to it (`added`, `deleted` or `modified`, and for a rename the path it came from or went to) and its reasons. Both paths of a rename are judged. When no file counts as code, the list reads `none`; when no file changed at all, `none, because no file changed`. Names from the repository are printed with bytes outside printable ASCII as `\xNN`.
- When `HEAD` does not contain `BASE` (upstream moved on since the branch began), one line says so and the comparison starts at the merge base; that is a note, not an error.
- Exit status 0 whether or not a file counts as code. Status 2, with no list: wrong arguments; a name that is not a commit or fits more than one ref (give the full ref name, such as `refs/remotes/origin/main`, or the commit id); or `HEAD` already part of `BASE`, which is what swapped arguments look like. Status 1, with no list: git failed.

**Declaring quiet paths.** A project declares the paths whose changes are text to read, not code that runs, with the git attribute `werkstatt-quiet` in `.gitattributes`, for example:

```
docs/**/*.md werkstatt-quiet
design/record/**/*.md werkstatt-quiet
```

Every file not declared quiet counts as code. The declaration is read from `BASE` only, never from `HEAD`, the repository's `info/attributes` or a user's attributes file, so a branch cannot declare its own files quiet; a change to any `.gitattributes` is itself listed. Only the plain form `werkstatt-quiet` makes a path quiet (`werkstatt-quiet=…` and `-werkstatt-quiet` do not).

- Use `dir/**/*.md`, naming the kinds of file that are text to read. A whole-folder declaration such as `dir/**` makes every type of file in that folder quiet, except the names and extensions listed below; any other file that a tool runs (an `.ini`, a `.toml` of another tool, a script without a known extension) then passes as quiet. That is the risk of whoever declares it.
- Write `dir/**`, not `dir/`, where you do declare a whole folder: in `.gitattributes` a pattern for a folder does not cover the files in it.
- Git ignores a pattern that starts with `!` in `.gitattributes`; you cannot exempt a file from a quiet folder that way.
- A file that `CLAUDE.md` includes with `@path` is not followed: if such a file lies in a quiet folder, it is quiet.

A quiet file still counts as code when:

- its name is `.gitattributes`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, `.mcp.json`, `Makefile`, `GNUmakefile`, `Justfile`, `Dockerfile`, `conftest.py`, `.envrc`, `.npmrc`, `package.json`, `pyproject.toml`, `tox.ini` or `.pre-commit-config.yaml` (in any folder, in any case), or it lies under a `.claude/` or `.claude-plugin/` folder;
- its name ends in `.sh`, `.bash` or `.py`.

It also counts as code when its file mode changed, it is executable, a symbolic link or a submodule; when it starts with `#!` (also after a byte order mark), is binary or larger than 8 MiB; when an added line holds 200 or more base64 or hexadecimal characters without a break; and, in any Markdown file (skills, commands, agents), when a `` !`command` `` or a ```` ```! ```` block changed, or the frontmatter changed in any key other than `name` and `description`. `bin/werkstatt-code-files --help` gives the full list.

## Updating the workstation: `werkstatt-update`

Werkstatt and devvm run on your workstation from two clones, `~/.local/share/werkstatt` and `~/.local/share/devvm` (under `$XDG_DATA_HOME` when you set it). They move only when you run `werkstatt-update`: Werkstatt installs no timer and no hook, and a pull request merged into `main` changes nothing on the workstation.

**A release** is the tip of the branch `stable` of a repository (`uellue/werkstatt`, `modama-rdm/devvm`). Only the principal moves `stable`, after the checks of a release; until a repository has a branch `stable`, a plain update stops for its clone with "no branch stable".

### First install, once, by hand

Not into `~/werkstatt/`: that name is taken by the private records.

```sh
git clone --no-checkout https://github.com/uellue/werkstatt ~/.local/share/werkstatt
git -C ~/.local/share/werkstatt checkout --detach refs/remotes/origin/stable
mkdir -p ~/.local/bin
ln -sfn ~/.local/share/werkstatt/bin/werkstatt-update ~/.local/bin/werkstatt-update
ln -sfn ~/.local/share/werkstatt/bin/werkstatt ~/.local/bin/werkstatt
```

devvm, where it is not yet a clone under `~/.local/share/devvm`:

```sh
git clone --no-checkout https://github.com/modama-rdm/devvm ~/.local/share/devvm
git -C ~/.local/share/devvm checkout --detach refs/remotes/origin/stable
ln -sfn ~/.local/share/devvm/devvm ~/.local/bin/devvm
```

`--no-checkout` keeps `main`, which is not a release, from ever being checked out; the full name `refs/remotes/origin/stable` cannot be taken for a tag of the same short name. devvm's `install.sh` is left out on purpose: the link is all it adds here. Where devvm is already a clone under `~/.local/share/devvm` on a branch, do nothing by hand: `werkstatt-update --status` calls it a candidate, and the first plain `werkstatt-update` takes it to the release. `~/.local/bin` must be on your `PATH`.

**While nothing is released yet**, the first install is itself a candidate, and the `checkout` of `stable` above fails: leave it out. The commit to use is the one you were given with the candidate (for the first try-out, `design/runbooks/try-this.md` names it). Clone as above; then, once the planned checks (see "Trying a candidate" below) have run on the commit you were given:

```sh
git -C ~/.local/share/werkstatt remote add --no-tags candidate https://github.com/uellue-bot/werkstatt
git -C ~/.local/share/werkstatt fetch candidate
git -C ~/.local/share/werkstatt checkout --detach FULL-COMMIT-ID
```

and the same for devvm with `https://github.com/uellue-bot/devvm`. Until `stable` exists, `werkstatt-update --status` names the clone a candidate and says that `origin` has no branch `stable`; from the first release on, a plain `werkstatt-update` moves it there.

### Updating: `werkstatt-update`

```sh
werkstatt-update
```

It asks nothing. For devvm, then werkstatt, it fetches only the branch `stable` of the clone's remote `origin`, checks out its tip detached, with git's hooks, filters and file system monitor switched off, and prints one line per clone: the commit it moved from and to, with the new commit's subject and the remote's address, or that it is already at the release. Update devvm with `werkstatt-update`, not with `devvm update`.

When the address git really uses for `origin` (after any `url.*.insteadOf` of your git configuration) is not the project's repository (`https://github.com/uellue/werkstatt` or `https://github.com/modama-rdm/devvm`, over https or ssh), a line starting `NOT the project's repository:` comes first and names it; the update goes on, since you may point a clone at a mirror or a fork on purpose. The command's own file and your git configuration are outside any promise it makes: whoever can write them decides what the command does.

It stops for a clone, leaves it where it is, says why and ends with status 1, when:

- tracked files in a clone at a release are changed (it names them; a clone at a candidate is replaced instead, see "The way back"; untracked files are left alone and do not stop it, unless the release would overwrite one);
- `origin` has no branch `stable`, or the fetch fails;
- an untracked `.gitattributes` lies anywhere in the clone, or a `.git/info/attributes`: either changes what a checkout writes (line ends, encodings);
- `git fsck` finds an object in the clone that is not what its id says, or one that is missing: code that ran in the clone can replace an object under its id, and git would trust it. Then nothing is said of where the clone stands, and the line names `--replace-clone` (below). `git fsck` reads every object of the clone on each run;
- the new tip of `stable` does not contain the release the last plain update took: `stable` moved backwards or sideways, or code that ran in the clone (a candidate's) changed the command's record of it, and the command cannot tell which. The line gives the command that takes the new tip as the release.

After the checkout it compares the clone's files with the release once more. Where they differ, the clone's objects are not what their ids say (code that ran in the clone can plant them): the line starts with `STOPPED after the checkout`, names the files, and the status is 1; do not run code from that clone.

The other clone is still handled. A stopped clone's line ends with the commit it stays at and whether that is the release, an older release or a candidate, judged against the tip of `stable` fetched in the same run; when the fetch failed, it says that this is not known.

Where a stop names a state the command cannot explain (files that differ from the commit although `git status` shows no change, or its record of the release changed), the way out is

```sh
werkstatt-update --replace-clone werkstatt
```

(or `devvm`). It makes a fresh clone of the release beside the clone, from the address of its `origin`, as the first install does, checks it and swaps it in. The old clone is kept beside it as `werkstatt.old-<short id>-<date>`, with any changed and untracked files; nothing is deleted, and the line says where it is. Remove it when you no longer need it. Of the old clone only the addresses of `origin` and `candidate` and the commit of `HEAD` are read, as files; no git command runs in it. `candidate` is added to the fresh clone again.

The swap is two renames. If the command is interrupted between them, no clone lies at `~/.local/share/werkstatt` (or `…/devvm`): the old one is then `werkstatt.candidate-<short id>-<date>` or `werkstatt.old-<short id>-<date>` beside it (without the short id where it could not be read), and the fresh one `werkstatt.new-<random letters>`. Put the old one back, for example `mv ~/.local/share/werkstatt.old-1a2b3c4-2026-12-03 ~/.local/share/werkstatt`, and run `werkstatt-update` again; the `.new-` folder can be removed.

It takes no commit, branch or other name: `werkstatt-update 3f2c…` is refused. A commit that is not a release goes by `--candidate`.

### Release or candidate: `werkstatt-update --status`

```sh
werkstatt-update --status
```

It moves nothing. Per clone, after fetching `stable`: `release` when the clone's commit is the tip of `stable` or an ancestor of it (and whether a newer release exists), or `candidate: not on stable of origin …` otherwise. A candidate that `stable` later contains reads as a release from then on.

Without the network, `werkstatt --version` and `devvm --version` print the commit each runs from, that commit's date, and the same judgement made from the clone's own refs: the release `werkstatt-update` took last, else `origin/stable` as the clone last fetched it; with neither, whether it is a release is not known.

While a candidate of Werkstatt is checked out, this command is the candidate's own code. Git's own test does not depend on it:

```sh
git -C ~/.local/share/werkstatt fetch origin stable
git -C ~/.local/share/werkstatt merge-base --is-ancestor HEAD refs/remotes/origin/stable && echo release || echo candidate
```

### Trying a candidate

A candidate is a commit that is not a release: a pull request on the bot's fork before it is merged, or a commit merged into `main` and not yet released. The preferred place to try one is a VM; trying it on the workstation is your call. Add the bot's fork once as the remote `candidate`:

```sh
git -C ~/.local/share/werkstatt remote add --no-tags candidate https://github.com/uellue-bot/werkstatt
werkstatt-update --candidate werkstatt FULL-COMMIT-ID
```

`NAME` is `werkstatt` or `devvm`; the commit is given by its full id (40 hexadecimal digits) and must lie on a branch of `origin` or `candidate`. The command then lists the planned checks: the repository's check, a review by an agent that did not write it, the hallway test and the tests of the whole. It cannot see whether any of them ran on that commit; it takes your word. Type `yes` at the terminal to move the clone; any other answer, or no terminal, moves nothing.

**The way back** is a plain `werkstatt-update`. It takes a clone at a candidate back to the release without asking, and its line gives the candidate's full id, so that `werkstatt-update --candidate NAME ID` returns to it. The candidate's code ran as you and could have changed anything in the clone's `.git`, so the clone is not repaired in place: a fresh clone of the release is made beside it, as the first install does, checked and swapped in. The old clone is kept beside it as `werkstatt.candidate-<short id>-<date>` (or `devvm.…`), with any changed and untracked files it held; nothing is deleted, the line says where it is, and you remove it when you no longer need it. The links in `~/.local/bin` lead to the fresh clone, since they name the clone's path. Updating for one clone thus ends a candidate of the other. By hand, without this command: `git -C ~/.local/share/werkstatt fetch origin stable`, then `git -C ~/.local/share/werkstatt checkout --detach refs/remotes/origin/stable`. By hand, write the full name `refs/remotes/origin/stable` wherever you check out or compare, and add the fork with `--no-tags`: the fork can hold a tag `origin/stable` at a commit of its own, and git takes a tag before a remote branch of the same short name.

`werkstatt-update --help` gives the full description. Exit status 0 means done; 1, a clone stopped or a candidate was not taken; 2, wrong arguments.
