# Independent check of the security pass: guards.md, decisions.md, not-met.md (private)

Written on 2026-12-02 by an agent that wrote none of the three files, briefed as their opponent (`check-brief.md`). Not reviewed by a person. On paper: files were read, nothing was run against GitHub, the network, an account or a setting, and nothing was tried.

**State checked.** `guards.md` as of 09:58, `decisions.md` and `not-met.md` as of 10:07 (private record, commit `6c22373`). The last two were rewritten while this check was reading them, after the principal's answers to 229 to 233 (round 93 of the collection). The brief still calls 229 and 230 unanswered; this check uses round 93 as well as rounds 8 and 76 to 92.

## For people

- **66 findings: 14 ways through that are not named, 16 on ratings, 10 on your words, 12 on kinds and "today", 8 contradictions, 6 on what the files owe.** The five that matter most:
- **By the record, strangers can comment on your public trackers today.** `guards.md` no. 18 says they cannot. The limit was set on three forks of the bot; the analysis says of the public trackers "nothing refuses it". One rating leans on the wrong entry (D1, B11).
- **Your answer to 229 is written as an acceptance you did not state:** no detection inside a taken VM, and a rebuilt VM that takes up what the old one wrote. "Rapid" is defined by the agent, and the definition sorts one more point into "accept". Neither reading is put back to you; both pass inside question 244 (C1, C2).
- **"One rule closes it" does not hold as worded.** A commit named at the merge is the head of that moment; your read was at the creation of the pull request. The rating of 108 rests on that rule, which is a proposal (B1).
- **Two ways past "the bot's account cannot write to your repositories" are named nowhere as its limit:** an agent's branch that lands in a repository of yours runs its own workflow there (a risk row of Part 4, missing from `not-met.md`); and the Claude token in every VM is your own account, of which the list keeps "outlives recovery" and drops "may act as the principal on GitHub" (A1, A2).
- **"Most of the twenty decisions cost little in safety" is at odds with the file's own numbers:** eight are rated up, three get a new row at 162 or above (E1). And moving energymanager first puts a VM onto your laptop that shares its checkout, unless the sharing is switched off when it is created: devvm shares by default (A9).
- **How far to trust the three files.** Counts, arithmetic, marks and quotations are right. `guards.md` holds as an inventory; about a dozen of its 44 rows have a kind or a "today" that needs correcting. `not-met.md` holds as a list of what the sheets label; its ten acceptances rest partly on readings of 229. `decisions.md` names the right gaps; of the 13 decisions that carry a value, 11 have one that rests on a proposal, an open point, an argument without a fact, or a single sentence (B1 to B11), so read them for direction, not for the number.

## For agents

Each finding: id; file and place; what is wrong; the fact with its source; what would put it right. "Judgement" marks a judgement. Ways through are named by what is reached and past which guard, without steps.

### A. Ways through that are not named

Searched for in the three files as a guard's limit, under a decision, or as a "not met" point. Where `items-A.md`, `items-B.md` or `today.md` name the way, that is said; those files were not checked.

- **A1. Past guards 9, 28 and 30 by the principal's own hand: an agent's branch that lands in a repository of the principal's runs its own workflow there, with the rights the workflow file asks for.**
  - Place: `guards.md` nos. 9, 28, 33 and the "For people" line "5 of those are one fact"; `decisions.md` "What holds is that the bot's account cannot write to your repositories"; absent from `not-met.md`.
  - Fact: Part 4 §10, first row: "New (the check, A3): an agent's branch pushed to the principal's repository runs its own workflow with rights it sets"; what remains: "a push by habit, as for all ten pull requests so far; the rule is not tried". Check of Part 4, A3: the rule set of item 126 lets a fast-forward push through. Check of Part 6, A3: the same holds for any copy of VM-written git content that the host pushes to a repository of the principal's.
  - Wrong: the sheet's row is not labelled "Not met", so `not-met.md` has no point for it. Guard 33 names "an agent's branch on upstream" as protected by "Rules on `main`", kind "barrier (GitHub)", although the rule that would do it is "to try". Guard 28 says "Today: yes" for "a pull request's head is on the fork" (see D7).
  - Put right: a point in `not-met.md`; in `guards.md` a limit on nos. 9 and 28 ("holds only while no branch a VM wrote is pushed to the principal's repository by anyone"), and guard 33 marked as resting on a rule not tried.

- **A2. Past the edge of the bot's account through the Claude token: every VM holds a credential of the principal's own Claude account, also in the design.**
  - Place: `guards.md` "Every barrier against text that turns an agent sits at the edge of the bot's account or of a VM" and no. 13; `not-met.md` N20; `REPORT.md` "a taken VM then reaches one fork for 30 days".
  - Fact: Part 6 §14, first row, what remains: "not known whether it is open today; if it is, it also spends the week and may act as the principal on GitHub". Check of Part 6, A1: the documentation quoted there says such tasks act through "your connected GitHub identity". `whole.md` §2: "Per VM: … a Claude token"; §6 puts cloud sessions and scheduled tasks outside the design (D 62: 153).
  - Wrong: N20 keeps "would outlive every recovery step" and drops "may act as the principal on GitHub" and "spends the week". The summary sentences rest the whole design on the bot's account, while the second credential in each VM belongs to the principal and its reach is the open question of issue 7. Judgement: until that look is done, "one fork for 30 days" is not known to be the reach of a taken VM.
  - Put right: N20 with the sheet's full "what remains"; a limit on guard 13 ("the Claude token is the principal's account in the VM; what it reaches beyond model requests is not known"); the report's sentence made conditional on the look.

