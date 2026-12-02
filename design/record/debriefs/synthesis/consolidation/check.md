Written by an agent (Claude Opus 5.5) on 2026-12-02 as the independent check of the consolidation. Not reviewed by a person.

## For people

**Count:** 4 must fix before publishing, 19 should fix, 27 notes (50 findings).

The five that matter most:

- **H1 (must):** the new files cite record files that the public repository does not have. The public collection ends at round 89, but the README says it holds rounds 1 to 111, and every [D 90+] mark cites it. The security pass, the terminal research and `BUILD.md` are cited too and are missing from `record/`. A reader can check none of the decisions of rounds 90 to 111.
- **D1 (must):** `design.md` line 85 and `open-items.md` line 249 state where `screen` runs today (round 106). That is a fact about today's set-up that only the private `for-this-set-up.md` holds. Next to the terminal research once it is public, it points to an open class of attack. The issue comment that was posted publicly avoided saying it on purpose.
- **A1 (must):** "[D 111: 285]" (the ceiling rule, `design.md` 93, `plan.md` 116) rests on the agent's reading of "288 a". No item 288 was ever put, and the reading was never read back.
- **F1 (must):** `plan.md` 114 says the note of an unattended run "is posted on the fork's tracker". The principal left that as "a TODO to clarify" (238), `design.md` 60 says so, and the list approved in 286 does not contain it.
- **E1 to E3 (should):** the principal's steps for the build machine fail as written. `gh` is not installed. No step installs devvm in the VM. The branch `design` exists only locally.

Also important: `design.md` applies its own rule "no state of today's machines" unevenly (B1). The decision for the build (281) has become a general rule of the design (A3). "No upstream PR yet" was dropped (C1).

Not checked: `open-items.md` row by row against the agents' status files; sections 1, 2 and 4 of `requirements.md`; `runbooks/agent-account.md` beyond a scan for addresses and secrets; any GitHub page; devvm by running it.

## How the check was done

- `design.md` was compared line by line with private `stepback/whole.md` (98 lines).
- Every mark citing round 90 or later was looked up in `fmea-collection.md`, and about 45 marks citing earlier rounds, across all eight sections. The principal's `>` lines of each round were extracted by a script.
- In `requirements.md` section 3, all 164 quote fragments (split at […]) were checked by a script against the principal's lines of the rounds given; a larger sample than the 25 asked for.
- `plan.md` was compared with `BUILD.md`, `stepback/for-the-plan.md` and `security-pass/for-the-plan.md`. The stage 2 steps were checked against `devvm --help`, the installed `devvm` script, its `defaults.env`, and the branch `build-machine` (`2a6ac6a`) of `uellue-bot/werkstatt`.
- The new files were scanned for addresses, credentials and the content of `today.md` and `for-this-set-up.md`, and compared with the public `record/`.
- About 45 rows of `open-items.md` were read, spread over the tables.

## Findings

### A. Marks in `design.md` (and the marks `plan.md` takes from it)

**A1, must fix.** `design.md` 93 and `plan.md` 116: "[D 111: 285]".
- Source: round 111, collection line 3059, "288 a yes exactly that makes sense". Line 3069: "no item 288 was put … Read as 285 (a) … The agent's reading of a slip of the number; said to the principal in the next message". Nothing after round 111 records the principal confirming it.
- What the reading adds: the three-quarter review with its contents, "no new agent meanwhile", and "spending beyond the ceiling needs the principal's word". The principal's own words (round 110) are only "we shouldn't "crash" but perhaps look how it is going …".
- Fix: mark it "[D 111: 285, the agent's reading of '288 a', not read back]", or read it back to the principal before publishing.

**A2, should fix.** `design.md` 104: "The record is public in `record/`, the security pass and the terminal research included … [D 110: 277]".
- Item 277 as put (collection 3018): they "join the public record after the scan".
- Today they are not in `record/` (checked: no `security-pass/` or `terminal-research/` under `record/debriefs/synthesis/`). The sentence states as done what was approved as a step after a scan.
- It also drops "no upstream PR yet" (round 86, line 2236; see C1).
- Fix: "… join the public record after the scan [D 110: 277]"; keep the round 86 limit.

