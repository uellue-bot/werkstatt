# enrolment-machine-half Specification

## Purpose

The script devvm runs in a new agent machine. It sets the bot's git identity, makes a signing key, installs Claude Code with pinned plugins, stores the Claude token, and places `werkstatt-incoming`, which reports commits that are neither the machine's own nor upstream's, and `werkstatt-done`, which says whether the enrolment is complete. It is for the person who enrols an agent account.

Specified in the change 6-enrolment-machine-half, archived 2026-12-07.

## Requirements

### Requirement: The machine half runs the placing steps of its tree

The machine half SHALL run every executable in `enrolment/place.d/` of its tree, in the order of their names, hand each the values of row I3, and end non-zero at the first step that fails, naming it. It SHALL write `/etc/werkstatt/enrolment`, owned by root: the machine's name, the commit, the upstream URL, the checkout's path and the date.

#### Scenario: What the enrolment places, with a slot for piece 4 (assumed)

- **WHEN** the machine half ends with status 0
- **THEN** every step of this table has run, and a piece adds to what is placed by adding a step, not by changing the machine half:

| Step | Specified in |
|---|---|
| identity, remotes, signing key, installs, Claude token, `werkstatt-incoming`, `werkstatt-done` | this change |
| Claude's home: settings, instruction text, starter command | change `3-claudes-home` |
| **slot:** the reading helper and its hook | piece 4's own change |

#### Scenario: A failing step fails the enrolment (I1-a of `design/open-items.md`; W09-13)

- **WHEN** one step ends non-zero
- **THEN** the machine half ends non-zero, names the step, prints what the earlier steps placed, and runs no later step; a run after the fault is mended completes without a second key or token

#### Scenario: A second run (E56)

- **WHEN** the machine half runs a second time on the same machine
- **THEN** the git identity, the signing key, the remotes of the checkout and gh's default repository are as after the first run, and the Claude token is replaced, not added

### Requirement: The bot's identity and a signing key of the machine's own

The machine half SHALL set the git name and e-mail of the machine's user from `bot_name` and `bot_email` of the parameter file (answers 13 R, 26 E), SHALL make one ed25519 key without a passphrase in the machine if none exists, and SHALL set git to sign every commit with it (`part-2.md`, section 3 [S]). It SHALL write the public key to `/etc/werkstatt/own-key` in the form of git's allowed-signers file.

#### Scenario: A commit is signed, and a missing key stops a commit (`part-2.md`, section 3)

- **WHEN** the user commits in the checkout after the enrolment
- **THEN** `git log --format=%G?` shows `G` for it under `/etc/werkstatt/own-key`; with the key file moved away, `git commit` fails

#### Scenario: Parameters missing (assumed)

- **WHEN** `bot_name` or `bot_email` is missing
- **THEN** the step stops, names the parameter, and sets no identity

#### Scenario: A site's values are set per user, not in Werkstatt (answer 26 E; the principal, 2026-12-02: "set per user, not global")

- **WHEN** the machine half runs with a parameter file that holds `bot_name=Egg Bot`, `bot_email=egg@example.org` and `bot_login=egg-bot`
- **THEN** the git identity is `Egg Bot <egg@example.org>` and `origin` is a repository of `egg-bot`; in Werkstatt's templates and documents such values and the principal's account stand as placeholders (`<principal-id>`, `<principal-login>`)

### Requirement: The checkout's remotes are the runbook's

