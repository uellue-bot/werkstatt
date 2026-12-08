# Design: the enrolment, machine half

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change. The build rests on endorsed leans of `openspec/stage-3-answers.md` (letter E) where a row cites one.

## Context

The first try-out has no key list and no host half (pieces 5 and 7 are of the second try-out), and the command sandbox stays out (24 E). The machine half is the script of row I1 of `enrolment-interface`; it is called as row I3 says and holds nothing (`part-2.md`, section 8).

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | Placing steps are files in `enrolment/place.d/` of the tree, so that pieces 3 and 4 add theirs without a change here. Three users exist: this change, piece 3, piece 4. | proposal | yes |
| 2 | The Claude token is stored in a file of mode 600 and given to `claude` by the starter command only, not exported from `.bashrc` as devvm does today. Commands a session runs still inherit it and root reads the file: fewer processes see it by default, and it is no barrier. | proposal; `part-2.md`, section 6 | yes |
| 3 | The signing key is made now although nothing outside checks it yet: the check of incoming commits needs "own", and the host half later reads this key. The first try-out's commits show as unverified on GitHub, and the enrolment says so. | the principal, answer 56 P: "yes!"; `part-2.md`, sections 3 and 8 [S] | yes |
| 4 | `werkstatt-incoming` is a command that the instruction text tells a session to run before it merges, rebases onto, cherry-picks or pulls a branch that is not its own. No git hook. | 30 E | yes |
| 5 | "From upstream" is judged by the machine's remote-tracking refs of the recorded upstream URL; the command does not fetch. | proposal | yes |
| 5a | "On my command" is a branch tip that the principal accepts once, in one sentence in the chat; everything reachable from it is accepted, and a commit that comes later is listed again. One `--accept` per commit was put to the principal and not taken: "sounds tedious TBH … No unnecessary noise, please!" The list holds one line per accepted tip (full commit id, time, the principal's sentence) and is kept in the machine. A successor that accepts its predecessor's branch at the enrolment was offered as a further step and not taken. | the principal, answer 57 P ("yes that sounds alright", choice (a)); D 97: 250 | yes |
| 5b | `--accept` takes only a full id of 40 digits. The principal may say a short one; the session takes the full id from the check's last line. A short id that is unique in this repository proves little: another machine with the bot's token can push a commit that starts with the same digits. Any session can run `--accept`; the command checks its arguments, not who spoke. | the review's V16, (a) as decided by the directing session | yes |
| 5c | Without a checkout (a private work repository, which `create` cannot clone before the GitHub token is typed) the machine half does what needs none, names what it skipped, and ends non-zero; `setup-dev` is run again after the clone. The first try-out is not hit: its repositories are public. | proposal, after the review's V12; row I7 allows the second call | yes |
| 6 | The installs list is a file of the tree: what `guest/setup-dev.sh` installs at `2649ab5`, each plugin with a commit, plus `gh` from Debian, which the runbook's steps and `werkstatt-done` need. Nothing else: "no unknown new third party software that we didn't look at yet" (round 74). The principal's answer of 2026-11-20 has devvm install a current `gh` in every VM by default (`design/requirements.md`, section 4); devvm at `2649ab5` installs none (W10-11). Until it does, the list carries it. | 1 P; D 50: 127; D 51: 132; round 74 | yes |
| 7 | The remotes are the runbook's: `origin` the fork, `upstream` the principal's repository; the fork is gh's default repository. | `design/runbooks/agent-account.md`, step 5 | yes |
| 7a | The bot's fork may be upstream. The machine half tells it by the owner of the `--upstream` URL being `bot_login`, records it, and says it; nothing stops. Then `werkstatt-incoming` passes every commit on the fork as from upstream and says so in its first line each time, and `werkstatt-done` cannot show a refused push to upstream: it reports that item as not checked, in words, and does not fail on it. Both commands are weaker in this case, and each says so itself. Outside the machine, the principal named the monitoring scripts and the watching of the bot's activity as further safeguards. | the principal, answer 78 P [D 117: 296]: "Warn, say what is what, but no refusal. Especially for testing this will be legitimate. And no matter who created the repository, I have to think and check that it is safe."; what the two commands print: proposal | yes |
| 8 | Without a Claude token the enrolment completes and says how to hand one over; it never starts a login. | D 106: 265 (a trial); 31 E | yes |

## Checked, and not

- Checked in a scratch repository on 2026-12-02 (git 2.47, OpenSSH): with `gpg.format ssh` and an allowed-signers file that holds one key, `%G?` is `G` for that key, `U` for another key and `N` unsigned, and `git verify-commit` ends 0, 1, 1; with `commit.gpgSign true` and a missing key file `git commit` fails with status 128.
- Checked in the documentation (code.claude.com/docs/en, fetched 2026-12-02): `claude setup-token` prints a one-year token and "does not save the token anywhere", and `CLAUDE_CODE_OAUTH_TOKEN` is read from the environment (`authentication.md`); `autoUpdatesChannel: "stable"` (`setup.md`, `settings-reference.md`).
- **Not verified:** how the installer puts a first install on the `stable` channel, and how a plugin is installed at a commit (both owed as trials by `design/plan.md`, section 8; task 2.3). That GitHub shows a commit signed with a key not on the account as unverified (from the sheet). That a dry-run push to the fork fails without write permission (the runbook's run 0 showed the refusal for upstream only).

## Risks

- A turned agent with root changes the check, the own-key file or the list of accepted tips, or a session does not run the check: it is a safeguard, and the proposal names what holds.
- An accepted tip covers everything below it, read or not. That is the price of the quiet the principal asked for; what was accepted, when and with which words stays in the list.
- A plain `devvm reset` lands at the snapshot "clean", before the enrolment, and a snapshot taken after it brings its credentials back (`wt-10`, step 24; `part-2-check.md`, A14). The reset to the enrolment's snapshot is piece 11; until then the README says that after a reset `setup-dev` runs again.
- The examples E52 to E57 are worded for one command and one token per bot; a walk asks that they be restated, not deleted (W10-26). This change says which it meets; the restating is proposed as an edit to `design/examples.md`, not made here.

## Questions for the principal

None is open. Answered on 2026-12-03 (answer 78): the bot's fork may be upstream, with a warning and no refusal (decision 7a). Answered on 2026-12-02 (`openspec/stage-3-answers.md`, 56 and 57): the signing key is made now (decision 3); a foreign branch is accepted by its tip, once (decision 5a).

## Who builds, who reviews

`design/plan.md`, section 5: code of a piece that guards. Opus 5.5 builds; the review is on Fable 5.2, by an agent that did not write it.