**A3, should fix.** `design.md` 69: "A reviewed change may be merged by an agent into an integration branch on the bot's fork, never into `main` and never upstream, so that pieces can build on each other. [D 110: 281]"
- Item 281 as put (line 3022) was one of nine questions on the building: "Merges inside the bot's fork: (a) into an integration branch on the fork, never `main`, never upstream". "Reviewed" and "so that pieces can build on each other" come from `BUILD.md`, not from the item.
- Placed in section 4 ("The flow of code"), the item becomes a standing rule of the design. The lead sentence "The agent never merges" (D 50: 131) is rewritten to match.
- Fix: say that 281 was decided for the building ("For the building: …"), or ask whether it holds beyond it.

**A4, should fix.** `design.md` 36 ("The terminal set-up is solved apart from the building. [D 107: 272]") and `plan.md` 24 ("[D 107: 272]").
- The words (line 2936): "We defer that for the larger plan we have to do now -- sounds like we can solve it independent of the "big" implementation."
- The collection reads it as "read as the terminal set-up being put aside while the plan is made" (2942), with "that" unclear. "Sounds like" is a lean.
- Fix: "[L 107: 272]" or "the agent's reading of 272".

**A5, should fix.** `design.md` 22: "Text that one VM writes and another reads is guarded, not accepted; …".
- `whole.md` 13 had "… was the agent's reading". The new text states it flat.
- Round 97 (2596) confirms it only "as a start" ("yes what you write sounds good as a start"). The "as a start" in `design.md` is attached to the paraphrase only.
- Fix: put "as a start" on the rule itself, with the mark [D 97: 250, as a start].

**A6, should fix.** `design.md` 36: "Nothing is tried on a terminal".
- The words (round 106, 2901): "Let's not try to actually mess with the terminal, that may get flagged". That was about attacks on a terminal, after the research.
- In the same round, 264: "I'll try it once we have it" (the tmux layer). The trial in issue 8 tries a long link and a copied block on a terminal.
- Fix: "No sequence that attacks a terminal is tried".

**A7, should fix.** `plan.md` 131 marks "no step has a person paste a secret into a window that showed a VM's output" as "[D 106: 265, a trial]".
- Rule 265 as put (2881) is about the principal's passphrases and passwords.
- The widening to any pasted secret is the agent's reading (collection 2909: "the agent's reading; to take up with the enrolment and the login flows"). `design.md` 47 marks that part [S] correctly.
- Fix: mark the row [S], as in `design.md`.

**A8, should fix.** `plan.md` 95: "The standing test [D 103: 259]: the change of each guard names one harmless input that the real flow must refuse or report, and where the outcome is noted."
- The principal's requirement is quoted at `design.md` 24.
- The per-guard mechanism is the agent's (`security-pass/for-the-plan.md` 74: "For the plan this asks …").
- Fix: "serves the requirement [D 103: 259]; the per-guard input is the agent's proposal".

**A9, note.** Earlier [D] marks whose words carry a trial, "for now" or "probably", while the line in `design.md` does not say so (carried over from `whole.md`):
- `design.md` 83, D 55: 135. Line 1343: "a let's go with that for testing".
- `design.md` 91, D 34: 97. Line 883: "host pulling sounds good for now".
- `design.md` 62, D 48: 123. Line 1146: "let's roll with that for now!".
- `design.md` 55, D 44: 110. Line 1055: "probably better to trigger work from the chat".
- `design.md` 92, D 59: 147. Line 1477: "sounds like a somewhat minor topic. We see!".

Fix: add "to try" or "for now" where the words have it.

**A10, note.** `design.md` 58: [L 89] "These parts are easy to adjust as we go".
- The words (2327): "Aslo, I think these parts are easy to adjust as we go?". It was a question, and the quote is not verbatim.
- Fix: quote with "I think" and the question mark, or paraphrase it without quotation marks.

**A11, note.** `design.md` 41, [D 98: 252].
- "Running them in a DMZ" is quoted as "RUnning" in the source (2629). Fine as a typo fix, but say so or paraphrase.
- "independent of Werkstatt" comes from "Sounds like sth we can tune independent of Werkstatt": a lean, not D.

**A12, note.** `design.md` 46: "What a credential of the Claude account reaches is not probed [D 98: 251]".
- The words are about "a full CLaude login". The widening to any credential is the agent's reading (2644).
- Fix: say whose reading it is.

