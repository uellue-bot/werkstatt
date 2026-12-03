# Kaizen ledger

What leaves a debrief: proposals with decisions, the fate of earlier ones, what did not fit in the plugin's skills, and notes for the next debrief. The full reports are private, in `.claude/debriefs/`.

Public: yes (the repository's record is public on the bot's fork, `design.md` [D 81, 86]); not asked anew, taken from the design on 2026-12-03.
Message size: not asked yet.

## Proposals

None yet: no debrief has run on this repository.

## Skill friction

- 2026-12-03, debrief: the skill was invoked only to capture one note. It then asks to start the ledger and to settle whether the repository is public; for a capture in the middle of a build that was more than the note needed.
- 2026-12-03, debrief: invoked again for one note. Loading the skill put its whole text (inputs, output, rules) into the directing session's context to append one line to the ledger; a capture could be a line the session writes itself, with the skill loaded only for a debrief.

## Notes for the next debrief

- 2026-12-03, the principal, in the chat of the build session during stage 3 (the first pieces were being built; five rounds of questions had gone over issues 12 and 14 to 17 of the working tracker): "Working with the issue tracker for reviewing and answering complex questions as well as dumping ideas out of band works really well for me. Chat session more for logging and steering, and when having conversation style interactions with many interactive turns".
- 2026-12-03, the principal, in the chat of the build session, while the fourth to sixth pieces were being reviewed: "We should look what hallway tests did in this session. They seem to have been used a lot! Lots of material to review and possibly improve kaizen." Material, as far as it exists at that moment: one hallway test per built piece (c, d6, d10 twice, 1, d4, d3), each by a fresh agent on Sonnet 5.5 with a written brief; the briefs and reports are in the build session's transcript and its sub-agents' transcripts; what each found against what the review of the same piece found is in the session's messages to the principal.
- 2026-12-03, the principal, on `uellue-bot/werkstatt` issue 19, answering whether Claude Code's auto memory stays on in an agent's VM: "I'd leave it on, track/monitor it, and route instructions and info in it to proper places like the VMs CLAUDE.md, Werkstatt project documentation etc. Sync and debrief will be good places to review MEMORY.md". A proposal for the kaizen plugin follows from it and is not built: sync and debrief read the auto memory file and propose where each entry belongs.
- 2026-12-03, the principal, in the chat, after the build session reported that it had gone over the ceiling unseen (about $650 against $400; it had measured after three small pieces and not again): "Let's see if it reduces cost, I'd like to include this in a debrief -- what helps to reduce waste when developing larger projects with complex requirements, i.e. a lot of context by nature." Material: the cost by model at the stop is in `openspec/build/record.md`; the changed way of working from then on (one review and one second look per piece, a fresh directing session started from the record, no status message per notification, a measurement after every piece) and what it cost against the first way.
- 2026-12-03, the principal, in the same message: "Also a point, to consider how to record progres in such a way that it can be resumed, incl. from what is pushed in branches in case the VM gets lost at any point. Good balance between cost of backup and everything around it (it also costs tokens), and damage from losing everything that is in the VM only." The moment: until that hour the code of every piece was on the forks, but the state of the build and what each review found lay only in the session's conversation and in a folder held in memory; `openspec/build/record.md` was written then.
- 2026-12-03, the principal, in the chat of the second build session, about three hours in: "The restart after being stopped by the session limit alone consumed 5 % of the next session limit. We may want to cut back on parallel work so that we stay clear of hitting the session limit, since that alone is expensive, and we don't get finished faster in wall clock time." The moment: four to five agents had worked at a time (two builders on Opus 5.5, reviewers on Fable 5.2, writers on Sonnet 5.5) when the account's five-hour usage limit stopped everything at about 12:50 UTC; two agents were cut off mid-work, the limit reset at 15:20, and the session then resumed them and started two more at once. What the session did on the note: from then on at most two agents at a time, and no new one while a reviewer on Fable 5.2 runs beside a builder.
