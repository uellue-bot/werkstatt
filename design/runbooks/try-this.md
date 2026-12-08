# Try this: the first try-out of Werkstatt

Drafted by an agent; not yet read by a person.

## Before you start

Everything lies on the bot's forks, branch `build` of `uellue-bot/werkstatt` and `uellue-bot/devvm`. Agents reviewed it; no person did. Neither upstream has a `stable` yet, so you run a candidate. The plan prefers a VM for that; your call.

The commits to install (2026-12-08: devvm as merged into `modama-rdm/devvm`; Werkstatt as merged into `uellue/werkstatt`, plus the kaizen pin moved to `uellue/skills`). Since the field test they add: `init` asks whether the bot has an account, has you confirm the bot's login and yours, and checks the version to enrol; the enrolment says each step as it starts; `werkstatt-claude` prints the line that resumes a session; `devvm create` asks the machine's size; the machine's token reaches all of the bot's repositories; a rewritten README with details in `docs/`; an MIT licence; code simplified without a change in behaviour.

- Werkstatt `a0702078ce7ea576c6efeac467c14acce25d3e53`
- devvm `036a7808288638355261166468f1ce2a6ca8d72e`

**What was tried.** On 2026-12-07 the principal ran `werkstatt init` and `create` in a nested VM playing a fresh Debian workstation, with the commits of that morning: a working machine for `modama-rdm/devvm`, the two token links in a browser, and a session at a terminal that filed issues and fixed one; one repository, no submodule. On 2026-12-05 a fresh agent with the README and this page ran `werkstatt init` and `werkstatt create` from start to end, for `werkstatt-sandbox/sandbox` with `uellue/skills` added (the sandbox holds `uellue/skills` as a submodule): a working machine, `werkstatt-done` with all 16 items passed, `werkstatt-incoming` sorting a foreign commit as foreign; its four findings are fixed. It used `init` without a `gh` login of yours (the username asked instead) and could not open a browser. Counted for `init` and `create` together: 2 commands, about 8 values typed or pasted, 20 questions, about 10 minutes of waiting; you add two trips to the browser for the tokens.

Changed on the workstation: `~/.local/share/werkstatt` (new clone), `~/.local/share/devvm` (moved to the commit), links in `~/.local/bin`, `~/.config/werkstatt/` (`bot-token`, `site.env`, `enrol-params`, `machines/`), devvm's record of each machine in its pool, and on GitHub the bot's forks with their settings. Undo: `devvm -n NAME destroy`, remove `~/.config/werkstatt/`, check out the devvm commit you noted, and delete the tokens on GitHub and in the Claude account.

## Steps

