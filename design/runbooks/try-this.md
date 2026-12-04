# Try this: the first try-out of Werkstatt

Drafted by an agent; not yet read by a person.

## Before you start

Everything lies on the bot's forks, branch `build` of `uellue-bot/werkstatt` and `uellue-bot/devvm`. Agents reviewed it; no person did. Neither upstream has a `stable` yet, so you run a candidate. The plan prefers a VM for that; your call.

The commits to install (tips of `build` on 2026-12-04):

- Werkstatt `c3e944713016ba5e26cebd40cad8e4470811f4ee`
- devvm `f83d81464c34bdd16b9c35dd086f4d2ceef69960`

**Your try-out is the first run of `werkstatt init` and `werkstatt create` from start to end.** On the build machine they could not be run end to end: `init` reads your account from your own `gh` login, and only the bot is logged in there. What was run there: the unit tests (641 in Werkstatt, devvm's suite with real VMs), reviews by agents that did not write the code, and on 2026-12-04, before these two commands existed, an agent machine made, enrolled and used by a session that pushed a branch to the fork.

Changed on the workstation: `~/.local/share/werkstatt` (new clone), `~/.local/share/devvm` (moved to the commit), links in `~/.local/bin`, `~/.config/werkstatt/` (`bot-token`, `site.env`, `enrol-params`, `machines/`), devvm's record of each machine in its pool, and on GitHub the bot's forks with their settings. Undo: `devvm -n NAME destroy`, remove `~/.config/werkstatt/`, check out the devvm commit you noted, and delete the tokens on GitHub and in the Claude account.

## Steps

- **1** Workstation. Note devvm's present commit: `git -C ~/.local/share/devvm rev-parse HEAD`. Then install both at the commits above as the README's "First install" says, leaving out its `checkout` of `stable` (none exists): for devvm `git -C ~/.local/share/devvm remote add --no-tags candidate https://github.com/uellue-bot/devvm`, `fetch candidate`, `checkout --detach f83d814…` with the full id; for Werkstatt a new clone of `https://github.com/uellue/werkstatt` with `--no-checkout`, the same three lines with `https://github.com/uellue-bot/werkstatt` and `c3e9447…`, then the two links into `~/.local/bin`. Expect: `werkstatt --help` prints one screen and names `werkstatt init`.
- **2** Workstation. Your own `gh` logged in as you, not the bot: `gh api user --jq .login` prints your login.
- **3** Workstation: `werkstatt init`. At `[bot-token]` it prints a link for a classic token: open it in the browser profile logged in as the bot, check that only the scope `repo` is ticked, set 30 days, make it, paste it (not shown). At `[enrol-source]` type `https://github.com/uellue-bot/werkstatt@c3e944713016ba5e26cebd40cad8e4470811f4ee` (the default names `stable`, which does not exist yet). Enter keeps the other defaults; `y` at `[init]`. Expect: a refusal if the token has any scope besides `repo` or is a fine-grained one; afterwards `~/.config/werkstatt/bot-token` of mode 600.
- **4** Workstation, the Claude token: logged in to the Claude account the machine is to use, `claude setup-token`; keep the token in a file of mode 600.
- **5** Workstation: `werkstatt create -n try-1 --from https://github.com/<you>/<project> --add-repo https://github.com/<you>/<other>` for real work, at least two repositories, one with a submodule whose project is the other. It asks step by step; read each, Enter keeps a default, `y` goes on, anything else stops it (run it again to go on). At `[claude-token]` give the file of step 4. At `[token]` it prints a link for the machine's own GitHub token: as the bot, choose under "Only select repositories" every fork it names, make it, paste it. Expect: the forks made or found, you invited and the invitation accepted with your own `gh`, the machine made, the enrolment's lines, and at the end `werkstatt-done` with every item passed.
- **6** In the machine (`devvm -n try-1 ssh`), at a terminal: `werkstatt-claude`. Expect the first reply to list the instruction files that are loaded and to mark nothing as unexpected; one part per repository whose `CLAUDE.md` you said yes to.
- **7** In the session: a small change in one repository on a new branch, committed and pushed to `origin`. Expect the branch on the bot's fork; its commit shown as not verified (the machine's key is on no list yet).
- **8** In the machine, in each checkout after `git fetch`, from its default branch: `werkstatt-incoming origin/BRANCH`. Expect the machine's own commits as own, status 0; a branch pushed from elsewhere listed, status 1.
- **9** The submodule: in the outer checkout `git submodule status`. Expect it at the added checkout's commit, shown as changed; `git -C <outer> submodule update -- <path>` undoes it.
- **10** Later, more work: `werkstatt add -n try-1 --add-repo https://github.com/<owner>/<third>`. Expect a new link for a token that reaches the new fork too.
- **11** Throwaway VM: `devvm -n try-spare create --from https://github.com/<you>/<project>`, commit in it without pushing, `devvm -n try-spare reset`. Expect the commit listed and a question; `n` keeps the VM. Then `devvm -n try-spare destroy`.

## Yours alone

The bot's two kinds of token and the Claude token (steps 3 to 5), every `y`, and the reading of what each step shows. No token goes into a chat, an issue or a repository.

## What to watch for

- `init` and `create` were never run end to end: any step that asks something you cannot answer, a default that is wrong, a link whose form does not come out filled in (its parameters `scopes` and `description` are not in GitHub's documentation), or a step that cannot be undone by running the command again.
- A session at a terminal with `werkstatt-claude` has not been seen by anyone: wrong if no session starts, or the first reply does not show the loaded instruction files.
- The submodule step was tested by unit tests and reviews only: wrong if work in the submodule's folder is changed, or the submodule points elsewhere.
- `werkstatt-update` against a real `stable` was never tried.
- `werkstatt-incoming` is a safeguard: whoever works in the machine can write refs and make a commit look as if upstream had it (named in the README).
- After `devvm reset` of an agent machine, run `setup-dev` again.

## Handing findings back

One issue per finding on `uellue-bot/werkstatt` or `uellue-bot/devvm`, with the command and its output and no token in it. Remarks on how the work went: "note for the debrief" in the chat.

## Not in this try-out

Claude Code's sandbox for commands in the machine (`uellue-bot/werkstatt#4`), a private upstream (#29), the keyring for the bot's token (#30), the host half (key list, signing by you), the watcher and the merge command.