The machine half SHALL leave the checkout with the remote `upstream` at the upstream URL of row I3 and the remote `origin` at the bot's fork, `https://github.com/<bot_login>/<the upstream's repository name>`, and with the fork as gh's default repository (`design/runbooks/agent-account.md`, step 5; the fork's address from `bot_login` is an agent's proposal).

#### Scenario: Remotes after the enrolment (assumed, from the runbook's step 5)

- **WHEN** the machine was created from the principal's repository and the enrolment has run
- **THEN** `git remote -v` in the checkout shows `origin` as the fork and `upstream` as the principal's repository

#### Scenario: No checkout yet (assumed; review finding V12)

- **WHEN** the path given with `--checkout` does not exist, as after `create` could not clone a private work repository without credentials
- **THEN** the steps that need no checkout complete; each step that needs one is skipped and named; the machine half ends with a status that is not 0, and its last lines give the order: type the GitHub token, clone with the command it prints, run `devvm setup-dev` again

#### Scenario: A GitHub address in another form is refused (the review of the build, finding 1)

- **WHEN** the URL given with `--upstream` is on github.com or a host name below it, but not in a canonical form (`https://github.com/OWNER/REPOSITORY`, `git@github.com:OWNER/REPOSITORY` or `ssh://git@github.com/OWNER/REPOSITORY`, each with or without `.git`), such as `https://github.com:443/egg-bot/project`, `https://www.github.com/…`, a trailing dot, `//`, a `.` or `..` segment, upper case in the host, a user part, a trailing slash or a percent sign
- **THEN** the machine half stops at its first step before it places anything, and the message shows the canonical forms; such an address would otherwise hide that upstream is the bot's fork

#### Scenario: Upstream is the bot's fork (answer 78 P: "Warn, say what is what, but no refusal."; D 117: 296)

- **WHEN** the URL given with `--upstream` is a repository of `bot_login`
- **THEN** the machine half goes on: `origin` and `upstream` name that one repository, `/etc/werkstatt/enrolment` records that upstream is the bot's fork, and the last lines say so in plain words, with what follows: the session's rules come from the fork's default branch, and commits on the fork count as from upstream

### Requirement: What a machine gets is Werkstatt's list, pinned

The machine half SHALL install what `enrolment/installs` of its tree lists and nothing else: Claude Code on the `stable` channel, each plugin at the commit the list names, OpenSpec at its latest (D 50: 127, 128; D 51: 132; answer 1 P). The first list holds what `guest/setup-dev.sh` of devvm installs at `2649ab5`.

#### Scenario: A plugin at its pin (D 50: 127)

- **WHEN** the enrolment has run
- **THEN** each installed plugin's checkout is at the commit the list names, and `autoUpdatesChannel` is `stable`

#### Scenario: What is installed is on the PATH of every shell (uellue-bot/devvm#13, its review)

- **WHEN** the enrolment has run, once or more often
- **THEN** the first line of the user's `~/.bashrc` is, once, the line devvm's `guest/setup-dev.sh` writes since devvm's `c951bbe`, `[[ "$PATH" =~ "$HOME/.local/bin:$HOME/bin:" ]] || export PATH="$HOME/.local/bin:$HOME/bin:$PATH"`, with a comment naming Werkstatt's enrolment; in an agent machine `setup-dev` runs Werkstatt's enrolment and not devvm's script, so without it `~/.local/bin` is on the PATH of login shells only, and only when it existed at login

### Requirement: The Claude token arrives as a file from the workstation, and no step asks for a secret

The machine half SHALL read the Claude token only from standard input when `--claude-token-stdin` is given, SHALL store it in a file only the machine's user reads, and SHALL NOT export it from a shell profile. No step SHALL read from a terminal or ask for a password, a passphrase, a token or a login (D 106: 265, a trial; `design/plan.md`, section 7; answer 31 E).

#### Scenario: Without a token the enrolment says how to hand one over (D 106: 265)

- **WHEN** the machine half runs without `--claude-token-stdin`, with a terminal as standard input
- **THEN** it reads nothing from it, starts no login, completes the other steps, and its last lines name `claude setup-token` on the workstation and `devvm setup-dev --claude-token-file FILE`

#### Scenario: The token is read from standard input (E53, for the Claude token)

- **WHEN** the token is given
- **THEN** it appears in no argument and in no output, the file's mode is 600, and the last lines say that the machine's snapshots hold it and that removing it in the Claude account's list of tokens is the remedy

#### Scenario: The one typed secret is named (answer 31 E)

