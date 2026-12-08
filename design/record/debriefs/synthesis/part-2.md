# Part 2: Identity and credentials (sheet, private)

> **Record, not the current design (note of 2026-12-02).** This sheet is kept as it was written, to show how the part was worked out. The design as it stands is `stepback/whole.md`; `stepback/changes-to-sheets.md` lists what no longer holds here.

Second version, 2026-12-01, by the agent, in a session started from `RESUME.md`. The first version, with the principal's answers of round 37, was checked the same day by an agent that did not write it (`part-2-check.md`); this version takes that check in (section 13 says what). Sources: `01-index.md` (Part 2 and the items listed under other parts), `../fmea-collection.md` (rounds 1, 7, 8, 10, 13 to 16, 22 to 37), `../fmea-indep-B3-github-signing.md` (T1 to T6, S1 to S13, S21 to S31, "From memory"), `../amp-study.md` (part for people), `design/runbooks/agent-account.md`, devvm's README at `2649ab5`, devvm working-tracker issue 7. A proposal: only what is marked "decided" is agreed. Not reviewed by a person; the second version was not checked again. "Tried" means throwaway keys in a scratch directory today (git 2.47.3, OpenSSH 10.0), by the writing session unless the check is named. "(memory)" is not checked.

## For people: the proposal in short

**What the part answers:** who is who, what each holds, for how long, and how it is proven who did something.

- **Each VM gets three things of its own, made at enrolment from the workstation:** a GitHub token of the bot for the forks that VM works on, with an end date; an SSH key that signs its commits and comments, ending on the same date; a Claude token. Nothing a VM holds works on another fork or reaches the account itself. Proposed, not yet agreed: when they end, the VM is re-created.
- **It costs more than today, and the sheet's first version understated that.** Today one GitHub token serves all VMs and devvm places the Claude token with no step. Proposed: per VM and per period, one round on a GitHub page (tick the fork, generate, paste) and one browser login for Claude, a rebuild, and old tokens deleted by hand. The 30-day trial is there to show whether that is bearable.
- **The proof is a list of keys that only your workstation writes,** signed by you. A watcher there checks every new commit and every branch movement on the bot's forks against it. GitHub's "Verified" badge is a convenience, not the proof.
- **Not stopped, only seen: one VM writing another VM's branch on the same fork** (your answer to 102).
- **The local signed merge needs three guards the first version lacked:** it merges the exact commit you reviewed and stops if the branch moved; it refuses commits that carry any name but the bot's; and it does not unpack the bot's files on the workstation. Otherwise your signature lands on things you did not check (section 4).
- **Reported first, because it holds today: on the bot's forks every VM can edit your comments.** Tried on 2026-12-01 with your go, on a test comment of yours: this VM's token changed its text; the comment still stands under your name, and only the "edited" mark and its history show that the bot did it. Signing the bot's comments does not cover that. Where instructions count is Part 3's; this part gives the watcher a flag for it (section 4a).

**Decided by you before this sheet:** a token by default, a full login only when warranted, then logged out, and flagged (round 15); never an e-mail connector (15); core access stays off agent machines (15); credentials in no repository (architecture); the bot token without account permissions and narrowed (runbook, 2026-11-30); the identity pieces built here, tried, then reviewed with a second provider (26). Wanted, in your words "we should definitely look into": signed commits and messages, and a finer identity than the shared account, verified per VM (15).

**Decided by you on this sheet (round 37):** **99** a token per VM with selected repositories and an end date you set, 30 days to try; **100** a token on the workstation that may only add signing keys; **101** a local merge, prepared and signed, to try, the rebase button as the fallback; **102** detection only, a push gate perhaps later as a job of the officer; **103** (the Workflows right) deferred.

**Decided by you after the check (round 39):** **105** the local merge is tried as a fast-forward ("I like fast forward"): the VM's own signed commits go onto `main` unchanged, GitHub shows the pull request as "Merged", and you sign nothing; **106** the test of the comment finding, done; **107** the enrolment script on your workstation adds each VM's line to the key list itself and signs the change with your key ("whatever is smoother").

**Needed from you:** nothing on this part. The comment finding goes to Part 3 as its first question.

## For agents

### 1. Who is who

