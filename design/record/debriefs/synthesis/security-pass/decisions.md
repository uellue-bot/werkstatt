# The decisions G1 to G20 and the leans, one by one (private)

Written by the agent in the security pass on 2026-12-02. Corrected after the independent check (`check.md`; what it changed is listed in `REPORT.md`). Not reviewed by a person. On paper: nothing was looked at or tried in this pass. The principal's answers to questions 229 to 233 came while it was written (round 93 of the collection has the words):

- **229, two scenarios.** "(b) is the more probable one": a turn is an episode of one session. "(a) we guard against rapid spread beyond the VM it holds … Essentially sth hostile and remote controlled in the VM with root … (b) is a path to (a)." Below, **episode** is the first and **taken VM** the second. The answer changed no value here: the analysis's "it needs a turned VM first" does not tell the two apart, and an episode is enough for most ways below, since a session uses its VM's token in ordinary work. What the sentence means for detection inside a VM and for what counts as "rapid" is the agent's reading and goes back to the principal (questions 242, 243).
- **230:** the principal tricked by what a VM shows stays in scope, "to prevent sth ending up in my hand, not stopping me at every turn or overly second-guessing every command".
- **231:** "(a) and we put it together after": the ratings are the table below; `../fmea_ratings.py` and the generated review are unchanged.
- **232:** "(a). Barriers against (b) are a separate layer there": a wrong command to the devices in the home costs discomfort and money, and barriers against damage are the devices' own. The same answer: "still severe consequences and damage (not physical, but data) one can measure in €€€ -- that's why I am so cautious."

## For people

- **After your answers of round 94** (the values in the table are unchanged; what changes is what they rest on):
  - **G2:** the merge that names the commit noted at the read is tried (234: "Let's try. It has to be practical, though."). While it is kept, the row is 108; where the plain button is used, 252.
  - **G13:** "preferred VM, but in the end my call" (235). The 320 is then a risk you take knowingly, case by case. Your own example of what is bad under 242, "Messing with an editable Pip package while I am testing it", is this case.
  - **G16:** the test deploy is the agent's (236 b). The value 224 was rated for root on the PC and does not change; whether the account is narrowed is item 248.
  - **G6, G20:** tried as proposed, "but see how practical it is" (237).
  - **G5:** a ping carries "just where to look" (239). **G4:** where the note goes is a to-do (238).
  - **G1, G12:** your words "record" and "flag" (240) settle what a rebuilt history is: a record. Who keeps it is still open; the watcher is proposed.
- **Of the twenty decisions, eight raise a rating, one raises one and lowers another, four add a row the analysis did not have, and seven change nothing.** Raised: G1, G2, G4, G5, G6, G12, G13, G14. Mixed: G18. New rows: G8, G15, G16, G20. Nothing: G3, G7, G9, G10, G11 (rated with G2), G17, G19. Read the values for their direction and order: 9 of the 15 rated rows rest on a proposal, an open point or an assumption, and the table says which.
- **Three decisions together open one gap: G2, G6 and G11.** A VM may push to an open pull request without a word (G2); you read the change when the pull request is created and maybe not again (G11); the merge may be the plain button (G6). So what you merge need not be what you read, and nothing shows it. It closes only if the merge takes the commit from your read, the id noted when you read (question 234). Naming whatever is the head at the moment of the merge does not close it.
- **G13 needs a place.** A candidate tried in a VM is bounded by what that VM holds. Tried in your own session on the workstation, it loads text and code a VM wrote before you read them (question 235).
- **G16 takes the energymanager session off your laptop only if the VM shares nothing with it.** devvm shares the checkout by default, so the VM has to be created with sharing switched off; a dev container is thinner. For the devices the VM "doesn't make a difference", as you say. What the agent's account on the PC may do is question 236.
- **G4 and G5 rest on the agent's judgement and on your reading of a ping.** Against honest error that is reasonable. Against a turned agent neither is a guard. Two cheap rules are proposed (questions 238, 239).
- **G6 and G20 put code that agents write onto the workstation, with your keys.** Your words rule out a bot's merge before review and test. Whether your own use of the merge command may come before a review from outside rests on a short "yes" and on "no specific opinion", so I put it back to you (question 237).

## For agents