- **WHEN** the enrolment ends
- **THEN** its last lines say that the bot's GitHub token is typed in the machine as step 2 of "Each machine" in Werkstatt's README says (the reasons for its permissions in `design/runbooks/agent-account.md`; the walk of 2026-12-04, issue 21) until the host half exists, that this is the one exception, and that `werkstatt-done` follows

### Requirement: A check of incoming commits, as a command

The enrolment SHALL place `werkstatt-incoming REF` (answer 30 E). In the checkout it SHALL sort every commit of `HEAD..REF` into from upstream, own, accepted or foreign, print each foreign commit with its id, author, committer and signature state, and end with status 1 if there is one, otherwise 0 (D 97: 250, "as a start"; `design/plan.md`, section 7; round 1 in `design/requirements.md`, 3.2.11: "can we trace its origin somehow?"). It changes nothing in the repository.

#### Scenario: The four kinds (D 97: 250; answer 57 P)

- **WHEN** the command sorts a commit
- **THEN** it is "from upstream" if a remote-tracking ref of the remote whose URL is the upstream of `/etc/werkstatt/enrolment` reaches it; else "own" if its signature is good under `/etc/werkstatt/own-key`; else "accepted" if a branch tip listed in `~/.local/state/werkstatt/accepted-tips` reaches it; else "foreign"

#### Scenario: A foreign commit is reported (D 97: 250; the harmless input)

- **WHEN** `REF` holds a commit signed with a key that is not the machine's, or unsigned, that upstream does not hold and no accepted tip reaches
- **THEN** the command prints that commit as foreign, ends with status 1, and its last line is the one command that would accept `REF` at its present commit, with the full commit id, for the session to put to the principal

#### Scenario: Upstream's and the machine's own commits pass (D 97: 250)

- **WHEN** every commit of `HEAD..REF` is reachable from upstream or signed with the machine's key
- **THEN** the command ends with status 0 and says how many commits of each kind it saw

#### Scenario: The checkout already holds REF (the walk of 2026-12-04, issue 21)

- **WHEN** `HEAD` already reaches the tip of `REF`, as when the checkout is on the branch a session worked on
- **THEN** the sorting is as always (`HEAD..REF`, so no commit), the command ends with status 0, and its first lines say in plain words that the checkout already holds that branch, so nothing is compared, and to check out the branch one would merge into, such as the default branch, and run it again

#### Scenario: The principal accepts a branch tip once (D 97: 250, "or on my command e.g. via chat"; answer 57 P: "No unnecessary noise, please!")

- **WHEN** the check's last line named the tip of `origin/build` with its full id, the principal says in the chat "take `origin/build` up to commit abc123", and the session runs `werkstatt-incoming --accept FULL-ID --because TEXT` with the 40 digits from the check and the principal's sentence as the text
- **THEN** the full commit id, the time and the text are appended to the list as one line, the command prints that line, and a later check counts everything reachable from that commit as accepted

#### Scenario: An abbreviated id is refused (review finding V16)

- **WHEN** `--accept` is given an id of fewer than 40 hexadecimal digits, unique in the repository or not
- **THEN** the command writes nothing and says that the full id is needed and where the check printed it; another machine with the bot's token could push a commit whose id starts with the same digits

#### Scenario: A commit that came after the accepted tip is listed again (answer 57 P)

- **WHEN** the accepted branch has gained a foreign commit since the tip was accepted
- **THEN** the check lists that commit, and only it, as foreign and ends with status 1

#### Scenario: A machine merges the fork's integration branch (answer 57 P; D 115: 294)

- **WHEN** the principal accepted the integration branch at a tip and the session checks that branch at that tip before merging it
- **THEN** the check ends with status 0 without a question to the principal, however many foreign commits the tip reaches

#### Scenario: A successor continues its predecessor's branch (answer 57 P)

- **WHEN** a new machine is enrolled to continue the branch of an earlier machine
- **THEN** the enrolment accepts nothing by itself; the predecessor's commits are foreign until the principal accepts the branch's tip, once

