# Design: what devvm puts into an agent machine

Not reviewed by a person. Marks as in `design/design.md`; "proposal" means an agent's proposal in this change.

## Context

devvm at `2649ab5`: `create` copies the workstation's git name and e-mail (script lines 732 to 737); `cmd_setup_dev` reads them again (1443, 1444) and pipes the file named by `DEVVM_CLAUDE_TOKEN_FILE` to `guest/setup-dev.sh` (1445 to 1458), which exports the token from the top of `.bashrc` and installs Claude Code, two plugins, Node.js and OpenSpec at their newest. `destroy` keeps the host key (1165). The hints that name `claude` are lines 822 to 824, 1447, 1448 and 1460. Issue 7 gives "731, 824, 1460" for the hints; 731 is the line that sets the login folder.

For a machine that is not an agent machine, devvm stays as F11, N1 and N2 of `~/devvm/design/requirements.md` and "setup-dev and the Claude Code token" of `~/devvm/design/spec.md` have it. "Agent machine" is the term of `GLOSSARY.md`.

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | The token is named on the command, per run. A set `DEVVM_CLAUDE_TOKEN_FILE` is refused for agent machines, whoever set it. | 2 E, 31 E for the file; the refusal: the principal, answer 54 P ("Ok that sounds good"), after I1-d and the pattern of 4 E ("a flag on the one command, never a variable left exported") | yes |
| 2 | A token file readable by others is refused, where today's devvm warns. | proposal; the file is one machine's credential | yes |
| 3 | Without `--claude-token-file` the enrolment is still run; devvm prints no hint about a login. | D 106: 265 (a trial); 31 E | yes |
| 4 | An agent machine that shares the workstation's checkout is not enrolled. | E54; D 15, 26 | yes |
| 5 | `destroy` removes the host key of an agent machine; `create` then makes a new one, as it does for a new name. | issue 7 | yes |
| 6 | After `setup-dev`, devvm keeps the token file on the workstation and says so, naming the file; removing it is the principal's. | proposal; the standing rule against deleting on a person's behalf | yes |
| 7 | devvm's `design/requirements.md` and `design/spec.md` change in the same commit as its code. Its Claude Code hooks do not run on the build machine; what they would check is done by hand and said in the hand-over. | devvm's `CLAUDE.md`; the build machine's instructions | no |

## Risks

- The names of d2 and d3 may differ from the ones used here; task 2.1 of the interface's change matches them.
- A VM made before this change keeps the principal's identity and the shared token; nothing here removes them. The move of today's VMs is the principal's (`design/plan.md`, section 9).

- Not in this change: a current `gh` in every VM by default, which the principal answered for devvm on 2026-11-20 (`design/requirements.md`, section 4) and which devvm at `2649ab5` does not do (W10-11). It has no piece in the plan; until it has, the enrolment's list of installs carries `gh`.
- A machine "that holds nothing" for a reviewer (W09-16) is an agent machine on which `setup-dev` is not run; this change makes that possible and adds no kind of its own.

## Questions for the principal

None is open. Answered on 2026-12-02 (`openspec/stage-3-answers.md`, 54): a left-over shared-token line stops `setup-dev` for an agent machine (decision 1).

Not settled, and outside this round: how a machine is marked as an agent machine. `DEVVM_AGENT_MACHINE=1` stands as written until that is.

## Who builds, who reviews

`design/plan.md`, section 5: code without a guard, Sonnet 5.5. Its review on Fable 5.2, since it carries the token (a proposal). One agent, one worktree of `~/devvm`; the pull request cites this change by its path and Werkstatt's commit.
