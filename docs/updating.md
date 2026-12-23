# Updating Werkstatt and devvm

Moved from the README's "Updating the workstation" on 2026-12-23, unchanged but for its links and headings; for the first install, see "Install" in the [README](../README.md). `werkstatt-update --help` and `werkstatt-upgrade --help` are the commands' own text.

## The workstation

Werkstatt and devvm run from two clones, `~/.local/share/werkstatt` and `~/.local/share/devvm` (under `$XDG_DATA_HOME` when set). They move only when you run `werkstatt-update`: no timer, no hook, and a merged pull request changes nothing on the workstation. With both installed this way, `werkstatt-update` updates devvm too, and devvm's own `devvm update` is not used: it pulls the latest version with `git pull --ff-only`, not the release, and does not check the clone.

**A release** is the tip of the branch `stable` of a repository (`uellue/werkstatt`, `modama-rdm/devvm`); only the principal moves `stable`, and tags each release with its version (`v0.0.1`). "Install" in the [README](../README.md) installs it.

`werkstatt-update` asks nothing. For devvm, then Werkstatt, it fetches only `stable` of `origin`, checks out its tip detached, with git's hooks and filters off, and prints one line per clone: the commit it moved from and to, or that it is already at the release. A clone at a candidate is replaced by a fresh clone of the release, and the old one is kept beside it (`NAME.candidate-<short id>-<date>`, with its changes; nothing is deleted or lost, remove it yourself when you no longer need it). It stops for a clone, says why and ends with status 1 when tracked files in it are changed, an untracked `.gitattributes` lies in it, `origin` has no branch `stable`, the fetch fails, `git fsck` finds a forged or missing object, or `stable` moved backwards or sideways. `werkstatt-update --replace-clone werkstatt` (or `devvm`) is the way out of a state it cannot explain. `werkstatt-update --help` has the full description.

`werkstatt-update --status` moves nothing and says per clone whether it is a release or a candidate. Git's own test, which does not depend on the command's code:

```sh
git -C ~/.local/share/werkstatt fetch origin stable
git -C ~/.local/share/werkstatt merge-base --is-ancestor HEAD refs/remotes/origin/stable && echo release || echo candidate
```

## Trying a candidate

A candidate is a commit that is not a release: a pull request on the bot's fork before it is merged, or a commit on `main` not yet released. The preferred place to try one is a VM. Add the bot's fork once as the remote `candidate` and move the clone to the commit:

```sh
git -C ~/.local/share/werkstatt remote add --no-tags candidate https://github.com/uellue-bot/werkstatt
werkstatt-update --candidate werkstatt FULL-COMMIT-ID
```

The name is `werkstatt` or `devvm`; the commit is the full id (40 hexadecimal digits) on a branch of `origin` or `candidate`. The command lists the planned checks (the repository's check, a review by an agent that did not write it, the hallway test and the tests of the whole), cannot see whether they ran, and asks for a typed `yes`.

**The way back** is a plain `werkstatt-update`: it takes a clone at a candidate to the release, and its line gives the candidate's full id for `werkstatt-update --candidate NAME ID`. By hand: `git -C ~/.local/share/werkstatt fetch origin stable`, then `git -C ~/.local/share/werkstatt checkout --detach refs/remotes/origin/stable`. By hand, write the full name `refs/remotes/origin/stable` and add the fork with `--no-tags`: a tag `origin/stable` in the fork would be taken before the remote branch.

## Agent machines

Agent machines stay at the release they were enrolled with; `werkstatt-update` does not move them. Each moves itself with `werkstatt-upgrade`, in the machine: it fetches `stable` of the Werkstatt repository named in the machine's enrolment record and moves only forwards from the enrolled commit. It refuses a machine enrolled from another branch than `stable`, or from a repository of the bot. It first shows in full what would change (the instruction text as it will be placed, the managed settings, the SessionStart hook, the installs and plugin pins, every other changed file by name, and what will be removed), and changes nothing until you say yes. Read that output itself, not a summary of it. Then it runs the enrolment again at the new commit and removes what the old commit placed and the new one does not; checkouts, worktrees and the auto memory stay. A session runs `werkstatt-upgrade --check` and offers the update when a newer release exists; on your "yes" in the chat it runs `werkstatt-upgrade --to FULL-ID`, which takes minutes. Restart the sessions afterwards. Afterwards devvm on the workstation still names the old commit: for a later `devvm -n NAME setup-dev`, add `--enrol-commit` with the new one. A machine made before `werkstatt-upgrade` existed has no record of where Werkstatt came from; move it once from the workstation, as `werkstatt-upgrade` says. Details: [machine.md](machine.md).
