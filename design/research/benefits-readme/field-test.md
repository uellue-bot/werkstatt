# Field test of the kaizen skill `benefits` on Werkstatt's README

The run's own record: what was done in each step, by which model, in how many minutes and at what estimated cost, and where the skill was unclear or wrong. Written on 2026-12-23 by the session that ran it (Claude Opus 5.5) in the agent machine `werkstatt-dev`. Not reviewed by a person.

## For people

The skill (kaizen 0.6.1-dev.6, commit e53aa2f, text id `ca220f11`; `version.py`: "benefits current") ran its full argumentation, all thirteen steps, on Werkstatt's README without the owner, who had left notes. The README was rewritten from 5,098 to 4,700 words, with a first screen of 304 words; updating and developing moved to `docs/`. Estimated cost: about $36 at list price, against a ceiling of $65 (stop at $50). Wall time about 50 minutes (08:19 to 09:10 UTC), most of it sub-agents working one or two at a time.

The five most important findings about the skill, in order:

- **1** The skill checks the text against "the code" of the default branch, but the README sends readers to install the release (`stable`). Nothing in the skill asks which version the reader gets and whether the text describes it (F13).
- **2** The second checker pays for itself in the fact checks, not in the argument checks: the two argument checkers doubted the same fourteen rows; the two fact checkers shared eight findings and each found serious ones the other missed (F12).
- **3** The walker brief limits the current text to its "Limits" section; for a product whose install lives only in the README, the walker counted Werkstatt's own install as an unread lookup. Let the walker read the current text's install and first steps as the product's documentation (F7).
- **4** "A finding one makes is checked against the source first" is costly with about 27 single findings; the session spot-checked the serious ones. The rework then added one piece of advice no source gives; only the session's reread caught it. A rule like "a single finding with `file:line` and a corrected wording is applied unless a spot check refutes it; the rework's additions are checked" would fit what happened (F11, F17).
- **5** The skill has no price table: `usage.py` gives tokens, and the session had to look up list prices elsewhere to keep to the ceiling (F9).

## For agents

### Steps

Times are wall-clock in UTC on 2026-12-23; costs are list prices from `usage.py` token counts per transcript (cache writes taken at 1.25 times the input price, an assumption), estimates.

