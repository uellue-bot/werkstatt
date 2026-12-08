# What Remote Control gives, and what else could give it

Started 2026-11-27, after the security analysis reopened the full login in agent VMs (`design/architecture-workstreams.md`, section 6; `uellue-bot/werkstatt#1`). The principal: "we will have to find sth better than remote control, or safe procedures around that. I don't like the trade off since it is a very useful feature."

Question: which parts of Remote Control can be had while the VM holds only the inference-only token from `claude setup-token`, and the full login stays on the principal's own laptop and phone?

Sources: the Claude Code documentation, read 2026-11-27 through the `claude-code-guide` agent; pages named per line. (c) confirmed by a quote, (u) not stated. Nothing here is tried yet.

## The parts, by need

| What Remote Control gives | Need | With the token only, or with the login on the principal's own device |
|---|---|---|
| Typing to a VM's session from a browser or the phone, without SSH and `screen` | N4 | Desktop app over SSH: the session runs on the VM, driven from the laptop. Phone: not covered (below). |
| Screenshots and files into and out of a session | N21 | Desktop app: "attach images, PDFs, and other files to your prompt from the **+** button" (`desktop`, c; over SSH: u). VS Code over Remote-SSH: "To attach an image, paste it from your clipboard into the prompt box" (`vs-code`, c; on a remote window: u). Out of the session: (u) for both. |
| One list of live sessions across machines | N2, N19 | Not found. `claude agents` works with the token, but "Sessions are local: background sessions run on your machine" (`agent-view`, c). |
| Push to the phone | N3 | Not found with the token: "When Remote Control is active, Claude can send push notifications to your phone" (`remote-control`, c). GitHub Mobile pushes a mention on GitHub. |
| Messages between sessions on different machines | – | Not with the token: it "needs a claude.ai sign-in as this session's active authentication" plus Remote Control (`cross-session-messaging`, c). Same machine: works over a local socket, "available on every provider" (c). |

## The candidates

- **Desktop app, SSH sessions** (`desktop`). "Desktop installs Claude Code on the remote machine automatically the first time you connect", and "Claude Code runs on the remote machine" (c). The credential: "Desktop renews that sign-in for the task only while Desktop is running, connected, and signed in" (c). That reads like the login staying on the laptop and the VM getting a sign-in only while the laptop is connected, but what lands on the VM, for how long, and whether it carries the full scope is (u). Such a session cannot move to Remote Control: "You can't move a session that runs over SSH or in WSL this way" (c). So: no phone, and no list across machines.
- **VS Code over Remote-SSH** (`vs-code`). Settings live "on that system", which suggests the extension runs on the remote host (u as to the credential). Image paste in the panel: (c), remote-specific (u).
- **Channels** (Telegram, Discord; `channels`). "They require Anthropic authentication through claude.ai or a Console API key" (c); with the setup token: (u), not listed. Files: (u).
- **Cloud sessions** (`claude-code-on-the-web`). Reachable from the phone (c, `mobile`). GitHub credentials "never enter a session's VM" (c). They use the subscription login on Anthropic's side, and need nothing in our VMs, but the work then runs in Anthropic's VM, not in ours.
- **Remote Control with a procedure.** No setting narrows its login (u). Its connection "uses multiple short-lived credentials, each scoped to a single purpose" (c), but establishing it needs the full login. With Trusted Devices switched on by an Owner, "Removing a device revokes its credential immediately" (c). Our own test (FMEA, 2026-11-27): `/logout` revoked a copied login on the server, including its refresh token; the documentation says nothing about this (u).

## The test every candidate has to pass

The principal, 2026-11-27: "For any of these we have to look at the same safeguards as for GitHub: Be sure who we are talking to, and who calls the shots!" On GitHub that is: only the principal's login gives instructions, a stranger's text is a suggestion, and a check outside the agent labels who wrote what (working tracker #4). For each way into a session, the questions are the same:

- **Who can write into it?** Anyone who holds the credential behind it (the laptop's login, a messenger account, an SSH key), and anyone who can put text where the session reads it (a channel's chat, a pasted file).
- **Can the session tell where a message came from?** Already known for Remote Control: Claude Code "can't tell messages sent through it from yours" (FMEA row 8). For the others: (u).
- **Who calls the shots?** Whether text arriving that way counts as the principal's instruction, as a suggestion, or as data. A hot act (merge, push outside the working trackers, a new credential) needs a way in that only the principal can use, and that the session can tell apart.

Not yet answered for any candidate; it goes into each test below.

## What to try next

1. The Desktop app's SSH session against a devvm VM: what credential appears on the VM (`claude auth status`, files under `~/.claude/`), whether it is the full scope, whether it is gone after the laptop disconnects, and whether a pasted screenshot reaches the session. If the VM gets only a short-lived sign-in, this covers N4 from the laptop and N21 in, with no lasting login in the VM.
2. A procedure for the rest (phone, list across machines, push): Remote Control only from a session that touches no untrusted material, `/login` before and `/logout` right after, and the check of "Wo du angemeldet bist" (`design/workstreams-notes.md`).
3. For the phone and the list: whether a GitHub-based view (the search of N1, mentions pushed by GitHub Mobile) covers enough of N2, N3 and N19 that Remote Control is needed rarely.

## Disagreement with an earlier record

`design/research/claude-code-features.md` quotes a PushNotification tool from `tools-reference.md`; this read found no tool of that name. Recheck before relying on either.
