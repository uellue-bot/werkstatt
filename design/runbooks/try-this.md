# Try this: the first try-out of Werkstatt

Drafted by an agent; not yet read by a person.

## Before you start

Everything lies on the bot's forks, branch `build` of `uellue-bot/werkstatt` and `uellue-bot/devvm`. Agents reviewed it; no person did. Neither upstream has a `stable`, so you run a candidate. The plan prefers a VM for that; whether to use one is your call.

Tips of `build` on 2026-12-03 (`git ls-remote` of both forks):

- Werkstatt `67812930530c212ac7ee943d712661126c72349f` (the commit the test of the whole and the walk ran with on 2026-12-04; later commits on `build` change only the record)
- devvm `1cf868edf73550ed8f03c5bff2715d72077b5078`

Changed on the workstation: `~/.local/share/werkstatt` (new clone), `~/.local/share/devvm` (moved to the commit), the links in `~/.local/bin`, `~/.config/devvm/site.env` (four lines added), `~/.config/devvm/enrol-params` and `~/.config/devvm/trusted-definitions` (new), the VMs with their disks in `DEVVM_POOL_DIR`, and your token file. Undo: `devvm -n NAME destroy`, remove those lines and files, check out the devvm commit you noted, and remove the tokens in the Claude account's list and on GitHub.

## Steps

- **1** Workstation. Note devvm's present commit: `git -C ~/.local/share/devvm rev-parse HEAD`. Then, for devvm (and the same with `werkstatt`, `uellue-bot/werkstatt` and its id; if you have no clone yet, clone as the README's "First install" says and leave out its `checkout` of `stable`, which cannot work yet):
  ```
  git -C ~/.local/share/devvm remote add --no-tags candidate https://github.com/uellue-bot/devvm
  git -C ~/.local/share/devvm fetch candidate
  git -C ~/.local/share/devvm checkout --detach 1cf868edf73550ed8f03c5bff2715d72077b5078
  ```
  Link `werkstatt-update` into `~/.local/bin` as that README does. Expect: `werkstatt-update --status` names both clones candidates and says `origin` has no branch `stable`.
- **2** Workstation. In `~/.config/devvm/site.env` put `DEVVM_ENROL_REMOTE=https://github.com/uellue-bot/werkstatt`, `DEVVM_ENROL_COMMIT=` the Werkstatt id above, `DEVVM_ENROL_SCRIPT=enrolment/enrol` and `DEVVM_ENROL_PARAMS=` the absolute path of the parameter file. That file holds `bot_name`, `bot_email`, `bot_login`, `principal_id` (`gh api users/LOGIN --jq .id`) and `principal_login`, one `name=value` per line, no secret.
- **3** Workstation: `devvm -n agent-1 create --agent --from https://github.com/<you>/project`. The bot's fork of that project must exist; the READMEs do not say that the enrolment makes it. Expect about a minute, and for a `.devvm/` folder a question "Trust this definition and run it on this workstation? [y/N]". It shows the remote, owner, commit and files; read them, then answer. A commit without `.devvm/` asks nothing. A private project: the clone fails, and the enrolment later ends with status 3 and prints the order to go on.
- **4** Workstation, logged in to the Claude account the machine is to use (a subscription is needed): `claude setup-token`; keep the token in a file of mode 600. `devvm -n agent-1 setup-dev --claude-token-file FILE`. Expect the enrolment's lines, no question, exit 0; the GitHub token is still missing, so it says what comes next.
- **5** Browser, logged in as the bot: Settings, Developer settings, Fine-grained tokens. Which repositories it reaches and how long it lasts is not settled between the runbook (all of the bot's repositories, no end date) and the plan (one token per machine, the one fork only); the README calls the narrower token the safer one until you decide. Read and write for Contents, Issues, Pull requests and Workflows, read for the others the runbook's step 0 lists, nothing under account permissions.
- **6** In the machine (`devvm -n agent-1 ssh`): `gh auth login --hostname github.com --git-protocol https`, "Paste an authentication token", then `gh auth setup-git`, then `gh api user --jq .login`. Expect the bot's login.
- **7** In the machine: `werkstatt-done`. Expect one line each, all passed, exit 0: the push to upstream refused, the push to the fork allowed. Before step 6 the two pushes show FAILED.
- **8** In the machine: `werkstatt-claude`. Expect the first reply to show `placed /etc/claude-code/CLAUDE.md (Managed, session_start)` and nothing marked `UNEXPECTED`. Type `/status`; the line `Setting sources` should read `Enterprise managed settings (file + drop-ins)`.
- **9** In the session, ask for a small change on a new branch, committed and pushed to `origin`. Expect the branch on `https://github.com/<bot>/<project>`, its commit shown as unverified (known, the key is on no list).
- **10** In the machine, after `git fetch`: `werkstatt-incoming origin/BRANCH`. Expect no foreign commit and exit 0 for the machine's own, and for a branch pushed from elsewhere a list and exit 1. `werkstatt-read OWNER/REPO NUMBER` on a thread you wrote in marks your text `[principal]`.
- **11** Throwaway VM: `devvm -n try-spare create --from https://github.com/<you>/project`; in it (`devvm -n try-spare ssh`) commit without pushing; then `devvm -n try-spare reset`. Expect the commit listed and a question; `n` leaves the VM as it is. `test` asks alike, when the project has a test command. Then `devvm -n try-spare destroy`.

## Yours alone

The Claude token (step 4), the GitHub token (steps 5 and 6), every yes or no to a definition (step 3), and the reading of what `create --from` shows. No token goes into a chat, an issue or a repository.

## What to watch for

- A session with `werkstatt-claude` ran once, on the build machine on 2026-12-04, without a terminal (`werkstatt-claude -p`), and pushed a branch to the fork. A session at a terminal, as step 8 has it, was never run, and nobody saw its first reply. Wrong: no session starts, the first reply does not show the loaded instruction files, or a push fails although `werkstatt-done` passed.
- `werkstatt-incoming origin/BRANCH` compares with what is checked out: while the checkout is on BRANCH itself it reports 0 commits. Switch to `main` first.
- Over `devvm ssh 'werkstatt-claude …'` (a shell that is not a login shell) the command does not find `claude`; at a terminal after `devvm ssh` it does.
- `werkstatt-update` against a real `stable` was never tried. Wrong: a plain update stops without a reason it names.
- The reading helper never met your own texts. Wrong: your text marked `[data]`, or another's `[principal]`.
- GitHub's refusal of a push to upstream: seen for a token that does not cover the repository, not for one that covers it read-only. Wrong: `werkstatt-done` shows FAILED for that push.
- `devvm --help` outside a repository fails with "Not in a git repository, no default VM"; `devvm -n VM --help` works. Known; anything else is a finding.
- `reset` and `test`: loose files outside a repository are lost without a question (documented, your decision); a saved or paused VM and nested repositories were not tried. Wrong: unpushed work gone without being listed.
- After `devvm reset` of an agent machine, run `setup-dev` again.

## Handing findings back

One issue per finding on `uellue-bot/werkstatt` or `uellue-bot/devvm`, with the command and its output, no token in it. Remarks on how the work went: say "note for the debrief" in the chat. Steering stays in the chat.

## Not in this try-out

The host half (key list, signing by you) and the watcher. The merge command. These belong to the second try-out.
