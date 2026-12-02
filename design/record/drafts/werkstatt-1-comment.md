**For people.** Remote Control needs a full login. The CLI refuses the long-lived token from `claude setup-token`: "Remote Control requires a full-scope login token. Long-lived tokens (from `claude setup-token` or CLAUDE_CODE_OAUTH_TOKEN) are limited to inference-only for security reasons." A full login can be copied to another machine and used from there, and it stays valid until someone logs out. It is like an SSH key without a passphrase. Rules from this:

- Avoid a full login on any machine, not only in agent VMs. Use a token from `claude setup-token` wherever it is enough.
- If Remote Control is needed, log in for it and log out directly afterwards.
- Don't use Remote Control in a session that touches anything that could carry an attack: foreign code, packages, issues and comments from others, web pages. That covers almost any development work.

So Remote Control stays out of the agent workflow for now.

---

**For agents.** Written by the agent from a risk analysis of the Werkstatt setup (2026-11-27), with the principal's rules; not reviewed by a person.

- Tested 2026-11-27: a copied full login worked from another machine on another network. Logging out in the original place revoked the copy, including its refresh token.
- Every full login and every token from `claude setup-token` shows as its own entry in claude.ai's settings under "Wo du angemeldet bist" (where you are logged in) and can be revoked there one at a time. Logging out of all of them also revokes every token, so each VM then needs a new one.
- A full login also reaches the account's connectors; see #2.
