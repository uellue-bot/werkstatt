# Werkstatt: coarse skeleton for the synthesis (private)

> **Record, not the current design (note of 2026-12-02).** This text is kept as it was written, to show how the design was worked out. The design as it stands is `stepback/whole.md`; `stepback/changes-to-sheets.md` lists what no longer holds here.

Written by the agent on 2026-12-01; the order and the seven parts were accepted by the principal the same day ("82 yes"). Everything else here is a first cut, not agreed, and not reviewed by a person. Private: it names security findings.

**What this file is.** The top of a tree. It lists the parts of the system, says in a few lines what each part is about and what is already settled, and fixes the rules by which every finding, practice and remark is sorted into one part. The detail stays in its sources; `01-index.md` (generated) lists what belongs to each part, and each part later gets a sheet of its own.

**What it builds on.** `design/requirements-workstreams.md` (needs, section 2.11 on safety), `design/architecture-workstreams.md` (the homes and the nine conventions, accepted 2026-11-25), the FMEA and its reviews (`../fmea-*.md`), the practice research (`../fmea-indep-B*.md`), the study of a messaging protocol (`../amp-study.md`) and the collection of the principal's remarks (`../fmea-collection.md`, rounds 1 to 18).

## Part 0: Principles that hold across all parts

- **Four aims** (principal, round 8): acceptable risk; good detection when things go wrong; limited reach; recovery.
- **The constraint:** everything works as smoothly as today or better. The safe way is the smooth way; an unsafe practice needs a specific action by the user. The yardstick for effort is a login flow.
- **Barrier or safeguard** (`GLOSSARY.md`): a barrier sits where no session it restricts can change it; a safeguard is a check within the agent's reach. "We need barriers and limited scopes."
- **Input, reach, agency:** harm needs untrusted input, something sensitive in reach and a way to act together. Roles and machines are cut so that the three do not meet (principal, round 14).
- **Authority comes from the channel and the person, not from the text.**
- **A flag only raises attention.** Nothing an agent writes approves anything or lowers attention.
- **Nothing cascades:** every step that widens an agent's reach has a slow human or a hardened check in it (requirements 2.11).
- **Existing tools, linked;** no code of our own without a reason (architecture, section 1).
- **Try, then adjust** (principal, round 14).

## The seven parts

Sorting rule: an item belongs to the part whose question it answers. Where two fit, the first that applies in the order below is the main part and the other is noted.

### Part 1: Layers and boundaries

- **Question:** what runs where, and what may never cross from one place to another?
- **Covers:** host, VM, Claude's own home folder, the checkout, the sandbox for commands; shared folders and mounts; sockets and messaging between sessions; the ways into a VM (SSH, editors, Remote Control as a connection, clipboard); the network a VM may reach; where unattended runs are started.
- **Settled so far:** the Matryoshka (host from Claude, Claude from what it works on); Claude gets its own home folder and the checkout is added with `--add-dir` (principal, rounds 15 and 16; probes of 2026-11-30); no `.claude` folder, socket folder, repository or worktree shared across a barrier; code leaves a VM only by push (architecture, convention 9, proposed); messaging between sessions disabled in both layers as far as possible; terminal and GitHub are the ways in for now, no `ssh -A` (round 18).
- **Lives in:** devvm (VM and dev container templates), the Werkstatt repository (settings templates).

### Part 2: Identity and credentials

- **Question:** who is who, what does each hold, for how long, and how is it proven who did something?
- **Covers:** the principal's own accounts and the mailbox behind them; the machine account; tokens (GitHub, the Claude login against a token for model requests only); SSH and signing keys; enrolment, rotation, expiry and revocation; scopes; signatures on commits and messages as proof of which VM.
- **Settled so far:** one machine account with a narrowed token and no user permissions (runbook, 2026-11-30); credentials live in no repository; all access flows from what the principal unlocks (requirements 2.11); a finer identity than the shared account is wanted, verified by a signature per VM; a token by default and a full login only when warranted; core access (keys, mail, authenticator) stays off the agents' machines; never a connector to e-mail (round 15). Proposed, not agreed: a token and a signing key per VM, issued at enrolment from the host, rotated together with the VM.
- **Lives in:** devvm (enrolment), the host (scripts of the officer), the password manager and GitHub's own lists.

### Part 3: Channels and authority

- **Question:** how do instructions, hand-overs, approvals and reports reach an agent or the principal, and whose word counts?
- **Covers:** terminal, trackers, the portfolio, Remote Control as a channel for commands; text that reaches an agent from outside (issues, pages, tool output, other agents) and what it may cause; approvals and the second channel; cover lines and signed messages; the instruction files and memory loaded into a session.
- **Settled so far:** a workstream is an issue, labels are the shared vocabulary, approvals stay in the chat (architecture, conventions 1, 2, 7); only the principal's text counts as a confirmation; trust goes by source; a second channel for what looks suspicious, as an idea worth pursuing (principal, 2026-11-30); instructions loaded into a session stay in view and version-controlled, and memory is routed and cleared (requirements 2.11; working tracker issue 12).
- **Lives in:** the Werkstatt repository (labels, briefs), the portfolio, each project's instruction files.

### Part 4: The flow of code