| Step | What was done | By | Minutes | Est. cost |
|---|---|---|---|---|
| 0 | `version.py` run (silent but for "benefits current"); form: full argumentation, with the brief's yes and ceiling | session | 1 | – |
| 1 | `frame.md` | session | 1 | – |
| 2 | `inventory.md`: 139 rows in 14 areas, history per area | sub-agent, Opus | 7 | $4.17 |
| 3 | `why.md` (owner's notes as `[answered]`, design record quotes as `[relayed]`), `why-derived.md`; tracker read with `werkstatt-read` (#2, #15, #17, #19, #21, #26, #34; #83 not found); verdict: not thin | session | 2 | – |
| 4 | `readers.md`: R1 the colleague of the owner's notes, R2 first visitor, R3 the principal | session | 1 | – |
| 5 | `product-statement.md`; `variants.md` from the code alone, run in step 2's slot | session; sub-agent, Opus | 3 | $1.08 |
| 6 | Not held (owner away); the notes answer the interview's questions 1 to 5; the rest goes to the hand-over | session | 1 | – |
| 7 | `spares.md`, on paper: four ways without the product, the indicator table, the question table; the session checked seven defaults and events and corrected one | sub-agent, Opus; session | 7 | $1.88 |
| 8 | `arguments.md`: 8 fixed, 6 counted, 3 per variant, 6 per area, row 0; two blind checkers; all doubts applied; the product statement's first sentence corrected | session; sub-agents, Opus and Sonnet | 3 | $1.11 |
| 9 | `outline.md`; moves: `docs/updating.md`, `docs/developing.md`, the board into `docs/disponent.md`; the product's messages searched for section names | session | 3 | – |
| 10 | Draft (4,284 words, first screen 333); session's check, 3 findings | sub-agent, Fable | 5 | $2.99 |
| 11 | Two blind fact checks (19 and 16 findings, 8 shared); rework (4,577 words, first screen 381) | sub-agents, Opus and Sonnet; Fable | 11 | $6.72 |
| 12 | First reader (12 places not understood; would stop at the packages for virtual machines); correction by Fable (4,935 words, first screen 321); the session cut one unsourced line; a fresh first reader with the same brief (16 places; would stop at the same packages); a last correction by Fable back to the length rule (4,695 words, first screen 299); the session restored "no private SSH key" | sub-agents, Opus; Fable; Opus; Fable | 17 | $0.45 + $2.08 + $0.46 + $2.85 |
| 13 | Hand-over, this record, the folder's README, the ledger line | session | 5 | – |
| all | The session's own tokens, all steps | session, Opus | – | about $12 |
| total | | | about 50 | about $36 |

The first readers' four answers matched the product statement and the why: both said what it is (a separate machine and a bot account, the work waits until they merge), that it is for them (the second paragraph describes them), what they would do without it (go on as themselves on permission prompts, or learn VMs and a second account), and what next (read "Limits", then "What you need"). Both named the same doubts: "first try-out", public repositories only, and for the second, Ubuntu not among the workstations machines were made on.

### Findings about the skill

- **F1** Step 3 files "the notes the person left" as `[answered]`, but the notes also held the session's own summary that the owner confirmed, and a decision the session took (quote nobody). The markers have no case for "the person confirmed an agent's wording". Decided: `[answered]` for the owner's reply, the summary named as the session's.
- **F2** The variants list belongs to step 5 but needs only the code. Run in step 2's slot beside the inventory; the skill neither allows nor forbids it.
- **F3** Several of the owner's reasons are about a sibling tool (devvm, which makes the machine). The skill has no way to mark a line as being about another product; the session filed them and listed the boundary as an open question.
- **F4** "A commit message with no agent's trailer" counts as the person's: here the person's squash merges carry agents' bodies with trailers inside. The author field alone misleads; the rule holds only when one reads the trailers in the body.
- **F5** The product statement's first version overclaimed ("nothing of the person's in reach"); the argument checkers caught it in row 0, as designed.
- **F6** Without a ranking, the argument checker's columns "compelling" and "relevance" stay empty: both did so; fine.
- **F7** The walker brief lets the walker read only the current text's "Limits". Werkstatt's install is only in the README, so the walker counted it as an unread lookup, and its count for "with the product" misses the install. Suggest: the walker reads the current text's install and first steps as the product's documentation.
- **F8** The owner named the reader ("a colleague who works with agents") but not what they know in detail; step 4's rule ("only what the product's first steps cannot do without") would strip the knowledge of Claude Code that "works with agents" implies. Decided: the owner's words decide; the rest derived and marked.
- **F9** The skill asks for a cost check after each step but gives no prices; `usage.py` gives tokens only.
- **F10** The harness flagged one checker's report as "instruction-shaped" because it cited a settings file by name: noise.
- **F11** "A finding one makes is checked against the source first": about 27 single findings, each with a source and a corrected wording. Checking each fully would cost a third checker; the session spot-checked the serious ones.
- **F12** Two models in each blind pair: in the argument check the second added nothing (same fourteen doubts); in the fact check each found serious points the other did not (Opus: the tokens lost after `devvm reset`, bare issue numbers that point to the wrong tracker; Sonnet: "public" missing from the first screen, how far each host was tried).
- **F13** The text is checked against the default branch; the reader installs the release. Werkstatt's release tags are not on `main`, and this run could not read `stable`.
- **F14** The drafter brief does not repeat "edit with the Edit tool"; the drafter used an inline script once (its own report). The rework briefs say it.
- **F15** Step 9's search of the product's messages for the old section names found that two commands and two tests cite "Enrolling an agent machine": the heading was kept. Without the rule, a rename would have left wrong pointers in the commands' output.
- **F16** The first screen grows with each correction: 333, then 381 after the fact checks (each scope added a clause), then 321 after an explicit brief to shorten it. The rework brief's "where a finding asks for a scope on the first screen, say 'by default'" does not cover scopes that are not defaults (public repositories, a Claude token).
- **F17** The correction after the first reader added advice that no source gives (what to do on an `UNEXPECTED` line); the rework brief asks to check commands, paths and links, not advice. The session's reread caught it.
- **F18** The skill speaks of "the session's scratch folder"; this run had one from its harness. Fine.
- **F19** The length rule ("after any rework, no longer than the step 10 draft plus about a tenth") was broken once by the session's own brief: the correction after the first reader was given the rework's length plus a tenth (4,577 + 10 %), so the text reached 4,935 words against 4,712; a last correction brought it to 4,700. Each round adds scopes and "what success looks like"; the rule is right to anchor on the draft, and a brief template that names the draft's count (not "the text's") would prevent the slip.
- **F20** "What is kept" says the run's own record stays out of the repository; the brief of this run asked for it in `design/research/benefits-readme/field-test.md`. The brief was followed; the skill could name a field test of the skill as the exception.
- **F21** A fresh first reader after the correction counted 16 places against the first reader's 12, on a text that had mended all 12: the two count different things (the second listed terms the first passed over). `load-indicators.md` warns that single counts differ by up to three times between testers; the skill's hand-over still asks for "the number of places it listed" per reader, which invites a comparison the counts do not support. Where both readers stopped (the packages for virtual machines) agreed, and carried.
- **F22** The skill's "Rules" ask for one line in the project's ledger under `## Skill friction`: done (`design/kaizen.md`).
