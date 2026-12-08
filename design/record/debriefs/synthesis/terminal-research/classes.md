# What the output of a machine one does not trust can do to a terminal: the classes (private)

Written by the agent on 2026-12-02 from published sources only; nothing was tried. Not reviewed by a person. Second version: the independent check (`check.md`) found all quotes it looked up standing and nine points in this file (A2 to A4, B2, B3, C9, E1, E3, and E5 in part), all taken in. Sources are named by their id in `sources.md`; a quote is from the downloaded copy in `pages/`. A class is described by its effect and its place; the working detail stays in the sources.

## For people

A terminal does not only show text: the text it receives also steers it, and "All of the issues below are actually documented features" (S03, 2003). Whoever is root in a VM decides every byte that arrives after the login, and the 2023 paper names this very case: an attacker who is "root on the host they are SSHed to" "can then escape back to the host the user SSHed from if there's a suitable terminal vulnerability (and the user connected from a local shell, i.e. they typed ssh host, rather than invoking SSH from a menu or similar)" (S02). Both conditions count: a terminal with such a weakness, and a shell behind the connection that reads what arrives after it.

The sources describe sixteen classes of effect. Sorted by what they need:

- **Need nothing but a terminal that works as documented:** a display that shows something other than what happened (1), a faked local prompt or closed connection (2), a changed window title (3), a link whose target is not its text (9), text that reads differently than it runs (12), a command handed over to copy (15), a terminal made unusable (16).
- **Need a feature that is switched on, by default or by the person:** writing to the clipboard and reading it (4), answers of the terminal that arrive as typed input (5), a string passed through a multiplexer to the terminal behind it (7), features that reach files, printers, notifications or the network (8), what SSH forwards beside the text (14).
- **Need an error in a program:** errors in how a terminal or multiplexer reads its input (10).
- **The same channel by another door:** pasting (6), a tool on the person's side that prints text from elsewhere (11), a recording shown again (13).

The brief named three, which are four here (4, 2, and 5 with 6). Three more stand elsewhere in the record (13, 14, 15). The other nine come from the sources.

## For agents

Components: **T** the terminal program on the machine the person sits at; **M** a multiplexer (`screen`, `tmux`); **S** SSH; **Sh** the shell or program that reads the keyboard; **P** the person; **Tool** a program on the person's side that prints text it received.

### 1. A display that shows something other than what happened (T, M, P)

Output can move the cursor, erase and overwrite what was shown, and print text in a form that cannot be seen, so that what stands on the screen is not what a file or a log contains or what a command did. S02: "invisible attributes" and "the same color for the foreground and background which can be used to hide text from a victim"; S15: sequences "can be used by a malicious actor to hide and misrepresent information, or to mislead the user into executing untrusted scripts"; S38 and S39 describe it for `scp`: control codes "to hide additional files being transferred". Reading a file with `cat`, a log with `tail`, a diff in a pager that passes sequences on, all count (S02: "text can easily be hidden when viewed with less, as is the default for git diff among other tools").

### 2. A faked local prompt, a faked closed connection (T, P)

The output draws what the person's own machine would draw: the line that says the connection closed and a local prompt after it, or a request for a passphrase or a password. What is typed then goes to the remote side. S07 calls it "a user-interface weakness rather than the usual kind of software vulnerability" and says why a simple mark does not help: "the Unix terminal model gives the server so much control over what is displayed", a separator line could be erased by the server at once. S40 is the same effect through a tool: a crafted address makes git's own credential prompt name a trusted host. The record names this class as A17 (`part-1-check.md`).

### 3. A changed window title, tab title or status line (T, M, P)

A program in the session sets the title of the window or tab, or the name a multiplexer shows for its window; the person reads there which machine they are on. S05 documents the two tmux options that govern it (`allow-rename`, `allow-set-title`); S13: "The hardstatus line can be changed with the ANSI Application Program Command", and the title of a window by a "Title Definition String". By itself this misleads; with class 5 it was the first published way to a command (S03, S42).

### 4. Writing to the clipboard, reading it (T, M)

A program in the session puts text of its choice on the clipboard of the person's machine, also "when the terminal is in the background" (S02); where reading is allowed, it receives what the person copied elsewhere. S02: "Few other terminals support reading the clipboard. However some support writing"; S04: "if a command can write text to a tmux pane, it can set the clipboard" when the option is `on`; S24: "any program, even the ones running on a remote server via SSH can read your clipboard" when the confirmation is disabled. Written text reaches whatever the person pastes into next: a shell on their own machine, a browser, a chat.

### 5. Answers of the terminal that arrive as typed input (T, Sh)

Some sequences ask the terminal a question, and the terminal answers by sending text as if it had been typed. Where the answer contains text the output chose (a title set before, a name of a font, a status string), the output has put characters on the input of whatever reads the keyboard next: the remote shell, or after a faked or real end of the session the local one. S08: "have the new window title sent back to the server as if typed at the keyboard. This allows an attacker to fake keypresses"; S02 names it "echoback" and distinguishes answers the attacker controls in full from limited ones; S36 is a case of 2022, through font operations. The oldest form is the answerback: a fixed string the terminal sends when one control character arrives, "as if you had typed the answerback string multiple times at the keyboard" (S08). S02: "nearly all terminals disable title reporting by default", but "I found several terminals in 2022 that did enable it by default".

### 6. Pasting (T, Sh, P)