#### Scenario: A bad accept writes nothing (assumed)

- **WHEN** `--accept` is given a commit the repository does not hold, or no text
- **THEN** the command writes nothing and says why; that the text is the principal's sentence is the session's word, which the command cannot check

#### Scenario: The check when upstream is the bot's fork (answer 78 P; D 117: 296)

- **WHEN** the enrolment recorded that upstream is the bot's fork and `werkstatt-incoming REF` runs
- **THEN** it sorts as always, and its first line says that upstream is the bot's fork, that every commit on a branch of that fork counts as from upstream, and that a status of 0 therefore says nothing about who wrote them; the status is as for any other upstream

#### Scenario: No upstream to compare with (assumed)

- **WHEN** the checkout has no remote with the recorded upstream URL
- **THEN** the command ends non-zero and says so, and passes nothing as "from upstream"

#### Scenario: History rewritten by a local write (the review of the build, finding 2)

- **WHEN** the checkout holds a ref under `refs/replace/` that puts an own commit in place of a foreign one, or a file `info/grafts` or `shallow` in its git folder
- **THEN** the replace ref is not followed and the foreign commit is reported; with grafts or a shallow file the command ends with status 2 and says which file to remove or to unshallow, and sorts nothing

### Requirement: One check says whether the enrolment is done

The enrolment SHALL place `werkstatt-done`. It SHALL report one line per item, each as passed or failed: the enrolment record; the bot's identity; a signed test commit that verifies; a Claude token file; each placed command; a push to upstream refused and a push to the fork allowed, both as dry runs. It SHALL end non-zero if any item failed (E55; I1-a).

#### Scenario: The reach of the token (E55)

- **WHEN** `werkstatt-done` runs after the GitHub token was typed
- **THEN** it reports the refused dry-run push to upstream and the accepted dry-run push to the fork; an accepted push to upstream or a refused push to the fork fails the check
- **AND** a refusal counts when GitHub answers "remote: Permission to OWNER/REPO denied to LOGIN." for the upstream, or "remote: Write access to repository not granted." together with git's "fatal: unable to access 'URL': The requested URL returned error: 403" for the upstream's address (a token that covers the repository read-only; the principal, 2026-12-04: "We should not signal failed if the system behaved as intended regarding outcome (no write access)."); the item says in words which of the two it saw and shows GitHub's `remote:` line that made it count, as printable ASCII (the walk of 2026-12-04, issue 21); a bare 403, or that line for another address, does not count

#### Scenario: The reach of the token when upstream is the bot's fork (answer 78 P; the outcome is an agent's proposal)

- **WHEN** the enrolment recorded that upstream is the bot's fork and `werkstatt-done` runs after the GitHub token was typed
- **THEN** the item "a push to upstream refused" is reported as not checked, with the sentence that upstream is the bot's fork and that this machine therefore cannot show that its token is kept out of the principal's repository; the push to the fork must be allowed, and the not-checked item alone does not make the check end non-zero

#### Scenario: Before the GitHub token (assumed)

- **WHEN** `werkstatt-done` runs before the token was typed
- **THEN** the two push items fail with "no GitHub token yet", and the check ends non-zero

### Requirement: The limits are said

The machine half and `werkstatt-done` SHALL print, in their last lines and in plain sentences, what this enrolment does not prove while the key list and the host half do not exist (pieces 5 and 7).

#### Scenario: The limits are printed (assumed)

- **WHEN** `werkstatt-done` ends, passed or failed
- **THEN** its output says: the key is in no key list and not on the bot's account, so nobody outside the machine can tell which machine signed, and GitHub shows its commits as unverified; nothing was observed from the workstation, so every line is the machine's own word; the GitHub token's scope and end date were set by hand and are checked only by the two pushes; `werkstatt-incoming` is a safeguard that root in the machine can change, and it knows a foreign commit only as "not mine, not upstream", not whose it is