**A13, note.** Item 280 as put (3021) was "(a) an organisation owned by the bot".
- `design.md` 106 adds "in which tests play both sides". `plan.md` 19 adds "with a scratch repository that the bot forks". Both come from `BUILD.md` 28, which the principal did not read as an item.
- Harmless, but beyond the item. Mark the addition as a proposal.

**Checked and found carried.** With quotes verbatim, round and item right:

| Rounds 90 and later |
|---|
| D 93: 229, 230, 231, 233 |
| P 93: 232 |
| D 94: 234 (marked a trial), 235, 236, 237 (a trial), 239, 240, 241, 242, 243, 245, 246 |
| D 95: 247, 249 (with the reading stated) |
| D 96 |
| D 97: 248, 250 |
| D 98: 258 |
| D 101: 253 |
| D 103: 259, 260 |
| L 103 |
| D 104, L 104 |
| D 106: 262, 264, 267, 269 |
| L 106: 266 |
| D 106: 265 (marked a trial) |
| D 107: 271 |
| D 110: 276, 278, 279, 282, 283, 284 |
| D 111: 286 (as a list; see F1) |

| Earlier rounds |
|---|
| D 8; D 76: 170, 173; D 89: 218 |
| D 15, 16; D 15, 26; D 26; D 31: 95, 96; D 15, 18; D 76: 167; D 27, 31, 34; D 76: 177; L 76: 175; D 88: 215; P 76: 170; P 79: 192 |
| D 37: 99, 100, 102; D 39: 107; D 76: 174 (marked a trial); D 59: 145, 149; D 79 (the rotation); D 79: 187; L 77 |
| D 42: 108, 109; D 44: 111, 114, 117; D 46: 118, 120, 121, 122; D 77: 169; D 88: 213, 216; D 89: 217; D 78: 184; D 76: 172; D 79: 186, 190, 191; D 89: 220; L 76: 178; L 79 |
| D 50: 124, 126, 127, 128, 129, 130, 131; D 50: 32 (the lean (b), stable); D 53: 134; D 39: 105; D 89: 224; L 76: 169; D 77: 181; D 79: 189; D 80: 188; D 87: 196; D 51: 132; D 88: 214; P 76: 168, 171 |
| D 57: 141, 142; D 59: 146 |
| D 1, 24; D 59; D 60: 152; D 62: 153, 154; D 59: 148 |
| D 4, 5; D 70: 157 (round 70 has no item number in the line; its heading names 157) |

### B. Dropped or changed against `whole.md`

**B1, should fix (not covered by the rule; a contradiction).** The rule is applied unevenly:
- `design.md` 14 says it does not hold "the state of today's machines and accounts".
- Yet it keeps `whole.md` 31's "Today Claude runs on the principal's laptop in WSL, outside any VM, and steers the automation PC …" (`design.md` 40).
- It keeps the `devvm` note "none is met yet" (33).
- It adds "`screen` runs on the workstation" (85; see D1).
- The laptop line was already public (old public `whole.md` 26), so it is not a leak. It is still a state of today, and it is why the line "moves into a VM" exists.

Fix: either restate it as the design's premise ("energymanager's session is to run in a VM that shares nothing with the laptop"), or change the head's rule to "nothing beyond what the record already published".

**B2, note.** `whole.md` 84, "The spend of unattended runs (round 25): not met. [O]", became "What holds the budget of a run on a timer: not met. [O]" (`design.md` 93).
- That is narrower. Round 25 (item 48) is about any unattended session ("They shouldn't exhaust weekly limits by themselves"). The building's unattended run is not on a timer.
- `design.md` 109 still lists "the spend of unattended runs", so it is half kept. Fix: keep the wording of round 25.

**B3, note.** `whole.md` 62: "[D 89: 224, replacing the reading of 176; …]". "Replacing the reading of 176" was dropped (`design.md` 72). A reader of 176 in the record no longer learns that it is overtaken. Not covered by the rule.

**B4, note.** `whole.md` 74, "a proposal for Werkstatt's glossary", became "a proposal" (`design.md` 84). This loses where the proposal goes (round 96, line 2581).

**B5, note (covered by the rule).** `whole.md` 33 dropped:
- "We run on a shared machine right now" [P 94];
- the host's credentials [P 94: 244].

