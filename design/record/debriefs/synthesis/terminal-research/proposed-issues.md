# The terminal research: texts proposed for the trackers (private)

Written by the agent on 2026-12-02. Not reviewed by a person. **Nothing here is filed.** Each text is filed only on the principal's word (item 268 in `REPORT.md`). Both trackers can be read by others, so the texts state requirements and published facts and say nothing about the state of any machine.

## 1. A comment on `uellue-bot/werkstatt` issue 8 (the terminal set-up)

**Filed on 2026-12-02 on the principal's word (round 106, 268: "a let's comment now!"), as worded here:** `https://github.com/uellue-bot/werkstatt/issues/8#issuecomment-7345055668`.

> ## For people
>
> A look at published sources on what a session's output can do to a terminal adds four requirements to the recommendation this issue asks for. They can decide between candidates:
>
> - **The layer that holds the sessions runs outside the VMs and passes nothing through to the terminal behind it.** tmux has this as its default since version 3.3 (`allow-passthrough` off; set it explicitly, and `get-clipboard off` with it); GNU Screen's manual documents a string that is output "directly to the host terminal without interpretation" and names no switch for it.
> - **Copying works without giving programs in a session the clipboard.** tmux's `set-clipboard external` (its default) does this: tmux sets the clipboard when the person copies, programs in a window cannot.
> - **A window's name on the status line is set from outside the session,** so that it can tell which VM a window belongs to (tmux: `allow-rename` and `allow-set-title` off).
> - **The terminal program at the person's desk** is part of the recommendation: its settings for clipboard access, title queries and links.
>
> The two tests of this issue (a long link, a block of twenty lines) are run with these settings in place, since they are what makes copying harder.
>
> ## For agents
>
> Not reviewed by a person. Written by an agent (Claude) from desk research of 2026-12-02; nothing was tried. Sources, each read on that day: tmux's manual (`https://man.openbsd.org/tmux.1`: `allow-passthrough`, `set-clipboard`, `allow-rename`, `allow-set-title`), tmux's wiki (`Clipboard`: "`external` only makes tmux set the clipboard and forbids applications inside from doing so"; `FAQ`: "As of tmux 3.3, the `allow-passthrough` option must be set to `on` or `all` for the passthrough sequence to work"), GNU Screen's manual (`https://www.gnu.org/software/screen/manual/screen.html`, the table of control sequences), and David Leadbeater's paper of 2023 (`https://dgl.cx/2023/09/ansi-terminal-security`, "Other protections"). The defaults of `allow-rename` and `allow-set-title` were not on the page read: set them explicitly. A multiplexer inside a VM can stay for sessions that outlive a connection; it is not the layer meant here.

## 2. A new issue on `uellue-bot/devvm`: `devvm ssh` names its window on the host's side

**Filed on 2026-12-02 on the principal's word (round 107, 270: "a let's file now"), as worded here:** `https://github.com/uellue-bot/devvm/issues/12`. 266 had been answered with a condition and a second purpose (round 106: "if that is easy, it also helps with knowing what is running where (honest slipup, wrong terminal stuff)"); the text has the second purpose added.

> **For people.** With several VMs open it is easy to type into the wrong window, and everything a VM sends after `devvm ssh` is drawn in the person's terminal, including text that looks like the session has ended. Proposal: when `devvm ssh` runs inside tmux on the host, it sets the window's name to the VM's name and restores the old name when it returns, so that the host's status line says where the window is. With `allow-rename` and `allow-set-title` off, a program in the VM cannot change that name. Outside tmux, `devvm ssh` behaves as today.
>
> ---
>
> **For agents.** Written by an agent (Claude) for the maintainer from desk research of 2026-12-02; nothing was tried on a VM; not reviewed by a person. The principle is PuTTY's for its own prompts: a mark "must be something the server can't cause PuTTY to display by sending escape sequences" (`https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-auth-prompt-spoofing.html`). tmux's options: `https://man.openbsd.org/tmux.1`. To decide in the issue: whether the name is set with `rename-window` or a style of the pane is changed as well; what happens with several panes in one window. Acceptance: inside tmux with both options off, the status line shows the VM's name during `devvm ssh <vm>` and the former name after it returns, also when the connection drops; a program in the VM that tries to set a title leaves the status line unchanged; a test in `tests/unit/` for the calls made.

## 3. A new issue on `uellue-bot/werkstatt`: which terminal programs to recommend

Not filed; 273 asks. The principal, round 106: "We should recommend "good ones" and work with any within their limits"; round 107: "a TODO for later, not critical for the core design. Maybe also file an issue to research that in due time?"

Title: Which terminal programs to recommend for working with VMs: criteria and a shortlist

> ## For people
>
> The recommended set-up (#8) puts a layer on the workstation that does not hand a VM's output on. The terminal program at the person's desk is the last thing that interprets what arrives, and their defaults differ. **Wanted, in due time and not before the core design:** a shortlist of terminal programs to recommend, per platform, with the settings that matter, and one line on what to expect from any other. Werkstatt works with any terminal within its limits; this is advice, not a requirement.
>
> Criteria, from published sources:
>
> - A session cannot read the clipboard, and cannot write it or is asked first.
> - The terminal does not answer queries with text a session chose (title, font and status queries), by default.
> - A link shows its address before it opens and does not open on a plain click.
> - A paste is filtered for control characters and asks before several lines are sent.
> - Features that reach files, printers or notifications are off by default or absent.
> - A second set of control characters inside UTF-8 text is not accepted, or can be switched off.
> - The tab's title can be fixed from the person's side.
> - Security fixes are published.
>
> ## For agents
>
> Not reviewed by a person. Written by an agent (Claude) from desk research of 2026-12-02 (see the comment on #8 for the multiplexer's side); nothing was tried. Read so far, each in part: xterm's manual (`https://invisible-island.net/xterm/manpage/xterm.html`), PuTTY's documentation (`https://the.earth.li/~sgtatham/putty/latest/htmldoc/Chapter4.html`), kitty's configuration reference (`https://sw.kovidgoyal.net/kitty/conf/`), two pages of Windows Terminal's documentation (no setting for clipboard access found on them). The criteria follow David Leadbeater's paper of 2023 (`https://dgl.cx/2023/09/ansi-terminal-security`) and the hyperlink specification's security section (`https://gist.github.com/egmontkob/eb114294efbcd5adb1944c9f3cb5feda`). To do: read the documentation of the candidates per platform against each criterion, quote the setting and its default with the version of the page, and say "not found" where a page is silent. Desk research only; a practical test of a terminal is the person's to decide.