- **1** Workstation. If devvm is already installed, note its present commit: `git -C ~/.local/share/devvm rev-parse HEAD`. Then install both as the README's section "Install" says, with the full ids above for `DEVVM-COMMIT` and `WERKSTATT-COMMIT`; where devvm is already a clone, run only its `remote add`, `fetch` and `checkout` lines. Expect: `werkstatt --help` prints one screen and names `werkstatt init`; `werkstatt --version` names the commit as a candidate.
- **2** Workstation. Your own `gh` logged in as you, not the bot: `gh api user --jq .login` prints your login. Without it `init` asks for your username instead and checks it less strongly, and `create` prints a link for you to accept each fork's invitation in your browser.
- **3** Workstation: `werkstatt init`. It first checks what it and `create` need and lists everything missing with the command to install it; install that and run it again. It asks whether the bot has an account; at `[bot-token]` it prints a link for a classic token: open it in the browser profile logged in as the bot, check that only the scope `repo` is ticked, set 30 days, make it, paste it (not shown). `[bot-login]` and `[principal-login]` are confirmed with Enter or `y`. At `[enrol-source]` type `https://github.com/uellue-bot/werkstatt@a0702078ce7ea576c6efeac467c14acce25d3e53` (the default names `stable`, which does not exist yet; `init` refuses it and asks again). Enter keeps the other defaults; `y` at `[init]`. Expect: a refusal if the token has any scope besides `repo` or is a fine-grained one; afterwards `~/.config/werkstatt/bot-token` of mode 600.
- **4** Workstation, the Claude token: logged in to the Claude account the machine is to use, `claude setup-token`; keep the token in a file of mode 600.
- **5** Workstation: `werkstatt create -n try-1 --from https://github.com/<you>/<project> --add-repo https://github.com/<you>/<other>` for real work, at least two repositories, one with a submodule whose project is the other. It asks step by step; read each, Enter keeps a default, `y` goes on, anything else stops it (run it again to go on). devvm shows the machine's size and asks you to confirm it. At `[claude-token]` give the file of step 4. At `[token]` it prints a link for the machine's own GitHub token: as the bot, choose "All repositories" (the form cannot preset it), make it, paste it. Expect: the forks made or found, you invited and the invitation accepted with your own `gh`, the machine made, the enrolment's lines, and at the end `werkstatt-done` with every item passed.
- **6** In the machine (`devvm -n try-1 ssh`), at a terminal: `werkstatt-claude`. Expect the first reply to list the instruction files that are loaded and to mark nothing as unexpected; one part per repository whose `CLAUDE.md` you said yes to. When you leave, it prints `werkstatt-claude --resume ID` to come back to the session.
- **7** In the session: a small change in one repository on a new branch, committed and pushed to `origin`. Expect the branch on the bot's fork; its commit shown as not verified (the machine's key is on no list yet).
- **8** In the machine, in each checkout after `git fetch`, from its default branch: `werkstatt-incoming origin/BRANCH`. Expect the machine's own commits as own, status 0; a branch pushed from elsewhere listed, status 1.
- **9** The submodule: in the outer checkout `git submodule status`. Expect it at the added checkout's commit, with a remote `local` pointing at that checkout; shown as changed only when that commit differs from the one the outer repository records; `git -C <outer> submodule update -- <path>` undoes it.
- **10** Later, more work: `werkstatt add -n try-1 --add-repo https://github.com/<owner>/<third>`. Expect a new link for a token that reaches the new fork too.
- **11** Throwaway VM: `devvm -n try-spare create --from https://github.com/<you>/<project>`, commit in it without pushing, `devvm -n try-spare reset`. Expect the commit listed and a question; `n` keeps the VM. Then `devvm -n try-spare destroy`.

## Yours alone

The bot's two kinds of token and the Claude token (steps 3 to 5), every `y`, and the reading of what each step shows. No token goes into a chat, an issue or a repository.

## What to watch for

- `init` and `create` were run end to end by agents and once by you in a nested VM, with one repository: with two, a question you cannot answer, a default that is wrong, a step that cannot be undone by running the command again, or a token link whose form does not come out filled in (its parameters `scopes` and `description` are not in GitHub's documentation).
- In a checkout in the machine, after a commit, `git log --show-signature -1` should show a good signature of the bot's key (signing is by SSH key; no GnuPG is installed or needed). "cannot run gpg" there is a finding.
- A session with `werkstatt-claude` ran once, with one repository: wrong if the first reply does not show the loaded instruction files, or a repository's part is missing or doubled; the line `werkstatt-claude --resume ID` printed at the end is new.
- The submodule step was tested by unit tests and reviews only: wrong if work in the submodule's folder is changed, or the submodule points elsewhere.
- `werkstatt-update` against a real `stable` was never tried.
- `werkstatt-incoming` is a safeguard: whoever works in the machine can write refs and make a commit look as if upstream had it (named in the README).
- After `devvm reset` of an agent machine, run `setup-dev` again.

## Handing findings back

One issue per finding on `uellue-bot/werkstatt` or `uellue-bot/devvm`, with the command and its output and no token in it. Remarks on how the work went: "note for the debrief" in the chat.

## Not in this try-out

Claude Code's sandbox for commands in the machine (`uellue-bot/werkstatt#4`), a private upstream (#29), the keyring for the bot's token (#30), the host half (key list, signing by you), the watcher and the merge command.