| Identity | Who answers for it | Lives where | Holds or proves | Today |
|---|---|---|---|---|
| The principal's GitHub account (`uellue`) | the principal | browser on L0, password manager, authenticator | merges upstream; owns `uellue/werkstatt` and the officer's record | merges by the button; an SSH key for authentication on GitHub, no signing (round 22) |
| The principal's mailbox | the principal | L0 | the way back into every account, the bot's included (its address is an alias into it, round 24) | — |
| The machine account (`uellue-bot`) | the principal (terms T6: one free machine account per person, the person answers for it) | its password and second factor with the principal only | owns the five forks and `portfolio`, and with them the working trackers | one token for all VMs |
| A VM (`<name>` in devvm) | the principal | L1 | its GitHub token, its signing key, its Claude token | the shared GitHub token pasted in each VM (runbook step 4); devvm can place one Claude token of the principal's account in every VM (README); the principal's git name and e-mail copied in (issue 7) |
| A session in a VM | the principal | L2/L3 of that VM | nothing of its own: all sessions of a machine have the same rights (Part 1) | — |
| The officer and the Polier (scripts) | the principal | L0, code at a commit the principal merged (section 8) | the key list, the record, the key-adding token; reads facts in fixed form from VMs, no free text (round 13) | not built |
| A reader VM (inspector, pointer, outside debrief) | the principal | its own VM | a token for its flag channel only, or none (round 14) | not built |

A signature proves which VM signed, not that the VM is sound (round 1). Root in a VM reads every file there (F18), so "per VM" bounds what one turned VM can do; it does not protect the VM's own credentials from itself.

### 2. The GitHub token per VM

Proposal: one fine-grained token of the bot per VM, made at enrolment; nothing else in the VM can write to GitHub. Decided in round 37 (99): selected repositories, an end date set by the principal, 30 days as a trial.

- **How it is made (T1).** The host half of the enrolment opens `https://github.com/settings/personal-access-tokens/new` with `target_name=uellue-bot`, `name=<vm>`, `description=werkstatt <date>`, `expires_in=<days>` and the permissions prefilled. With `target_name` set, a browser logged in as the principal shows "Cannot find the specified resource owner" instead of offering the principal's own repositories (GitHub's page on managing tokens, by the check, D1). Repositories cannot be prefilled: the principal ticks this VM's fork ("Only select repositories", T3) and generates. The script reads the token from a prompt that does not echo (the runbook's VM steps ran in a recorded terminal) and sends it into the VM over SSH's standard input.
- **Checked before it goes in** (as runbook step 6 does for upstream): `GET /user` is the bot; a dry-run push to another fork of the bot is refused; `GET /user/ssh_signing_keys` is refused, so the token has no account rights (T3: with "SSH signing keys" or "Git SSH keys" at write a token adds keys to the account itself). A token that fails is not placed. This catches "All repositories", which is one click where selecting is several (check, C2). Later widening needs the bot's browser login, which no VM has.
- **What it may do.** Contents, Issues and Pull requests read and write; Metadata read; the read rights of today's token (runbook). Workflows write stays for now (103 deferred): it lets a VM push a workflow that runs on GitHub's machines (F4; rows 4 and 30), and it is what `gh repo sync` needs when upstream changes a workflow.
- **Selected repositories** separate VMs that work on different forks. VMs on the same fork stay equal (section 5). A repository per VM instead of a shared fork would separate them too, but a pull request to upstream needs a fork of it, and an account has one fork per upstream (memory); not pursued.
- **The portfolio (open, for Part 3).** Every VM reads it; it is private and the bot's. A token has one set of permissions for all its repositories (memory), so ticking it gives every VM write there, which is today's state (F6). A second, read-only token per VM would be a third browser round. Part 3 decides what a VM needs from the portfolio at all.
- **Warning before the end** (round 1, item 64). From L0: the record holds each token's end date and the officer warns seven days before (a turned VM stays silent). GitHub also mails the account before a token ends (memory; the mailbox is the principal's, round 24). From the VM: the header `GitHub-Authentication-Token-Expiration` (T2: a changelog of 2021; not confirmed for fine-grained tokens; one `gh api -i user` with a dated token settles it).
- **When the date is missed with work unpushed** (check, C1: otherwise a new token in the old VM is the only way to save the work, and the unsafe way is the smooth one). A named exit: one officer command fetches the VM's branches over SSH into the bare repository on L0 that the watcher uses (section 4), and pushes them to the fork under `rescued/<vm>/…` with a short-lived token of the bot made for that. The VM is then re-created. The key's end date (section 3) makes commits from a hand-renewed VM fail the check, so that path is at least seen.
- **Re-enrolment of an old name.** The script refuses a VM name it has enrolled unless devvm's own state on L0 says the VM was created after the last enrolment (the creation time of its disk or domain; to look up in devvm). Not the SSH host key: devvm keeps it when a VM is destroyed (README at `2649ab5`, line 259; issue 7 asks to change that), and the old VM's root holds it anyway.
- **Limits.** 50 fine-grained tokens per account (T3). Five VMs rotated monthly make 60 tokens a year, so expired ones are deleted, by hand in the browser: no way to delete them by API was found. Whether expired tokens count towards the 50 is not known.
- **The route not taken now: a GitHub App** (T4, round 7). One-hour tokens, narrowed per request, minted with the app's key on L0 and pushed into each VM. Better: no long-lived token in any VM, every issue logged on L0. Costs: an app and its key; the host must be on for VMs to keep working (F42); activity is attributed to the app, not to `uellue-bot`. Revisit if the monthly round proves to be churn.

