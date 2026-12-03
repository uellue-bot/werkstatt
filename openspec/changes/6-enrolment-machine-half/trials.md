# Trials of the install step (task 2.3)

Run on 2026-12-03 on the build machine, in a nested VM `p6-trial` made with devvm (branch `build`, an ordinary VM, Debian 13 cloud image), destroyed afterwards. No Claude login was used: neither trial needs one.

## From the documentation first

- First install on a channel: "To install the stable version: `curl -fsSL https://claude.ai/install.sh | bash -s stable`" and "The channel you choose at install time becomes your default for auto-updates" (code.claude.com/docs/en/setup.md, "Install a specific version").
- A plugin at a commit: a marketplace's `ref` is "Branch, tag, or the full lowercase SHA of a commit on a branch or tag … A SHA requires Claude Code v2.1.324 or later" (code.claude.com/docs/en/plugins/marketplace-reference.md, "Fields by type"); `claude plugin install` needs `-y` "when stdin or stdout is not a TTY" (`claude plugin install --help`, Claude Code 2.1.335).

## Trial 1: a first install on the stable channel

```
curl -fsSL https://claude.ai/install.sh -o /tmp/install.sh; bash /tmp/install.sh stable < /dev/null
```

Status 0; `~/.local/bin/claude -> ~/.local/share/claude/versions/2.1.332`; `claude --version` 2.1.332 (the build machine's `latest` was 2.1.335); the installer wrote `~/.claude/settings.json` as `{"autoUpdatesChannel": "stable"}`. Run again, it installs nothing new.

## Trial 2: plugins at a commit

```
claude plugin marketplace add https://github.com/uellue/skills.git#a5cecd42dccc4fb8c5b79ab59863aaaedd23505b < /dev/null
claude plugin install kaizen@uellue --scope user -y < /dev/null
claude plugin marketplace add mattpocock/skills@1f8d61cb8488f474a657391d7d7bdb78a36642d7 < /dev/null
claude plugin install mattpocock-skills@mattpocock --scope user -y < /dev/null
```

Each status 0. `~/.claude/plugins/installed_plugins.json` records `gitCommitSha` a5cecd42… for `kaizen@uellue` and 1f8d61cb… for `mattpocock-skills@mattpocock`; `git rev-parse HEAD` in `~/.claude/plugins/marketplaces/<name>` gives the same ids; `~/.claude/settings.json` holds the marketplaces with `ref` set to the commit. The same `add` again ends 0 ("already on disk"); an `add` of the same name from another source ends 1 ("its source doesn't match its extraKnownMarketplaces entry"), so a changed pin needs `claude plugin marketplace remove NAME` first.

## The install step, real, in the same VM

`tests/vm/enrolment-machine-half.sh` after a reset to the snapshot `clean`: the machine half with real `sudo` and installs, upstream `https://github.com/werkstatt-sandbox/sandbox`, a made-up token. Status 0; Claude Code 2.1.332 on `stable`, both plugins at their pins, Node.js v22.23.5 checksum verified, OpenSpec 2.3.0; `werkstatt-done` passed every item but the two pushes ("no GitHub token yet", status 1); a second run kept the signing key and the one `user.name`. `20-installs` run again with the Matt Pocock pin moved to 793bb190… ended 0 with the marketplace's `ref` and the plugin at that commit.
