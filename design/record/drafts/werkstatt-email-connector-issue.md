**For people.** A Claude account can connect to a mailbox (an email connector). If the same mailbox receives login links, verification codes, second-factor codes or password resets for some account, then any Claude session that can use the connector can start a login there, read the code and complete the login on its own, with no person involved. A mailbox like that is proof of ownership for every account that sends its codes there. If that account is the Claude account itself, a session can create fresh logins for it after every logout.

This is not about one provider's mail. It is about agents holding the key to someone's digital identity. Agents are hard to secure, they read a lot of untrusted material, and they act on their own. Logging in to a VM over SSH does not give that VM your mailbox. A full Claude login in the VM does, through the connector.

Rule: never connect an email connector to a Claude account if that mailbox is used for security in any role (login link, second factor, account recovery, password reset), for this account or any other.

Next step: write this rule into Werkstatt's requirements for agent accounts. For accounts used by Werkstatt agents, allow no connectors unless each one is listed and justified.

---

**For agents.** Written by the agent from a risk analysis of the Werkstatt setup (2026-11-27), with the principal's reasoning; not reviewed by a person.

- Chain: a session with a login that carries the connector scope (`user:mcp_servers`) → the account's authorised connectors → the mailbox → the verification mail for a login it started itself → a new session. Revoking the old login does not break this, since the chain can mint a new one.
- Settings inside a VM (`disableClaudeAiConnectors`) only hold if the agent cannot change them. The agent's user owns that file, so it is a safeguard, not a barrier. The connector has to be removed from the account itself.
- Related: #1 (Remote Control needs a full login in the VM).
