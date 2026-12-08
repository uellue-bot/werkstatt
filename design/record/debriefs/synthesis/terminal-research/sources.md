# The terminal research: its sources (private)

Written by the agent on 2026-12-02. Not reviewed by a person. Every page was found with a web search or by its known address at the program's own site, downloaded with `curl` on 2026-12-02, and read from the copy in `pages/`. No search and no download carried a name, a project or a host of the principal's.

## For people

- 44 addresses were asked for; 43 returned a page, one returned "not found" and is listed at the end.
- **Read in part, not in full.** The long pages (manuals, the 2023 paper) were read at the passages the files quote, found by searching the copy for the terms; a statement that a page "does not say" something means that this search did not find it.
- **The copies in `pages/` are safe to show in a terminal:** HTML is reduced to text, and every control character except newline and tab, and the Unicode characters that reorder text, are replaced by a visible mark. Some pages print working examples as text; they stay in the source and are not repeated in the other files.
- Thirteen advisory numbers were recalled from memory and then checked against the record of the National Vulnerability Database; all thirteen exist. Twelve say what the files take from them; the record for Windows Terminal (S37) has a title and no description, and what the files say about that case is from S02.
- **An independent check** (`check.md`, an agent on Sonnet 5.5) looked up about 35 quotes and found all standing; its 30 findings on what was built on them are taken in, as each file says.

## For agents

Format: id, address, what it is, what was read. "Read" means downloaded and read at the passages named; "found" means it appeared in a search result and was not downloaded.

### Overviews

- **S02** `https://dgl.cx/2023/09/ansi-terminal-security` — David Leadbeater, "ANSI Terminal security in 2023 and finding 10 CVEs". Read: the introduction, "Past work", "Classes of vulnerability" (misuse, queries and echoback, parsing, lack of escaping, denial of service), the passages on the clipboard, on logs and on SSH, "Mitigating echoback vulnerabilities", "Other protections", "Terminals to avoid", the summary. Not read line by line: the parts on single terminals in between.
- **S01** `https://dgl.cx/term` — returns the same article as S02 (the copies differ only in the address line).
- **S03** `https://marc.info/?l=bugtraq&m=104612710031920&w=2` — H D Moore, "Terminal Emulator Security Issues", 2003, as posted to Bugtraq. Read: summary, "Escape Sequences", the section headings, "Terminal Defense".
- **S22** `https://cwe.mitre.org/data/definitions/150.html` — CWE-150, "Improper Neutralization of Escape, Meta, or Control Sequences". Read: description, alternate terms, potential mitigations.
- **S26** `https://embracethered.com/blog/posts/2024/terminal-dillmas-prompt-injection-ansi-sequences/` — Johann Rehberger, 2024, on control sequences in the output of tools that print a language model's text. A blog, not a primary source. Read: the lines that name effects and mitigations.

### The programs' own documentation

