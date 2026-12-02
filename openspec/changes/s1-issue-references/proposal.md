# Piece s1, the part with behaviour: references that name their tracker

## For people

The plugin's check of commit messages learns the full form of a reference. Today `Refs uellue-bot/skills#13` earns a false warning that the reference is missing, and `Closes uellue-bot/skills#13` earns no reminder that it closes the issue on merge; both were tried. After the change the first is accepted and the second is reminded like `Closes #13`. Nothing is ever blocked, as today.

Nothing is left for you to decide here (answer 72); the details are settled by the agent in this change's `design.md`. The rest of s1 is text and has its own brief, `openspec/briefs/s1.md`.

## For agents

Not reviewed by a person. Piece s1 of `design/plan.md`, section 3. Refs uellue-bot/skills#18.

### Why

"`Refs` and `Closes` name their tracker, the working one apart from upstream" [D 79: 186]. The agents already write `Refs uellue-bot/<repo>#n` (`design/plan.md`, section 5). The plugin's check does not know the form, so it warns where the rule is followed and stays silent at the one line that acts by itself.

### What is today (tried 2026-12-02, `commit_check.py --message` at `a5cecd4` of the skills repository, scratch repository with a ledger row that cites "issue 13")

| Message holds | Today |
|---|---|
| `Refs #13`, `Ledger: 900` | no warning |
| `Refs uellue-bot/skills#13`, `Ledger: 900` | "ledger row 900 cites issue 13 and the message has no 'Refs #13'" |
| `Closes #13` | "'Closes #13' closes the issue when this reaches the default branch …" |
| `Closes uellue-bot/skills#13` | no warning |
| `Fixes https://github.com/uellue-bot/skills/issues/13` | no warning |

`.githooks/commit-msg` of that repository has the same pattern, and `tests/test_commit_check.py` holds a list of cases on which both must agree.

### What changes

- Both the plugin's hook script and the repository's `commit-msg` hook read `owner/repo#n` after a keyword.
- The cases both hooks agree on get the new forms.

### Persona and need

The manager (`design/stakeholders.md`), who follows "the 'bread crumbs' to understand the full picture" (round 79). The request named the lines; that the check must not contradict them follows from the trial above and is an agent's finding, not the principal's request.

### Premises nobody confirmed

- A ledger row says "issue 13" without a tracker. That a reference to issue 13 on any tracker satisfies the row is an agent's proposal.
- That GitHub closes an issue on a fork from a line merged upstream was not tried; its page "Linking a pull request to an issue" (read 2026-12-02) gives `KEYWORD OWNER/REPOSITORY#ISSUE-NUMBER` for "an issue in a different repository".

### Behaviour towards the user

A person sees nothing new. An agent in a project with the plugin gets one false warning less and one reminder more.

### Examples

None of `design/examples.md` (they are Werkstatt's). Scenarios are marked "(assumed)".

### What it guards

The reminder reports a closing keyword, so that an issue is closed "only after the person confirmed" (standing instructions). **Harmless input the real flow must report:** a commit whose message holds `Closes octo-org/octo-repo#13`; the hook's warning names the line. Noted in the output of the skills repository's `./check.sh`, which runs the case at every run. **What holds when it misses:** the hook is a safeguard and never blocks. No barrier stops the line; GitHub acts on it only when the commit reaches the default branch, which is the principal's merge, and a closed issue can be opened again.

### Capabilities

- New: `commit-reference-check` (the current behaviour is specified first, then the change).

### Not verified

- Whether a full link after a closing keyword closes an issue. It is not specified.
- Whether Claude Code still gives the hook its input as the script expects: not looked at; the change touches the patterns only.
