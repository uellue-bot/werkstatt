# Design: d2, a site's lock and read-only mounts

Not reviewed by a person. Line numbers are of `~/devvm/devvm` at `2649ab5`, looked up on 2026-12-02.

## Context

- The settings are sourced at lines 198 to 220: the exported environment is saved, `defaults.env` and `site.env` are sourced, the three `DEVVM_MAX_*` are saved (line 214), the project's `config.env` is sourced, the three are restored (line 219), then the saved environment is applied again (line 220). So the limits hold against the project and not against the environment.
- **Documented behaviour and code agree here, and the answers file differs from both.** `README.md` ("`site.env` (or the environment)"), `defaults.env` (lines 15 and 16), the comment at line 388 and the test `test_environment_can_override_the_site_limits` all say the environment sets the limits. The answers file (4 E) wants a site's lock to hold against the environment.
- `plan_mounts` (lines 568 to 645) knows `readonly` and `ro`; any other word is "Unsupported option". `README.md` says the host enforces `readonly`.

## Decisions

| No. | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The lock holds against the environment, with one way out: a flag on the one command. | endorsed lean (answers file, 4 E; D 8) | yes |
| 2 | One list, `DEVVM_SITE_LOCKED`, instead of one switch per setting. Three users exist: the shared checkout and the mounts here, the settings of d3 and d4. The names are open to the principal and to devvm's maintainers. | agent's proposal | yes, until a site uses it |
| 3 | The size limits behave as today unless the site lists them. So no default changes for a user who sets nothing. | the principal: "Yes, we let people do what they want to do." (answers file, 50 P) | yes |
| 4 | A value that is not applied does not stop `create`; the site's value is used and a message says so. The owner rejected "clamping silently" for the limits (F10 of devvm's requirements); this is not silent, and issue 2 words it so ("does not get one, and `create` says why"). The other choice, refusing, would stop every project whose committed `config.env` sets the value. | agent's proposal | yes |
| 5 | The way out is a global option before the command, like `-n`: the settings are read before the command is known (line 183 on), and d3 needs the same option for commands other than `create`. | agent's proposal | yes |
| 6 | `DEVVM_MOUNTS_READONLY` and the word `readwrite`. Under a locked 1, `readwrite` does not count. **Issue 2 says two things here:** its second proposal makes read-only "the default ... with `readwrite` as the word to type for an exception", its acceptance says a project's writable mount "does not get one". The two settings states (set; set and locked) give each sentence its case. | agent's proposal | yes |
| 7 | Implementation: the listed names are saved after `site.env` and restored after the environment is applied again, the way lines 214 and 219 do it for the limits. | agent's proposal | yes |
| 8 | Only `create` prints the message; other commands use the site's value without a line. | agent's proposal | yes |

## The limit of this guard

`config.env` and `commands.sh` are sourced as shell code. A file that runs code instead of setting variables can undo the restore (for example by changing the variable that holds the saved values before line 219 evaluates it). That is devvm's documented trust model (N9: "a project's `.devvm/` is code that runs on the host"), not a new finding. This change does not close it; d3 does, by taking `.devvm/` only from a trusted remote.

## Questions

- **d2-a, answered:** the size limits stay as documented; the environment sets them (answers file, 50 P).
- **Open with the principal, this change waits for it (answers file, 50 P):** "So defaults, not changeable, but user can override, and also make the override the default. I guess we'll have documentation why the default is no sharing?" devvm's default today is a shared checkout (`defaults.env`, line 44); the sentence takes "no sharing" as the default. That question, and what the lock is for an agent machine, are put back to the principal; decisions 1, 2 and 4 to 8 are not revised until the answer is in.
- **d2-b (the build can start on the lean):** names. `DEVVM_SITE_LOCKED`, `--unlock`, `DEVVM_MOUNTS_READONLY`, `readwrite` are the agent's; devvm's upstream has other maintainers who may want others.

## Seam with d7

- needs from d7: nothing.
- gives to d7: `DEVVM_SITE_LOCKED` is where a site makes one of d7's settings its own (for example the line for a shared Claude token, open item I1-d); d7 names the setting.

## Not verified

- That virtiofs refuses a write by root in the VM on a read-only share: the README says the host enforces it; task 1.3 tries it on a nested VM. On a real host it is a trial owed (security pass, `for-the-plan.md`, section 3, L1-d) and goes on the page "try this".
- Whether a project in use relies on the environment for a setting a site would lock.

## Who builds and who reviews

A piece that guards: code Opus 5.5, review on Fable 5.2 by an agent that did not write it, hallway test Sonnet 5.5 (`design/plan.md`, section 5).
