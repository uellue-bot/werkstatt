# A terminal set-up for working with VMs: draft of the recommendation for Werkstatt (private until placed)

Written by the agent on 2026-12-02 after round 106, from the manuals named below. Not reviewed by a person. **Nothing here was tried:** every line is from a manual, and the first use is the trial. It contains nothing about any machine's present state and is meant to go into Werkstatt once the principal says where.

## For people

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
- **Naming a window:** `tmux rename-window <vm>` before `devvm ssh <vm>`; the name stays until you change it. devvm can do this itself (proposed as an issue).

**What to try first** (the two tests of `uellue-bot/werkstatt` issue 8, now inside this set-up)

- A link longer than two terminal widths, printed in a VM: can it be opened or copied in one piece?
- A block of twenty lines copied with tmux's copy mode: does it arrive on the laptop's clipboard with the text's own line breaks? This needs a terminal on the laptop that accepts a clipboard write from tmux; if it does not, the block stays in tmux's own buffer.

**What it does not do**

- It does not stop a VM from drawing a false prompt or a false "connection closed" inside its window. The status line and the rule "a VM's window never asks for a secret of yours" are for that.
- Links are handed on to your terminal where it supports them; look at an address before opening it.
- tmux itself reads the VM's output and has had an error in doing so (fixed in 3.1c); keep it current.
- Your own terminal program: any will work within its limits. Which ones to recommend is open (item 271).

## For agents

- Sources, read on 2026-12-02 as text copies in `pages/`: tmux's manual (S05: `allow-passthrough`, `set-clipboard`, `get-clipboard`, `allow-rename`, `allow-set-title`, `rename-window`, `automatic-rename`, and the note that `-w` "may be unnecessary - tmux will infer the scope from the option name"; its example `set-option -wg automatic-rename off` is the form used here); tmux's wiki (S04: `set -s set-clipboard external`, and the three things the clipboard needs: the option, the `Ms` capability, the terminal's own setting; S06: "As of tmux 3.3, the `allow-passthrough` option must be set to `on` or `all` for the passthrough sequence to work", and "the `-q` flag suppresses warnings about unknown options"); the release looked up at `https://api.github.com/repos/tmux/tmux/releases/latest` (3.8, published 2026-09-09).
- Not known from the pages read: in which version `get-clipboard` and `allow-set-title` appeared (the manual read is the current one), hence `-q` and the check. What a distribution ships as tmux was not looked up.
- `set-clipboard external` and `set-clipboard off` differ in whether the person can copy to the laptop at all; `off` is the stricter line if the copy test fails anyway.
- For devvm (proposed issue): `rename-window` switches automatic renaming off for that window ("This flag is automatically disabled for an individual window when a name is specified", S05); restoring is `set-option -wu automatic-rename` or the old name. From the manual, not tried.
- The reach of this set-up by the sources, class by class, is in `defences.md`, D2; the principal's words that decide it are in round 106 of `../../fmea-collection.md`.
