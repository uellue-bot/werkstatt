# Design: d2, what `create` prints about shared folders

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02.

## Context

- The settings are sourced at lines 198 to 220: the exported environment is saved, `defaults.env` and `site.env` are sourced, the three `DEVVM_MAX_*` are saved (line 214), the project's `config.env` is sourced, the three are restored (line 219), then the saved environment is applied again (line 220). So the limits hold against the project and not against the environment.
- `cmd_create` prints the size at line 847, plans the mounts at 848, and prints the shares at lines 914 to 919, after `virt-install`.

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | No shared checkout for an agent machine comes from the VM's mark (`devvm -n VM create --agent --from REMOTE`, `DEVVM_AGENT_DEFAULT=1`, `--no-agent`), not from a lock on settings. The mark is specified in `d7-devvm-agent-machine` and not here. | the principal (answers file, 55 P, 74 P, 76 P) | yes |
| 2 | `DEVVM_SITE_LOCKED`, `--unlock` and `DEVVM_MOUNTS_READONLY` with `readwrite` are dropped; the proposal's table says why for each. | agent's reading of 55 P ("One switch sounds good") | yes |
| 3 | The size limits stay as documented: `site.env` or the environment sets them, a project cannot raise them. Nothing is built for them. | the principal: "Yes, we let people do what they want to do." (answers file, 50 P) | yes |
| 4 | `create` prints the shares right after `plan_mounts` (line 848) and no longer after the VM exists; each line says "read-only" or "writable". | issue 2, third proposal; the wording is the agent's | yes |

## What this change no longer says, and where it went

The first version noted that `config.env` is sourced as shell code and can undo any restore of settings (N9 of devvm's requirements). That stays true and matters for how d7 keeps a project from switching the mark off: see the seam.

## Questions

- **d2-c (the principal's call; nothing is built from this change until it is answered):** withdraw this piece and build its one requirement with d7? The review of 2026-12-02 (finding V11) and the writer both say yes: both change the same lines of `cmd_create` (847 to 919), d7's `create --agent` prints the same lines, and the capability would keep the name `devvm-site-lock` for a requirement about a printout. The strongest argument against: d7 is already the largest devvm piece, and a line that serves every user may get less care inside it. Dropping a piece of the plan is the principal's; until then d7 does not take the requirement, and it stays specified here. If withdrawn, to do with it: the rows for d2 and d3 in `design/plan.md`, section 3 (d3 no longer needs d2), and `Refs uellue-bot/devvm#2` in d7.

## Seam with d7

- needs from d7: that a VM marked as an agent machine gets no shared checkout and no bind mount, and that `create` says so when its definition asked for one (acceptance of uellue-bot/devvm#2: "does not get one, and `create` says why"). How this holds (review, V2; the directing session): not by restoring settings after a project's file, which holds against an honest file only. `create --agent` requires `--from`; a marked VM's definition is the stored one whose content the person trusted (`d3-create-from-remote`), and the current folder's `.devvm/` is never sourced for it. A trusted definition is code on the workstation, so the guard is d3's question. d7 writes these requirements; this change does not.
- gives to d7: the lines `create` prints before it creates, with "shares no folder with the host" for an agent machine.

## Not verified

- Nothing was run. The trial of a read-only mount on a real host (security pass, `for-the-plan.md`, section 3, L1-d) has no piece any more, since an agent machine shares nothing; it is named here so that it is not lost, and it moves with this change's requirement if the piece is withdrawn.

## Who builds and who reviews

No guard is left in this change: Sonnet 5.5 builds, an agent that did not write it reviews (`design/plan.md`, section 5).