- **A3. After a flag, a rotation or a rebuild, a copied Claude token goes on working; nothing in the design ends it.**
  - Place: `guards.md` no. 14 ("ends whatever settled in a VM … barrier (the old machine is gone)"), no. 41 ("delete its token at once"), no. 10 (the end date is GitHub's only).
  - Fact: Part 2 §9, row F18: "the Claude token lives a year unless removed by hand". Check of Part 2, A14: a rotation "adds a live token each time unless the old one is revoked, which the sheet does not know to be possible". Check of Part 6, A2: "the pause stops the machine, not the credentials". Check of Part 1, A10 and of Part 6, A11: the SSH host key of a VM is kept across its re-creation (in `items-A.md` as I3-h, not in the three files).
  - Wrong: guards 14 and 41 are stated without these limits. `not-met.md` N15 mentions the year only as "today".
  - For the other side: row 20 of the analysis records that each such token "shows as its own entry" in the account's list, "so one VM's token can be revoked alone" (the principal, 2026-11-27). So the step exists; it is by hand and no guard names it.
  - Put right: limits on nos. 14 and 41 ("its token" means both tokens; the Claude token ends only by the principal's hand in the account's list); a line under N15 that the per-VM Claude token has no end date in the design.

- **A4. What a VM can reach over the network, as opposed to what it can send out: services on the workstation, other VMs, the surrounding network under the workstation's address.**
  - Place: `guards.md` no. 1 ("barrier (the host holds the wall)", Today "part" for the shared checkout only), no. 12; `not-met.md` N15, whose acceptance names only what "can leave unseen".
  - Fact: check of Part 1, A11 and A16 (both marked there as judgement, not checked on a host): all VMs sit on one virtual network; a VM is behind the workstation's address; "The table in section 2 has no row for this crossing". The skeleton lists "the network a VM may reach" under Part 1.
  - Wrong: the three files treat the open network as a way out only. It is also a second way from VM to VM beside the fork (which the answer to 229, "rapid spread beyond the VM", is about) and a way to the workstation that does not pass guards 2 to 5.
  - Put right: a limit on guard 1; N15 split into "sends" and "reaches"; the check that would settle it named in `for-a-later-pass.md` (whether guests on the VMs' network reach each other and the host's listening services).

- **A5. Guard 42 is itself a way onto the workstation: what the host pulls from every VM is text and size a VM chooses.**
  - Place: `guards.md` no. 42 (way in "E" only; Today "part: pulled"), no. 3 ("Work leaves a VM only by a push to the bot's fork").
  - Fact: Part 1 §5, first row, what remains: "a Claude session on L0 reading notes pulled from a VM". Check of Part 6, A4 (no size limit on the fetch), A8 ("nothing says who reads it or with what") and A10; Part 6 §14 "New (the check): the recovery as a way to do harm … a full disk on L0 pauses VMs".
  - Wrong: the pull exists today by the file's own "Today" entry, so this is partly a state of today; `today.md` has no line for it. Guard 3 and guard 42 contradict each other (E5). With question 235 (a candidate tried "in your own session") the principal's session on the workstation is in play as a reader.
  - Put right: way in "T" on guard 42 with the limit named; the state reported under `today.md` by the writer (not this check's to decide).

- **A6. Text an agent wrote gains the principal's standing when the principal posts it.**
  - Place: `guards.md` no. 16 ("counts only if every edit is theirs") and no. 28 ("opens it from a ready link"), both without this limit; `decisions.md` G14 ("the principal quoting the AI's part").
  - Fact: check of Part 3, A1: such a text "has the principal as author and no foreign edit. It passes the rule". Part 3 §10, row F31, what remains: "a draft posted without its mark; what the principal pastes". `whole.md` §4: the ready link "carries the agent's draft".
  - Wrong: the rule of guard 16 tests the author, and three decided habits put agent-written text under the principal's name (the ready link, the quoted AI part of a review, the paste of 122). No file names it.
  - Put right: a limit on guard 16; the link named under guard 28 with way in "P" (a VM chooses what the link names).

- **A7. An answer of the principal's is bound to nothing around it; a typed pointer fixes a place, not a content.**
  - Place: `guards.md` nos. 15 and 16; `not-met.md` N4 (covers the principal's own text only).
  - Fact: check of Part 3, A2 (the question, issue text or title can change after the principal's "yes"; "The bot editing the bot's text trips no rule") and A3 ("The line fixes a pointer, not a content"). Part 3 §10, row F31: "an issue changed between the principal's reading and the session's". `items-B.md` mentions "first seen" three times; the three files do not.
  - Wrong: N4's proposed acceptance ("what counts is said at the terminal") does not cover it: the terminal line "do as issue n describes" is said at the terminal and still takes its content from text every VM of the fork can change.
  - Put right: a point in `not-met.md`, or N4 widened to "the principal's word on a tracker and anything a terminal line points to there".

- **A8. G4 with G7: the approval that an unattended run reads "by its intent" exists only inside the VM.**
  - Place: `decisions.md` G4 ("detects: the note … it is the VM's own word") and G7; `not-met.md` N5 ("falls").
  - Fact: Part 3 §10, the row N5 is taken from, what remains: "any process of the VM's user can type at the terminal". Check of Part 3, A6: "'starts only work that was authorised before' needs a record of the authorisation that no VM can write … The sheet names no carrier." `RESUME.md` line 68 hands "an outside record of approvals typed in a VM" to Part 5. Guard 39 records output only and misses detached hours.
  - Wrong: G4 names the note as self-report but not the approval it cites. With N5 struck, nothing outside a VM shows what was approved before a run, so a note can cite an approval that was never given and no record contradicts it.
  - Put right: named under G4 ("Detects") and kept in `not-met.md` as what stays of N5 (see C4).

- **A9. G16 with guard 2 as it is today: the energymanager VM would be made by a devvm that shares the checkout by default, on the principal's laptop.**
  - Place: `decisions.md` G16 (after: 4/7/8) and "For people"; `REPORT.md` lines 8 and 9 (T1 as the first piece of the plan, the unsharing as the second).
  - Fact: `guards.md` no. 2, Today: "devvm shares by default; its issues 2 to 8 are not built"; no. 5: "devvm reads `.devvm/` from the current checkout". `today.md` T2 rates a VM that shares at 4/10/8 on rows 22 and 23. `whole.md` §1: "to try: devvm on WSL, otherwise a dev container".
  - Wrong (judgement): in the proposed order the move makes the laptop a host of a sharing VM, which is T2's state on the machine T1 is about, unless the VM is created with the sharing switched off (Part 6 line 142 names the setting, `DEVVM_SHARE_WORKSPACE=0`); no file of the pass says so for this move. The "after" value of G16 assumes a VM that shares nothing, and a VM at all.
  - Put right: G16's "after" stated for three cases (a VM that shares nothing; a VM by today's devvm; a dev container), and the order in the plan argued with that.

- **A10. A stop or a narrowing on a tracker can be used to halt or steer sessions.**
  - Place: `guards.md` no. 16 ("a stop is honoured") without a limit.
  - Fact: `whole.md` §3: "a stop or narrowing in it is honoured". Check of Part 3, A5: a narrowing "read as 'followed' … steers"; every forced stop "ends in a question at the principal's terminal, asked by a session that has just read the attacker's text".
  - Wrong: not named. With guard 18 standing, the party is a VM of the same fork, not a stranger; after the limit lapses it is anyone. It bears on question 240 (what a false alarm costs), which prices rebuilds only.
  - Put right: a limit on guard 16.

- **A11. A tool that is unpinned by decision is installed in every VM.**
  - Place: `guards.md` no. 34 lists plugins pinned and Claude Code on `stable`, and leaves out the third item of the same sentence.
  - Fact: `whole.md` §4: "plugins pinned by commit in Werkstatt, Claude Code on the `stable` channel, OpenSpec at its latest" (D 50: 127, 128; D 51: 132). Check of Part 6, A12: an unpinned package at enrolment "comes back at every reset". "OpenSpec" occurs in none of the files of `security-pass/`.
  - Put right: named in guard 34 as its decided exception, way in "C".

- **A12. The outside review (guard 36, and the review question 237 leans on) can be scoped by the party it reviews, and its report returns as the principal's word.**
  - Place: `guards.md` no. 36; `decisions.md` G6 and G20 ("a review by a party that did not write it").
  - Fact: check of Part 7, A2 ("the route at hand is the principal's paste at a terminal, and by 122 a paste counts as the principal's word") and A3 ("Who writes the reviewer's brief is not said"); Part 7 §10 rows "A reviewer's report returns as the principal's word" and "A reviewing model is steered by what it reads".
  - Wrong: the three files count the review as what settles G6 and G20 and name none of its limits.
  - Put right: two limits on guard 36. It holds for this check too: its brief was written by the session it checks.

- **A13. The watcher and the recording can be kept from seeing, and the recording shows only what a VM chose to draw.**
  - Place: `guards.md` nos. 37 and 39 ("a record no VM can rewrite"; Today "it would miss hours detached in `screen`"); "For people": "Until the watcher and the recording exist, a failure … inside a VM shows only if you look".
  - Fact: Part 5 §8, row F63, what remains: "sessions without the principal's terminal (unattended runs; a session that goes on after the terminal closed); what the tool does not draw; … after a turn, what the VM chose to show". Check of Part 5, A5 (one VM can stall the round) and of Part 2, A7 (a shared quota).
  - Wrong: the "For people" line implies that with both built a failure inside a VM shows. By the sheet it does not for unattended runs (G4, G5) nor for a taken VM. `not-met.md` N10 covers the time between rounds, not a round that a VM keeps from completing.
  - Put right: guard 39's limit in the sheet's words; the "For people" line cut back.

- **A14. G5 covers a ping to the principal only; the same act reaches other people.** Judgement.
  - Place: `decisions.md` G5; `not-met.md` N17.
  - Fact: round 76, 170: the guards are against tricking "an agent (or a human, for that matter)"; 171: in modama-rdm colleagues merge. That a mention on a public fork notifies any named account is from memory, not checked.
  - Wrong: a ping that asks a colleague to act (to merge, to run something) is not rated or named; G15 counts the colleague's merge as the second approval.
  - Put right: one line under G5 and G15; the lookup named for a later pass.

### B. Ratings that rest on air

All in `decisions.md` unless said. Scale: `../fmea-review.md` lines 9 to 13.

- **B1. G2, "after, with a merge that names the commit 4/9/3 = 108", and "One rule closes it" ("For people"; `REPORT.md` "108 with the commit named").**
  - Wrong: the value rests on question 234, a proposal; and the rule as worded does not close the gap it is credited with. G11 puts the read at the creation of the pull request; a commit named at the time of the merge is the head of that moment, not the commit that was read.
  - Fact: check of Part 4, A4: "the id pasted there has the same weakness as A1 way 2 unless it comes from the page that was read"; A1 way 2: a review made without a commit id "defaults to the most recent commit"; A2: every inline reply makes such a record. How the merge command learns the commit that was read is open (P16 in `stepback/for-the-security-pass.md` §4).
  - Put right: D 3 only for "the id is taken when the read is done, from the page that was read"; otherwise D 7 as with the button. "Closes it" reworded; question 234 says where the id comes from.

- **B2. G1, "after 3/6/7" and "by the sheets 3/6/4".**
  - Wrong: D 7 ("only if someone looks") assumes the record is kept outside the VM. Who keeps it is open (`guards.md` no. 20: "self-report if the VM does"; `whole.md` marks it [O]). If the VM keeps it, a hostile reset is in no record, and the file's own "Higher" says it "looks like the owner's own rebuild": the scale's 9. D 4 "by the sheets" rests on the watcher's rules, which `whole.md` §2 and §5 mark [S].
  - Also: the "Lower" argument (a commit under another VM's key is still checked) is answered by the "Higher" one (the old commit carries the owner's signature; check of Part 2, A4).
  - Put right: two "after" values, by who keeps the record; the "before" value marked as resting on [S].

- **B3. G5, D 4 before and after.**
  - Wrong: contradicts the same entry ("Nothing tells a ping of a turned VM from an honest one: sender and kind are the same") and the scale (4 "a visible step a person sees"; 7 "only if someone looks"). The same property gives D 7 under G2.
  - Put right: D 7, or the argument why the person who is being tricked is the one who notices.

- **B4. G6, P 2 "after" for rows 22 and 23, against G13's P 4 on the same row.**
  - Wrong: G13 raises P to 4 because a candidate tried on the workstation "would be the regular procedure, not an unusual step". The merge command handling a VM-written branch on the workstation at every merge is a regular procedure too, with one tried fact against it (check of Part 2, A13). The entry gives no reason why one is 2 and the other 4. The "Lower" argument "no bot uses it" says nothing about the principal using it.
  - Also: "by the sheets 1/10/8" rests on a review whose time is open (`guards.md` no. 36: "when is O").
  - Put right: one P for both with the argument, or the difference argued from a fact. Judgement.

- **B5. G4, the "Lower" argument "the acts that cannot be undone are outside the token's reach (guard 22)".**
  - Wrong: contradicted in the same set of files and in the analysis. `not-met.md` N4: "one edit voids a text for good, a deletion removes it" (a VM's token, tried 2026-12-01). Row 36: an issue, comment or pull request "on the bot's public forks is public at once" and "hard to take back". Row 38: private text in a public place. G1: dropped branches.
  - Also: "Recovers: by the rule's own condition, the act is reversible" is the condition the entry's own "Higher" says is judged by the party that fails. The H part ("no value of its own") gives no higher, lower or what would settle it, although the rule gives a hostile act the look of an honest stretch, which under G2 raised P by one.
  - Put right: the argument dropped or replaced by a fact; the H part argued in four parts, or said to be not rated.

- **B6. G8, "Lower: no reader VM exists; the first trial waits".**
  - Wrong: "not built" is used to rate lower in a value defined as "if built" (the file's own rule under "How to read a rating"). S 7 is given although the entry's "Higher" names "a pasted token": a recording can show the principal's Claude token, the scale's 8 (check of Part 5, A7: "tokens and the principal's words").
  - Put right: the argument removed; S argued against 8.

- **B7. G13, E, row 46: "today 5/6/4 … after 5/6/3. Why: a trial before the merge is a visible step more".**
  - Wrong: one part of four, no fact. By the scale a visible step is 4, which is today's value; the independent review of row 46 has D 5 ("after a release nothing reports back"). Who runs the trial is not said; if the agent does, the result is its own report (check of Part 1, A19: "the branch's own code produces the result and the exit status").
  - Also: "For people" says the trial "is safe in a VM"; "For agents" says "bounded by what that VM holds". The second is the claim the sheets support.
  - Put right: D 4 kept, or argued; "safe" replaced by the bounded form.

- **B8. G14, "today 2/6/4", and `guards.md` no. 24 "Today: yes".**
  - Wrong: P 2 and the "yes" are argued with "From memory, not checked: a token of that kind cannot write to a repository of another owner". It is marked, but not as "No fact; assumption", so a search for assumptions misses it; and `guards.md` states the result without the mark. S 6 has no argument, for a post in another project under the principal's bot.
  - A fact was at hand and is not cited: the runbook quotes the token's own page, "This applies to all current and future repositories you own. Also includes public repositories (read-only)." (`design/runbooks/agent-account.md`, step 0). Whether "read-only" covers comments on another owner's tracker is not said there.
  - Put right: the quote in place of the memory; what it leaves open named as the lookup.

- **B9. G15, "Lower: … a colleague merging it, the merge is a second person's approval".**
  - Wrong: rests on a practice the principal described as not followed in the stretch in question. Round 76, 171: "We try to follow four eye principle … but we had a long stretch of new development … There, maintainers merged their own PR since we wanted to move quickly, and we'd rather test in testing what it does than stare at large volumes of code." `not-met.md` N6 repeats it as a fact: "Where colleagues merge (G15), their merge is the second approval."
  - Put right: "Lower" marked as "No fact; assumption: the four-eye practice is followed for an agent's pull requests"; N6's sentence made conditional.

- **B10. G16, "after (in a VM) 4/7/8 = 224", and "For people": "that is the gain: from 320 today to 224".**
  - Wrong: (1) the value is for a VM; the decision's own words allow a dev container ("TODO try devvm on WSL … Otehrwise devcontainer", round 88, 215), which `guards.md` no. 35 calls "as thin as the container". (2) It assumes a VM that shares nothing (A9). (3) "P and D do not change with the move", while the entry's own "Loosens" says the key is unlocked by hand today and a VM would hold it. (4) S 7 has no step in the scale for a machine in the principal's home on which the account "counts as root"; the answer to 232 was about "a wrong command to the devices", not about that machine and what it reaches. (5) The gain is stated as a difference of products, against the scale's note "The order is more trustworthy than the values".
  - Fact for S: the walk-through of energymanager quotes the principal's acceptance of 2026-11-23, "the PC is not critical, the account holds no credentials" (`walkthroughs/wt-05-…md`, W05-18). That supports a lower S and is not cited.
  - Put right: values per case; S argued with that quote or marked as assumption; "For people" without the product difference.

- **B11. G18, H, row 5 unchanged because "the one class that needs no foothold, text a stranger posts, is held by the limit today".**
  - Wrong: the limit is on the bot's forks. Row 9 of the analysis: "On the public trackers: nothing refuses it"; row 5: "the public trackers accept comments from any GitHub account". Text fetched from the web (row 54, P 4) needs no foothold either and no limit holds it. So the reason given for "no change" does not stand (see D1).
  - Also, E, row 38 "after 4/6/5": one part of four. What stays private after the publication is the sharper part (the states of today in `today.md`; the weaknesses of a third party's plugin, kept private by round 83, 205), so "a slip discloses less" has an argument against it that is not weighed.
  - Put right: row 5 argued from where the limit is; row 38 in four parts.

- **B12. G3, "no value changes … Lower: the principal reads the clean series … Why: the read covers the merged content either way … Settles: nothing needed".**
  - Wrong: no fact. It is an assumption about the principal's reading of a resubmitted series that the VM reports as "the same end result"; 168 says "possibly before merging", 178 "coarsely review upon creation". The comparison from outside is only proposed (`for-the-plan.md`).
  - Put right: "No fact; assumption: a resubmitted series is read like a new one"; "Settles": the tree comparison made outside the VM.

- **B13. The deferred Workflows right: "Rows F4 (2/6/5 = 60) and F30 keep their values. With G1 a pushed and removed workflow file is less visible".**
  - Wrong: the second sentence is an argument to raise D of row 4, stated and not applied.
  - Put right: the value moved, or the reason it is not.

- **B14. "How to read a rating": the sorting of H ratings into "episode" and "taken VM".**
  - Wrong: no argument per rating and no fact. G1, G2 and G12 are sorted under a taken VM "where the way needs the VM's token, key or patience". A session of the VM uses the token in ordinary work (Part 2 §9, F18: "root in a VM reads every credential there"), so an episode is enough for a late push or a reset. The principal called the episode "the more probable one" (round 93, 229); sorting the pull-request gap under the less probable scenario makes it look rarer than the words allow. The file then says the sorting changes no P.
  - Put right: the sorting argued per rating, or dropped; a sentence that the answer to 229 changed no value.

- **B15. "Today" values are the analysis's own, also where its independent review disagreed.**
  - Fact: `../fmea-review.md`, "Independent review" lines: row 3 "P 4; 'no turned VM is known' proves nothing at D 8"; row 34 "P 4"; row 22 "P 3 until the principal says whether a machine with their rights handles the bot's branches"; row 46 "D 5". Row 3's P 3 has "no incident recorded" as its argument to rate lower.
  - Wrong: G1, G2, G6 and G13 measure a decision's effect from these baselines without saying so (`today.md` T4 says it for row 34 only). G2's "P rises to 4" is the value the review already gave for today.
  - Put right: one line per affected rating, or a note under "How to read a rating".

- **B16. Values or "no change" without the four parts.** G4 (H), G9 ("Higher: none found", no why), G10 (no why, no settles), G12 (E, row 47), G13 (E), G14 (E, 4/6/4), G17 and G19 (no settles), G18 (E), and the five leans, of which two say "No value now" and none has a value before and after. `SECURITY-PASS.md` §4 asks for "a rating before and after, argued as the format asks" for "the decisions G1 to G20 and the leans" (see F2).

### C. The principal's words

- **C1. The answer to 229 is written as an acceptance the principal did not state.**
  - Place: `decisions.md`, top ("what happens inside is not guarded"); `not-met.md` "For people" ("I read your sentence … as: that is accepted") and N9 ("A, in the principal's words of 229 … Accepted is that nothing sees it inside"), N12.
  - Words: "(a) we guard against rapid spread beyond the VM it holds." (round 93). The sentence says what is guarded. It does not say that the inside of a taken VM is accepted, and it is about reach; round 8 names "good detection if/when things turn south, limited reach, and recovery" as separate aims.
  - Wrong: the reading drops detection inside a VM (N9) and empties the recovery (N12: the rebuilt VM takes up what the old one wrote, against "A suspect VM is rebuilt, never cleaned", `whole.md` §6) on the strength of a sentence about spread. Round 93 says the reading is "Read back with the report (item 242)"; question 242 as put in `REPORT.md` is a choice about commits between VMs of one fork and reads neither point back. Both then pass inside question 244, ten acceptances in one answer. N9's "in the principal's words" attributes the acceptance to the principal.
  - Put right: the reading as its own (a)/(b) question ("inside a taken VM: no detection wanted for now / detection stays an aim"); N9 and N12 worded as the pass's proposal.

- **C2. "Rapid" is defined by the agent, and the definition decides what is accepted.**
  - Place: `not-met.md` N3 ("It needs the other's own step and is the slow path"), "For people" ("acceptance of the slow one"); `decisions.md` G12.
  - Words: "rapid spread beyond the VM it holds". Round 93, "Read for its form": "'rapid' is read as spread that needs no further step of a person or of an agent that is not turned". That is the agent's.
  - Fact against "slow": sessions "read the trackers at the start of work" (row 5 of the analysis), without a step of a person. Judgement: by the definition every way that passes through another agent's routine reading counts as slow, however soon it happens.
  - Put right: the definition read back; N3 under Q until then.

- **C3. G6, "Loosens: … the identity pieces reviewed by a second provider 'once before the first reliance'", is written as decided.**
  - Words: 176: "yes sounds good", to an either-or question (the step back's check, round 88, already found this). 224, the read-back: "we can do both, no specific opinion. Just not a bot doing that before proper review and test." `whole.md` §4: the review "stays wanted (round 26)".
  - Wrong: the principal's own sentence rules out a bot's merge before review and test. That the principal's own use of the merge command may come before the second provider's review rests on a short yes and on "no specific opinion", which `SECURITY-PASS.md` §5 says are not decisions in the wording of the question.
  - Put right: G6 says so; question 237 is named as the read-back of this point.

- **C4. N5 and G7: more "falls away" than 173 covers.**
  - Place: `not-met.md` N5 and "Fallen away (173): proof that an approval or a login is yours"; `decisions.md` G7 ("Loosens: … requirement N41").
  - Words: question 173 was "the home laptop as a terminal of the principal's" (collection, line 1912); the answer: "Let's not look into defending against my access being compromised … if I can log in as me, that's me." Round 76 records what goes with it: "What in the sheets rests on telling the principal's terminals apart (the recorded login at the home laptop)".
  - Fact: the sheet's row that N5 copies has as what remains: "any process of the VM's user can type at the terminal" (Part 3 §10). That is not the principal's access being compromised, and it is input, where F52 (named as what stays) is what a VM shows.
  - Put right: N5 "falls in part": telling the principal's logins apart falls; an approval typed by a process inside the VM stays (A8).

- **C5. G3 credits a lean as a tightening.**
  - Place: `decisions.md` G3, "Tightens: the old branch is kept and the new one compared with it".
  - Words: "maybe work in a `*-draft` branch, and create a new `*-clean` branch …?" (round 77), recorded there under "Proposed by the principal, not decided"; `whole.md` §3 marks it "[L 77; taken up in round 78 by the agent's reading]". G1 in the same file does it right ("if the `*-draft` lean is followed").
  - Put right: "would tighten, if the lean is taken up".

- **C6. G4 and guard 21 are firmer than 172.**
  - Place: `decisions.md` G4 ("stretching within the intent is now the rule"); `guards.md` no. 21 ("An unattended run is walked through dry and its acts approved before").
  - Words: "Ideally one should do a dry run walkthrough …"; "it depends on the case: If it is reversible and reasonably safe, and generally has been approved before, it might be OK to not be super literal … in such a case where the scope of an approval wasn't 100 % clear." `whole.md` §3 keeps "ideally".
  - Wrong: guard 21 turns an ideal into a guard that exists ("Today: practice"). G4's E rating takes P 6 from "now the rule", where the words give three conditions and "might be OK" for an approval whose scope was unclear, not for an act without one.
  - Put right: "ideally" kept in guard 21; G4's P argued from the conditions.

- **C7. The top of `decisions.md` on 232: "not damage or a hazard".**
  - Words: "(a). Barriers against (b) are a separate layer there, e.g. maintenance settings in the device that I can only change on the screen …". The principal did not say that damage cannot follow; they said another layer holds against it. The same answer goes on: "still severe consequences and damage (not physical, but data) one can measure in €€€ -- that's why I am so cautious."
  - Put right: as round 93 records it: "costs discomfort and money; barriers against damage are the devices' own".

- **C8. Acceptances that change a rule the principal decided, or that the principal was not asked about one by one.**
  - N4: `whole.md` §3 has, as decided (D 42: 108, 109; D 44: 111, 117), that the principal's text on a tracker counts under a condition and that "a stop or narrowing in it is honoured". The proposed acceptance says "what counts is said at the terminal … and a stop is given there too". That replaces a decided rule and leaves a run without a terminal with no stop from outside. The principal, 167: "GitHub worked well to add inline comments and questions for the agent."
  - N15: "what is accepted" names the checkout and two tokens. By the same files a VM can also read its private notes, named data folders (guard 3), the key for the automation PC (G16) and, in a reader, recordings. "today the principal's" reads as if the per-VM Claude token of the design were not the principal's (A2). The principal on data, round 93: "damage (not physical, but data) one can measure in €€€".
  - N17: "no VM works on a repository where others merge, except modama-rdm" is a new rule inside an acceptance, against the lean of 178 (a project like LiberTEM forked as the bot).
  - All ten go to one question (244, lean (a)). The report names the weakness itself; by `SECURITY-PASS.md` §5 a short yes to it would not count.
  - Put right: N4, N15 and N17 as questions of their own; the rest one by one if the principal says so.

- **C9. `guards.md`, "Named as outside the design, so no guard", lists points the design owes.**
  - Fact: `whole.md` puts only cloud sessions and scheduled tasks outside (D 62: 153) and the proof of a login (D 76: 173). "The spend of unattended runs" is "(round 25): not met" there and is the principal's own requirement (`not-met.md` N14 says so). "What a VM sends over the network", "other people's repositories" and "machines the layers do not name" are "[O]" and "not met as it stands" in `whole.md` §8.
  - Wrong: four open points, one of them a requirement, are filed as out of scope.
  - Put right: two headings, "outside by decision" and "open, no guard yet".

- **C10. Smaller points.** G9, "Tightens: no second machine holds a first one's token", states the effect of "no copy"; the words are "Let's defer copy, unless we identify that we need it" (the step back's check found the same). G14's heading has "later posted by `uellue-bot`" as part of the decision; the words are "In the future, once everything works smoothly, I'd like uellue-bot to post it". G7 says "Named as accepted: … (S 10)"; the words are "Let's not look into … for now", a decision not to look, without a severity. Guard 8 names "a VM"; the words allow "Otehrwise devcontainer" (D5). G17 quotes "the release notes say which it was" with "(round 87)" as if the principal's; it is the agent's reading of round 80, to which the principal said "196 sounds reasonable!".

### D. Barrier and safeguard; "Today"

All in `guards.md`. Glossary: a barrier is "enforced where no session it restricts can change it"; a safeguard is "within the agent's reach".

- **D1. No. 18 names the wrong trackers, the wrong kind of setting, and a "yes" the record does not give.**
  - Entry: "Strangers cannot comment on the public trackers for now | … (F5, F9) | barrier (a setting of the account) | P 81 | yes".
  - Fact: the limit is a setting of each repository, "Set by the principal on the bot's three public forks on 2026-11-26" (`design/runbooks/agent-account.md`, step 0). Row 9 of the analysis, whose subject is the public trackers: "On the bot's forks: the interaction limit … On the public trackers: nothing refuses it." Row 5: "the public trackers accept comments from any GitHub account". Whether forks made after 2026-11-26 have it is not in what was read. `whole.md` has no line on this limit and no mark "P 81" (E4).
  - Wrong: by the record a stranger can comment on the public trackers today; F9 is not protected by this guard. `decisions.md` G18 and G14 lean on the entry (B11).
  - Put right: "the bot's forks that had it set on 2026-11-26; per repository; the public trackers are open"; Today "yes for three forks, not known for later ones".

- **D2. No. 24 is called a barrier; two of its three parts are safeguards, and the third is a different fact from the one it is counted under.**
  - Fact: "Upstream the agent is a helper, recognisable as AI" is a rule the agent applies. The barrier part ("while the bot has no rights there") is argued in `decisions.md` G14 "From memory, not checked" (B8 names the quote in the runbook that would carry most of it). It concerns other owners' repositories and the token's kind, not the bot's missing rights on the principal's repositories (nos. 9, 22, 28, 30), so "5 of those are one fact seen from five sides" counts it in wrongly.
  - Put right: kind split as in no. 19; the source named in Today; "4 of those are one fact".

- **D3. No. 22, Today "yes for the plugin; the automation PC is apart", leaves out what the record says about deployments.**
  - Fact: round 76, 170: "with Crawler, it turns out that agents are extremely good at managing and also analysing a deployment, finding and fixing issues". For the automation PC the agent's account is in the `docker` group (`decisions.md` G16). For the plugin, users follow `main` (no. 32, Today), so the merge is the release.
  - Wrong: "Release, deploy and publishing are the principal's, by hand" (D 44: 114) is, by the record, not the state for two of the three lines of work the record names (the plugin, the crawler, energymanager).
  - Put right: Today per line of work; the crawler's deployment named.

- **D4. No. 3 is called "barrier once built" for three things of which none is a limit on a VM.**
  - Fact: "Work leaves a VM only by a push to the bot's fork" cannot be enforced while "the machine's network stays open" (Part 1 §5) and the agent is root. "Files copied on request" is the principal's act at an agent's request (check of Part 1, A6 and A18). All three are marked [S].
  - Put right: "a barrier on what the workstation takes in, once built; no limit on what leaves"; way in "P" added.

- **D5. No. 8, "barrier (the VM)", for a decision that allows a dev container.** Words: "TODO try devvm on WSL … Otehrwise devcontainer" (round 88, 215). No. 35 calls a container "as thin as the container". Put right: kind "barrier if a VM; thinner if a container; to try".

- **D6. No. 13, Today "no full login in VMs", is wider than the record.**
  - Fact: the analysis speaks of one VM ("full login out of the VM", `../fmea-review.md` line 14; row 1: "full login removed; the session runs on the inference-only token"). Row 20: on 2026-11-27 the principal "logged out of all of them", which is a state of that day. Part 2 §9, row F20, what remains: "whether the account lists them". The principal on 233: "nothing that I know of".
  - Also: "never an e-mail connector" is held today by a setting "in a file the agent owns (safeguard)" (row 1) and, for a VM on a token, by the token's kind (Part 2 line 141). The entry says "barrier by absence" for the whole.
  - Put right: "none known since 2026-11-27; not looked at"; the connector part split.

- **D7. No. 28, kind "barrier" and Today "yes", for three things of which one is GitHub's refusal.**
  - Fact: "The agent never merges" is the barrier (the bot has no right). "A pull request's head is on the fork" and "the principal opens it from a ready link" are the principal's practice. For the second, the record's last word is Part 4 §10: "a push by habit, as for all ten pull requests so far", and the analysis's review of row 22: "upstream has a branch `kaizen-0.6.2`".
  - Put right: kind split; Today "the right: yes; the head on the fork: a practice since the ready link, earlier pull requests had their head upstream".

- **D8. No. 25 is called a safeguard where, by the record, the session cannot change it.**
  - Fact: for a VM on a token, "It can't establish Remote Control sessions" (documentation quoted in Part 2, line 141), and tried: "`/remote-control` refuses it" (row 1 of the analysis, 2026-11-27). That is out of the session's reach. For a VM with a full login it is a default the agent can change.
  - Put right: "barrier by the token's kind in a VM on a token; safeguard in a VM with a full login".

- **D9. No. 40, "A reader VM that holds nothing | barrier by absence", without its limit.** By D 76: 177 it is given recordings; it holds a Claude token and has a network (check of Part 5, A7: "'Holds nothing' … is no longer true once L0 copies records in"). `decisions.md` G8 and `not-met.md` N11 say so; the row does not. Put right: "by absence until it is given a recording".

- **D10. Nos. 32 and 33 are barriers that rest on a rule not decided or not tried.** No. 32: "once a rule lets only the principal move it"; `whole.md` §4 has the branch as decided and "Rules on `main`" as "a to-do". Part 4 §10: "a rule to try … the rule is not tried". The eval gate of no. 32 is run and reported by agents, a safeguard. No. 33: since GitHub already refuses the bot's push (no. 9), the rule restricts the principal and workflow tokens; whether it stops the second is "Not checked: not tried" (check of Part 4, A3). Put right: both marked "barrier if the rule to try holds".

- **D11. The way-in column leaves out "P" where the guard is the principal's own act on something a VM made.** No. 2 (Part 1 §5: "the principal checking out a bot branch on L0 by hand"), no. 5 (check of Part 1, A1 and A18: the principal names the remote), no. 28 (the ready link), no. 41 (Part 5 §8, "New: the principal made to act"). The principal's answer to 230 keeps this way in scope. Put right: "P" added to the four.

- **D12. A "Today" entry dated later than its source.** No. 1: "most share a checkout (Part 6, 2026-12-01)". Part 6 line 142 gives its own source: "most share a checkout, round 30". The state is as old as round 30; `today.md` T2 cites rounds 27 and 30. Put right: the round, not the sheet's date.

- **No entry was found that states a check made in this pass.** The header says nothing was checked, and the entries that say "tried" (no. 16) cite the record.

### E. Contradictions and counts

The counts are right; see "What holds". The contradictions:

- **E1. `decisions.md`, "For people": "Most of the twenty decisions cost little in safety", against the file's own ratings.**
  - Fact, from its entries: the value "after" is above the value before for eight decisions (G1 72 to 126; G2 81 to 252, or 108; G4 72 to 180; G5 108 to 144; G6 80 to 160; G12 as G1; G13 for a hostile party 160 to 320; G14 48 to 96). Three more get a new row at 162 or above (G8 189, G15 162, G20 210). Six change nothing (G3, G7, G9, G10, G17, G19).
  - Also: the six it names as "inside the bot's forks" include G1 and G12, which it rates up, and G9 and G17, which are not about the forks (a copy of a VM; the gate of a release to users).
  - `REPORT.md` repeats the sentence. Put right: the sentence replaced by the count.

- **E2. `decisions.md` takes "today 2/10/8" for rows 22 and 23 (G6, G13); `guards.md` and `today.md` say most VMs are not in that state.**
  - Fact: `guards.md` no. 1: "most share a checkout"; `today.md` T2: "For those VMs the same row is 4/10/8". The analysis's 2/10/8 is argued with "This VM shares no folder with its host".
  - Wrong: G13 presents a candidate tried on the workstation as taking the row from 160 to 320. By T2 the row is at 320 today for most VMs.
  - Put right: "today" given for both kinds of VM.

- **E3. `not-met.md` N2, the proposal of question 242: "the check sits in the receiving VM, which the pushing VM cannot change. Cost: nothing after set-up".**
  - Against "cost nothing": `decisions.md` G10 (a fix by the principal in GitHub's editor puts a commit under another signature on a VM's branch), the cluster M2 ("Real branches carry the principal's own commits …", `stepback/for-the-security-pass.md` §3), check of Part 2, A8 (applied suggestions, "Update branch"), and 187 ("Rebase as needed"), which `REPORT.md` itself gives as the argument against.
  - Against the wording: a check in the receiving VM is within the receiving session's reach, a safeguard by the glossary. It holds against a pushing VM and not against text that reaches the receiving one (N3).
  - Put right: the cost named; "safeguard" said.

- **E4. `guards.md` says it is written "from `stepback/whole.md`" with marks "as in `whole.md`"; no. 18 and its mark are not there.** `whole.md` has no line on the limit on comments and no mark "P 81". The guard comes from the record (the runbook, rows 5 and 9). Put right: the source named in the row.

- **E5. `guards.md` no. 3 against nos. 39 and 42.** "Work leaves a VM only by a push to the bot's fork" [S]; the host also pulls the private records from every VM [D 34: 97; D 62: 154] and records terminal output [D 57: 141]. `whole.md` carries the first in §1 and the others in §5 and §6 without joining them; the pass repeats the sentence as a guard. Put right: no. 3 names the two decided exceptions.

- **E6. "One fork for 30 days."** `not-met.md` N1 ("with it the reach is one fork"), `REPORT.md` ("a taken VM then reaches one fork for 30 days") and `decisions.md` ("the bot's token is what limits") against `not-met.md` N15 (a Claude token of the principal's, "valid about a year"), N20, and A2 to A4 above. Put right: "one fork for 30 days on GitHub; on the Claude account and the network, see N15 and N20".

- **E7. `guards.md`, "For people": "Every barrier against text that turns an agent sits at the edge of the bot's account or of a VM", against its table.** No. 11 (a key list on the workstation), nos. 32 and 33 (rules in the principal's repository), no. 35 (a container on the workstation) and no. 18 (a setting of a tracker) are barriers with way in "T" that sit elsewhere. Small.

- **E8. Left over from before round 93.** `not-met.md` N5: "(reading 230)", which is now an answer. `decisions.md`, "How to read a rating", lists G4 among the H ratings for an episode; G4 says "no value of its own". `guards.md` was not touched after round 93 and says nothing of the two scenarios or of 230.

### F. What is missing from the job

Against `SECURITY-PASS.md` §4.

- **F1. `guards.md` owes "every guard of the design as it stands".** Not in the table, though in `whole.md`: Claude's home apart from the checkout, which is added with `--add-dir` (§1, D 15, 16; Part 1 §5, row F27: runs that start from Claude's home did not load the project's hooks in the probe); the roles kept apart, with the officer and the Polier as scripts first (§0, D 13 to 15; the Polier is not named); the two decided exceptions to a guard (a plugin loaded from the checkout, D 31: 95; OpenSpec at its latest, A11); the two conditions of 187 (a structure that avoids conflicts; no two instances on one issue). Whether the file keeps to three pages was not measured.

- **F2. `decisions.md` owes, for each decision and lean, "what now detects a failure, limits its reach and recovers from it" and "a rating before and after".** The first is missing for G7, G9, G10, G11, G12, G14, G15, G17, G18, G19 and G20, and for all five leans. The second is missing for the leans; G15 and G20 have no value before.

- **F3. `decisions.md` owes a table.** The principal chose "(a) a table in `decisions.md` with three values per row" and added "we put it together after" (round 93, 231). The top of the file and `REPORT.md` say "a table here". The file has no table; the values are in sentences under twenty headings, and all three values exist for four ratings only (G1, G2, G4, G6). Put right: one table, a line per rating (row, H or E, today, by the sheets, after), which is also what joining with `../fmea_ratings.py` needs.

- **F4. `not-met.md` owes "the sheets' own 'not met' lists in one list"; the rule by which a row counts is not said.** N20 and N21 are taken from rows that are not labelled "Not met". Rows of the same kind are left out: Part 4 §10, first row (A1); Part 5 §8, row F63 (sessions without the principal's terminal are in no record); Part 2 §9, row F18 ("the Claude token lives a year unless removed by hand"); Part 7 §10 ("Another tool's login reaches more than model requests … not known"; unattended runs that "bill credits unasked"); and two points `whole.md` marks open (the recording "misses every detached hour"; "An end date that passes while the principal is away"). Put right: the rule stated, and these either taken or named as left out.

- **F5. `not-met.md` owes, for an acceptance, "what is accepted named".** N8, N10, N16 and N21 give a reason or a guard, not what is accepted. N15 is incomplete (C8). No accepted point shows the value of its row, although the analysis has one (rows 10 and 11, for N15: 224 and 144; row 3: 168). The principal is asked to accept ten points (question 244) without the numbers beside them.

- **F6. `guards.md` owes the premises as answered.** `decisions.md` and `not-met.md` took round 93 in; `guards.md` did not (E8), and its way-in column does not show where a tricked principal is the way (D11), which 230 keeps in scope.

### What holds

- **Counts.** `guards.md`: 44 rows; 20 barriers, 11 safeguards, 4 detection, 7 acts or practices, 1 review, 1 none; of the barriers 6 yes, 2 part, 11 no, 1 not known; none of the 4 detection guards exists. All as stated. `not-met.md`: 21 points; 1 falls, 20 stay; 10 accept, 8 guard, 2 ask; the three lists in "For people" match the table.
- **Arithmetic and sources of values.** Every product in `decisions.md` is right. Every "today" value matches `../fmea-review.md` (rows 3, 5, 22, 23, 27, 34, 36, 37, 38, 46, 47, 50, 52, 55, and 4).
- **Marks.** Every mark in `guards.md` except no. 18 is the mark `whole.md` gives.
- **Completeness of the list.** Every row a sheet labels "Not met" or "Not smooth" is in `not-met.md`, and all seven points of `whole.md` §8.
- **Quotations.** The principal's sentences from rounds 76 to 93 quoted in `decisions.md` and `not-met.md` were compared with the collection and are verbatim, apart from spelling; one quoted sentence is the agent's (C10).
- **What the files see themselves.** The gap of G2, G6 and G11; that G13 does not say where; that a note and a comparison reported by a VM are its own word; that a proposal is not an argument to rate lower (kept in most entries, broken in B1, B2, B6); "no incident … says nothing where nothing would show one" (G16). No. 20 keeps "detection, outside" apart from "self-report".

### What was not checked

- **The principal's words before round 76,** except round 8. Marks such as D 37: 102, D 42: 108, D 59: 144 and "round 26", "round 38", "round 55" were taken from `whole.md` and the sheets, not compared with the words.
- **The other files of the pass.** `items-A.md`, `items-B.md`, `items.md`, `for-the-plan.md`, `for-a-later-pass.md` and `choices.md` were searched for words only. `today.md` and `REPORT.md` were read and are cited, not checked.
- **The sheets** beyond their risk sections and single lines; the check reports beyond "A. Ways through"; `../fmea-workstreams.md` (the scales were taken from the head of the review); `../fmea_ratings.py`; the reports `../fmea-indep-*.md`; `stepback/contradictions.md` and `open-items.md`; the lists `all-L2.md` and `all-L3.md`.
- **Rows of the analysis** other than 1, 3, 5, 9, 20, 22, 27, 34, 36 and 46; for the rest only the values in the overview.
- **Any state.** No account, repository, VM or setting was looked at. Every "today" above is the record's and may be out of date. Lookups named as open (what a token's "read-only" covers; whether a mention reaches any account; whether guests on the VMs' network reach each other) were not made.
- **Not opened:** transcripts of sessions; `../amp-study.md`.
- **Changes after 10:07.** The three files were not read again after the times given at the top.
- **What was visible to me of this run:** every read and every write I asked for was carried out, and no section was stopped or left out.