- **S05** `https://man.openbsd.org/tmux.1` — the manual of tmux. Read: `allow-passthrough`, `allow-rename`, `allow-set-title`, `set-clipboard`, `get-clipboard`. The page does not give the defaults of these options at the passages read.
- **S04** `https://raw.githubusercontent.com/wiki/tmux/tmux/Clipboard.md` — tmux's wiki, "Clipboard". Read: "How it works", "Changing set-clipboard", "Security concerns", "Quick summary".
- **S06** `https://raw.githubusercontent.com/wiki/tmux/tmux/FAQ.md` — tmux's wiki, FAQ. Read: "What is the passthrough escape sequence and how do I use it?".
- **S13** `https://www.gnu.org/software/screen/manual/screen.html` — the manual of GNU Screen. Read: 10.8 "Hardstatus", the table of control sequences in "Virtual Terminal", 17.1 "Using the message line from your program", the `hardstatus` command. Searched without a hit: "clipboard", "bracketed", a setting that switches the pass-through string off.
- **S11** `https://man.openbsd.org/ssh_config.5` — OpenSSH client configuration. Read: `EscapeChar`, `ForwardAgent`, `ForwardX11`, `ForwardX11Trusted`, `PermitLocalCommand`.
- **S12** `https://man.openbsd.org/ssh.1` — OpenSSH client. Read: "ESCAPE CHARACTERS".
- **S09** `https://invisible-island.net/xterm/manpage/xterm.html` — the manual of xterm. Read: `allowColorOps`, `allowFontOps`, `allowMouseOps`, `allowPasteControls`, `allowTcapOps`, `allowTitleOps`, `allowWindowOps`, `disallowedPasteControls`, `disallowedWindowOps`.
- **S10** `https://invisible-island.net/xterm/ctlseqs/ctlseqs.html` — xterm's list of control sequences. Downloaded; only searched for "bracketed paste" (it has a section of that name). Nothing in the files rests on it.
- **S08** `https://the.earth.li/~sgtatham/putty/latest/htmldoc/Chapter4.html` — PuTTY's documentation, chapter 4 (configuration). Read: 4.6.6 (window title querying), the passages on bracketed paste and on control characters in pasted text, the option that disconnects when authentication was trivial. The page does not name PuTTY's version at the passages read.
- **S07** `https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-auth-prompt-spoofing.html` — PuTTY's record of the vulnerability "Authentication prompts can be spoofed by a malicious server". Read in full up to the list of Plink's options.
- **S23** `https://raw.githubusercontent.com/MicrosoftDocs/terminal/main/TerminalDocs/customize-settings/interaction.md` — Windows Terminal's documentation, "Interaction". Read: the paste warnings, `trimPaste`, `copyOnSelect`.
- **S27** `https://raw.githubusercontent.com/MicrosoftDocs/terminal/main/TerminalDocs/customize-settings/profile-advanced.md` — Windows Terminal's documentation, advanced profile settings. Read: `suppressApplicationTitle`. Searched without a hit: "OSC 52".
- **S24** `https://sw.kovidgoyal.net/kitty/conf/` — kitty's configuration reference. Read: `paste_actions`, `clipboard_control`, `clipboard_max_size`, `allow_hyperlinks`.
- **S18** `https://man7.org/linux/man-pages/man1/less.1.html` — the manual of less. Read: `-r`, `-R`, `-u`, `-U`.
- **S19** `https://man7.org/linux/man-pages/man1/script.1.html` — the manual of `script` (util-linux). Read: description, `--log-in`, `--log-out`, the notes on what the log holds.
- **S29** `https://man7.org/linux/man-pages/man1/scriptreplay.1.html` — the manual of `scriptreplay`. Read: description.
- **S20** `https://tiswww.case.edu/php/chet/readline/rluserman.html` — GNU Readline's user manual. Read: `enable-bracketed-paste`.
- **S16** `https://git-scm.com/docs/git-config` — git's configuration manual, the page for version 2.56.1. Read: `sideband.allowControlCharacters`.
- **S17** `https://gist.githubusercontent.com/egmontkob/eb114294efbcd5adb1944c9f3cb5feda/raw` — Egmont Koblinger, "Hyperlinks (a.k.a. HTML-like anchors) in terminal emulators", the specification terminals follow for links. Read: "Security".
- **S28** `https://mosh.org/` — mosh's own page. Read: the introduction and "Careful terminal emulation". The page does not say which sequences mosh passes on.

### Advisories and security notes

- **S14** `https://security.opensuse.org/2025/05/12/screen-security-issues.html` — SUSE's security team, "Multiple Security Issues in Screen", 2025. Read: the contents, "About the Screen Multi-User Mode", 3.c, section 5.
- **S15** `https://github.com/git/git/security/advisories/GHSA-7jjc-gg6m-3329` — git's advisory on control sequences in messages from a remote. Read: impact, patches, workarounds.
- **S30** `https://github.com/cli/cli/security/advisories/GHSA-crc3-h8v6-qh57` — GitHub CLI's advisory on control sequences in workflow logs. Read: summary, details, impact, remediation.
- **S21** `https://www.openwall.com/lists/oss-security/2023/10/20/2` — a message by David Leadbeater on the oss-security list, 2023, on paste and control characters. Read in full.
- **S25** `https://trojansource.codes/` — the page of the "Trojan Source" paper (Boucher and Anderson). Read: the page; the paper itself was not downloaded.
- Records of the National Vulnerability Database, each read in full from `https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=<number>`: **S31** CVE-2026-45803 and **S32** CVE-2026-64654 (GitHub CLI), **S33** CVE-2021-26937 and **S34** CVE-2020-9366 (GNU Screen), **S35** CVE-2020-27347 (tmux), **S36** CVE-2022-45063 and **S42** CVE-2003-0063 (xterm), **S37** CVE-2022-44702 (Windows Terminal; the record has a title and no description), **S38** CVE-2019-6109 and **S39** CVE-2019-6110 (OpenSSH's `scp`), **S40** CVE-2024-50349 and **S41** CVE-2024-52005 (git), **S43** CVE-2021-25743 (kubectl).

### Found, not downloaded

Nothing in the files rests on these alone.

- A CyberArk article of 2022 on window titles in terminals for Windows; threads of 2015 and 2017 on the oss-security list on where the defence belongs; a thread of 2025 on the suckless list and one on the tmux-users list on control characters inside pasted text; Red Hat's pages for the two GitHub CLI advisories and for CVE-2024-52005; the patch series for git's setting on the kernel's patchwork.

### Not found or not looked for

- `https://gitlab.gnome.org/GNOME/vte/-/raw/master/doc/ctlseqs.txt` returned "not found". Nothing was read on the terminals built on VTE (GNOME Terminal and others), on iTerm2, on Alacritty, WezTerm, foot, Ghostty or the terminal of an editor.
- How Claude Code treats control characters in what it draws was not looked up (the brief allows no agent besides the check, and such claims are checked with the `claude-code-guide` agent).
- Whether a purpose-built filter program for a live terminal session exists was not searched beyond what the sources above name.