### 3. The signing key per VM

- **Made in the VM, at enrolment:** `ssh-keygen -t ed25519`, no passphrase, git set to sign every commit (`gpg.format ssh`, `user.signingKey`, `commit.gpgSign true`; S1). One key per VM, never shared or moved (AMP:R21, AMP:X6). With a missing key git refuses the commit (check, B7).
- **Proof of possession (AMP:L10, AMP:R20).** The host reads the public key over the verified SSH connection, sends a fresh challenge, the VM signs it with `ssh-keygen -Y sign -n werkstatt-enrol` (S2), the host verifies and accepts once. What the host observes counts, never what the VM says about itself.
- **The key list.** An allowed-signers file, one line per VM. The format, tried (the first version's line was rejected by git, check B1): options separated by commas, values quoted:
  `skills-3@werkstatt namespaces="git,werkstatt-comment",valid-after="20261201",valid-before="20261231" ssh-ed25519 AAAA…`
  A malformed line is skipped and the others still work, so one VM's commits would fail quietly; the script that writes a line verifies a test signature against the file before it commits.
- **Who writes it (decided, 107: "whatever is smoother").** The first version said "only the principal merges there" and also "automatic"; both cannot hold (check, E2). So: the host half of the enrolment, run by the principal on L0, writes the line and commits it signed with the principal's key. It takes from the VM exactly one `ssh-ed25519` key of the right length and re-emits it; the name and the dates come from the host. A key never vouches for its successor (AMP:L6).
- **Where it lives (section 8):** in the officer's record, a private repository of the principal that only L0 writes.
- **The end date** is the token's (`valid-before`; AMP:L7). Dates in the file catch the honest case: a VM kept alive by hand produces commits that stock `git verify-commit` rejects. They do not catch a thief: git judges the dates by the commit's own time, which the signer sets. Tried: with `valid-before` in June, a commit made today is rejected and the same commit dated in March by its signer is accepted. So the watcher judges by a time from outside: when it first saw the commit, or GitHub's push time (S8) or `verified_at` (S5).
- **On the bot's GitHub account, for the badge (decided, 100):** a token of the bot held on L0 only, with nothing but the account permission "SSH signing keys" at write, used by the enrolment with the VM's name as the key's title. A thief of it can add a key that gets the badge, and delete keys (T3). The watcher does not go by the badge. The token gets an end date, the officer warns before it, and its use shows in the bot's security log (S9). If it lapses unnoticed, new VMs' commits show "Unverified" on GitHub (S4) while the watcher still passes them.
- **Drift:** the watcher compares the bot's keys on GitHub (`GET /users/uellue-bot/ssh_signing_keys`, public) with the list and flags any key on one side only (check, D4).
- **Retiring a key early:** the line's `valid-before` set to now, the key removed from the account. GitHub keeps earlier commits "Verified" (S5).
- **No CA to start with** (COL:69): no page says GitHub verifies certificate-signed commits (S10: not stated either way), and the file does what is needed.

### 4. Proof of origin: the watcher and the merge

**The watcher** (round 1, items 59 to 61; round 13: a script, no model), on L0.

- **How it reads.** Commits by `git fetch` into one bare repository per fork on L0, never checked out; this is a named exception to Part 1's "no VM branches on the workstation" (D3), as data only (check, E1). Comments and branch movements through the API with a token of the principal's account, which reads public repositories (T3): the bot's API quota is shared by every VM's token (5,000 requests an hour per account, GitHub's page on rate limits, by the check), so a VM could starve a watcher that used a bot token. "Could not read" is itself a flag.
- **Its rules for commits,** for every commit not reachable from upstream:
  - signed by a key in the list, valid at the time first seen, and that key is the one of the VM the branch belongs to (`<vm>/…`);
  - committer is the bot's identity; any other author is flagged. Git does not compare the key's name with the names in the commit: tried, a commit with the principal as author and committer, signed by a VM key, shows a good signature for that VM (check, A3). The first version's rule "author differs from committer" missed it;
  - commits GitHub signed itself (a suggestion applied in a review, "Update branch") are listed apart as "made on the web": expected, and worth a glance (check, A8).
- **Its rules for branches** (signatures do not bind a commit to a branch or to its position; check, A4, A5): from the activity endpoint (S8), every force push, deletion and non-fast-forward update is a flag; any commit on the fork's `main` that is not in upstream is a flag; a branch outside `<vm>/…` is a flag. A ruleset on the fork's `main` would be a barrier if it holds against the owner's token (the runbook's open trial).
- **What it does not see:** what happens between a push and its next round, above all a pushed workflow that runs at once while Workflows write stays (103); refs outside branches, if GitHub accepts them (memory).
- **Its record** (verdict, commit, branch, time first seen) is pushed to the officer's record after each round, so that it outlives L0 (COL:r13-checker; check, D3). Flags go where VMs cannot write (round 14; Part 5).

**The merge** (decided, 101: a local merge, prepared and signed, to try; the button stays as the fallback). The web's "Rebase and merge" adds the commits "without commit signature verification", with new ids (S6), so a VM's signature never reaches upstream that way.

- **The command** (officer, L0) takes the pull request and the commit id the principal reviewed; lean: it reads the id from the principal's own approving review on GitHub (memory: a review records the commit it was given on, and the bot cannot write a review as the principal). It then:
  - stops if the branch's head is not that commit (check, A1: the watcher's verdict is about signatures, which the VM controls, so "a good verdict" alone would merge whatever was pushed after the review);
  - stops unless the watcher's verdict for every commit is good, and unless author and committer of every commit are the bot's. Tried by the check (A2): a VM-signed commit that names the principal as author came out of a signed rebase as author, committer and signer the principal;
  - prints repository, title and the list of commits, and asks once;
  - works in the bare repository without unpacking files. A rebase in a working tree runs programs: tried by the check (A13), a filter named in the user's own git settings (git-lfs installs one) was started when the incoming branch asked for it, hooks off or not. So the command requires that the branch sits on top of upstream's `main` (keeping it there is the agent's job) and runs with the user's git settings switched off;
  - writes the pull request, the commit ids before and after, and the verdict to the officer's record.
- **Two ways from there (decided, 105: the fast-forward is tried first):**
  - **Fast-forward (chosen):** `main` moves to the reviewed commit. The VM's commits arrive unchanged, with their signatures, so upstream itself shows which VM wrote what; GitHub marks the pull request "Merged" ("A pull request can be marked as merged if its head branch commits become reachable from the base branch outside that pull request", GitHub's page on pull request merges, read today). The principal signs nothing; their act is the push.
  - **Re-signed (not chosen for now):** each commit is made anew with the same content and author, the principal as committer and signer (tried by the check in a bare repository with `git commit-tree -S`; tried here as a rebase: signed only when signing is switched on by the command). New ids, so GitHub shows the pull request "Closed", not "Merged", and it is closed by hand; the VM's signature stays on the fork and in the record only. What the principal's signature then says: "I merged this", as the button says today.
