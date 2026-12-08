# Map of the seven sheets for the walk-through agents (private)

Generated on 2026-12-01 from the headings of `../part-1.md` to `../part-7.md`. Line ranges are for the Read tool (`offset`, `limit`) on `/home/dev/work/skills/.claude/debriefs/synthesis/part-<n>.md`. **core** = the three sections the mission names (the top for people, the principal's steps, the changes per repository): read these for every sheet a walk leans on. **design** = read when a step of the walk needs the detail. **skip** = the risk table and the independent check: not read in this mission (security is handled separately). The files `part-<n>-check.md`, `01-index.md`, `map-*.tsv` and everything named `fmea-*` are not read either.


## part-1.md (118 lines, 18 kB): Part 1: Layers and boundaries

| Lines | Section | Read |
|---|---|---|
| 5-21 | For people: the proposal in short (2 kB) | core |
| 24-36 | 1. The layers (1 kB) | design |
| 37-53 | 2. What may cross, and what makes it so (2 kB) | design |
| 54-69 | 3. Changes to devvm (working tracker `uellue-bot/devvm`) (3 kB) | core |
| 70-77 | 4. What Werkstatt provides (`uellue/werkstatt`; the bot cannot push there, not re-checked  (1 kB) | core |
| 78-93 | 5. The risks of this part (2 kB) | skip |
| 94-109 | 6. The principal's steps, with their real cost (1 kB) | core |
| 110-115 | 7. Not covered in this sheet (0 kB) | design |
| 116-118 | 8. Independent check (0 kB) | skip |

## part-2.md (221 lines, 40 kB): Part 2: Identity and credentials

| Lines | Section | Read |
|---|---|---|
| 5-23 | For people: the proposal in short (3 kB) | core |
| 26-39 | 1. Who is who (1 kB) | design |
| 40-54 | 2. The GitHub token per VM (4 kB) | design |
| 55-69 | 3. The signing key per VM (3 kB) | design |
| 70-97 | 4. Proof of origin: the watcher and the merge (5 kB) | design |
| 98-115 | 4a. Signed comments and descriptions (the principal's question in round 37) (4 kB) | design |
| 116-129 | 5. One VM against another (F3, COL:r32-no-cascade-gap) (1 kB) | design |
| 130-149 | 6. The Claude credential per VM (3 kB) | design |
| 150-156 | 7. The principal's own keys and the inventory (0 kB) | design |
| 157-173 | 8. Where the pieces live, and what the officer holds (2 kB) | core |
| 174-191 | 9. The risks of this part (2 kB) | skip |
| 192-208 | 10. The principal's steps, with their real cost (2 kB) | core |
| 209-212 | 11. Not covered in this sheet (0 kB) | design |
| 213-216 | 12. To check or try before a script is written (0 kB) | design |
| 217-221 | 13. Independent check (1 kB) | skip |

## part-3.md (282 lines, 60 kB): Part 3: Channels and authority

| Lines | Section | Read |
|---|---|---|
| 5-39 | For people: the part in short (5 kB) | core |
| 42-64 | 1. The ways text reaches a session (5 kB) | design |
| 65-85 | 2. Whose word counts (5 kB) | design |
| 86-118 | 3. The principal's text on a tracker: the rule and where the check runs (7 kB) | design |
| 119-133 | 4. Reading foreign text: the helper and its hook (3 kB) | design |
| 134-148 | 5. Approvals (4 kB) | design |
| 149-163 | 6. Hand-overs, pastes and wake-ups (2 kB) | design |
| 164-173 | 7. What reaches the principal (1 kB) | design |
| 174-201 | 8. Instructions loaded into a session, and memory (8 kB) | design |
| 202-212 | 9. Changes per repository (2 kB) | core |
| 213-234 | 10. The risks of this part (3 kB) | skip |
| 235-255 | 11. The principal's steps, with their real cost (3 kB) | core |
| 256-259 | 12. Not covered in this sheet (1 kB) | design |
| 260-271 | 13. To check or try before a script or template is written (1 kB) | design |
| 272-282 | 14. Independent check, and what came after it (2 kB) | skip |

## part-4.md (345 lines, 77 kB): Part 4: The flow of code

| Lines | Section | Read |
|---|---|---|
| 5-48 | For people: the proposal in short (8 kB) | core |
| 51-68 | 1. The road out, and who can write at each station (3 kB) | design |
| 69-111 | 2. What looks at a change, and what each look is worth (9 kB) | design |
| 112-142 | 3. The merge (7 kB) | design |
| 143-171 | 4. Release and users (item 32) (6 kB) | design |
| 172-226 | 5. Code that comes in (15 kB) | design |
| 227-237 | 6. Code the routine runs from the checkout (2 kB) | design |
| 238-246 | 7. What runs on the workstation (1 kB) | design |
| 247-261 | 8. Tests outside the working VM (2 kB) | design |
| 262-271 | 9. Changes per repository (2 kB) | core |
| 272-291 | 10. The risks of this part (4 kB) | skip |
| 292-314 | 11. The principal's steps, with their real cost (4 kB) | core |
| 315-318 | 12. Not covered in this sheet (1 kB) | design |
| 319-332 | 13. To check or try before a script or template is written (1 kB) | design |
| 333-345 | 14. Independent check (4 kB) | skip |

## part-5.md (308 lines, 76 kB): Part 5: Watch and record

| Lines | Section | Read |
|---|---|---|
| 5-45 | For people: the part in short (9 kB) | core |
| 50-75 | 1. What is recorded, and who can change it (5 kB) | design |
| 76-100 | 2. The round: one script, no model (8 kB) | design |
| 101-132 | 3. Flags (9 kB) | design |
| 133-180 | 4. Records that leave a VM (14 kB) | design |
| 181-204 | 5. The reader VM (6 kB) | design |
| 205-216 | 6. What waits for the principal (3 kB) | design |
| 217-228 | 7. Changes per repository (2 kB) | core |
| 229-253 | 8. The risks of this part (3 kB) | skip |
| 254-276 | 9. The principal's steps, with their real cost (3 kB) | core |
| 277-280 | 10. Not covered in this sheet (1 kB) | design |
| 281-295 | 11. To check or try before a script is written (1 kB) | design |
| 296-308 | 12. Independent check (3 kB) | skip |

## part-6.md (424 lines, 95 kB): Part 6: Recovery and care

| Lines | Section | Read |
|---|---|---|
| 5-64 | For people: the part in short (14 kB) | core |
| 69-94 | 1. What a machine holds, and what happens to it at a rebuild (3 kB) | design |
| 95-116 | 2. The copies (5 kB) | design |
| 117-141 | 3. Three kinds of rebuild (8 kB) | design |
| 142-163 | 4. After a flag (8 kB) | design |
| 164-179 | 5. Templates, and keeping them in step (3 kB) | design |
| 180-224 | 6. The check that guards are live (7 kB) | design |
| 225-240 | 7. What lapses: the dated list, and the review of access (3 kB) | design |
| 241-252 | 8. Private text in public places (3 kB) | design |
| 253-277 | 9. Limits on cost and resources (5 kB) | design |
| 278-295 | 10. Wrong targets, shared checkouts, destructive slips (2 kB) | design |
| 296-306 | 11. Data: writing only where it is needed (2 kB) | design |
| 307-321 | 12. The procedures the principal runs by hand (2 kB) | design |
| 322-334 | 13. Changes per repository (3 kB) | core |
| 335-361 | 14. The risks of this part (4 kB) | skip |
| 362-387 | 15. The principal's steps, with their real cost (4 kB) | core |
| 388-398 | 16. Not covered in this sheet (1 kB) | design |
| 399-417 | 17. To check or try before a script or template is written (1 kB) | design |
| 418-424 | 18. Independent check (3 kB) | skip |

## part-7.md (254 lines, 59 kB): Part 7: Tools and providers

| Lines | Section | Read |
|---|---|---|
| 7-37 | For people: the part in short (11 kB) | core |
| 40-59 | 1. Which tool and model does which work (4 kB) | design |
| 60-86 | 2. What the tool will not let us look at (9 kB) | design |
| 87-98 | 3. The vendor's Cyber Verification Program (looked up; support articles 14604842, "Updated (3 kB) | design |
| 99-120 | 4. Other providers' tools (5 kB) | design |
| 121-128 | 5. An open-weight model on hardware the institute controls (1 kB) | design |
| 129-152 | 6. The comparison of tools (FT3) (3 kB) | design |
| 153-177 | 7. Limits, the week, and what pays for unattended runs (Part 6's first questions) (5 kB) | design |
| 178-184 | 8. Claude Code's version, channel and defaults per machine (handed over by Part 4) (1 kB) | design |
| 185-193 | 9. What to raise, and with whom (2 kB) | design |
| 194-211 | 10. The risks of this part (2 kB) | skip |
| 212-228 | 11. The principal's steps, with their real cost (2 kB) | core |
| 229-232 | 12. Not covered in this sheet (0 kB) | design |
| 233-241 | 13. To check or try before a template, brief or choice (1 kB) | design |
| 242-254 | 14. Independent check (3 kB) | skip |
