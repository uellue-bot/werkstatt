## For people

A draft of the recommendation this issue asks for, as far as the layer on the workstation goes. **Nothing here was tried:** every line is from a manual, and the first use is the trial.

**What it is for.** Everything a VM sends is drawn in your terminal, and a terminal obeys what it draws. The set-up puts one layer on your side that draws a VM's output again instead of handing it on, keeps the clipboard yours, and shows on a line the VM cannot write which VM a window belongs to.

**The set-up**

- **tmux on the workstation, version 3.3 or later** (current release: 3.8 of 2026-09-09). It is a new dependency there. One tmux session holds the windows; each `devvm ssh` runs in a window of its own. Attaching from another machine works as with `screen`: `tmux attach`.
- **These lines in `~/.tmux.conf` on the workstation:**

```
# A VM's output is drawn again by tmux and not handed on to your terminal
set -wg allow-passthrough off
# You can copy out of tmux to your clipboard; a program in a window cannot write or read it
set -s set-clipboard external
set -sq get-clipboard off
# The window's name on the status line is set from the workstation only
set -wg allow-rename off
set -wgq allow-set-title off
```

- **Check once after starting tmux:** `tmux show -s get-clipboard` and `tmux show -wg allow-set-title` each print `off`. The two lines with `q` are skipped without a message by a tmux that does not know the option; then that tmux is too old for this set-up.
- **A multiplexer inside a VM** (`screen` or tmux there) can stay for sessions that outlive a connection. It protects nothing on your side; the one on the workstation does.
- **Naming a window:** `tmux rename-window <vm>` before `devvm ssh <vm>`; the name stays until you change it. uellue-bot/devvm#12 proposes that devvm does this itself.

**What to try first** (the two tests of this issue, now inside this set-up)

- A link longer than two terminal widths, printed in a VM: can it be opened or copied in one piece?
- A block of twenty lines copied with tmux's copy mode: does it arrive on the laptop's clipboard with the text's own line breaks? This needs a terminal on the laptop that accepts a clipboard write from tmux; if it does not, the block stays in tmux's own buffer.

**What it does not do**

- It does not stop a VM from drawing a false prompt or a false "connection closed" inside its window. The status line, and the rule that a VM's window never asks for a secret of yours, are for that.
- Links are handed on to your terminal where it supports them; look at an address before opening it.
- tmux itself reads the VM's output and has had an error in doing so (CVE-2020-27347, fixed in 3.1c); keep it current.
- Your own terminal program: any will work within its limits. Which ones to recommend is #10.

## For agents

Not reviewed by a person. Written by an agent (Claude) from the manuals below, read on 2026-12-02; nothing was tried.

- tmux's manual (`https://man.openbsd.org/tmux.1`): `allow-passthrough`, `set-clipboard`, `get-clipboard`, `allow-rename`, `allow-set-title`, `rename-window`, `automatic-rename`; the note that `-w` "may be unnecessary - tmux will infer the scope from the option name"; its example `set-option -wg automatic-rename off` is the form used here.
- tmux's wiki: `Clipboard` (`set -s set-clipboard external`, and the three things the clipboard needs: the option, the `Ms` capability, the terminal's own setting); `FAQ` ("As of tmux 3.3, the `allow-passthrough` option must be set to `on` or `all` for the passthrough sequence to work", and "the `-q` flag suppresses warnings about unknown options").
- The release: `https://api.github.com/repos/tmux/tmux/releases/latest` (3.8, published 2026-09-09).
- Not known from the pages read: in which version `get-clipboard` and `allow-set-title` appeared (the manual read is the current one), hence `-q` and the check. What a distribution ships as tmux was not looked up.
- `set-clipboard external` and `set-clipboard off` differ in whether the person can copy to the laptop at all; `off` is the stricter line if the copy test fails anyway.
- How far the layer reaches by the sources: pass-through, clipboard writes and titles are stated; answers to a terminal's queries and features beyond the window follow from tmux reading the output itself and are not stated anywhere read; links are not covered. David Leadbeater's paper of 2023 (`https://dgl.cx/2023/09/ansi-terminal-security`, "Other protections") calls it "some protection".
- Once tried and confirmed, this becomes a file in Werkstatt through a pull request.