Dropping them is right under the rule. But the design consequence goes with them: the watcher runs on that host "for starters" (D 55: 138), and `open-items.md` 304 lists R21 (whether that host holds the principal's keys) as settled, with the answer now nowhere public. Consider a neutral design line: "pieces that need none of the principal's keys do not run on a host that holds them".

**B6, note (covered or superseded).** Dropped, and covered by the rule, by the change of paths, or by later rounds:
- `whole.md` 20 ("nothing is built now", D 77: 182), now the head's "Nothing of it is built yet";
- `whole.md` 27 (the brief `TERMINAL-RESEARCH.md`);
- K10 and G16 at 31;
- "[O; security pass]" at 41, 54, 69 and 76;
- 95 to 96 (the pass first, a text per part; superseded by D 110: 276);
- the old 80 (delete the token at once; superseded by 249, which `design.md` 90 states).

No other change of meaning was found line by line.

### C. Rounds 105 to 111

**C1, should fix.** The limit "No upstream PR yet I'd say" (round 86, 2236) is dropped from `design.md` (whole.md 93) and appears nowhere in `plan.md`.
- `BUILD.md` 103 has it: "A pull request to `uellue/werkstatt` only on the principal's word".
- Yet `plan.md` 35 (step 4) presupposes "once the branch `build-machine` is merged there", that is, upstream.
- Fix: carry the limit in `plan.md` section 1 and in `design.md` 104; in step 4, make the fetch from the fork the main way.

**C2, should fix.** `BUILD.md` 93 is dropped from the plan: "A check in Werkstatt's `check.sh` (to be written with the first code): every [D] mark in `design.md` names a round; no file outside `design.md` carries the heading of a design part."
- It is the one mechanical guard against the design fraying again, the aim the principal named in round 109.
- Fix: add it as a piece in `plan.md` section 3.

**C3, note.** Round 111, 279: "For the last time I can still make an old style devvm for that". `plan.md` 28 carries this as [P 111]. Neither file says what follows from it: every later VM is made the new way. Add a line in `design.md` section 8, or leave it to the principal.

**C4, note.** Round 109's judgement: the design is "validated to a point where only real world tests … will give more insight". `BUILD.md` 20 gave the strongest argument against it: many lines are [S] or [W], 257 items are open, and no piece is specified at the detail it is built from. `plan.md` drops that caveat. The reader of the plan should keep it.

Nothing else from rounds 105 to 111 is missing. Each of these is carried, though `plan.md` names 266 only through the issue (devvm 12):
- 261 / 105 (the ceiling of the research);
- 262, 264, 265, 266, 267, 268 and 269 (round 106);
- 270 to 272 (round 107);
- 273 to 275 (round 108);
- 276 to 284 (round 110);
- 285 to 287 and 279 (round 111).

### D. Private content

**D1, must fix.** `design.md` 85, "`screen` runs on the workstation [P 106: 263]", and `open-items.md` 249 (row F3-e, "`screen` runs on the workstation (263)").
- This concerns the terminal multiplexer in the principal's chain today, from private `for-this-set-up.md` 7.
- The earlier public copy did not say it. The comment posted on issue 8 (`posted-recommendation-comment.md`) avoids it.
- Once the terminal research joins the record, the two together name a class of attack as open today.
- Fix: drop it from both, keep "the layer on the workstation is a tmux recommendation [D 106: 264]", or get the principal's word.

**D2, should fix (before `BUILD.md` joins the record, which `plan.md` 3 presupposes).** Private `BUILD.md` is marked "(private)" in its title. Its section 2 table (the row "This VM") and section 4 (the paragraph "Verdict …") state what the agent's VM holds today and how far one login reaches. Fix: scan it like the other files before publishing, or cite `plan.md` instead.

**D3, note (already public).** Lines that touch today's state but were already in the earlier public record:
- `plan.md` 11 and 170: today's VMs off a shared checkout; the energymanager work into a VM; "since one token per VM limits a turned VM to one fork".
- `plan.md` 143 (the date 2027-05-26).
- `plan.md` 157 (the trials on today's VMs).
- `design.md` 40.
- `design.md` 56 and `requirements.md` 443 (the comment limit only on the bot's repositories; decided, and visible publicly anyway).

None goes beyond the earlier public copy (public `stepback/for-the-plan.md` 70 and 71, public `RESUME.md` 35, public `whole.md` 26, devvm issue 1).

**D4, note.** Personal data and addresses:
- `stakeholders.md` 7 names the principal (already public in `uellue/skills`, `design/stakeholders.md` 7).
- `runbooks/agent-account.md` 25 has the bot's e-mail address, "public on purpose" by its own line, and public in the skills repository.
- `open-items.md` 56 has a path in the agent's VM (`/home/dev/devvm-trial/…`), harmless.

No token, key or password was found (scanned for `ghp_`, `github_pat`, `sk-ant`, IP addresses and e-mail patterns).

### E. `plan.md` against the brief

**E1, should fix.** Stage 2, step 6 (`plan.md` 37): `gh auth login --with-token` in the build VM will fail.
- Neither devvm's `DEVVM_PACKAGES` default (`git curl ca-certificates docker.io docker-compose docker-buildx`) nor `.devvm/config.env` on `build-machine` nor `setup-dev` installs `gh` (the devvm script has no `gh`).
- `BUILD.md` 109 had "`openspec`, `gh`, docker and libvirt"; the plan dropped `gh`.
- Fix: add `gh` to the step, or to `DEVVM_PACKAGES` in the config (from Debian or GitHub's repository: a dependency to flag).

**E2, should fix.** No step installs devvm in the build machine, yet section 11 (`plan.md` 189) checks "devvm installed from `~/devvm`".
- `provision.sh` on `build-machine` says "devvm is installed in it from its repository" but does not do it. It ends with `site.env`.
- Step 7 only clones the repository.
- Fix: a step "in `~/devvm`: the install command of devvm's README", or put it into `provision.sh`.

**E3, should fix.** Step 7 (`plan.md` 38): "In `~/werkstatt`: `git switch design`".
- The branch `design` exists only in the local checkout here. The fork has `main`, `build-machine` and `design-record` (`git ls-remote`).
- The stage 3 command reads `design/README.md`, `design/plan.md` and `design/design.md` from that branch.
- Fix: name the branch as pushed (after this check, on the principal's word), and have the principal read it before starting stage 3, like the two files of step 4.

**E4, note.** Step 5 (`plan.md` 36): `devvm create` refuses a VM above the site's `DEVVM_MAX_*` limits. The devvm script, around line 105: "a project's config.env cannot raise them". The plan does not say to check `~/.config/devvm/site.env` on the workstation first. Add one line.

**E5, note (trust in what is unread).** Step 5: `devvm setup-dev` installs Claude Code, the kaizen plugin from `uellue/skills`, Matt Pocock's skills and OpenSpec, each at its latest, unpinned (devvm's help text).
- D 50: 127 decides plugins pinned by commit. The plan should at least say that the build machine runs these unpinned and why.

**E6, note.** Steps 6 and 7 have the principal paste token A and token B into the VM's window. `plan.md` 131 itself requires that no step does that, in the agent's widened reading (A7). Either keep the requirement to the principal's own secrets, or say how a token reaches the VM otherwise (a file copied in by `devvm`).

**E7, should fix (order changed without a reason).**
- Piece 0, the review brief for a second provider, was first in `stepback/for-the-plan.md` 30 and 43 ("text … first"). `security-pass/for-the-plan.md` 24 has it name which pieces wait. `plan.md` 56 puts it with try-out 2.
- The rebuild of `kaizen-0.6.2` and the files leaving the skills repository were stage 1 work (`BUILD.md` 100). `plan.md` 70 moves them to stage 3 as piece s3, while `plan.md` 7 calls stage 1 "done on paper".
- Fix: give the reasons, or restore the order. Say what of stage 1 is not done: the publication, the skills branch, the list for devvm.

**E8, should fix (dropped without a reason).**
- From `BUILD.md` 128: the skills lane's issue 3 (the runbook for a new repository) is missing from pieces s1 to s4.
- From `stepback/for-the-plan.md` section 6: trials V5-d (automatic continue on a VM's token), F2-b and F2-d (a theme for the bot's account, how often "a VM, or you" arises), and P1-b (a line-by-line read per fix in the first weeks). F3-e and L4-f are about `screen` and partly overtaken by the tmux recommendation.
- `open-items.md` still lists F2-b and V5-d as T. Fix: add them to `plan.md` section 8, or say why they left.

**E9, note.** `plan.md` 116 adds to 285 as put (3049): "With the principal at the desk the review goes into the chat; otherwise onto the fork's tracker, with a ping". That is `BUILD.md` 179, not the item. Mark it as a proposal.

**E10, note.**
- `plan.md` 34 states "a fine-grained token has one owner of its resources" as fact. `BUILD.md` 115 had "(from memory; checked at the act)". Keep the caveat, or cite GitHub's documentation.
- `plan.md` has no "not checked" section; `BUILD.md` 189 to 195 did. The estimates are still assumptions.

### F. Contradictions

**F1, must fix.** `plan.md` 114 ("The note is posted on the fork's tracker when the act is done") contradicts `design.md` 60 ("Where the note of such a run goes is 'a TODO to clarify'. [D 94: 238]").
- The list approved in round 111 (286, as put at 3050) does not contain it. It sits under a line marked [D 76: 172] and [D 111: 286].
- This plan drives an unattended run.
- Fix: mark it as the agent's proposal for the building, open as 238, or put 238 to the principal.

**F2, note.** `open-items.md` 14 says "D1 to D10 … are its issues 1 to 8". `design.md` 33 and the record's drafts (`record/drafts/devvm-agent-machine-issues.md` 3) say issues 2 to 8, with issue 1 the note on shared checkouts.

**F3, note.** `plan.md` 96 and 189 name the integration branch `build`. `plan.md` 179 says how "the integration branch" fits one scheme of names is decided with a piece and put to the principal.

**F4, note.** `README.md` 36 calls "a glossary of Werkstatt's own words … a piece of the plan". `plan.md` 179 lists it among what is decided in the change of a piece; no piece has it.

**F5, note.** `plan.md` 3 says "everything without a mark is an agent's proposal". Section 1 (`plan.md` 23) cites decisions by bare numbers (181, 184, 186, 189, 188, 196, 134). Write them as [D …].

**F6, note.** `open-items.md` 14 says the mark SP "should not occur any more". Rows R7 (25) and R44 still say "named in SP".

**F7, note.** `README.md` 3 to 15 make the design files authoritative and the record frozen. But `record/README.md` 43 still says the three files lie in `design/` under their old names. `README.md` 50 explains the renaming. Acceptable, but a frozen file now misdirects.

**F8, note (one statement, one place).** These are stated in both `design.md` (106) and `plan.md` (sections 1, 4):
- the definition of the first try-out (282);
- the build VM (278);
- the merge into the integration branch (281);
- the read of the tops (283).

`plan.md` 81 to 84 repeats `BUILD.md`'s "done" list, which `design.md` 106 says lives in `plan.md`. Keep each decision in one file and point from the other.

### G. Section 3 of `requirements.md`

**G1, note.** The quotes are verbatim.
- 164 fragments across all rows were checked mechanically against the principal's `>` lines of the rounds given.
- Three were not found at first. Rounds 27 and 33 are fine on reading: an elided "…", and a quote embedded in the round's text. Round 16 (line 409) drops a full stop: the source has "MEMORY.md. mixes all three".
- Every quote is the principal's own line, and the rounds are right.

**G2, note.** Several rows state a mechanism or a step of this project's work rather than a need of Werkstatt's users:

| Mechanism | Project process |
|---|---|
| round 15 (`ssh -A`) | round 77, item 182 (now overtaken) |
| round 16 (`--addDir`) | rounds 81, 86, 87 (publication and moves) |
| round 31, item 96 | round 109 (both rows) |
| round 79, item 186 | round 110 (the ceiling) |
| round 89, item 220 | |
| round 94, item 239 | |
| round 98, item 252 (the DMZ) | |
| round 106, item 264 (the tmux recommendation) | |

The head of section 3 says such decisions belong in `design.md` "unless the principal stated the need behind it". Several here state none (186 does: "follow the bread crumbs"). Mark them, or move them when section 3 is worked into sections 1 and 2.

**G3, note (question D).** Rows that state today's set-up:
- line 443, round 94, item 245 (the comment limit only on the bot's repositories);
- line 304, round 94, item 236 ("that's what we do");
- line 381, round 59, item 143 (a backed-up folder);
- line 302, round 79 (`screen` breaks links);
- line 301, round 79, item 192.

All but the two of round 94 are in the public collection. 245 is visible on GitHub anyway; 236 says only that a test deploy happens. Line 305 cuts "We run on a shared machine right now" correctly. Nothing restates `today.md` beyond that.

**G4, note.** The last heading, "3.9.9 Release and other", does not follow the form's numbering used above it (3.1.1 to 3.2.11).

### H. A reader with only the public repository

**H1, must fix.** References into a record the public repository does not have:
- `README.md` 35 says `record/debriefs/fmea-collection.md` "holds rounds 1 to 111". The public file ends with round 89 (`BUILD.md` 58 says so, and the task's brief confirms it). Every [D/L/P 90+] in `design.md`, `plan.md`, `requirements.md` section 3 and `open-items.md` cites rounds a reader cannot find.
- Missing from `record/`:
  - `record/debriefs/synthesis/security-pass/` (`design.md` 14, 108, 109; `open-items.md` 14; `plan.md` 121);
  - `terminal-research/REPORT.md` (`design.md` 36; `README.md` 45);
  - `BUILD.md` (`plan.md` 3);
  - `items-A.md`, `items-B.md` and `for-a-later-pass` (rows of `open-items.md`, for example L2-d, L4-g, M2-b, M6-a).

Fix: publish the collection to round 111 and the two folders with the scan in the same push (277), or rewrite the README and the citations to say what is still private. Publishing the collection's rounds 90 to 111 needs its own scan: round 94 has 241 and 244, and round 106 has 263.

**H2, should fix.** Terms used and explained nowhere in the new files:

| Group | Terms |
|---|---|
| Roles | "the officer" and "the Polier" (`design.md` 27, 61; `stakeholders.md` 3 points to section 0, which only names them) |
| Pieces | "the watcher", "the round" (and "the round's first group"), "the reading helper", "the enrolment" with its "machine half" and "host half", "the starter command", "the key list", "rescue", "warner" (`plan.md` 67) |
| Set-up and documents | "the site file" and "the template" (`design.md` 62), "Part 3's list" (`design.md` 57), "Part 1 §4" |
| Planning | "the stand-in", "try-out", "egg" |
| Ids | K, N, G, R, W, L, M, F, V, P, X |

Fix: a short list of terms in `README.md`, pointing to the sheet of each part, until Werkstatt's glossary exists.

**H3, should fix.** `plan.md` 149 ("the probe `run-settings.sh` is ready") and `open-items.md` 56 point to files under `/home/dev/devvm-trial/` in the agent's private VM. A fresh machine has no such probe. Fix: put the probe into `research/` or `record/`, or say that it lies in the private record.

**H4, should fix.** `design.md` 3 names `record/debriefs/synthesis/stepback/whole.md` as its source. The public copy there is the version from before round 90 (diff confirmed). Fix: say "the private version of 2026-12-02; the public copy is older", or replace it with the newer one.

**H5, note.** `open-items.md`, row X2-a: "Stage 1, `design.md` (BUILD.md section 3): name the PC as a device host". `design.md` section 1 does not name the automation PC in the layers; it only appears in the energymanager line. Either do it, or move the row to the piece of `plan.md` 139.

**H6, note.** Commands that cannot be followed yet:
- `plan.md` 93 cites `check.sh` of the repository; Werkstatt has none yet.
- `plan.md` 189 runs `openspec init` "with the plugin's rules"; it names `references/openspec-config.yaml` of `uellue/skills` at 94, which exists.

Say that `check.sh` comes with the first code (`BUILD.md` 93).

## What was not checked

- `open-items.md`: the head and about 45 rows were read. They were not checked against `open-items-status-A.md` and `-B.md`, and not for rows dropped or wrongly settled. The 29 settled ids at line 304 were not each verified.
- `requirements.md`: the head and section 3 only. Sections 1, 2 and 4 were not read.
- `examples.md` and `stakeholders.md`: the heads only. `runbooks/agent-account.md`: only scanned for addresses and secrets.
- The public `record/`: only `whole.md` was diffed. Nothing else in it was compared with the private record.
- Earlier-round marks: about 45, not all.
- `plan.md` section 7 (19 requirements) was compared with `security-pass/for-the-plan.md` section 2 row by row. Section 8 was compared with the two trial lists. Section 3 was compared with `wt-09` only through `stepback/for-the-plan.md`.
- GitHub: no page, token setting or organisation policy was checked (for example whether an organisation must approve fine-grained tokens). devvm was not run. `.devvm/provision.sh` was read, not run.
- Whether OpenSpec 2.1 "has stores and worksets" (`plan.md` 94) was not looked up.
