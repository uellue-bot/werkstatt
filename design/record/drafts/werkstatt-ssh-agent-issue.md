**For people.** One SSH key often opens a lot (servers, GitHub, GitLab), and once it is in the agent, any process running as you can use it without a prompt. `ssh -A` carries that to the remote machine: whoever is root there, or runs as you there, can sign as you for as long as the connection lasts. They can't copy the key, but they can log in and push as you. To work out:
- Personal practice: separate keys per purpose; `ssh-add -c` (a prompt per use) and `-t` (a lifetime); a hardware key that needs a touch; no `-A` into machines others or agents control, `ProxyJump` (`-J`) instead.
- Werkstatt defaults: VMs get no forwarded agent; where a service insists on SSH inside a VM, a key for that VM only, with the narrowest rights (a deploy key per project). Check whether devvm, VS Code Remote-SSH or devcontainer setups forward the agent by default.

Where this meets Werkstatt (principal): practices that don't encourage anyone to `ssh -A` into a devvm, but work with narrow dedicated tokens and accounts with limited reach upstream, and make that so easy that there is no reason to forward an agent.

---

**For agents.** From the security analysis of 2026-11-30, written by the agent; not reviewed by a person. Mechanism: sshd creates a socket under `/tmp/ssh-*` named in `SSH_AUTH_SOCK`; file rights of the login user protect it; root ignores them, and a process of the same user finds it in `/tmp` or in `/proc/<pid>/environ`. `ssh-add -h` sets destination limits per hop (OpenSSH 8.9 and later). Related: #4.
