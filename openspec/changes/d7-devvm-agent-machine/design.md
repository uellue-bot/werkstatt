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
| 4 | An agent machine shares nothing: `create --agent` shares no workspace whatever `DEVVM_SHARE_WORKSPACE` says, and `devvm ssh` forwards no agent to it whatever `DEVVM_SSH_FORWARD_AGENT` says. devvm's default `DEVVM_SHARE_WORKSPACE=1` stays for ordinary VMs. That `create --agent` stops on a bind mount in `DEVVM_MOUNTS` is a proposal: silently dropping a mount the user named would surprise. So no enrolled machine shares a checkout, and the earlier stop in `setup-dev` is not needed. | the principal, answers 74 P ("That sounds like agood idea!") and 76 P; E54; D 15, 26; the bind mount: proposal | yes |
| 8 | A VM is an agent machine by `devvm create --agent NAME`; `--no-agent` makes an ordinary one. `DEVVM_AGENT_DEFAULT=1` in `site.env` makes `--agent` the default on that workstation; without it the default is devvm's of today. The setting `DEVVM_AGENT_MACHINE` of earlier versions of this change is gone. | the principal, answer 76 P: "sounds good!" | the mark of one VM: no; the names: yes |
| 9 | The mark is stored where devvm keeps what it knows of one VM: the domain's libvirt metadata in devvm's namespace (`META_URI`, script line 530), where `create` records the shared workspace (lines 906 to 908) and `vm_workspace` reads it (804 to 811). An agent machine shares nothing, so its entry is the mark alone. It lives on the workstation, so root in the machine cannot change it, and `virsh undefine` at `destroy` removes it with the VM. Every command reads it there; none takes an option for it after `create`, and none writes it again. A VM without it is an ordinary VM. | the place: proposal, after the code; "for its life": 76 P | yes |
| 10 | `devvm setup` asks a third question, after pool and public key: agent machines by default, yes or no, default no; the answer is written as `DEVVM_AGENT_DEFAULT` with a comment line, as the other two are. | the principal, in the chat on 2026-12-02: "Btw, `devvm setup` would be a good place to settle the defaults with the user, no?", read as this one default | yes |
| 11 | With an existing `site.env`, `setup` offers its values as the defaults of the questions and keeps every line it does not ask about. Today it writes the file whole after "exists, overwrite?" (`cmd_setup`, script lines 66 to 109; the question at 69), which would remove the `DEVVM_ENROL_*` lines of a workstation already set up. | the directing session's proposal | yes |
| 12 | `setup` does not ask about `DEVVM_SSH_FORWARD_AGENT`: forwarding is meant to be discouraged, and a question would offer it. | the directing session's proposal | yes |
| 5 | `destroy` removes the host key of an agent machine; `create` then makes a new one, as it does for a new name. | issue 7 | yes |
| 6 | After `setup-dev`, devvm keeps the token file on the workstation and says so, naming the file; removing it is the principal's. | proposal; the standing rule against deleting on a person's behalf | yes |
| 7 | devvm's `design/requirements.md` and `design/spec.md` change in the same commit as its code. Its Claude Code hooks do not run on the build machine; what they would check is done by hand and said in the hand-over. | devvm's `CLAUDE.md`; the build machine's instructions | no |

## Risks

- The names of d2 and d3 may differ from the ones used here; task 2.1 of the interface's change matches them.
- A VM made before this change keeps the principal's identity and the shared token; nothing here removes them. It has no mark and cannot get one: an agent machine is made anew. The move of today's VMs is the principal's (`design/plan.md`, section 9).
- A user with `virsh` on the workstation can edit the metadata by hand. That is the principal's own account, not something an agent machine reaches.
- Not in this change: a current `gh` in every VM by default, which the principal answered for devvm on 2026-11-20 (`design/requirements.md`, section 4) and which devvm at `2649ab5` does not do (W10-11). It has no piece in the plan; until it has, the enrolment's list of installs carries `gh`.
- A machine "that holds nothing" for a reviewer (W09-16) is an agent machine on which `setup-dev` is not run; this change makes that possible and adds no kind of its own.

## Questions for the principal

None is open. Answered on 2026-12-02 (`openspec/stage-3-answers.md`, 54): a left-over shared-token line stops `setup-dev` for an agent machine (decision 1). Answers 74 and 76: how a machine is marked and what the mark implies (decisions 4, 8 and 9).

This change owns the mark's definition. The changes `d2-site-lock`, `d3-create-from-remote`, `d4-ssh-options` and `d5-copy` refer to it and use its names: `--agent`, `--no-agent`, `DEVVM_AGENT_DEFAULT`.

## Who builds, who reviews

`design/plan.md`, section 5: code without a guard, Sonnet 5.5. Its review on Fable 5.2, since it carries the token (a proposal). One agent, one worktree of `~/devvm`; the pull request cites this change by its path and Werkstatt's commit.
