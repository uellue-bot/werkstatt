# Check of the terminal research (private)

Written by an agent on Sonnet 5.5 that wrote none of the files checked. No person has reviewed it. Files only were read (grep, sed, wc, the quote aid); nothing was run or sent to a terminal.

## For people

- Quotes are reliable: about 35 checked, all stand; the weaknesses are in what is built on them. Counts: A 4, B 5, C 10, D 6, E 5.
- **C3, C4:** the tmux proposal (P1, D2) claims more than the sources give: tmux is supported for titles, clipboard writes and pass-through, not for answers, features beyond the window or links; and its defaults hold from tmux 3.3 (pass-through) and 2.6 (clipboard), while no question asks for the tmux version. P1 also says "three options" where two are explicit.
- **C1, C2:** "many programs have these off by default" does not hold for xterm (title, font and mouse operations default on) or kitty (clipboard writes allowed); for the Windows laptop the sources give no setting at all.
- **C5, C7:** "barrier" is too strong for paste protection (a program can switch bracketed paste off) and for current versions (updating enforces nothing).
- **C6, E1:** a pager in default mode does not close hidden text (S02 says less honours backspaces); and `screen` can be told by output to run its own commands (S13), which the classes leave out.
- **D4:** the files say `screen` runs on the workstation in some places and call it unknown in others.
- Trust: use the files as a good map of sources and quotes; do not rely on the "Kind", "Classes" and cost columns of the defences table or on P1 as written until C1 to C7 are put right.

<!-- end of people part -->

## For agents

Line numbers: files are the four research files (`c` = classes.md, `d` = defences.md, `f` = for-this-set-up.md, `s` = sources.md); copies are `pages/sNN` with the line in the copy.

### A. Quotes

- **A1** d:43. The words "was designed from scratch" (S28:84) belong to a sentence about supporting one character set (UTF-8), not about terminal emulation. The claim itself stands in S28:499-500 ("build a clean UTF-8 terminal emulator from scratch", heading "Careful terminal emulation"). Fix: quote that sentence.
- **A2** c:7. The S02 passage is cut so that a condition drops out. S02:915-920 says the attacker needs to "run code as the user, or root on the host they are SSHed to", and that it works "(and the user connected from a local shell, i.e. they typed ssh host, rather than invoking SSH from a menu or similar)". The file keeps "root" and "suitable terminal vulnerability" and omits the second condition; it matters for a chain where a tool starts the SSH connection (the `devvm ssh` hop). Judgement on how much. Fix: add the condition.
- **A3** c:52. S37 is cited for "a duplicated tab that ran a command (Windows Terminal, S37, 2022)". The S37 copy is a title only ("Windows Terminal Remote Code Execution Vulnerability", S37:5). The detail stands in S02:324-334 (CVE-2022-44702, WSL, working directory, tab duplicated). Fix: cite S02 for the mechanism, S37 for the number.
- **A4** c:76. S11 quote "Users with the ability to bypass file permissions on the remote host ... can access the local agent through the forwarded connection" skips "(for the agent's Unix-domain socket)" and the next sentence, "An attacker cannot obtain key material from the agent, however they can perform operations on the keys" (S11:794-798). The cut makes the risk read as key theft being possible or unstated; the source limits it. Fix: add the sentence.

### B. Claims without a source

- **B1** d:11. "Colours, full-screen programs and links by plain address stay" names no source and is not marked. D7 itself lists "colours in some views" as broken, and D1 lists "one-click links" as broken. Fix: source it, or mark as judgement.
- **B2** c:60. "The programs that interpret the output are large parsers, many in C" has no source (S33 to S35 name C functions and a buffer overflow, not the language of the programs). Minor. Fix: drop or mark.
- **B3** c:84. "Where the multiplexer that holds all windows is hit, all sessions in it are" is an inference; S02:397-399 only says denial of service is "an inconvenience". Fix: mark as derived.
- **B4** f:36. "partly closed if the workstation's shell is a current bash (S20)": S20 gives the default "On" but no version (S20:636-638); "modern versions of bash" is S08:869, a PuTTY page. "Current" is not sourced. Fix: say which version, or "from memory".
- **B5** d:79. "S33, S34 and S35 are closed in later versions": S34 says "before 4.8.0" (S34:5) and S35 "before version 3.1c" (S35:5), which imply a fix; S33 says "through 4.8.0" (S33:5) and no copy names a fixed version of that one. Fix: say "S34, S35 fixed at the named version; S33 fix not in the copies".

### C. Beyond the source