Text copied from a session and pasted into a shell on the person's side is typed input there. A line break in it runs the line; control characters in it can act on the shell or the editor. S23: "if you paste text that contains the "new line" character into a shell"; S08: the clipboard may hold "control characters such as ESC which could have surprising effects if pasted into a terminal session". Bracketed paste lets a shell tell pasted from typed text (S08, S20), and S21 says its implementations "vary in their correctness, some do not filter all non-whitespace control characters". With class 4 the person need not have copied anything from the session.

### 7. A string passed through a multiplexer to the terminal behind it (M, T)

A multiplexer reads the output of its windows and draws them again, which keeps much from the terminal behind it. Both have a documented way around: `screen`'s Device Control String "Outputs a string directly to the host terminal without interpretation" (S13), and tmux's pass-through sequence lets "programs in the pane ... bypass tmux" where `allow-passthrough` is on (S05). S02: "You may think this provides a layer of isolation from your actual terminal, however this is a false sense of security, screen has an escape sequence to pass straight through to the actual terminal." S30 names `screen` as a terminal emulator in which injected sequences can "potentially execute arbitrary commands"; the advisory does not say by which feature. `screen`'s manual documents one more thing of this kind: a sequence in the output that makes `screen` run one of its own commands, which "only works if multi-user support is compiled into screen" and is governed by an access list (S13).

### 8. Features that reach beyond the window (T)

Terminal programs have grown features that write files, print, show desktop notifications, load fonts and icons, transfer files or look up names on the network, started by sequences in the output. S03 describes a screen dump to a file and a menu bar in terminals of 2003; S02 a desktop notification that could be abused (kitty, a case of 2022), a duplicated tab that ran a command in a session under WSL (Windows Terminal, 2022; the number is S37, whose record has no description), a name lookup that leaks text (Apple's Terminal); S08 documents "Remote-controlled printing" in PuTTY; S24 a file transfer that, with a password set, lets "any programs running on the remote machine ... read/write to the local filesystem, without permission". Which of these a terminal has differs for each program and version.

### 9. A link whose target is not its text (T, P)

With the hyperlink feature, text on the screen carries an address that is not shown. S17 sees no new risk compared with a web page and still lists what terminals "might consider": not to open "on a simple mouse click", to "let the user know the URI upfront", a confirmation, and notes that a handler for a custom scheme "might be vulnerable". S26 shows a link that carries data in its address.

### 10. Errors in how a terminal or multiplexer reads its input (T, M)

The programs that interpret the output can have errors in doing so. S33: `screen` through 4.8.0, a crash "or possibly ... unspecified other impact via a crafted UTF-8 character sequence"; S34: `screen` before 4.8.0, a buffer overflow by "Specially crafted output"; S35: tmux before 3.1c, "a stack-based buffer-overflow that can be exploited by terminal output". Such an error acts on the machine that runs the parser: for a multiplexer on the workstation, the workstation. S02 on terminals that accept a second set of control characters inside UTF-8 text: "My recommendation would be to not use these terminals with untrusted data."

### 11. A tool on the person's side that prints text from elsewhere (Tool, T)

No session is needed: a program run on the person's machine prints what a remote side sent. git's messages from a remote (S15, S41), `scp`'s progress display (S38), GitHub CLI's workflow logs (S30, S31) and "gist, API, pull request, release, codespace, skill, or agent-task content" (S32), kubectl (S43). S22 is the general entry. S02: "a terminal does still deal with untrusted data, even if there is another layer of defence that programs outputting to them should escape data."

### 12. Text that reads differently than it runs (P)

Characters that reorder or hide text make source code show another logic than the one that runs; it is a property of Unicode, not of terminals, and holds in an editor and on a web page too. S25: "Adversaries can leverage this deception to commit vulnerabilities into code that will not be seen by human reviewers." S02 treats it as the neighbour of hidden sequences.

### 13. A recording shown again (T, P)

A recording of a session holds the raw output: "script places everything in the log file" (S19). Shown with `cat` or replayed, it goes through a terminal again, at another time and possibly another terminal: "any escape characters in the typescript may be interpreted differently by the terminal to which scriptreplay is sending its output" (S29). All classes above apply to that second showing. The record names it as A9 of Part 5's check.

### 14. What SSH forwards beside the text (S)

Not output, but the same crossing. With a forwarded agent, "Users with the ability to bypass file permissions on the remote host ... can access the local agent through the forwarded connection. An attacker cannot obtain key material from the agent, however they can perform operations on the keys" (S11); forwarded X11 gives remote programs a way to the person's display (S11, read at its opening lines only). The client's command line can start a local command where `PermitLocalCommand` is on (S12, S11); that takes the person's own typing, and no source read says output can do it. The record covers this in `uellue-bot/devvm` issue 4.

### 15. A command handed over to copy (P)

The session shows a command and asks the person to run it elsewhere. No feature of a terminal is involved. No source was read for it; the record names it as A18.

### 16. A terminal made unusable (T, M)

Output can leave a terminal in a state where nothing readable is drawn, or use up its memory. S02: "These are less interesting as really they are an inconvenience, the user can recover fairly quickly in most cases, although in some cases they may be persistent". Derived, not from a source: where the multiplexer that holds all windows is hit, all sessions in it are.

### One more place: the text of a language model's tool

S26 describes tools that print a model's answer without neutralising control characters, so that text the model read can reach the terminal through the model's answer. This is not a class of effect but another door to classes 1, 4, 8 and 9. How Claude Code treats control characters in what it draws was not looked up.
