# Werkstatt

Werkstatt gives a coding agent (Claude Code) a machine and a GitHub account of its own, so that it works on a person's GitHub repositories without their login, keys or files in reach, and its work reaches their repository only when they merge it.

It is for someone who runs Claude Code on their own Linux workstation, is uneasy about what the agent can reach there, and does not want to become an expert in virtual machines and containers first.

There, a session works as the person: it can read most of their files and push under their name to every repository they can write, held back by permission prompts and instructions. Werkstatt takes three things off them.

- **What is in reach.** The agent works in a separate machine: a virtual machine by default, or a container. The machine gets no folder of the workstation, no SSH key and no GitHub login of the person, so a tricked session holds nothing with which to act as them. Their one credential in it lets Claude Code use their Claude subscription.
- **Whose name the work carries.** The agent pushes as a second GitHub account, the bot, to the bot's forks. GitHub refuses its pushes to a repository the bot does not own, so its work carries the bot's name and waits on a fork until the person merges it.
- **The setting up.** Two commands ask each step with its default: `werkstatt init`, once, takes in the bot account; `werkstatt create` turns a repository's link into a working machine and ends with a trial push to the person's repository, which GitHub must refuse.

Werkstatt is a first try-out, its machines tried on Debian 13 and Rocky 9 only. It needs a Linux workstation (x86-64), a GitHub account for the bot and a Claude subscription, and works on public repositories on github.com. Not protected: [Limits](#limits). First steps: [What you need](#what-you-need).

## Why a machine and an account of its own

Werkstatt rests on a few reasons. Instructions and an agent tool's own prompts are a weak protection: what could do more damage than a person is willing to absorb belongs out of the agent's reach, behind limits that tested code enforces from outside the session. An agent should not act under a person's name: what it wrote and what they wrote are to stay apart, so that nobody has to pretend to have written or understood the other's text. Work on code belongs on an issue tracker with review, which GitHub already is, and not in a chat window. And all of this has to be easy, since people keep running agents on their own computer for as long as isolating one takes a systems engineer.

The table puts the questions of someone who wants an agent on their repository beside what answers them. The column without Werkstatt was counted on paper from the other tools' own documentation and Werkstatt's record of a set-up by hand, in December 2026, not from a trial.

| The question | Without Werkstatt | With Werkstatt |
|---|---|---|
| What of mine can it reach? | On the workstation: most files the person can read, and their GitHub login. Claude Code's own sandbox for commands, where it is switched on, still leaves most files readable. Keeping the login out means finding where each tool stores it and denying each place. A development container opened from an editor in the usual way shares the checkout and, by default, hands in the person's git credentials and the use of their SSH keys (the SSH agent). | Nothing of the workstation and no login of the person: devvm makes the machine that way, a container behind a thinner wall than a VM. What a repository carries to steer Claude Code (its settings, skills, hooks and MCP servers) does not load into the session. It does hold a Claude token, and it reaches every repository of the bot ([Limits](#limits)). |
| As whom does it push? | As the person. | As the bot: each commit carries the bot's name and is signed with a key that the machine made for itself. |
| Can it push to my repository? | Yes, and to every other repository the person can write. With a second account made by hand, it depends on choices on GitHub's token form that nothing checks. | Where the bot does not own it, GitHub refuses the machine's token there. `werkstatt-done` tests it: a trial push to the person's repository must be refused, and one to the fork must pass. Where the bot owns the repository, nothing refuses the push and nothing tests it. |
| How does it get onto GitHub? | By hand: a second account, a fork, an invitation to oneself, a limit on who may comment (in that order, or the person's own comments are shut out), a token with its permissions chosen one by one, a login in the machine. | `werkstatt create` asks each of these steps, prints a link to GitHub's page for making a token, with the permissions filled in, checks the token it is given and warns about dangerous permissions. By hand remain the bot account, making its two tokens in the browser (one choice on the page is not filled in) and the Claude token. |
| How do I take its work? | Copy it over, or open a pull request from the second account's fork. | The session is instructed to hand a branch over in an issue on the fork, assigned to the person, with the link to open the pull request and its title and description ready to copy. The person opens it and merges. |

Three things are enforced where no session can change them: devvm gives the machine nothing of the workstation, GitHub refuses the token's writes outside the bot's repositories, and the bot's administrative token stays on the workstation. A permission granted in a session therefore reaches no further than the machine, every repository of the bot and the person's Claude account; whether a machine reaches others over the network is not checked ([Limits](#limits)). Claude Code's permission prompts stay as they are; Werkstatt only adds a few calls that are refused without asking, such as other ways to read issues and pull requests ([Security](#security)).

The work itself happens on GitHub. Each fork has issues switched on and a label `idea` for parking ideas, the person is a collaborator of it, and comments on it are limited to collaborators, so that strangers cannot write into the agent's tracker.

## What it looks like

After the [install](#install) and `werkstatt init`, one command makes a machine for a repository:

```sh
werkstatt create -n myproject --from https://github.com/OWNER/REPO
```

It asks for the Werkstatt version of this machine (Enter keeps the default that `init` set, the release), a file with the Claude token and whether the repository's `CLAUDE.md` becomes the sessions' rules, then asks each step with `[Y/n]`: fork the repository as the bot, switch issues on, invite you, limit comments, make the machine. At one step it prints a link to GitHub's page for making the machine's token: you open it as the bot, make the token and paste it into the terminal. Its last lines look like this (a sketch from the code, with names in place of values; the lines of the test, of the comment limit and of what is not checked are left out):

```text
Machine:   myproject
Upstream:  https://github.com/OWNER/REPO, checkout ~/REPO, fork https://github.com/BOT/REPO
Werkstatt: https://github.com/uellue/werkstatt at FULL-COMMIT-ID
Token:     ends DATE
Start a session: devvm -n myproject ssh, then werkstatt-claude
```

Then, in two steps:

```sh
devvm -n myproject ssh     # log in: a shell in the machine, which `exit` leaves
werkstatt-claude           # there: start the Claude Code session
```

The session works in `~/REPO` in the machine and pushes branches to `BOT/REPO`. When a branch is ready, its instructions have it open an issue there, assigned to you, with the link to open the pull request on `OWNER/REPO`. You read it, open the pull request and merge.

## What you need

- A Linux workstation with an x86-64 processor. Debian 13 and Rocky 9 are tried with machines; Ubuntu 22.04, 24.04 and 26.04 and Rocky 10 pass Werkstatt's own check, and not every step with machines has been tried there. macOS was not tried.
- `git` 2.34 or later, `curl`, Python 3.9 or later, and `gh` (GitHub's command-line tool) 2.97 or later from [GitHub's packages](https://github.com/cli/cli/blob/trunk/docs/install_linux.md), since the distributions' `gh` is too old or missing.
- [devvm](https://github.com/modama-rdm/devvm), the separate tool that makes the machines, and the distribution's packages with which Linux runs virtual machines (KVM, libvirt, `virtiofsd`). devvm uses them; you install them once with the command here, and `werkstatt init` names what is still missing. On Debian and Ubuntu `sudo apt install qemu-system-x86 qemu-utils libvirt-daemon-system virtinst virtiofsd`, on Rocky `sudo dnf install qemu-kvm qemu-img libvirt virt-install virtiofsd`; then your membership in the group `libvirt`, which devvm checks (`sudo usermod -aG libvirt $USER`, and log in again). The exact text is devvm's [Prerequisites](https://github.com/modama-rdm/devvm#prerequisites). For machines in containers only, Podman or Docker takes the place of KVM and libvirt ([A VM or a container](#a-vm-or-a-container)).
- An SSH key, with which devvm logs in to the machines: `ssh-keygen -t ed25519` when `~/.ssh/` holds no `id_*.pub`.
- `~/.local/bin` on your `PATH`.
- Your own `gh` logged in as you (`gh auth login`). Without it, `init` asks for your login and checks it less strongly, and `create` prints a link for you to accept each invitation in the browser.
- A GitHub account for the bot, which you make and control. `werkstatt init` prints the steps if you have none: a new browser profile (a second set of logins in your browser, so that your own stays as it is), a sign-up with an address of its own, two-factor authentication.
- A Claude subscription, and Claude Code on any computer logged in to that account, to make the machine's Claude token: `claude setup-token` prints it, and you save it to a file that `create` asks for ([docs/setup.md](docs/setup.md), "The Claude token").

To see whether all of this is in place, run `werkstatt init` once it is installed: before its first question it checks the tools, devvm with what devvm needs, and the SSH key, lists what is missing with the command that installs it on your distribution, and writes nothing until they are there.

## Install

You install the release: the commit at which the branch `stable` of each repository stands. Each clone is put at that commit and on no branch (`checkout --detach`), and moves only when you run `werkstatt-update` ([Updating](#updating)). First devvm, after the packages above. Each block stops at its first failing line, so paste it whole:

```sh
mkdir -p ~/.local/bin &&
git clone --no-checkout https://github.com/modama-rdm/devvm ~/.local/share/devvm &&
git -C ~/.local/share/devvm checkout --detach refs/remotes/origin/stable &&
ln -sfn ~/.local/share/devvm/devvm ~/.local/bin/devvm
```

If the clone fails because `~/.local/share/devvm` exists, an older devvm is a clone there. Move that clone to the release instead; the first two lines show changes of yours in it and stop at them, and you then keep or remove them yourself:

```sh
git -C ~/.local/share/devvm status --short &&
test -z "$(git -C ~/.local/share/devvm status --porcelain)" &&
git -C ~/.local/share/devvm fetch origin stable &&
git -C ~/.local/share/devvm checkout --detach refs/remotes/origin/stable &&
ln -sfn ~/.local/share/devvm/devvm ~/.local/bin/devvm
```

When the block has passed, `command -v devvm` prints the path of the link in `~/.local/bin`. Then run `devvm setup`, devvm's own set-up of the workstation, once: it asks which public SSH key may log in to the machines and offers the one in `~/.ssh/`; the rest of what it does is in devvm's README. Whether it has run is part of what `werkstatt init` checks. Then Werkstatt:

```sh
git clone --no-checkout https://github.com/uellue/werkstatt ~/.local/share/werkstatt &&
git -C ~/.local/share/werkstatt checkout --detach refs/remotes/origin/stable &&
ln -sfn ~/.local/share/werkstatt/bin/werkstatt ~/.local/bin/werkstatt &&
ln -sfn ~/.local/share/werkstatt/bin/werkstatt-update ~/.local/bin/werkstatt-update
```

`werkstatt --version` names the commit it runs from and says whether it is a release. Next: `werkstatt init`.

## Enrolling an agent machine

An *agent machine* is the machine an agent works in; *enrolling* it gives it the bot's identity, its tools and its instructions. Two commands on the workstation do it, and both ask the same way: every parameter shows its default (Enter keeps it; an option such as `-n` replaces the question), and every step that makes or changes something says what it does and as which account and asks `[Y/n]`: Enter or `y` goes on, `n` stops. Where a step deletes something, decides whom to trust, goes on despite a warning or replaces a limit already set, the question is `[y/N]` and only `y` goes on. Ctrl-D at a question (the end of the input) stops the command. Each question has a short name in brackets, such as `[bot-token]`. After a stop or an interrupt, run the same command again: it goes on, and a step already done is said and not asked.

**`werkstatt init`**, once.

- Asks whether the bot has an account (if not, it prints the steps to make one and stops), then for the bot's *administrative token*: a string that lets Werkstatt act as the bot on GitHub when it prepares forks. `init` prints a link to GitHub's page for making a token, with the one permission filled in; you open it in the browser profile where you are logged in as the bot, make the token and paste it. A token of another account or with more permissions is refused; one made on your own account by mistake you delete there, in GitHub's settings.
- Asks you to confirm the bot's login and yours, the bot's name and address, and the Werkstatt version that `create` then offers as its default for each machine (the release).
- Writes `~/.config/werkstatt/bot-token` (readable by you only) and two settings files beside it. Your own `gh` login and `~/.gitconfig` are not touched. This token goes to no machine.
- Undo: `rm ~/.config/werkstatt/bot-token`, and delete the token on GitHub as the bot.

**`werkstatt create -n NAME --from https://github.com/OWNER/REPO`**, once per machine. The repository must be public and on github.com.

- Asks for the Werkstatt version of this machine (Enter keeps `init`'s default), then for the file with the Claude token, and explains how to make one (`claude setup-token`, saved to a file; when others can read the file, `create` offers `chmod 600`). Enter goes on without it; no session starts until you hand one over with `devvm -n NAME setup-dev --claude-token-file FILE`.
- Asks whether the repository's `CLAUDE.md` is to be placed as rules of every session: by default yes for your own repository, no for someone else's.
- Per repository, as the bot: forks it, switches issues on, invites you (you accept, by your own `gh` or at a printed link), limits comments to collaborators for six months, and makes the label `idea`.
- `[token]`: prints a link to GitHub's page for making the machine's own token, valid 30 days (`werkstatt tokens` replaces it later), with the permissions filled in. Open it as the bot, choose "All repositories" under "Repository access" by hand (the link cannot set it), make the token and paste it. A token that is not the bot's or cannot push to the fork is refused; one with a permission that could do damage and that the machine does not need, such as Administration or Secrets, is named, and `[token-permissions]` asks `[y/N]` before going on.
- Makes the machine with devvm, enrols it, and at `[token-in]` sends the token into the machine. Then `werkstatt-done` runs in the machine and prints one line per check, each passed, FAILED or not checked ([Working in the machine](#working-in-the-machine)); the last lines name the machine and how to start a session.
- Undo: `devvm -n NAME destroy` deletes the machine and with it what was not pushed. Its forks, its token on GitHub and `~/.config/werkstatt/machines/NAME.params` stay for you to remove; the bot deletes the token at `https://github.com/settings/personal-access-tokens`.
- Options: `--add-repo URL` for each further repository the work needs, `--backend` and `--gpu` for a container, `--image` for another system in the machine ([A VM or a container](#a-vm-or-a-container)).

**`werkstatt add -n NAME --add-repo https://github.com/OWNER/REPO`** brings one more repository into a machine that `create` made, with the same steps, and asks for a new token only when the old one does not reach the new fork.

Nothing is deleted by these commands except the Claude token's file, when you answer `y` at `[delete-claude-token]`. Every question by its name, the files they write and how each token is checked: [docs/setup.md](docs/setup.md).

## Working in the machine

Log in with `devvm -n NAME ssh`.

**`werkstatt-claude`** starts the Claude Code session; arguments such as `--continue` or `--resume ID` pass through. Use it and not plain `claude`, which would start without the Claude token. The session starts in an empty folder with each checkout added, so that the files with which a repository can steer Claude Code (its `CLAUDE.md`, skills, hooks, MCP servers and settings) do not steer it. Its instructions are a text the enrolment placed, owned by root: Werkstatt's lines, the standing instructions of the kaizen plugin (a set of working habits for sessions that the enrolment installs) and, where you said yes, each repository's `CLAUDE.md` as its default branch had it at the enrolment. The first reply lists the instruction files that were loaded; expected is the one placed file. A line marked `UNEXPECTED` names a file the enrolment did not place: the session was started another way, or something was added. Look at that file before you go on ([docs/machine.md](docs/machine.md)).

**`werkstatt-done`** says, one line each, passed, FAILED or not checked: the enrolment's record, the bot's identity, a test commit signed with the machine's key, the Claude token, each placed command, and per repository the two trial pushes (the one to the original repository not checked when the bot owns it). Run it at any time.

The session uses these itself; their output is what you will see it quote:

- `werkstatt-read OWNER/REPO NUMBER` prints an issue or pull request with each text marked `[principal]` (yours; the *principal* is the person who directs the agents) or `[data]` (anyone else's, the bot's included), so that the session can tell an instruction of yours from a stranger's text. The reading guard, a check that Claude Code runs before the session's shell commands and web fetches, denies the ordinary other ways to read issues and pull requests.
- `werkstatt-incoming REF` sorts the commits a merge would bring by where they come from: the original repository, this machine (signed with its key), a branch you accepted in the session, or anywhere else. The last are called foreign, and it reports them before the session merges them.
- `werkstatt-upgrade` moves the machine to a newer release of Werkstatt ([Updating](#updating)).
- `werkstatt-loaded SESSION-ID` lists the instruction files a session loaded.

All of these run inside the machine, where the agent has administrator rights (root) and could change them. They catch a mistake and a session misled by a text; a session that sets out to get past them can. What holds then are the limits outside the machine: what devvm gives it of the workstation, and what GitHub refuses its token ([Security](#security)). Details: [docs/machine.md](docs/machine.md), [docs/reading-helper.md](docs/reading-helper.md).

## A VM or a container

By default (unless devvm's setting `DEVVM_BACKEND` names another backend) the machine is a virtual machine (VM), made by devvm with libvirt. It has a kernel of its own, which makes it the thicker wall, and snapshots: `devvm reset` takes it back to the state before the enrolment, and `devvm -n NAME setup-dev --claude-token-file FILE` enrols it again; then `werkstatt tokens -n NAME`, `r`, puts a new GitHub token in. What was not pushed is lost.

`werkstatt create --backend podman` or `--backend docker` makes it a container instead. A container starts in seconds and needs no KVM. It shares the workstation's kernel, so a flaw in the kernel is a way out of it that a VM would not give, and under Docker whoever reaches Docker's daemon (the group `docker`) is root on the workstation. It has no snapshots: to start over, `devvm -n NAME destroy`, then the same `werkstatt create`. Containers need a devvm that has container backends, which is not in a devvm release yet.

`--gpu`, with a container, gives the machine all NVIDIA GPUs of the workstation. The agent then reaches the driver's device files and shares the GPU with everything else that uses it. This is built, but has not yet been tried on a real GPU. No VM gets a GPU.

`--image ubuntu:24.04` (or `rocky:9`, and so on) puts another system in the machine than devvm's default, Debian 13. Supported are Debian, Ubuntu and Rocky; devvm's README, "The guest's image", lists the names.

Details: [docs/machine.md](docs/machine.md), "An agent machine in a container".

## Security

Werkstatt tells two kinds of protection apart. A *barrier* is enforced where no agent can change it: on GitHub or on the workstation. A *safeguard* runs within the agent's reach and catches slips, not a session set on getting past it. The agent is root in its machine, so everything that runs in the machine is a safeguard. The guards are aimed at influence from outside that turns or tricks a session, such as a hostile text in an issue.

- **Text from outside reaching the agent.** Comments on the bot's forks are limited to collaborators, the person and the bot: barrier. In the machine, `werkstatt-read` marks each text as the person's or as data, the reading guard denies other ways to read it, a checkout's own `CLAUDE.md`, skills, hooks and settings do not load, and `werkstatt-incoming` reports foreign commits: safeguards.
- **The machine acting on the workstation.** devvm's agent machine gets no shared folder, no forwarded SSH agent (the means by which a login from the workstation would lend the use of its SSH keys) and no git identity of the person; the repository's own machine definition (`.devvm/`) runs only after the person's `y`, a barrier as far as they have read it. The others are barriers. For a container they hold as for a VM, behind a thinner wall.
- **The agent acting on GitHub.** The machine's token is a fine-grained token of the bot, one limited to named permissions on the bot's repositories, so GitHub refuses its writes to a repository of another owner; the bot's administrative token goes to no machine: barriers.
- **The workstation's own code.** `werkstatt-update` takes only the tip of `stable` of `uellue/werkstatt` and `modama-rdm/devvm`, which no machine's token can write (who else can write devvm's `stable` is not checked): barrier.

Each mechanism with its file, what it does not cover and its tests: [docs/security.md](docs/security.md).

## Limits

What Werkstatt does not protect against, does not check or does not do yet. Each line names its issue where there is one.

- **A machine whose session is turned reaches every repository of the bot.** Its one token covers them all: it can push to, comment on and open pull requests in each, other machines' forks included, and rewrite their branches. It cannot write a repository of another owner. Where the bot itself owns the original repository, nothing stands between the machine and it (uellue-bot/werkstatt#67; two tokens instead: uellue-bot/werkstatt#75). Whether a machine reaches other machines and the workstation over the network is not checked.
- **A turned session can switch off every safeguard in its machine.** `werkstatt-incoming` and the reading guard included: it can write refs that make a commit look accepted, and read tracker text in ways the guard does not know ([docs/reading-helper.md](docs/reading-helper.md)).
- **A container is a thinner wall than a VM**: a way out through the kernel or Docker's daemon passes every barrier between machine and workstation (uellue-bot/werkstatt#108).
- **The Claude token is in the machine.** Whoever works there can use the person's Claude account with it; it is valid for a long time, and a VM's snapshots hold it and the GitHub token.
- **The GitHub token ends after 30 days, and nothing warns before.** Pushes then fail and `werkstatt-done` shows FAILED; `werkstatt tokens` checks and replaces it (uellue-bot/werkstatt#76). Its scope and end date are set by hand on GitHub's form, and `create` warns about dangerous permissions without refusing them (uellue-bot/werkstatt#83).
- **The comment limit on a fork ends after six months**, and nothing reminds of it; the end date is printed at `create`.
- **The bot's administrative token lies in a file** on the workstation, readable by its owner only; no keyring yet (uellue-bot/werkstatt#30).
- **Not built yet** (uellue-bot/werkstatt#53): a list of the machines' signing keys, so GitHub shows their commits as unverified and nobody outside a machine can tell which one signed; a watcher of the bot's forks; a command to merge. Nothing observes the machines from the workstation: every line of `werkstatt-done` is the machine's own word.
- **No session without a terminal.** Werkstatt has no way yet to allow tools for a run without a person at the terminal.
- **Claude Code's own sandbox for commands** is not set up in the machine (uellue-bot/werkstatt#4); messaging between sessions is only partly shut off (uellue-bot/werkstatt#51).
- **Original repositories must be public and on github.com** (uellue-bot/werkstatt#29).
- **Settings that claude.ai serves** to the Claude account of the token rank above the placed ones; that account should serve none ([docs/machine.md](docs/machine.md)).
- **x86-64 only**: the enrolment installs binaries for that processor.
- **Release and install are by git**, the branch `stable`, tagged with the version; a package is planned (uellue-bot/werkstatt#41), and rules that protect `stable` on GitHub are not set up yet (uellue-bot/werkstatt#90).

The full list of gaps: [docs/security.md](docs/security.md), "Known gaps".

## More commands

**`werkstatt tokens [-n NAME]`** checks every GitHub token with GitHub, one line each: the administrative token, the Disponent's two GitHub tokens and each running machine's token, which the machine's own `gh` checks. When run, it says which token ends within 7 days, which has expired and which GitHub refuses before its end date. In a terminal it then offers to replace a token, or per machine `r` for a new token and `d` to delete the machine after `[destroy NAME] [y/N]`, with what the undo of `create` says is lost and stays. The Claude tokens are not checked, since a check would use them. Details: [docs/setup.md](docs/setup.md).

**The board and the Disponent**, for several machines at once. The board is a GitHub Project of the bot with one card per issue or pull request; the Disponent is one Claude Code session, in a rootless Podman container on the workstation, that keeps it: it turns the agents' labels and assignees into card moves and flags what waits for the person. Its tokens let it write the board, labels and comments in the bot's repositories and push nowhere. `werkstatt disponent token claude`, `token github` and `token project` keep its three tokens, then `werkstatt disponent start` and `attach`. As shipped, its instructions name the bot `uellue-bot` and its board 1 (`enrolment/disponent/instructions.md`); another person changes them first. Steps, and the board's commands: [docs/disponent.md](docs/disponent.md).

**`werkstatt-code-files`** (`bin/` of the clone) lists which files of a change count as code that runs, to be read line by line, and counts the rest. It is an aid to a review, not a verdict. Details: [docs/code-files.md](docs/code-files.md).

## Updating

On the workstation, Werkstatt and devvm run from the two clones of the install. They move only when you run `werkstatt-update`: it takes both to the release, the tip of `stable`, prints from which commit to which, and stops with the reason at a clone whose state it cannot explain. On request it moves a clone to a named commit that is not a release, to try it. No timer and no merged pull request changes the code on the workstation.

Agent machines stay at the release they were enrolled with. In the machine, `werkstatt-upgrade` shows in full what a newer release would change; the session offers it and runs the move on your yes in the chat. That yes is an instruction the session follows, not a barrier. It works for machines enrolled from `stable` of a repository that is not the bot's.

Details, trying a commit before its release and the way back: [docs/updating.md](docs/updating.md).

## Documentation

- [docs/setup.md](docs/setup.md): `init`, `create`, `add` and `tokens` step by step, every question by its name, the files they write, submodules, a repository that the bot owns.
- [docs/machine.md](docs/machine.md): what the enrolment places, a machine in a container, `werkstatt-incoming`, `werkstatt-upgrade` and `werkstatt-claude` in detail, and a machine that develops a Claude Code plugin (`plugin_dir`).
- [docs/security.md](docs/security.md): each barrier and safeguard, where it lives, what it does not cover, where it is tested; the known gaps.
- [docs/reading-helper.md](docs/reading-helper.md): the rules of `werkstatt-read`, the reading guard, what passes it.
- [docs/disponent.md](docs/disponent.md): the board, the Disponent's tokens, starting it, what it may and may not do.
- [docs/updating.md](docs/updating.md): `werkstatt-update` and `werkstatt-upgrade`.
- [docs/code-files.md](docs/code-files.md): `werkstatt-code-files`.
- [docs/developing.md](docs/developing.md): the repository's layout and its check.
- [GLOSSARY.md](GLOSSARY.md): the terms. Every command also describes itself with `--help`.
- [design/README.md](design/README.md): the design, the requirements and the record of decisions, and which of them is authoritative.

## Developing Werkstatt

`./check.sh --fast` before each commit and push, the whole `./check.sh` before a branch is handed over; a passing run ends with `check.sh: all parts passed`. `git config core.hooksPath .githooks` switches on the hooks that run the checks before a commit and a push. On GitHub the whole check runs on pull requests. What the check needs and what it covers: [docs/developing.md](docs/developing.md).

## Help and licence

Questions and reports go to the issues of [uellue/werkstatt](https://github.com/uellue/werkstatt/issues). Werkstatt is under the MIT licence: [LICENSE](LICENSE).