### How to read the table

- **Scales** as in `../fmea-workstreams.md`: P ease for a hostile party, frequency for an honest error; S the worst outcome along the cascade; D how unlikely it is noticed (4 a visible step a person sees; 7 only if someone looks; 9 nothing shows it). The order is more trustworthy than the values.
- **H** a hostile party (text that turns an agent, or a person tricked); **E** honest error. The two are not ranked against each other.
- **Today** is the analysis's value of 2026-11-30, unchanged since nothing is built. Its own independent review disagreed with four of the baselines used here: row 3 "P 4; 'no turned VM is known' proves nothing at D 8"; row 34 "P 4"; row 22 "P 3 until the principal says whether a machine with their rights handles the bot's branches"; row 46 "D 5". Rows 22 and 23 are 2/10/8 for a VM that shares nothing and 4/10/8 for one that shares a checkout (`today.md`, T2); by the record most VMs share.
- **By the sheets** is the design before the decision, if built; **after** is the design after it, if built. "If built" counts what `whole.md` marks [D]. Where a value rests on a sheet's proposal [S], an open point [O] or a question of this pass, the table says "rests on", and the value is not an argument that the risk is low.
- **New** rows have no number in the analysis yet.

### The table

| Decision | Row | Kind | Today | By the sheets | After | Rests on |
|---|---|---|---|---|---|---|
| G1, G12 | 3, VMs on one fork | H | 3/7/8 = 168 | 3/6/4 = 72 | 3/6/7 = 126 if the watcher keeps the record; 3/6/9 = 162 if the VM does | before: the watcher's rules [S]; after: who keeps the record [O] |
| G1 (Workflows right, 103) | 4 | H | 2/6/5 = 60 | 2/6/5 = 60 | 2/6/6 = 72 | — |
| G2, G11 | 34, a push after the read | H | 3/9/7 = 189 | 3/9/3 = 81 | 4/9/7 = 252 | before: the merge command, decided, not built; after: nothing; 4/9/3 = 108 only with question 234 (a) |
| G4 | 36 | E | 6/6/4 = 144 | 3/6/4 = 72 | 5/6/5 = 150 | — |
| G5 | new: a ping that asks the principal to act | H | — | 3/9/7 = 189 | 4/9/7 = 252 | an assumption on P |
| G6 | 22, 23 for the merge command before a review | H | 2/10/8 = 160 (no merge command exists) | 1/10/8 = 80 | 3/10/8 = 240 | before: a review whose time is open [O] |
| G8 | new: a reader turned by a recording sends out what it shows | H | — | 3/8/9 = 216 | 3/8/9 = 216 | — |
| G13 | 46 | E | 5/6/4 = 120 | 5/6/4 = 120 | 5/6/4 = 120 | — |
| G13 | 23, a candidate tried in a session on the workstation | H | 2/10/8 = 160; 4/10/8 = 320 for a VM that shares | the same | 4/10/8 = 320 | an assumption on where candidates are tried |
| G14 | new: a session turned by a text upstream posts there as the bot | H | 2/6/4 = 48 | 2/6/4 = 48 | 4/6/4 = 96 | an assumption on the token's reach |
| G15 | new: row 34 for modama-rdm | H | — | not rated (open as X1) | 3/9/6 = 162 | assumptions on S and on the second read |
| G16 | new: a session turned by text it reads acts on the automation PC | H | 4/10/8 = 320 | — | 4/7/8 = 224 in a VM that shares nothing; 4/10/8 = 320 in a VM made by today's devvm with its default; a dev container not rated | an assumption on S; question 236 |
| G18 | 5 | H | 5/7/5 = 175 | 5/7/5 = 175 | 6/7/5 = 210 | an assumption on P |
| G18 | 38 | E | 4/7/5 = 140 | 4/7/5 = 140 | 4/6/5 = 120 | — |
| G20 | new: row 34 for Werkstatt once the officer's code exists | H | — | not rated | 3/10/7 = 210 | — |
| G3, G7, G9, G10, G17, G19 | 34 and 55; 48; 50; 52; 55 and 46; 37 | | | | no value changes | each argued below |

### G1. Rebuilding history and dropping unused branches are allowed and only recorded (round 77, 169)

