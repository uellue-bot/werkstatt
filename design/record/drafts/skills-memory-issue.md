**For people.** Claude Code's auto memory (`MEMORY.md` and its files under `~/.claude/projects/<folder>/memory/`) is written by the agent, lives outside any repository, and differs per machine and per project folder. The principal: "I don't like MEMORY.md since it means every agent on every machine has a different opinion on every different project I work on, and it's a bit of a mess." What it holds belongs somewhere version-controlled that travels:
- per project: the project's instruction files or design records;
- per person or account: a global `CLAUDE.md` / `AGENTS.md`, "ideally not in a file, but pulled from claude.ai";
- per machine: the home folder's `~/.claude/CLAUDE.md`.

Proposal: `/kaizen:debrief` and/or `/kaizen:sync` route every memory entry to one of these places, with the person's yes, and leave the memory empty or as a short pointer. The debrief stops proposing memory as a destination (`plugins/kaizen/skills/debrief/SKILL.md`, step "Carry forward", which today says "worth saving as memory or project docs").

---

**For agents.** Written by the agent from the security analysis of the Werkstatt setup (2026-11-30); not reviewed by a person.

- Security angle: memory is loaded into every later session of a project, is written by the agent without review, and leaves no diff. A session steered by hostile text can write a memory that steers every later one, after the session that read the text is gone. The principal's rule for it: "everything persisted should be version controlled and also hedged / anchored to prevent drift", and such files kept short.
- First case: this repository's own memory in the VM, five files (terminal size, numbering across messages, eval budget, no session link in commits, the index). Each is a rule the principal gave; where each belongs is part of the work.
- To find out: whether Claude Code can take user-level instructions from the claude.ai account (not checked); how the routing names the three levels in the skills' terms (`GLOSSARY.md`).
- Related: the debrief's "Carry forward" step; the standing instructions, which already travel with the plugin into `AGENTS.md`.