- **The button** stays and nothing ties it to the watcher's verdict; what the principal sees there is the badge, which follows GitHub's key list (check, C4). Lean: the watcher writes its verdict for a pull request's head where the principal looks before merging (Part 5 says where).
- **Vigilant mode on the principal's account** (S4, S24): the detector for commits that name the principal (F49). It needs the principal's own commits signed on every machine they commit from. With the button, commits merged by rebase would show "Unverified" if the merger becomes the committer (B3:mem-2, memory), so it fits once the local merge is the habit. F49 shrinks anyway once devvm copies no git identity into agent machines (issue 7) and the two refusals above hold.
- **Trailers** (S21, S27, S28; Q:57): `Co-Authored-By` names tool and model; no `Signed-off-by` by an agent; no session link in public commits. Which VM made a commit is in the signature.

### 4a. Signed comments and descriptions (the principal's question in round 37)

Yes for the bot's own text, with the VM's key; GitHub has no signing for comments (round 1, item 70). What a signature covers and how it is checked is this part; what a signed text may cause is Part 3.

- **What is signed** (AMP:L2): a header and the text: the VM's name, the place (repository and issue or pull request number), the time, a nonce, what it answers, then the body.
- **How:** `ssh-keygen -Y sign -n werkstatt-comment` (S2). Tried: the signed text verifies against the list; one changed character fails; the same signature checked in the namespace `git` fails; the signature is 314 characters. Line endings matter: text with CRLF fails (check, B7), so the helper signs a normalised form and the watcher normalises the same way.
- **Where it sits:** at the foot, in a block people can see and fold, not hidden: text a browser hides is a risk of its own (rows 34, U6).
- **Who signs:** a helper from Werkstatt used in place of `gh issue comment`, also for issue and pull request descriptions, review comments and review bodies; it refuses to post when signing fails (AMP:X8) and signs again when it edits.
- **Who checks:** the watcher, on the raw text from the API, against the list at the time GitHub says the comment was created. It flags a comment of the bot account that is unsigned, fails, names a VM other than the key's, sits in another place or time than it says (beyond a few minutes), repeats a nonce already seen, or was edited by anyone but through the helper.
- **What it gives:** which VM wrote a text of the bot, unchanged and unmoved. **What it does not give:** authority. A turned VM signs validly.
- **The principal's comments (reported first).** The first version said "GitHub's login is their proof". On the bot's forks that does not hold: "Anyone with write access to a repository can delete comments on issues, discussions, pull requests, and commits" (GitHub's page on managing disruptive comments, read today), and by the check's reading of the same page anyone with write access can edit them. The bot owns the working trackers, so a turned VM can rewrite an instruction of the principal's, which still stands under the principal's name.
  - **Tried on 2026-12-01 (item 106, with the principal's go, on the comment they named for it, `uellue-bot/werkstatt` issue 5):** `PATCH …/issues/comments/<id>` with this VM's token (Issues read and write, no account rights) changed the text of a comment by `uellue`. Afterwards the REST answer still names `uellue` as `user`, with a new `updated_at` and no field for an editor. GraphQL names it: `editor: uellue-bot`, `lastEditedAt`, and the edit history (`userContentEdits`) lists each edit with its editor; `viewerCanDelete` was true for the bot (deleting not tried). The text was restored; the history keeps both edits.
  - What this part adds: the watcher reads `editor` and the edit history through GraphQL and flags every comment, issue text and pull request text whose last editor is not its author (the principal, round 40: "We definitely want to flag if a comment is edited by someone else than the author, right?"); a deletion shows only as a comment that is gone, so the watcher keeps the ids it has seen.
  - **How far GitHub's edit record can be relied on** (GitHub's page "Tracking changes in a comment", read 2026-12-01): who edited and when stays; the content of a revision does not have to. "Comment authors and anyone with write access to a repository can delete sensitive information from a comment's edit history"; then "the person who made the edit and when they made the edit is still visible in the comment history but the content of the edit is no longer available." And: "GitHub retains a maximum of 100 edits per content item … the original content and the most recent 99 edits are always preserved." So the bot cannot make its edit vanish, but with write access it can remove what a revision said, the principal's own wording in between included; whether a token can do that or only the web page is not known (memory: the page only). The watcher therefore keeps its own copy of each text of the principal as first seen, in the officer's record, and does not lean on GitHub's history for the content.
  - What neither covers: an agent that reads and acts on an edited comment before the watcher's next round. A reading helper in the VM that asks for `editor` and shows a foreign edit as such is a safeguard for that; Part 3. What Part 3 has to decide: whether instructions count from a tracker the bot owns at all, or only from the chat and from repositories the bot cannot write.
