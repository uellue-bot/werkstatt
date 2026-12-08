# For the security pass: a list, without rating

Written by the agent in the step back on 2026-12-02. Not reviewed by a person. The security pass is a separate piece of work (round 74). This file only collects what it has to look at; nothing here is rated, extended or probed, and no line says whether a guard is good. Rows of the sheets' risk tables are named where they were looked up (allowed in round 88, 211); "F…" is a row of the analysis as the sheets cite it.

## For people

- **Two premises of yours come first,** because they decide how every other line is read: the guards are against outside influence that turns or tricks an agent or a person, not against a hostile agent (170); and your own access is not defended against for now (173).
- **The security pass is the next piece of work** (your answer of round 89, 222); the plan follows it.
- **Twenty decisions of rounds 76 to 89 change what a guard does or allows.** The widest are: history rebuilt, rebases and dropped branches are ordinary and recorded (169, 213); an unattended run reads an approval by its intent (172); reliance on the merge command and the watcher before a second provider's review (176); the energymanager work in a VM that reaches the automation PC (215).
- **From the walks:** the clusters M2 and M6 as wholes, the proposals P14 to P22, and the items of the list of open items that go here first (65 of 257 rows). Two of them rested on my reading of a short answer; round 89 confirms G2 and rewords G6. Three are worded more narrowly since the independent check (G9, G11, G16).
- **Still owed, and not this list's to give:** the attacker's side of the analysis with a model that is not an Anthropic product (your requirement of 2026-11-27), and the choice of that provider (159, deferred).

## For agents

### 1. The premises

| No. | Premise | In the principal's words | What it touches |
|---|---|---|---|
| S1 | whom the guards are against | "we are protecting against outside influence 'turning' or tricking an agent (or a human, for that matter), not the agent in itself being hostile" (round 76, 170) | every "not met" row that speaks of a turned VM (Parts 1 to 6); the weight of "a patient turned VM" (Part 5 §8, Part 6 §14) |
| S2 | the principal's own access | "Let's not look into defending against my access being compromised. Let's assume, for now, if I can log in as me, that's me" (round 76, 173) | Part 3 §5 "proof and log" (N41) and its row "Not met: proof that an approval in a VM was the principal's"; F48; the login from the home laptop |
| S3 | why the account and the fork are separate | "we work with separate bot account and fork for a reason so that the 'crater' is limited in size" (round 88, 213) | what counts as acceptable inside the bot's forks |

### 2. Decisions of rounds 76 to 88 that change what a guard does

