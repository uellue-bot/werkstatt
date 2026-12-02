# Design: d2, what `create` prints about shared folders

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02.

## Context

- The settings are sourced at lines 198 to 220: the exported environment is saved, `defaults.env` and `site.env` are sourced, the three `DEVVM_MAX_*` are saved (line 214), the project's `config.env` is sourced, the three are restored (line 219), then the saved environment is applied again (line 220). So the limits hold against the project and not against the environment.
- `cmd_create` prints the size at line 847, plans the mounts at 848, and prints the shares at lines 914 to 919, after `virt-install`.

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | No shared checkout for an agent machine comes from the VM's mark (`create --agent NAME`, `DEVVM_AGENT_DEFAULT=1`, `--no-agent`), not from a lock on settings. The mark is specified in `d7-devvm-agent-machine` and not here. | the principal (answers file, 55 P, 74 P, 76 P) | yes |
| 2 | `DEVVM_SITE_LOCKED`, `--unlock` and `DEVVM_MOUNTS_READONLY` with `readwrite` are dropped; the proposal's table says why for each. | agent's reading of 55 P ("One switch sounds good") | yes |
| 3 | The size limits stay as documented: `site.env` or the environment sets them, a project cannot raise them. Nothing is built for them. | the principal: "Yes, we let people do what they want to do." (answers file, 50 P) | yes |
| 4 | `create` prints the shares right after `plan_mounts` (line 848) and no longer after the VM exists; each line says "read-only" or "writable". | issue 2, third proposal; the wording is the agent's | yes |

## What this change no longer says, and where it went

The first version noted that `config.env` is sourced as shell code and can undo any restore of settings (N9 of devvm's requirements). That stays true and matters for how d7 keeps a project from switching the mark off: see the seam.

## Questions

- **d2-c (the build can start on the lean):** is the one remaining requirement built as a change of its own, or with d7, whose `create --agent` prints the same lines? Lean: with d7; this change is then withdrawn and issue 2 is served by d7 (`Refs`).

## Seam with d7

- needs from d7: that a project's `config.env` and the environment cannot give a VM marked as an agent machine a shared checkout or a bind mount, and that `create` says so when a project asked for one (acceptance of uellue-bot/devvm#2: "does not get one, and `create` says why"). The mark and `DEVVM_AGENT_DEFAULT` therefore have to be read where a project's file cannot change them.
- gives to d7: the lines `create` prints before it creates, with "shares no folder with the host" for an agent machine.

## Not verified

- Nothing was run. The trial of a read-only mount on a real host (security pass, `for-the-plan.md`, section 3, L1-d) has no piece any more, since an agent machine shares nothing; it is named here so that it is not lost.

## Who builds and who reviews

No guard is left in this change: Sonnet 5.5 builds, an agent that did not write it reviews (`design/plan.md`, section 5).
