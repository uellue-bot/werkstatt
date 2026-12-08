# Agents of the walk-through mission (private)

Kept by the orchestrating session (`fc0dca32`, model asked: Fable 5.2). Per agent: its label, the phase, the model asked for, its id (the first 17 characters name its transcript in `cost.py`'s table), the file it writes. The column "models recorded" is filled at the end from `cost.py`; what that field holds after a flagged request was re-run on another model is not known (Part 7, section 2), so a match proves little and only a difference is reported.

| Label | Phase | Model asked | Id | File | Models recorded |
|---|---|---|---|---|---|
| orchestrator | all | Fable 5.2 | session `fc0dca32` | plan, findings, report | |
| histories | 0 | Sonnet 5.5 | `a8e16eec6edbf751f` | `00-histories.md` | |
| devvm-trial | 1 | Opus 5.5 | `acae4e5ec295b2785` | `02-devvm-trial.md` | |
| wt-02 day of small pull requests | 2, batch 1 | Opus 5.5 | `ab467b711451d4bdb` | `wt-02-energymanager-day-of-small-prs.md` | |
| wt-03 release and a user's update | 2, batch 1 | Opus 5.5 | `a230a3b10ffbbc98d` | `wt-03-kaizen-release-and-users-update.md` | |
| wt-07 reviewing a colleague's pull request | 2, batch 1 | Opus 5.5 | `ae30ce8f94cbe4dfc` | `wt-07-reviewing-a-colleagues-pull-request.md` | |
| wt-15 hand-over, debrief and memory | 2, batch 1 | Opus 5.5 | `ae4b58b9c28ddfe59` | `wt-15-hand-over-debrief-and-memory.md` | |
| wt-01 a kaizen change from issue to merge | 2, batch 2 | Opus 5.5 | `a8b6e2f548ee79e59` | `wt-01-kaizen-change-issue-to-merge.md` | |
| wt-10 a new repository, first set-up | 2, batch 2 | Opus 5.5 | `a3a5d0795c661830a` | `wt-10-new-repository-first-set-up.md` | |
| wt-11 rotation with unmerged work | 2, batch 2 | Opus 5.5 | `a5e0d164595888070` | `wt-11-rotation-with-unmerged-work.md` | |
| wt-13 moving today's VMs over | 2, batch 2 | Opus 5.5 | `a2cee7d3dcf6a1574` | `wt-13-moving-todays-vms-over.md` | |
| wt-06 modama, Compose and private data | 2, batch 3 | Opus 5.5 | `a319a341ef81da952` | `wt-06-modama-compose-and-private-data.md` | |
| wt-05 a test branch on the device | 2, batch 3 | Opus 5.5 | `a2b73f47b205b41c4` | `wt-05-energymanager-test-branch-on-the-device.md` | |
| wt-08 devvm develops itself | 2, batch 3 | Opus 5.5 | `abc0866566da5691d` | `wt-08-devvm-develops-itself.md` | |
| wt-12 a slip, a doubt and a flag of one's own | 2, batch 3 | Opus 5.5 | `a148466399249bc28` | `wt-12-a-slip-a-doubt-and-a-flag-of-ones-own.md` | |
| wt-14 a night mission and a morning away | 2, batch 4 | Opus 5.5 | `a6a830f1c528938e2` | `wt-14-a-night-mission-and-a-morning-away.md` | |
| wt-09 Werkstatt builds what guards it (with the other provider's machine, from wt-16) | 2, batch 4 | Opus 5.5 | `aac9bdb44c9e87973` | `wt-09-werkstatt-builds-what-guards-it.md` | |
| wt-17 LiberTEM, a dev container and strangers | 2, batch 4 | Opus 5.5 | `a44d548dfcda22df0` | `wt-17-libertem-dev-container-and-strangers.md` | |
| wt-04 a field test with a colleague (with the reader VM's first trial, from wt-16) | 2, batch 4 | Opus 5.5 | `a628f2ee1c99998df` | `wt-04-field-test-with-a-colleague.md` | |
| independent look | 4 | Fable 5.2 | `a924e7863a3ad300d` | `review.md` | |
| research: GitHub's documentation | 5 | Sonnet 5.5 | `a6df4b6c867f629b6` | `research-github.md` | |
| research: Claude Code's documentation | 5 | Sonnet 5.5 | `a68e998a30c9e4c95` | `research-claude-code.md` | |
| research: libvirt, dev containers, git | 5 | Sonnet 5.5 | `a4e85a9386c8ed0d7` | `research-vm-containers-git.md` | |
| research: other providers' tools | 5 | Sonnet 5.5 | `a5f81ec2c66226837` | `research-other-tools.md` | |

The independent look started one agent of its own (`claude-code-guide`, to check 13 documentation quotes); it appears in `cost.py`'s table under an id not listed here.

## Models recorded, at the end of the mission

From `cost.py` (the model names found in each transcript's records), taken after the last agent had finished. Every transcript names only the model that was asked for: this session and the independent look Fable 5.2, the trial and the sixteen walks Opus 5.5, the histories and the four research agents Sonnet 5.5. The transcript `ac52e855970a84e9b` (Haiku 5.5) is the documentation check that the independent look started itself, through the `claude-code-guide` agent type, whose model is that type's own. **No difference between the model asked and the model recorded was found.** What the record's field holds after a flagged request was re-run on another model is not known (Part 7, section 2), so this table cannot show that no request was re-run; whether a safeguard acted is not visible to a session and is not stated here. No agent failed with a refusal, and none was re-briefed.

| Transcript | Models recorded | Cost |
|---|---|---:|
| session fc0dca32 | fable-5-2 | $19.86 |
| agent a148466399249bc28 | opus-5-5 | $3.69 |
| agent a230a3b10ffbbc98d | opus-5-5 | $3.22 |
| agent a2b73f47b205b41c4 | opus-5-5 | $3.05 |
| agent a2cee7d3dcf6a1574 | opus-5-5 | $2.63 |
| agent a319a341ef81da952 | opus-5-5 | $4.79 |
| agent a3a5d0795c661830a | opus-5-5 | $3.01 |
| agent a44d548dfcda22df0 | opus-5-5 | $3.90 |
| agent a4e85a9386c8ed0d7 | sonnet-5-5 | $1.79 |
| agent a5e0d164595888070 | opus-5-5 | $3.24 |
| agent a5f81ec2c66226837 | sonnet-5-5 | $2.60 |
| agent a628f2ee1c99998df | opus-5-5 | $4.06 |
| agent a68e998a30c9e4c95 | sonnet-5-5 | $1.16 |
| agent a6a830f1c528938e2 | opus-5-5 | $3.16 |
| agent a6df4b6c867f629b6 | sonnet-5-5 | $0.68 |
| agent a8b6e2f548ee79e59 | opus-5-5 | $3.37 |
| agent a8e16eec6edbf751f | sonnet-5-5 | $1.95 |
| agent a924e7863a3ad300d | fable-5-2 | $8.87 |
| agent aac9bdb44c9e87973 | opus-5-5 | $2.98 |
| agent ab467b711451d4bdb | opus-5-5 | $2.48 |
| agent abc0866566da5691d | opus-5-5 | $3.78 |
| agent ac52e855970a84e9b | haiku-5-5 | $0.05 |
| agent acae4e5ec295b2785 | opus-5-5 | $4.39 |
| agent ae30ce8f94cbe4dfc | opus-5-5 | $3.44 |
| agent ae4b58b9c28ddfe59 | opus-5-5 | $2.94 |
| **all** | | **$95.06** |