- **C1** d:16 (D1 row), d:9, f:35 (class 5 row). The files say most settings are "default" in many programs and that answers as input are "off by default in the terminals read (S08, S09)". S09 copy: `allowTitleOps` default "true" (S09:2022-2024), `allowFontOps` default "true" (S09:1954-1956), `allowMouseOps` default "true" (S09:1958-1961); S36 (CVE-2022-45063) is an echoback through font operations in xterm; S02:243-245 "several terminals in 2022 ... did enable it by default"; kitty by default allows clipboard writing (S24:4153). So for xterm and kitty the default is partly on. Fix: state defaults per program and setting; drop "many programs" or give the count.
- **C2** d:14-17 (D1 and D2 rows), d:8, f:61 (P1). Statements about one program carried to the principal's: the laptop is a Windows machine by the record, and for Windows Terminal the copies S23 and S27 give no setting for clipboard, answers, links or features beyond the window (d:31 says so only for the clipboard). D1 classes "3, 4, 5, 8, 9" rest on xterm, PuTTY and kitty pages. Fix: mark the classes per program, "not found" for Windows Terminal. Judgement: P5 already waits for 262, but the table and "For people" read as general.
- **C3** d:17 (D2 row "3, 4, 5, 7, 8, 9"), f:61 (P1 "serves 3, 4, 5, 7, 8, 9 at once"). The copies support tmux for 3 and 4 (S05:5606-5620, S04:59-63) and 7 (S06:472, S02:1061-1062 "does provide some protection"). No copy says tmux stops answers as input (5), features beyond the window (8) or links (9); S06:449 is a general sentence ("takes care not to send escape sequences ... it isn't going to understand"). Also "protection" for 7 is "some protection" (S02), the table says barrier and the people part says "strongest single measure". Fix: list 5, 8, 9 as "not found in the sources" for tmux.
- **C4** d:17, f:61 (P1). The defaults are version-bound and no version is asked. `allow-passthrough` off by default only from tmux 3.3 (S02:1061, S06:472); `set-clipboard` default `external` only since 2.6 (S04:59); S35 is fixed only at 3.1c. P1 says "pass-through stays off, the clipboard stays external" as "kept by default"; questions 262 and 263 ask for the laptop terminal and for `screen`, not for the tmux version on the workstation (tmux may be absent, so it is also a new dependency, which P1 does not flag, while D2 flags mosh). Also `get-clipboard` (reading) has no default in the copy (S05:4295-4305), so "stays external" settles writes only. Fix: state a minimum version and set the options explicitly; add the version to the questions.
- **C5** d:21 (D6 "barrier"). Bracketed paste is switched on and off by a program through control sequences (S08:867; S10:1043 "Set bracketed paste mode", S10:1185 "Reset bracketed paste mode"), and S21:125 says Windows Terminal's behaviour holds "if bracketed paste mode is off". By the glossary, a setting that output can change is not a barrier. The terminal-side filters (S08:1115, S09:1963-1971, S24:2439) are settings. Judgement: the shell half is a safeguard. Fix: split D6 into the two kinds.
- **C6** d:22 (D7 "1 ... in part"), d:68-69. D7 treats a pager "in its default mode" as the measure for class 1, but S02:142-146 says less honours backspaces so "text can easily be hidden when viewed with less, as is the default for git diff", and c:24 quotes that sentence. S18 default mode is caret notation for control characters (S18:2130), which does not cover that case as S02 states it. Fix: say class 1 is not closed by the default pager in the case S02 names, or give the source that it is.
- **C7** d:24 (D9 "barrier", classes 10, 11), d:42. Updating is neither a setting nor enforced where no session can change it; the text itself says "D9 lowers it, nothing closes it" (d:42) and no copy says the current versions are free of the errors. Fix: kind "habit" (or "safeguard"), classes shown as "lowers 10".
- **C8** d:79, f:55. "most of them for version 5.0.0 or an installation with elevated rights" understates S14: the matrix (S14:713-780) lists 3.b "partly" for Debian 12 (4.9.0), Ubuntu 24.04 (4.9.1), openSUSE TW and OpenBSD 7.7 with no special privileges. The check list in f:55 asks only about elevated rights. Fix: add "3.b partly on 4.9.x without special rights".
- **C9** c:76 (class 14). "A local command can be started from the session's own command line where `PermitLocalCommand` is on (S12, S11)": the copies say the `!command` escape and `~C` are functions the user's client offers (S11:1283-1286, S12:981-994); nothing says output from the remote side can use them, except through a typed answer (class 5), which the sources do not connect. Fix: say it needs the person's typing; D3's "closes 14" then covers forwarding only.
- **C10** d:7 (people part). "Where the defence belongs, by the sources: in the terminal program" rests on S03 (2003, S03:243-246). The same S03 paragraph says "The ideal solution is to sanitize all data before displaying it" (S03:240), and S02:857-859 names a further layer, programs that should escape data. A 2003 text stated as the sources' position today. Judgement. Fix: give both sentences, date S03.