- **Not covered:** titles, labels, assignments, reactions, closing and reopening have no place for a signature.
- **Strongest argument against signing comments:** a block on every comment, and a flag that a forgotten helper trips more often than an attacker, for detection only. So it starts with the watcher reporting, and nothing depending on it.

### 5. One VM against another (F3, COL:r32-no-cascade-gap)

| Way | Stopped by | With this part |
|---|---|---|
| Push to another fork | selected repositories per token, checked at enrolment | barrier, on GitHub's side |
| Push to another VM's branch on the same fork, or reset it to an older commit of that VM | nothing on GitHub's personal plan: rulesets do not tell tokens of one account apart; "Committer must match pusher" is an Enterprise preview (S7, S22) | **detected only**: a foreign or missing signature, a force push, a non-fast-forward update |
| Push to the fork's `main`, from which VMs branch | nothing today | detected; a ruleset to try |
| Read and reuse another VM's credentials | separate VMs, nothing shared (Part 1) | barrier, as long as nothing is shared |
| Comments, labels, issues on the shared tracker; edits of others' comments | nothing per VM | signed comments and the editor flag (4a); Part 3 |
| The portfolio's text | nothing per VM | Part 3 |
| A rebuilt VM fetches the turned VM's branch | the watcher's verdict before work continues | detected, if the rebuilt VM's start asks for it (Part 4) |