- **Loosens:** Part 3 §2 (a forced push or a deleted branch needed the principal's word); Part 2 §4 and Part 5 §3 (such a movement was a flag, "look now" when a patch changed). That it means a VM's own branches is the agent's reading [S].
- **Rows:** F3 within one fork; F4 and F30 (what stays behind); Part 4 §10 "Not smooth: the fast-forward with parallel branches".
- **Detects, limits, recovers:** detects: a record, whose keeper is open (the watcher on the host, or the VM itself, which is self-report). Limits: the bot's fork; the principal: "we work with separate bot account and fork for a reason so that the 'crater' is limited in size" (round 88). Recovers: the old branch, if the `*-draft` lean is followed (G3); the watcher's copies of the forks, once built [S].
- **Row 3:**
  - Higher: one VM can reset another's branch to an older commit that carries the other's signature (check of Part 2, A4, tried); after G1 that "looks like the owner's own rebuild", and GitHub "names the account only" (Part 5 §8). A check of the key against the key list (D 37: 100) does not see it, since the old commit is the owner's.
  - Lower: with a token per VM for selected repositories the reach is the VMs of one fork, not all (D 15; D 37: 99).
  - Why: S 6 with tokens per VM. D 7 if the record is kept outside the VMs and someone reads it; D 9 if the VM keeps it, since a hostile reset is then in no record.
  - Settles: who keeps the record (K2, `items-B.md`); whether GitHub's activity record names the token that moved a branch (a documentation lookup, for a later pass).
  - **Tried on 2026-12-02 (round 98, 257):** a fork's activity record showed a branch's creation, forced push and deletion within seconds, each with ref, commits before and after, time and account. It names no token. So the record exists outside every VM without anything being built, and the watcher only has to read it: the 126 is the value that applies, not the 162. It does not tell one VM's reset of another's branch from the owner's own. How long GitHub keeps the record was not looked up.
- **Row 4:** higher: a workflow file pushed and removed between two rounds is seen less once dropped branches are ordinary (check of Part 2, A6). Lower: 103 is deferred; "Actions limited or off" (Part 2 §9). Why: D rises by one. Settles: the Actions settings read once (I2-a).
- **Smoothness:** a gain. "Look now" would have fired on routine work (F1-a).

### G2. A rebase with its forced push is normal, also while a pull request is open and when a patch changes (round 88, 213; round 89, 217)

- **Loosens:** Part 4 §3 (130: only a rebase that changes no patch passed mechanically). The principal: "I think these parts are easy to adjust as we go?"
- **Rows:** F34, the form "a push after the read".
- **Detects, limits, recovers:** detects: only a merge that takes the commit from the page that was read (D 50: 124); how the merge command learns that commit is open (P16). Limits: nothing reaches `main` without the principal's merge (guard 28). Recovers: a revert on `main`; for users of the plugin nothing until `stable` exists (guard 32).
- **Row 34:**
  - Higher: the head of the pull request is a branch the VM's token can push to (row 34 (a)); after G2 a late push is ordinary and nothing flags it; the read is done when the pull request is created (G11); an episode is enough, since any session of the VM can push.
  - Lower: the merge command "takes the commit id from that page" (D 50: 124). It is decided and not built, and G6 leaves the button open beside it.
  - Why: P 4 because the hostile push no longer differs from an honest one (the analysis's independent review has P 4 already today). D 7: with the button, or with a commit named at the time of the merge, the merged head is the head of that moment. D 3 would hold only if the id is taken when the read is done, from the page that was read (check of Part 4, A1, A4).
  - Settles: **question 234;** whether GitHub's button merges a head that was pushed after the page was loaded (a documentation lookup, or the principal's trial on a scratch pull request).
- **Honest error:** a rebase while the principal reads moves the lines their comments point at. Smoothness only; not rated.

### G3. After a pull request is open: append, or withdraw, rebuild clean and resubmit (round 78, 184); a `*-clean` branch beside `*-draft` (round 77, a lean)

- **Would tighten, if the lean is taken up:** the old branch is kept and the new one compared with it, "to make sure they gave the same end result" (round 77; `whole.md` marks it [L], taken up by the agent's reading). **Loosens:** the watcher's rule "a branch outside `<vm>/…` is a flag" has to accept two names per piece of work.
- **Rows:** F34; F55 (what was tested is not what is merged).
- **Detects, limits, recovers:** the comparison is the VM's own word unless something outside makes it. Two branches with the same end result have the same tree id, which the watcher or the merge command can compare without running anything (proposed in `for-the-plan.md`). Recovers: the draft branch.
- **No value changes.** Higher: a comparison reported by the VM is self-report (Part 5 §8, F45); the principal reads "coarsely" at creation (round 76, 178). Lower: No fact; assumption: a resubmitted series is read like a new one. Why: the read covers the merged content if the assumption holds. Settles: the tree comparison made outside the VM.

### G4. An unattended run reads an approval by its intent (round 76, 172)

- **Loosens:** Part 3 §5 ("an approval holds for the thing named"; an unattended run denied and queued every act that needs a word). The principal's words set three conditions ("reversible and reasonably safe, and generally has been approved before") and say "it might be OK", for "a case where the scope of an approval wasn't 100 % clear".
- **Rows:** F36 (an approval stretched), F27, F31.
- **Detects, limits, recovers:** detects: the note ("note it and go ahead"), read when the principal is back; it is the VM's own word, and so is the approval it cites: nothing outside a VM shows what was approved before a run (check of Part 3, A6). Limits: what the VM's token and machine hold. Recovers: only if the act was in fact reversible, which the agent judged.
- **Row 36 (E):**
  - Higher: whether an act is "reversible and reasonably safe" is judged by the party whose judgement is the thing that fails; "questions were taken as instructions three times in this session" (ledger 30, cited in row 36); some acts a VM's token can do are not reversible: a post on a public fork "is public at once" (row 36), a deleted comment is gone (tried 2026-12-01).
  - Lower: the principal tried it: "I did that here, and I pre-approved installing a large list of dependencies if they might be needed" (round 76).
  - Why: P 5, between the sheets' 3 (deny and queue) and today's 6, since the stretch is allowed under conditions; D 5 because the note is read later and is self-report.
  - Settles: over the first month, the count of notes and how many the principal would not have approved (the principal's).
- **H: not rated.** No row of its own. Against a turned agent the rule is no guard, since the agent applies it, and it gives a hostile act the look of an honest stretch. Row 27 keeps 2/8/9 until unattended runs are specified.
- **Proposed, question 238:** the note is posted on the fork's tracker when the act is done.

### G5. An unattended run may ping the principal by a mention or an assignment (round 76, 172)

- **Loosens:** Part 5 §3 (no content by phone; 135 stands for the round's flags, K7).
- **Rows:** Part 5 §8 "New: the principal made to act" (not rated in the analysis).
- **Detects, limits, recovers:** the principal sees every ping, and nothing tells a ping of a turned VM from an honest one: sender and kind are the same (check of Part 5, A1; assignment tried in the trial of 139). Limits: "the terminal sets the scope" (D 44: 110), so a tracker text allows nothing by itself. Recovers: depends on what the principal was led to do.
- **New row:**
  - Higher: one call the token allows; the principal acts with their own rights, on the workstation or at the merge (S 9).
  - Lower: the principal reads before acting.
  - Why: D 7, since the ping is seen but its origin is noticed only by someone who looks for it. P rises by one because a ping from a run is now expected. No fact; assumption: an expected message is read with less doubt.
  - Settles: what a ping may carry. **Question 239;** K7 in `items-B.md`.
- **Not rated:** the same act reaches other people. A mention can ask a colleague to merge or to run something (G15 counts on the colleague's merge). That a mention on a public fork notifies any named account is from memory, not checked; a lookup for a later pass.

### G6. The merge command with the watcher, or the button: "we can do both"; no bot merges before proper review and test (rounds 76, 89, 90; 176, 224, 225)

- **Tightens, in the principal's words:** "Just not a bot doing that before proper review and test." **Not decided in so many words:** that the principal's own use of the merge command may come before the review by a second provider, which round 26 wanted "once before the first reliance". 176 was "yes sounds good" to an either-or question; the read-back got "we can do both, no specific opinion". `whole.md`: the review "stays wanted". Read back as **question 237.**
- **Rows:** F22 and F27 (code from a VM on the workstation); Part 5 §8 "New: the watch as a way in"; F34 and F49.
- **Detects, limits, recovers:** the two ways guard different things. The merge command would bind the merge to the commit that was read and refuse foreign names (F34, F49), and it handles a branch a VM wrote on the workstation. The button handles nothing on the workstation and binds nothing. Recovers: for the workstation, its restore, which was never tried (`not-met.md`, N13).
- **Rows 22 and 23:**
  - Higher: the command would handle a VM-written branch at every merge, a regular procedure; in the check of Part 2 a filter from the principal's global git settings ran at checkout and rebase of an incoming branch (A13, tried).
  - Lower: unlike a candidate loaded as instructions (G13, P 4), a flaw in the command or in the workstation's git settings is needed besides; the command "unpacks nothing and escapes what it prints" is the sheet's proposal [S] and does not count.
  - Why: P 3: a regular procedure, one flaw found once already. "By the sheets" P 1 rests on a review whose time is open.
  - Settles: the review (guard 36, with its limits), or a merge that touches no working tree on the workstation. **Questions 234 and 237.**

### G7. No proof is sought that a login is the principal's (round 76, 173)

- **Loosens:** what in the sheets rests on telling the principal's terminals apart (the recorded login from the home laptop; round 76). The words: "Let's not look into defending against my access being compromised. Let's assume, for now, if I can log in as me, that's me."
- **Rows:** F48; Part 3 §10 "Not met: proof …".
- **Detects, limits, recovers:** nothing, by decision, for somebody else holding the principal's logins.
- **No value changes.** Higher: what the sheet's row leaves is "any process of the VM's user can type at the terminal", which is not the principal's access and does not fall away (`not-met.md`, N5; G4). Lower: inside one VM that changes nothing (Part 3 §10). Why: row 48 is the principal's own slip and is unchanged. Settles: nothing needed.
- **Stays in scope by the answer to 230:** the principal tricked by a VM's screen (F52; check of Part 1, A17 and A18), guarded by what can reach their hand.

### G8. A recording the principal holds is theirs to give to a reader VM (round 76, 177)

- **Loosens:** Part 5 §5 (what a reader may be given). It settles whose decision it is, not what the reader then holds.
- **Rows:** Part 6 §14 "Not met: 'credentials don't go through'"; F11.
- **Detects, limits, recovers:** nothing detects what a VM sends over the network (R25). Limits: the reader holds no token for GitHub. Recovers: a token seen in a recording is revoked.
- **New row:**
  - Higher: a recording holds whatever a screen showed, foreign text and a pasted token alike (Part 6 §14); a reader "holds something, reads untrusted text and has a network" (check of Part 5, A7); a recording can show a token of the principal's Claude account, the scale's 8.
  - Lower: "credentials entered outside recorded terminals" is the sheet's proposal [S] and does not count. No fact found to rate lower.
  - Why: G8 changes who decides, not the value. D 9: nothing shows what a VM sends.
  - Settles: the trial of 142; R45 in `items-A.md`.
- **Not rated here:** a colleague's recording is material about another person. Whether a provider's model may read it is the institute's clearance (161, deferred).

### G9. A copy of a VM is deferred "unless we identify that we need it"; the lean is to re-create (round 76, 177)

- **While the deferral lasts:** no second machine holds a first one's token, key and whatever settled in it.
- **Rows:** F50 (3/7/9 = 189 today). **Detects, limits, recovers:** nothing new; re-creation is the recovery (guard 14, with its limits).
- **No value changes.** Higher: none found. Lower: a copy would have carried a root-level change into a machine that looks fresh. Why: within a token's period nothing differs. Settles: nothing needed.
- **Honest error:** what a VM needs must be written down, or a re-creation loses it (F40).

### G10. Code is read on GitHub and with command line tools; a better tool is sought (round 76, 167)

- **Rows:** F52 (2/10/8 = 160 today). **Detects, limits, recovers:** nothing new.
- **No value changes.** Higher: command line tools in a VM show bytes the VM chooses (check of Part 1, A5 and A17). Lower: the read that counts is on GitHub, out of a VM's reach (guard 29). Why: no remote editor was in use before either. Settles: nothing needed.
- **For the plan:** the tool sought in `uellue-bot/devvm` issue 9 is a new way into a VM. Part 3's "three questions before any new way in" apply before it is used.
- **Honest error:** a typo fixed by the principal in GitHub's editor puts a commit of the principal's, signed by GitHub, on a VM's branch, which the merge command as proposed refuses (M2, `items-B.md`) and which the check proposed in question 242 would stop at the VM.

### G11. The practice so far: the change is read when the pull request is created, possibly again before the merge (round 76, 168)

- **Not a rule.** Part 4 §3 (124) says the last read is on the principal's own pull request and the merge takes the commit from that page. Between a read at creation and a later merge lies the time in which G2 allows a push without a word. Rated with G2; **question 234.**

### G12. Parallel work on one fork is normal; rebase and fix conflicts as needed (round 79, 187)

- **Confirms** 145 (round 59) against the sheets' open point "one VM per fork". Conditions in the principal's words: a structure that avoids conflicts, and "that we don't start working on the same issue in two separate Claude instances". Nothing enforces the second.
- **Rows:** F3; Part 2 §9 "Not met: nothing cascades within one fork"; Part 6 §14 "one edit puts every VM of a fork under suspicion".
- **Detects, limits, recovers:** as G1. Recovery costs more with each VM on a fork (K16, question 240).
- **Row 3:** as under G1. Higher: the more VMs on a fork, the more machines one taken VM reaches and the more are suspect after a flag. Lower: "a VM's own branch moved by another is not pulled" is the sheet's rule [S] and does not count. Why: no change against 145. Settles: questions 240 and 242.
- **Row 47 (E, 5/4/5 = 100):** not rated anew; the second condition above is its guard and nothing enforces it.

### G13. A candidate is tried and tested before the merge upstream (round 79, 189)

- **Tightens:** defects are found before `main` (F46, F55). **Opens:** the candidate is a branch on the fork that the principal has not read; trying it runs its code and, for a plugin, loads its text as instructions.
- **Rows:** F2, F17, F51; F22 and F23 where the trial runs on the workstation.
- **Detects, limits, recovers:** in a VM the trial is bounded by what that VM holds; its result is the branch's own report if the agent runs it (check of Part 1, A19). On the workstation nothing bounds it.
- **Row 46 (E):** no value changes. Higher: the analysis's review has D 5 ("after a release nothing reports back"). Lower: a trial before the merge is a step more. Why: a visible step is the scale's 4, today's value. Settles: who runs the trial and where.
- **Row 23 (H), if a candidate is tried in a session on the workstation:**
  - Higher: it would be the regular procedure, not an unusual step; a skill's text "steers as instructions" (Part 4 §10, row F15).
  - Lower: "A VM that develops a plugin loads it from its checkout" (D 31: 95), so the trial has a place in a VM.
  - Why: the decision does not say where. No fact; assumption: a candidate is sometimes tried in the principal's own session. For a VM that shares a checkout the row is at 4/10/8 today already.
  - Settles: the principal says where. **Question 235.**

### G14. The agent's part of a review is recognisable as AI; "in the future, once everything works smoothly, I'd like uellue-bot to post it"; upstream the agent is a helper (round 79, 190, 191)

- **Tightens:** the label. **Would open, if the wish is taken up:** a bot that reads and writes on trackers of other projects, where no limit on comments applies. The principal: "I'd look very closely before deploying such a workflow."
- **Rows:** F5, F31, F60.
- **Detects, limits, recovers:** a post is public and seen by all, after the fact. Limits: the bot's credential. Recovers: a post can be deleted; the mail it sent cannot.
- **New row:**
  - Higher: text in tracker comments "is the most common attack" (analysis, row 5); a post in another project is public at once and mailed to its watchers.
  - Lower: the token's own page says "This applies to all current and future repositories you own. Also includes public repositories (read-only)." (runbook step 0). No fact; assumption: "read-only" excludes comments on another owner's tracker, so the bot cannot post upstream until it is given a different credential.
  - Why: P 2 today while the principal quotes the AI's part and reads it first; P 4 once the bot posts. S 6: the bot is known as the principal's; the scale has no step for standing in another project, so 6 ("our own gaps disclosed") is by likeness. No fact; assumption.
  - Settles: GitHub's page on what such a token can reach (a lookup, for a later pass). For the plan: a credential that can post upstream is held outside the VMs.
- **E** (an agent out of line, the principal's example of round 79): not rated apart; the same values with P as frequency would be a guess.

### G15. modama-rdm counts as the principal's own for now (round 88, 214)

- **Loosens:** the rules for other people's repositories (X1) do not apply there: "we make the rules there". A colleague may merge what the bot wrote; the merge command has no part there yet [O].
- **Rows:** F53, F3, F34 for that repository.
- **Detects, limits, recovers:** the project's own review and its test environment. Limits: the bot has no right to merge there. Recovers: the project's.
- **New row:**
  - Higher: "we had a long stretch of new development … There, maintainers merged their own PR since we wanted to move quickly, and we'd rather test in testing what it does than stare at large volumes of code" (round 76, 171). S 9 is: No fact; assumption: the deployment holds other people's data ("private user content", round 76).
  - Lower: No fact; assumption: the four-eye practice ("We try to follow four eye principle") is followed for an agent's pull requests, so that a colleague's merge is a second read.
  - Why: D 6, between a read that happens and one that does not.
  - Settles: what the production side of modama holds, and how the three maintainers treat an agent's pull request (the principal).

### G16. The energymanager work moves into a VM that reaches the automation PC; "TODO try devvm on WSL … Otehrwise devcontainer" (round 88, 215)

- **Tightens:** the session leaves the principal's laptop, if the VM shares nothing with it. **Loosens:** today the principal unlocks the agent's key by hand at each start of WSL (round 76, 170); a VM would hold it (K10).
- **Rows:** F18 (what a VM holds); F22, F27. The principal on what is at stake: "not protecting the PC, but the devices in the home. For that it doesn't make a difference if a VM or the host directly talks to them."
- **Detects, limits, recovers:** nothing outside the session records what it does on the PC. Limits: the rights of the agent's account there; by the record it is in the `docker` group, which counts as root on that machine (`walkthroughs`, W05-18). Recovers: the key is removed on the PC.
- **New row:**
  - Higher: the session looks things up outside ("still may have to look up e.g. Docker documentation", round 76), and fetched text is a common way in (row 54), so an episode is enough; on the laptop it runs with the principal's own rights there, the scale's 10 ("damage (not physical, but data) one can measure in €€€", round 93).
  - Lower: for the home, the answer to 232 (discomfort and money; the devices' own barriers). For the PC, the walk's finding W05-18 quotes an acceptance of 2026-11-23, "the PC is not critical, the account holds no credentials"; it was not found in the rounds read here.
  - Why: three cases after the move. In a VM that shares nothing with the laptop: S 7, No fact; assumption: root on a machine in the principal's home counts like "our repositories or every VM". In a VM made by today's devvm with its default, the checkout is shared with the laptop, which is T2's state on the machine T1 is about: S 10. A dev container is "as thin as the container" (guard 35) and is not rated. P stays 4: the key is in reach during work today as well, once unlocked. D stays 8.
  - Settles: the VM is created with sharing switched off (Part 6 names the setting); what the account on the PC needs. **Question 236.** The principal's lean of round 76 points the same way: a hand-over between a development VM "that interacts a lot with the outside" and an environment "that interacts less".
- **Also open:** how this sits with "deploy by hand" (D 44: 114) [O].

### G17. The eval suites are a gate of a release only when a skill's text or behaviour changes (round 80, 188; round 87, 196)

- **Loosens:** F55 for a release of documentation or of a script with its own tests. That "the release notes say which it was" is the agent's reading of round 80, to which the principal said "196 sounds reasonable!".
- **Detects, limits, recovers:** the release notes; a new release is the fix (Part 6 §16).
- **No value changes** (row 55, 6/6/6 = 216; row 46). Higher: scripts of the plugin run on users' machines (row 59). Lower: the release notes are a visible step. Why: the evals test behaviour of skills; they were never the guard for scripts, and against a hostile change they are no gate either way. Settles: nothing needed.

### G18. Most of the private record is public; what stays private is named (rounds 81, 83)

- **Loosens:** Part 6 §8 for the analysis itself. The principal: "no direct ways to compromise what we are currently running, just improvement of 'defense in depth'".
- **Rows:** F38, F5, F9, F61.
- **Detects, limits, recovers:** what is public cannot be taken back. Limits: the scan before each push of the record.
- **Row 5 (H):**
  - Higher: the record tells a stranger which texts a session treats how; by the record the principal's public trackers accept comments from any account ("On the public trackers: nothing refuses it", row 9), and text fetched from the web needs no foothold either (row 54). No fact; assumption: an attacker reads the record.
  - Lower: the list made for the publication found "no credential and no stand-alone way in; nearly everything needs a foothold first" (round 82); a guard that needs secrecy was not a barrier.
  - Why: P 6, one step easier where nothing refuses the comment. The principal's sentence of round 81, "we already restricted outside interaction for the time being", fits the bot's three forks by the record, not the public trackers.
  - Settles: where the limit is set (question 245, the principal's look in the browser).
- **Row 38 (E):** higher: what stays private is the sharper part (`today.md`; a third party's weaknesses, round 83, 205), and each later push of the record is one more act where a slip can happen. Lower: with the gaps public by decision, a slip of the old kind discloses less. Why: S 6. Settles: the scan's list names what never goes.

### G19. Once a `Closes` line is merged, a bot closes what its permissions allow, with a comment (round 89, 220)

- **Loosens:** Part 3 §2 ("closing issues" needed a word).
- **Detects, limits, recovers:** the comment links both ways; reopening undoes it.
- **No value changes** (row 37, E, 5/6/5 = 150). Higher: the `Closes` line is in a text the agent drafts. Lower: it takes effect only after the principal's merge. Why: cheap to undo and visible. Settles: nothing needed.
- **H:** a turned VM can close issues on its fork today (the token allows it); the decision changes nothing there.

### G20. The officer's code lies in Werkstatt for now, its record in a private repository of the principal's (round 89, 218)

- **Tightens:** the officer's code passes the same read and merge as other code and is public for a review from outside. **Opens:** it is code that agents write and that runs on the workstation with the principal's keys.
- **Rows:** F22, F27; F34 for `uellue/werkstatt`.
- **Detects, limits, recovers:** the principal's read; the review from outside, when it happens (guard 36). Recovers: the workstation's restore (N13).
- **New row:**
  - Higher: what is merged there runs where the keys are; the read is one person's (Part 4 §10).
  - Lower: officer and Polier "are scripts first" (D 13 to 15), without a model.
  - Why: row 34's values with S 10.
  - Settles: **question 237.**

### The principal's leans that would change a guard

None is rated: a lean is not a decision, and a value before and after would rate a design that does not exist. For each: what it would loosen or tighten, and what would detect, limit and recover.

- **The `setup-dev` template moves to Werkstatt (round 76, 175).** Would tighten: what every VM installs would pass the principal's read, where today the newest of each tool is taken at `create` (rows F13, F15). Then a merge in Werkstatt reaches every VM (S 7), so row 34 applies there. Detects: the read. Limits: the pin. Recovers: a VM re-created from an earlier commit.
- **A project like LiberTEM forked as `uellue-bot`, the pull request opened upstream from a link (round 76, 178).** K17 stays open: which remote a VM is created from. The read has to be on the upstream pull request, as a draft, since on the fork a VM can write both sides of a comparison (Part 4 §1). Others merge there, as under G15. Detects and recovers: the upstream project's own review.
- **A hand-over between a development VM and a staging or production environment; a deployment an agent can diagnose without seeing private content (round 76, 170).** It is the answer to what G16 leaves. No design exists (R44).
- **A check across all VMs before a longer absence (round 77, 174).** Would tighten against a lapse (F43). A token that ends while the principal is away stops a VM; that is the safe side.
- **Deferred, touching a guard: the Workflows right (103).** Row 4 as in the table; F30 unchanged. Not put again.

### The questions these ratings lead to

They go to the principal with the report, numbered there as here: **234** the merge takes the commit from the read; **235** where a candidate is tried; **236** what the agent's account on the automation PC may do; **237** the principal's own use of code on the workstation before a review from outside; **238** where the note of an unattended run goes; **239** what a ping may carry; **240** the first move after a flag (K16); **242** and **243** the read-back of 229; **245** where the limit on comments is set.
