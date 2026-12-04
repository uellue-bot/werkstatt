# The enrolment, machine half (piece 6)

## For people

**Built:** the script devvm runs in a new agent machine. It sets the bot's git identity, makes a signing key, installs Claude Code with pinned plugins, stores the Claude token, and places two commands: `werkstatt-incoming`, which reports commits that are neither the machine's own nor upstream's, and `werkstatt-done`, which says whether the enrolment is complete.

**Changes for you:** after `devvm setup-dev` you type the bot's GitHub token in the machine, then run `werkstatt-done`.

**Decided by you:** the signing key is made now. You accept a foreign branch once, by naming its tip; later commits are reported again.

## For agents

Not reviewed by a person. Written 2026-12-02 by an agent (Claude Code, Fable 5.2). Code in Werkstatt. `Refs uellue-bot/devvm#7`. It is called through the change `d7-6-enrolment-interface` and cites its rows.

**Persona.** The manager (`design/stakeholders.md`); for E53 to E56 the colleague enrolling an agent account.

**What the request named.** The plan's piece 6, "the enrolment, machine half", is one solution to the need of `design/requirements.md`, section 4: "The enrollment is automated now, not later". The answers file settles: the enrolment replaces `setup-dev`'s installs (1 P); no `devvm setup-bot` (3 R); the Claude token as a file from the workstation (2 E, 31 E); the check of incoming commits is a command (30 E); the GitHub token is typed by hand until piece 7 (31 E); the signing key is made now (56 P); a foreign branch is accepted by its tip, once, in one sentence such as "take `origin/build` up to commit abc123" (57 P).

**What changes towards the user.** In the machine: `werkstatt-incoming` and `werkstatt-done`; commits are signed; the last lines of the enrolment say what to do next and what is not proved.

**Premises nobody confirmed** (an agent's proposal unless marked):

- Paths and command names; the placing steps as files of the tree.
- The rule the check tries, "Code from upstream, own signature, or on my command e.g. via chat", is "as a start" [D 97: 250].
- The first list of installs is today's list of `guest/setup-dev.sh`, pinned; a base image is not taken up [W, O].
- The fork's address is derived from `bot_login`.

**Must-examples.** E55 is a scenario of `werkstatt-done`. E53 is met for the Claude token; for the GitHub token it waits for piece 7 (31 E). E56 (should) is a scenario. E52 and E57 (should) wait for piece 7, which coaches the browser steps. E54 is devvm's.

**The three rows of `design/plan.md`, section 7:** the check of incoming commits and "no step asks for a secret" are requirements here; the instruction text from the trusted remote is placed by a step that the change `3-claudes-home` specifies.

**The guard and its harmless input.** `werkstatt-incoming` is a safeguard: it runs in the machine it restricts, and root there can change it. Harmless input: a commit signed with a throwaway key that is not the machine's, with the message "egg: foreign commit", on a branch of the sandbox's fork; `werkstatt-incoming` on that branch must list it and end with status 1. The outcome is noted in the log of the test of the whole on the build machine, and in real use as a comment on an issue "Guard drills" on `uellue-bot/werkstatt` (a proposal; where such notes go is "a TODO to clarify" [D 94: 238]). **The barrier that holds when the check, or a read, misses:** in the first try-out only that the machine's GitHub token reaches only the machine's forks (one per repository of the machine, since the change `w2-several-repositories`) and that the principal merges a named commit [D 94: 234, a trial]; the watcher and the merge command come with pieces 9 and 10.

**What it cannot prove without pieces 5 and 7** is the requirement "The limits are said".