- **Question:** how does code get from a VM to users, and how does foreign code get in, without running where it should not?
- **Covers:** branch, review, merge, release, the marketplace and its users; the review agent and its brief; CI; hooks and scripts a repository ships and its routine runs; dependencies, plugins and skills from others; testing an agent's branch on the host.
- **Settled so far:** the agent never merges; merges go through the principal's review; a trial of code owners and a CI job that points at sensitive changes is in draft pull request 14; auto-update only for what went through more than a change on `main` and a tag, releases from tags after some QA (principal, 2026-11-30); tests on the host are sometimes needed and run sandboxed by default (round 1); released and checked versions are preferred for what comes in (requirements 2.11).
- **Lives in:** each project (its rules for merges and releases), the kaizen plugin (the review brief), the Werkstatt repository (the release process).

### Part 5: Watch and record

- **Question:** how do we notice, outside the place where it happens, that something went wrong or is about to?
- **Covers:** records that leave a VM; the consistency checks of the whole (the Polier); the reader roles (inspector of material, pointer for the human review, outside debrief); where flags arrive and what they may claim; false alarms; what GitHub itself records.
- **Settled so far:** the roles are cut by input, reach and agency; one reader VM that holds nothing; the officer and the Polier start as scripts on the host, advisory first; flags arrive where working VMs cannot write, such as an issue assigned to the principal (principal, rounds 13 to 15).
- **Lives in:** the host (scripts), a reader VM, the portfolio (the one list for the principal).

### Part 6: Recovery and care

- **Question:** what keeps an honest slip small, and how do we get back after a slip or an attack?
- **Covers:** the home of the private record and backup; rebuilding a VM; templates and defaults for VMs, dev containers and repositories; the check that guards are live; limits on cost and resources; wrong targets; exceptions that stay; a write sandbox for data.
- **Settled so far:** a suspect VM is rebuilt, never cleaned; templates with good defaults and a fitted write sandbox, as ideas (principal, round 1); the private record has a repository in the VM that the host pulls (2026-12-01, "for now").
- **Lives in:** devvm (templates), each project (repository defaults), the host (copies).

### Part 7: Tools and providers

- **Question:** which agent tool and model does which work, and what do we do about what a tool will not let us look at?
- **Covers:** the behaviour of the model's safeguards as observed by the principal; a second provider and an open-weight fallback; the comparison of tools; what to raise with a vendor.
- **Settled so far:** a second provider for securing and auditing the Claude setup, for probing, and for code that handles authorization or authentication, not for everyday code; the tool is chosen at the start of a piece of work (principal, rounds 4 and 5); the attacker's side of an analysis is done with a model that is not an Anthropic product (requirements 2.11).
- **Lives in:** the portfolio (the principal's settings), the Werkstatt repository (the comparison).

## Sorting rules settled while sorting (2026-12-01)

The two agents that sorted the FMEA and the published practices reported where the part definitions were unclear. These rules answer them; they are the agent's, not yet read by the principal.

- **Code from a checkout that runs inside Claude** (a hook, a skill, a check script): how it arrives, by commit, review and merge, is Part 4; where it runs and what it can touch there is Part 1.
- **The tool's own permission system as a guard** (deny rules, allow lists, hooks used as gates, settings that fail closed) is the inner layer of the Matryoshka and belongs to Part 1. Checking that such guards are live is Part 6.
- **Private material reaching a public place:** moved out by a hostile party it is Part 1; as a slip it is Part 6 with Part 1 noted.
- **Signed messages:** keys, what a signature covers and how it is verified are Part 2; wrapping of foreign text, approvals and whose word counts are Part 3.
- **Messaging between sessions:** the mechanism (socket, settings) is Part 1; text from another agent and its authority is Part 3.
- **What a repository ships:** instruction text is Part 3; hooks and scripts are Part 4.
- **Which model or provider does a job** is Part 7, also for a second model as reviewer and for a model as a supply chain; the job itself stays in its own part.
- **GitHub's own records** (activity view, security log) are Part 5. **Periodic review of access and exceptions** is Part 6 with Part 2 noted.
- **Working discipline** (claims taken as checked, sessions colliding on one checkout, open items never done) is Part 6, which so far is also where most honest-error rows land.
- **Part 0 or a part:** a principle that names no mechanism is Part 0; as soon as it names one, it goes to that mechanism's part.
- **Part 5 is mostly a second part.** Noticing is a column of almost every risk, so rows go to an earlier part first. The sheet for Part 5 draws on every item that names it second; the index lists those in full.
- **"No part fits"** holds remarks about the analysis itself (how to rank, which rows to split) and caveats on a whole list (quotes read through a summary, setting names unchecked). They concern the method, not the system.

## How the tree is filled

- `map-*.tsv`: one line per item with its id, kind, main part, other part, a cost mark where it is a measure, a short text and its source. Kinds: `risk` (an FMEA row), `practice` (published advice), `agreed` (said or accepted by the principal), `idea` (proposed, not agreed), `open` (a question for the principal), `todo` (a check or test to run), `fact` (a checked fact that constrains the design), `avoid` (a lesson on what not to build).
- Cost marks for measures (round 8): `N` nothing after setup; `E` one login-sized step per enrolment, rotation or release; `U` attention at each use; `?` not clear yet.
- `render.py` writes `01-index.md` from the map files and reports what fits no part.
- Then one sheet per part (`part-1.md` to `part-7.md`): what it must do, the risks it carries, what holds today, what is proposed and at what cost, what is decided, what is open; each checked by an agent that did not write it and by a walk through the principal's own steps.