| No. | Decision | Round, item | Sheet section | Row of a risk table, where looked up |
|---|---|---|---|---|
| G1 | rebuilding history and dropping unused branches are allowed and only recorded | 77, 169 | Part 3 §2 (the list); Part 2 §4 (the watcher's rules for branches); Part 5 §3 (rank 2) | Part 2 §9: F3; Part 4 §10: F3, "Not smooth: the fast-forward with parallel branches" |
| G2 | a rebase of a VM's own branch with its forced push is normal and recorded; more acts will probably be allowed by list over time. It holds also while a pull request is open and when a patch changes | 88, 213; 89, 217 | the same three; Part 4 §3 (130) | Part 4 §10: F34 (the commit that was read) |
| G3 | once a pull request is open: append, or withdraw, rebuild clean, resubmit; a new `*-clean` branch beside `*-draft` (a lean) | 78, 184; 77 | Part 4 §3; Part 2 §4 ("a branch outside `<vm>/…` is a flag") | Part 4 §10: F34 |
| G4 | an unattended run reads an approval by its intent; note and go ahead if reversible, reasonably safe and of a kind approved | 76, 172 | Part 3 §5 (unattended runs; "an approval holds for the thing named") | Part 3 §10: F36, F31; Part 1 §5: F27 |
| G5 | an unattended run may ping the principal by a mention or an assignment | 76, 172 | Part 5 §3 (the phone as a bell); Part 3 §7 | Part 5 §8: "New: the principal made to act" |
| G6 | the merge command with the watcher, or the button: "we can do both"; "just not a bot doing that before proper review and test" ("that" read as the merge; read back as item 225) | 76, 176; 89, 224 | Part 2 §8; Part 4 §7; Part 7 §4 | Part 4 §10: F22 and F27; Part 5 §8: "New: the watch as a way in" |
| G7 | no proof is sought that a login is the principal's | 76, 173 | Part 3 §5; Part 5 §4 | Part 3 §10: F48, "Not met: proof …" |
| G8 | a recording the principal holds is the principal's to give to a reader VM | 76, 177 | Part 5 §5 | Part 6 §14: "Not met: 'credentials don't go through'" |
| G9 | a copy of a VM is deferred unless a need shows; the lean is to re-create a VM | 76, 177 | Part 1 §1; Part 6 §3 | Part 6 §14: F50 |
| G10 | code is read on GitHub and with command line tools; a tool to read code in a VM is sought | 76, 167 | Part 1 §2 (L1 → L0, terminal), §4 | Part 1 §5: F52, F22 |
| G11 | the principal's practice so far, not a rule: the change is read when the pull request is created, possibly again before the merge | 76, 168 | Part 4 §3 (124) | Part 4 §10: F34 |
| G12 | parallel work on one fork is normal; rebase and fix conflicts as needed | 79, 187 | Part 2 §5; Part 5 §9 | Part 2 §9: F3, "Not met: nothing cascades within one fork"; Part 6 §14: "one edit puts every VM of a fork under suspicion" |
| G13 | a candidate is tried and tested before the merge upstream | 79, 189 | Part 4 §4, §8 | Part 4 §10: F2, F17, F51; F32, F46 |
| G14 | the agent's part of a review is recognisable as AI and later posted by `uellue-bot` itself; upstream the agent is a helper, not a maintainer | 79, 190, 191 | Part 3 §2, §12; Part 4 §2 | Part 3 §10: F5, F31 |
| G15 | modama-rdm counts as the principal's own for now | 88, 214 | Part 4 §8 (129); Part 3 §2 | Part 4 §10: F53, F3 |
| G16 | the energymanager work moves into a VM that reaches the automation PC; devvm on WSL to try, otherwise a dev container. The principal on what is at stake: "not protecting the PC, but the devices in the home. For that it doesn't make a difference if a VM or the host directly talks to them" (76, 170) | 88, 215 | Part 1 §1, §2; Part 4 §8 | Part 2 §9: F18 (what a VM holds); Part 4 §10: F22 and F27 |
| G17 | the eval suites are a gate of a release only when a skill's text or behaviour changes | 80, 188; 87, 196 | Part 4 §4 | Part 4 §10: F55, F32 and F46 |
| G18 | most of the private record is public; what stays private is named | 81, 83 | Part 6 §8 | Part 6 §14: F38 |
| G19 | once a `Closes` line is merged, a bot closes what its permissions allow, with a comment that refers to the closing commit merged upstream | 89, 220 | Part 3 §2 (the list: "closing issues") | not looked up |
| G20 | the officer's code lies in Werkstatt for now, its record in a private repository of the principal's | 89, 218 | Part 2 §8 | not looked up |

Leans of the principal that would change a guard if taken up, listed so that they are not missed: the `setup-dev` template moves to Werkstatt (76, 175; Part 4 §5, rows F13 and F15); a project like LiberTEM forked as `uellue-bot`, the pull request opened upstream from a link (76, 178; Part 4 §1); a hand-over between a development VM and a staging or production environment, with a deployment an agent can diagnose without seeing private content (76, 170); a check across all VMs before a longer absence (77, 174).

Deferred by the principal and touching a guard: the Workflows right on the VMs' tokens (103; Part 2 §9, F4 and F30).

### 3. The clusters M2 and M6

- **M2: honest branches the merge command and the watcher would refuse** (items M2-a to M2-c; Part 2 §4; row "F49" of Part 2 §9 and "The merge signs what was not reviewed"). Real branches carry the principal's own commits, the principal's display name with the bot's address, rewritten history with old committer dates, and commits of a VM enrolled by hand. Either the rule changes or the habits do.
- **M6: the machine's definition from a trusted remote against real projects** (items M6-a to M6-c; Part 1 §3, D2; row "F22, F23" of Part 1 §5). Real projects define their machine on the branch being worked on, or have no definition; where the checkout for `create` lives is not said.

### 4. The proposals P14 to P22

| Proposal | In short | State |
|---|---|---|
| P14 | a name for the line of work apart from the machine's name | open; items I3-a, I3-b |
| P15 | a lighter rule for a VM's rewrites and deletions of its own branches | decided as G1 and G2; here for what the watcher records |
| P16 | the compare page as the page of the last read; several pull requests in one merge; quiet paths per project | open; M1-c, M3-b |
| P17 | the merge command's rule on names and signatures | open; M2 |
| P18 | the machine's definition for a branch that changes it | open; M6 |
| P19 | a pending review made from the agent's draft | open; M3-c |
| P20 | a mission's last act is a review request to the principal | pinging is decided as G5; what it may carry is open |
| P21 | evals paid by use, with a key of their own | open; V5-b |
| P22 | house rules per project for other people's repositories | open; X1-b, X1-c, X1-f, X1-g. modama-rdm counts as the principal's own (G15), so the first sheet of this kind is due for LiberTEM |

Proposals that the walk-throughs' report counts as touching no guard, with a side that does: P3 (where copies land on the workstation), P4 (what runs when the image is built), P6 (what "not enrolled yet" lets pass), P7 (what a flag carries).

### 5. Items of the list of open items that go here

From `open-items.md`, by its ids; the sentence of each is there and in the two input files.

- **Part 1:** L1-d, L1-f, L2-b, L2-c, L2-d, L2-f, L3-b, L3-e, L3-g (if it becomes a container), L4-g, L5-i, L6-a, L6-b.
- **Part 2:** I1-b, I1-d, I1-g, I2-a, I2-c, I2-d, I3-a, I3-b, I3-f, I3-h.
- **Part 3:** C1-d, C2-b, C4-d, C5-a, C6-a, C6-c, C6-h.
- **Part 4:** M1-a, M1-b, M1-c, M2-a to M2-c, M3-b, M3-c, M4-g, M5-e, M6-a to M6-c, M7-c, M8-c, M8-d, M8-e, M8-f, M8-h.
- **Part 5:** F1-a (the rank of the record), F1-b, F1-c, F1-d, F2-a, F2-c, F3-b, F4-e.
- **Part 6:** V1-e, V5-b, V5-f.
- **Part 7 and across:** P1-e, X1-b, X1-c, X1-f, X1-g, X2-a (the automation PC itself).
- **From the sheets and the record:** R7 (the Workflows right), R20 (a GitHub App of the principal's), R21 (what the host that runs the VMs holds), R25 (what a VM sends over the network), R44 (a deployment an agent can diagnose without seeing private content), R45 ("credentials don't go through" a reader of recordings; Part 6 §14 lists it as not met), R40 (limits on a VM's network; other people as principals; a stop by someone affected).
- **Marked for the pass in round 78:** W04-11 (a commit or a branch for a colleague; in M4-g) and T-21 (keep or renew the host key at a rotation; in I3-h).
- **From `contradictions.md`:** K2 (which rank the record has), K7 (what a ping may carry), K10 (a key for the automation PC held in a VM), K16 (what a false alarm costs).

### 6. What the pass can start from, and what it lacks

- **The sheets' own lists:** each sheet's risk table and its "not met" rows; the "ways through" of the seven `part-*-check.md` reports; `fmea-review.md` and the independent reviews `fmea-indep-*.md`. All are in the public record except the study of a third-party plugin.
- **Two lists made for the publication, private:** `public-staging/_review/all-L2.md` (what read as open on 2026-12-02) and `all-L3.md` (doubts). Not read in this step: no decision of rounds 76 to 88 needed them to name a row.
- **Not walked, so without findings:** a flagged request under "ask each time" during a night; the review of access; a day inside the sandbox with root off; the restore of the workstation's part (the independent look of the walk-throughs).
- **Lacking:** the attacker's side by a model that is not an Anthropic product (requirements 2.11); a first step for it waits on 159.