### D. Counts and contradictions

- **D1** d:12 against d:16-24. The people part says D1 to D4, D6 and D9 "cost nothing after set-up"; the table gives D4 "a glance when in doubt", D6 "a confirmation at a paste of several lines", D2 "a change of tool". Fix: align.
- **D2** d:10 against d:17-24, d:81-85. "Two classes are not closed by any setting: 2 and 15". The body also has no setting for 16 ("No measure found"), 12 ("Not covered"), 10 ("nothing closes it"), and 13 is a habit; and 2 has a barrier for the mark (D4, "2, 3"). Fix: list the open classes as the body does.
- **D3** f:61. "three options set explicitly": the text names `allow-rename` and `allow-set-title` as explicit, and pass-through and clipboard "stay" at their defaults; d:41 says only those two are set explicitly for lack of a default in the copy. Two or four, not three.
- **D4** f:7, f:11, f:37 against f:22 and the question 263. The people part and class 7's row say `screen` runs on the workstation ("by the record", "open with `screen` on the workstation"); f:22 says where it runs is "the brief's reading, not a quoted fact". Fix: state class 7 as "if `screen` runs there".
- **D5** f:40. "S33, S34 for `screen` through 4.8.0": S34 is "before 4.8.0" (S34:5), S33 is "through 4.8.0". Minor.
- **D6** s:7 and s:10. "all returned a page" next to "One address returned not found" reads as a contradiction (43 downloaded, one more not found); and "all thirteen ... say what the files take from them" does not hold for S37 (title only, see A3). Fix: reword. Source ids: every id used is listed; no id is listed as read at a passage the copy lacks (checked S10, S13 17.1, S28 "Careful terminal emulation", S23 `trimPaste`, S24 `clipboard_max_size`).

### E. What is missing

- **E1** Not in classes or defences: an escape sequence in the output makes `screen` execute its own commands, with access control through a pseudo-user (S13:3421-3425, only if multi-user support is compiled in). Effect: output driving the multiplexer's commands.
- **E2** D1 names no setting for font operations or mouse reports, both default "true" in xterm (S09:1954-1961), and S36 is a font-operations case.
- **E3** Answerback strings: a fixed string the terminal sends on a control character in the output (S08:601-609, S09:2119-2120); an effect of class 5, not named.
- **E4** S02:160-163: VTE-based terminals, kitty and WezTerm accept C1 controls inside UTF-8 by default, with a recommendation not to use them with untrusted data; class 10 notes the recommendation but D1 gives no measure (choice of terminal, option to turn off).
- **E5** S02:1078-1083: terminal options that disable "potentially insecure" sequences as a group (iTerm2, rxvt-unicode), and S02:324-334 for the principal's WSL laptop: the Windows Terminal case with WSL is named in class 8 but not tied to the set-up in f (row 8 says "not known").

### What holds

- About 35 quotes were checked word for word in the copies across S02, S03, S04, S05, S06, S07, S08, S09, S11, S12, S13, S14, S16, S17, S18, S20, S21, S23, S24, S27, S28, S29, S30, S32, S33, S34, S35, S36, S38, S40, S42: all stand (line breaks aside). The quote aid printed no ELSEWHERE and 8 MISS; the MISS lines are cut passages or quotes of the record, and I checked those that name a source (d:32, d:53, c:40) by hand.
- The conflict between S02 and the xterm manual on OSC 52 is reported honestly (d:31); S09 is dated 2026-12-01 (patch #413), so "the later text" holds.
- The statements that `screen` has no clipboard text and no switch for pass-through match grep of S13 (no hit for "clipboard"; the string is "without interpretation", S13:3414-3416). The "does not say" claims for S05 defaults and S28 sequences match the copies.
- The S14 count of five numbered vulnerabilities, the 2.92.0 and 2.97.0 versions (S30:62, S32:5) and git's default masking (S16:9008) match.
- Marked proposals (D4, D5, D8) are marked; the "from memory" lines are marked.

### What was not checked

- Quotes of the record (rounds, parts, issues) in f.
- S01, S10 (beyond "bracketed paste"), S15, S19, S22, S25, S26, S31, S37, S39, S41, S43 only at the quoted passages; S12 and S11 only at the passages named.
- Whether the principal's actual set-up matches f's chain; versions of any program on any machine; claims from memory (marked ones).
- Whether any class or measure in the sources is missing beyond E1 to E5: the long copies were searched, not read.
