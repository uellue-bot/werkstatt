# Design: the seam between devvm and the enrolment

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change. The build rests on endorsed leans of `openspec/stage-3-answers.md` (letter E) where a row cites one.

## Context

- devvm at `2649ab5`: `create` copies the workstation's git name and e-mail (script lines 732 to 737), `cmd_setup_dev` reads them again (1443, 1444) and pipes `DEVVM_CLAUDE_TOKEN_FILE` to `guest/setup-dev.sh` (1445 to 1458), which exports the token from the top of `.bashrc` to every process and installs Claude Code, two plugins, Node.js and OpenSpec at their newest. `destroy` keeps the host key (1165). The hints that name `claude` are lines 822 to 824, 1447, 1448 and 1460. Issue 7 gives "731, 824, 1460" for the hints: 731 is the line that sets the login folder, not a hint.
- For a machine that is not an agent machine, devvm stays as F11, N1 and N2 of `~/devvm/design/requirements.md` and "setup-dev and the Claude Code token" of `~/devvm/design/spec.md` have it. A site marks its VMs as agent machines ("agent machine" as in `GLOSSARY.md`) with `DEVVM_AGENT_MACHINE=1` in `site.env`; the name is a proposal, and it has to become the one piece d2 uses.
- The first try-out has no key list and no host half (pieces 5 and 7 are of the second try-out), and the command sandbox stays out (24 E).
- The specifications of d2 and d3 are written at the same time by another agent. This change reads from them: the lock that keeps a project from overriding a site setting (d2), the list of trusted remotes, devvm's clone of a remote in its pool, the checkout's path in the machine and the remote a machine was created from (d3).

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The tree reaches the machine as `git archive` of the named commit, made on the workstation from devvm's clone and unpacked over SSH; the machine does not fetch it. Reason: the workstation chooses what runs ("what runs or allows comes from Werkstatt upstream", D 27, 31, 34), and devvm already sends its own script that way (`vm_run`). devvm runs nothing of the tree on the workstation. | proposal | yes |
| 2 | A named commit is a full id; a tag follows "once it settles". | 29 R (a sheet's proposal, made consistent by the step back) | yes |
| 3 | The Claude token is named on the command, per run, and a set `DEVVM_CLAUDE_TOKEN_FILE` is refused for agent machines. | 2 E, 31 E for the file; the refusal is a proposal after open item I1-d and the pattern of 4 E ("a flag on the one command, never a variable left exported") | yes |
| 4 | Parameters travel as one file the site names, with lines `name=value`: `bot_name`, `bot_email`, `bot_login`, and `principal_logins` for piece 4. It holds no secret. It is not the site file of the design, which the host half places. | 26 E for "a parameter"; the file is a proposal | yes |
| 5 | The token is stored in a file of mode 600 and given to `claude` by the starter command only, not exported from `.bashrc`. Commands a session runs still inherit it, and root reads the file; this narrows who sees it by default and is no barrier. | proposal; `part-2.md`, section 6 | yes |
| 6 | The signing key is made by the machine half although nothing outside checks it yet: the check of incoming commits needs "own", and the host half later reads this key. | `part-2.md`, sections 3 and 8 [S] | yes |
| 7 | `werkstatt-incoming` is a command the instruction text tells a session to run before it merges, rebases onto, cherry-picks or pulls a branch that is not its own. No git hook. | 30 E | yes |
| 8 | "From upstream" is judged by the machine's remote-tracking refs of the recorded upstream URL; the command does not fetch. "Accepted" is one commit id per entry. | proposal | yes |
| 9 | Placing steps are files in `enrolment/place.d/`, so that pieces 3 and 4 add theirs without a change to the machine half. Three users exist: this change, piece 3, piece 4. | proposal | yes |
| 10 | The installs list is a file of Werkstatt's tree with today's content of `guest/setup-dev.sh` plus `gh`, each plugin with a commit. No base image. | 1 P; D 50: 127; the base image is [W, O] | yes |
| 11 | devvm's requirements and spec (`~/devvm/design/`) are updated in the same commit as its code, by that repository's `CLAUDE.md`. Its Claude Code hooks do not run on the build machine; what they would check is done by hand and said in the hand-over. | devvm's `CLAUDE.md`; the build machine's instructions | no |

## Checked, and not

- Checked in a scratch repository on 2026-12-02 (git 2.47): `git fetch --depth 1 <url> <full id>` from GitHub succeeds, an abbreviated id fails; `git archive <commit> | tar` gives the tree; with `gpg.format ssh` and an allowed-signers file that holds one key, `%G?` is `G` for that key, `U` for another key, `N` unsigned, and `git verify-commit` ends 0, 1, 1; with `commit.gpgSign true` and a missing key file `git commit` fails with status 128.
- Checked in the documentation (code.claude.com/docs/en, fetched 2026-12-02): `claude setup-token` prints a one-year token and "does not save the token anywhere" (`authentication.md`); `CLAUDE_CODE_OAUTH_TOKEN` is read from the environment (same page); `autoUpdatesChannel: "stable"` (`setup.md`, `settings-reference.md`).
- **Not verified:** how the installer puts a first install on the `stable` channel; how a plugin is installed at a commit (`design/plan.md`, section 8, owes both trials to an agent: they are task 2.4). That GitHub shows a commit signed with a key not on the account as unverified (from the sheet). That a dry-run push to the fork fails without write permission (the runbook's run 0 showed the refusal for upstream only). The machine's passwordless `sudo` was read in `cloud-init/user-data.tmpl`, not tried.

## Risks

- A turned agent with root changes `werkstatt-incoming`, the own-key file or the list of accepted commits: accepted, it is a safeguard. What holds is named in the proposal.
- The archive of the tree is written by root in the machine; a later session can still read it. It holds no secret.
- The Claude token file stays on the workstation after the hand-over; `setup-dev` says so and names the file. Removing it is the principal's.

## Questions for the principal

None blocks; the build can start on each lean.

- **d7-a** The tree is sent from the workstation, not fetched by the machine (decision 1). Lean: yes.
- **d7-b** A set `DEVVM_CLAUDE_TOKEN_FILE` is refused for agent machines, so that the one shared token cannot reach them by habit (decision 3). Lean: refuse.
- **d7-c** The machine half makes the signing key now, a try-out before the key list exists; commits of the first try-out then show as unverified on GitHub. Lean: yes, and say so.
- **d7-d** "On my command" for a foreign commit is one `--accept` per commit, with your words as the reason, kept in a file in the machine. Lean: yes, as a start.

## Who builds, who reviews

`design/plan.md`, section 5: `enrolment-machine-half` is code of a piece that guards: Opus 5.5, reviewed on Fable 5.2. `devvm-agent-machine` is code without a guard: Sonnet 5.5; its review on Fable 5.2 since it carries the token (a proposal). Two agents, two worktrees, both held to `enrolment-interface`; the devvm pull request cites this change by its path and Werkstatt's commit.