Decided in round 37 (102): detection only; "push gate would add too much noise. Later maybe a job for authorized officer?" The gate (the VM holds no write token; a script on L0 checks and forwards each push; B:C3) is noted as a possible later job of the officer and not designed here.

### 6. The Claude credential per VM

- **Decided:** a token by default; a full login only when warranted, then logged out; full-login sessions flagged (round 15).
- **Today:** devvm places one token of the principal's account, made with `claude setup-token`, in every VM that asks, readable by every process of the VM user, exported from `~/.bashrc`, kept in snapshots, "valid for a long time" (README at `2649ab5`). No step per VM.
- **Proposal:** one `claude setup-token` per VM, run on L0 at enrolment (a browser login per VM), sent in over SSH as today; at rotation the old one is removed in the browser.
- **Checked with `claude-code-guide` on 2026-12-01** (Claude Code's documentation through a converting fetch; the support articles through an extraction step that quotes sentences, not checked against the pages; `claude setup-token --help` and `claude auth --help` run here):
  - Lifetime: one year, not selectable ("generate a one-year OAuth token with `claude setup-token`", code.claude.com/docs/en/authentication.md; the help shows no option). So the Claude token outlives a 30-day VM by eleven months unless it is removed.
  - Revoking one alone: in the browser, not by a command. "manage your authorization tokens in Settings > Claude Code"; "To remove a token and log out of Claude Code, click the trash can icon" (support.claude.com/en/articles/10310342). So there is a list, and a per-token removal, by hand.
  - Whether each run makes a credential of its own: not stated in the documentation; the support page speaks of "tokens created with `setup-token`" with one icon per token. Observed by the principal (round 38, 2026-12-01): "the token shows up as its own session and can be revoked". Read as: each token is an entry of its own in the account's list and is removed alone.
  - What it allows: "It can't establish Remote Control sessions or fetch claude.ai connectors. MCP servers you configure locally still work" (authentication.md). This is the documented form of "a token reaches less than a full login" (round 15) and closes F19 for token-only VMs on the tool's side.
  - "Log out of all active sessions" covers "Claude Code, including tokens created with `setup-token`" (the same support page), which agrees with the test of 2026-11-30 (FT6); a search result names a report to the contrary, not opened.
  - A Team owner's view of members' tokens: not documented. Adjacent: `setup-token` enforces only `forceLoginMethod`, "so they can mint a token in a different organization" (authentication.md).
- **What follows:** a token per VM is worth its browser login only if the old one is removed at each rotation (a row in section 10), since nothing ends it for a year; with removal, one stolen token dies with its VM and the others go on, which one shared token cannot give (check, A14).
- **Known by test** (FT4 to FT7, 2026-11-27): a copied full login works from elsewhere; logout in the VM revoked the copy; "log out everywhere" removed every login and token, which makes it the emergency switch at the price of a new token everywhere.
- **Snapshots:** a snapshot taken after enrolment (the runbook's `bot-ready`) brings old credentials back at `devvm reset`. With rotation as re-creation, snapshots end with the VM; within a period they hold the same credentials as the VM.
- **Kept from commands:** the token file and `CLAUDE_CODE_OAUTH_TOKEN` named in the sandbox's deny list, which has no built-in one (B:C4; Part 1, section 4). With root the agent reads it (F18).
- **What a stolen one is worth:** model requests on the principal's plan, against the weekly limit (row 41; round 25).
- **Connectors:** `disableClaudeAiConnectors` in Claude's home (Part 1); never the e-mail connector (F19, round 15).
- **Old logins** (F20): the record lists each VM's Claude credential with its date; a Polier check flags a VM that holds a full login.

### 7. The principal's own keys and the inventory

- **Inventory first** (COL:r22-key-inventory; REQ:credential-inventory; B2:K7): the keys on `uellue` and on `uellue-bot`, deploy keys, tokens of both accounts, and which machine holds which private key; unknown ones removed. Kept in the password manager, not in a repository (ARC:cred-no-repo).
- **A signing key for the principal:** needed for the key list (107) and for the re-signed merge; the existing key uploaded a second time as a signing key (S3), git set to sign on the principal's machines. Hardware keys: documented by GitHub for authentication, not for signing (S11).
- **Accounts behind the accounts** (B2:K1 to K6; round 24): second factor on both accounts, recovery codes in the password manager. To check (COL:r24-mail-check): GitHub's security notices for the bot still reach the inbox.
- **Never on an agent machine:** the principal's SSH keys, mail, password manager, authenticator (round 15); no `ssh -A` (Part 1, D4).

### 8. Where the pieces live, and what the officer holds

The first version named three places for the enrolment (check, E3). Proposed split:

| Piece | Runs | Code lives in | Holds |
|---|---|---|---|
| Enrolment, machine half: Claude's home, git identity and signing, the comment helper | in the VM, called by `devvm setup-dev` (issue 7) | Werkstatt, at a tag | nothing |
| Enrolment, host half: token page and checks, challenge, key list line, key upload, record | L0, by the principal | Werkstatt, at a commit the principal merged, pulled by L0 from upstream only | the key-adding token (100) |
| Watcher, warner | L0, on a timer | the same | a read token of the principal's account for public repositories; no write to GitHub except the record |
| Merge command, rescue command | L0, by the principal | the same | uses the principal's own signing key and push right; for a rescue, a short-lived token |
| The officer's record: key list, enrolment record, verdicts, merge map | written by L0 only | a private repository of the principal, commits signed | no secrets |

- Agents in VMs write this code like any other (round 26: built here, tried, then reviewed with a second provider); it reaches L0 only through the principal's merge. The architecture's "the officer is one repository, policy included" (ARC:officer-repo) would become: code in Werkstatt, record private. To settle at the step back.
- **Own code** (Part 0: existing tools, no code of our own without a reason; round 26: as little authentication code of our own as possible): five short scripts around `git`, `ssh-keygen`, `gh` and devvm. None implements cryptography or a protocol; each decides from a signature verdict, a list and a date. They are the "identity pieces" of round 26.
- **Root on request** (handed over by Part 1; round 33; devvm issue 8): the grant is an act of the principal on L0 through a way that does not pass the VM's user; the record notes VM, time and duration. After a grant the machine counts as the agent's until re-created (Part 1). Nothing more is needed from this part.
- Not held by the officer: the bot's password or second factor, the principal's keys, anything that resets an account.

### 9. The risks of this part

| Risk | With sections 2 to 8 in place | What remains |
|---|---|---|
| F18: root in a VM reads every credential there (RPN 256) | the VM holds a token for its fork with an end date, its own key, a Claude token | everything those allow until they end or are revoked; the Claude token lives a year unless removed by hand |
| F3: one VM pushes to another VM's branch, which pulls and runs it (168) | other forks: barrier. Same fork: detected, including resets and `main` | the time between push and the watcher's round; a VM that runs a branch before the verdict (Part 4) |
| F30: the attacker stays in through content the token wrote (168) | no Administration, webhooks, deploy keys or account rights; an end date | Workflows write (103 deferred); dormant code and text: Parts 3, 4, 6 |
| F49: commits under the principal's name (168) | the watcher and the merge command refuse any name but the bot's; no git identity copied in (issue 7) | the button; vigilant mode later |
| F31, F9 (Part 3): a turned VM rewrites the principal's comments on a fork | the watcher flags a foreign editor | until Part 3 decides where instructions count |
| F20: old full logins pile up (144) | token by default; record; Polier flag | whether the account lists them |
| F1: the full login file copied out (126) | no full login by default | while one is in use |
| F19: a new login through the e-mail connector (80) | connectors off; never e-mail | — |
| F4: a pushed workflow runs on GitHub's machines (60) | Actions limited or off (round 23); read-only workflow token | open while Workflows write stays |
| F29: a way back in that survives revocation (48) | the token cannot add deploy keys, webhooks, account keys or collaborators | the Part 6 review (B2:K7) |
| F42: a safety step locks the principal out or stops the agents | the rescue command; warnings from L0; the button stays | L0 lost: the record is in a private repository, the key-adding token is re-made in the browser |
| The merge signs what was not reviewed (new, check A1, A2) | the reviewed commit id; the name refusals | a review that missed something |
| **Not met: "nothing cascades" within one fork** | | section 5 |

### 10. The principal's steps, with their real cost

| Step | Today | With the proposal | Cost against today |
|---|---|---|---|
| Enrol a VM | paste the shared GitHub token in the VM (`gh auth login`), set the git identity by hand; Claude token placed by devvm without a step, or a login in the VM | `setup-dev` runs the machine half; the host half opens the token page (tick the fork, set the days, generate, paste) and runs `claude setup-token` (browser login); checks, key, upload, key list and record without the principal | **more:** a token made, not only pasted, per VM; a Claude login per VM where today there is none. Fewer hand steps otherwise |
| Each period (30 days in the trial) | nothing | per VM: push everything, re-create, enrol again; delete the old GitHub token and remove the old Claude token, each on its settings page in the browser | **new:** the whole enrolment per VM per period, a rebuild with its lost tool state, and with several VMs a warning most weeks |
| Daily work | — | — | none: commits signed by a setting; comments through the helper |
| Date missed, work unpushed | — | the rescue command, then re-create | one command; without it the old VM gets a new token by hand |
| Merge | button, rebase | one command on L0 after the approving review on GitHub; with the re-signed way also closing the pull request by hand. The button stays | a terminal on L0 instead of a click |
| Renew the key-adding token | — | one browser round as the bot per its period | new, rare |
| Suspicion about a VM | revoke the shared token: every VM stops | delete that VM's token in the browser, end its key in the list, remove it from the account, destroy the VM | one VM stops, the others go on |
| Your own signing | none | a setting per machine; the key uploaded once more | once per machine |
| Inventory | none | once, then reviewed (Part 6) | an hour, once (guess) |
| Move today's VMs over | | each re-created and enrolled after its work is pushed (as in Part 1) | once per VM |

Where the unsafe way stays the smoother one: a new token into an old VM by hand (seen through the key's end date, not stopped); the merge button (nothing ties it to the verdict); `gh issue comment` without the helper (reported only); "All repositories" on the token page (caught by the check at enrolment).

### 11. Not covered in this sheet

How signed text from another agent is wrapped when shown to a model, approvals, whose word counts and on which tracker (AMP:R8, R9, R16; the comment finding): Part 3. Where the watcher's flags arrive and their false alarms: Part 5. Branch naming, "a look before work continues", the merge method as a rule of each project: Part 4. Periodic review of access, revocation order, the record's backup: Part 6. Unattended runs under the Team login and the second provider's review: Part 7. Passkeys and SMS for the principal's accounts: the principal's own judgement. Gitsign: GitHub shows it unverified; not proposed.

### 12. To check or try before a script is written

The expiry header on a dated fine-grained token; whether GitHub mails before a token ends; whether expired tokens count towards 50; deleting a token by API; what a review records as its commit; whether the activity endpoint shows every force push and deletion, and for how long (S8: retention not stated); a ruleset on the fork's `main` against the owner's token; what a web rebase merge sets as committer (B3:mem-2); devvm's record of a VM's creation time; how the signature block reads in notifications.

### 13. Independent check

`part-2-check.md` (2026-12-01, on Fable, 189,000 tokens by the notification), on the first version with round 37. Its verdict: the direction holds; as written it did not hold in three places: the signed local merge, the watcher's rule, and "GitHub's login is the proof" for the principal's own comments. Re-run by the writing session, and they hold: the key list's line format (B1), a VM-signed commit naming the principal passes git's check (A3), backdating past `valid-before` (A11), devvm keeps the host key (A12, README line 259), the two quotes from GitHub's pages on indirect merges (B6) and on deleting comments (A9). Not re-run: the filter started during a rebase (A13), the forged author through a signed rebase (A2), the rate-limit and token-page quotes (A7, D1).

Taken in: A1 to A5, A7 to A14, B1 to B8, C1 to C5, D1 to D5, E1 to E7. A6 (what is missed between polls; refs outside branches) is named as remaining. Changed against the first version in substance: the merge command (reviewed commit, name refusals, no working tree, two ways with their effect on the pull request); the watcher's rules (committer, branch movements, `main`, its own reading path and quota, its record off L0); the key list's format, writer and end date; the rescue for an expired token; the checks on a pasted token; the cost table; the comment finding; the split of where code and record live.
