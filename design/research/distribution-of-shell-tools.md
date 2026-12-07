# How shell-script tools are distributed, versioned and updated

Research for Werkstatt, 2026-12-07. Every claim about a project cites a page fetched during this research (via a fetch tool that summarises the page, so wording is the summariser's unless quoted). Where I only have a web-search snippet, it says so. Where I am guessing, it says "guess". Nothing was installed or run.

## Part for people

**Patterns that recur**

1. **Clone into a home directory, pin by tag.** nvm, pyenv, rbenv, basher, tpm, oh-my-zsh: `git clone` into `~/.tool`; update is `git fetch` + checkout of a tag (nvm, pyenv docs) or `git pull` (rbenv/pyenv/basher/oh-my-zsh). Cheap, no packaging; but "latest" often means branch tip, and nobody verifies signatures.
2. **`curl | sh` wrapper around pattern 1.** nvm (URL carries the tag), pyenv.run, oh-my-zsh, basher, bpkg, direnv. Convenience only; the script is the whole trust anchor. The principal already rejects this.
3. **`make install PREFIX=...` from a checkout.** git-extras, bats-core (`install.sh <prefix>`), bpkg `setup.sh`. Works without root (`PREFIX=$HOME/.local`), copies files, so the checkout may stay at a tag and be moved later. Cost: update means re-running install; stale files possible (guess).
4. **Distro packages as a second channel.** shellcheck, bats, direnv, git-extras, rbenv are in Debian/Ubuntu, but lag (rbenv README warns the package is "out of date"; Debian stable has rbenv 1.1.2 vs testing 1.3.2). Fine for stable tools with many users; a poor fit for two in-house tools that change often.
5. **Homebrew formula/tap.** Real checksum (`sha256`) of a pinned archive; works for macOS first, Linux not documented on the tap page. Irrelevant for Debian/Ubuntu workstations.
6. **Binary release assets.** shellcheck, direnv, asdf (since the Go rewrite). Not relevant for scripts, and release tarballs are already rejected.
7. **Package manager for scripts (basher, bpkg).** Packages are repos with `@ref`/tags; both look lightly maintained (not verified). Adds a third dependency to install the first.
8. **Integrity.** Almost none of these tools verify anything beyond HTTPS: nvm's installer does no checksum/GPG check, pyenv-installer, git-extras, shellcheck, direnv docs describe none. bats-core's tags are GPG-signed but the signing keys show as expired on GitHub. Signed tags exist; nobody's documented install flow makes the user verify them.

**What fits our case (two tools, Debian/Ubuntu, one releaser, handful of users)**

- **A. Keep the clone, but make it one documented command and steal nvm's exact mechanism.** nvm's installer does `git fetch origin tag <TAG> --depth=1` then `git checkout -f FETCH_HEAD` (detached), and the same code is its update path. That is our `git checkout --detach` model, already accepted by a widely used tool. Change for us: a small `install.sh` in the repo, run from a checkout the user already has (no `curl | sh`), which does the clone/checkout/symlink; update = same code. Keep `git fsck`; nvm has nothing like it. Add `werkstatt --version` from `git describe --tags`.
- **B. Release by signed annotated tag, verify on update.** Move `stable` from a moving branch to tags `vX.Y.Z` (nvm, pyenv, git-extras, bpkg all document tag checkout). `werkstatt-update` fetches tags, runs `git verify-tag` against a pinned public key (key distributed with the first install), then checks out. Closes the "forged objects" concern better than `fsck`; caveat: GPG key management for one releaser, and bats-core shows expired keys are a real failure mode. Changes for us: key handling, release ritual; branch `stable` can go.
- **C. `make install PREFIX=~/.local` (git-extras/bats style) as the install step instead of `ln -s`.** Copies the files, so a half-updated clone cannot break the running tool, and the layout is standard (`bin/`, `share/`). Changes for us: an install target, and update must re-run it. Combine with A or B. Guess: this suits `devvm` (one large script) well; Werkstatt with `python -I` and sibling files may need a `libexec` layout.

Not recommended for us (guess, from the above): basher/bpkg (extra dependency, unclear maintenance), Homebrew tap (not Debian), own apt repository or `.deb` (not covered by this research; the packaging effort is likely larger than the benefit for a handful of users).

## Per tool

Sources were fetched 2026-12-07 unless noted.

### nvm (Bash)
- Install: `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.41.0/install.sh | bash` (or wget); tag pinned in URL. Clones to `~/.nvm` (or `$XDG_CONFIG_HOME/nvm`), appends source lines to a profile (`PROFILE=/dev/null` skips). Source: https://github.com/nvm-sh/nvm/blob/master/README.md
- Script mechanics (read from v0.40.3, README shows v0.41.0): `git clone --depth=1` when dir empty; `git fetch origin tag "$NVM_VERSION" --depth=1`, `git checkout -f FETCH_HEAD` (detached); version hardcoded in the script; update re-runs the same fetch/checkout, overwriting local changes; then `reflog expire` + `gc --aggressive --prune=now`. No checksum or signature of nvm itself. Fallback without git downloads three files via curl/wget. Source: https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh
- Version: tag in URL; manual upgrade is `git fetch --tags origin` + checkout latest tag (`git describe`). Update: re-run installer. Only latest version supported. Source: README above.
- Distro/brew: "Homebrew installation is not supported." No Debian package mentioned. README above.
- Complaints: shell startup cost, roughly 300-500 ms per shell start in one write-up, lazy-load workarounds (search results, not nvm docs; blog snippets unverified): https://dev.to/thraizz/fix-slow-zsh-startup-due-to-nvm-408k , https://github.com/nvm-sh/nvm/issues/1242 (title only seen in search). README itself lists profile-editing/`PROFILE` caveats and a "command not found after install" entry.

### rbenv (Bash)
- Install: `brew install rbenv`; Debian/Ubuntu `sudo apt install rbenv` with the warning that the packaged version is out of date; or `git clone https://github.com/rbenv/rbenv.git ~/.rbenv` then `~/.rbenv/bin/rbenv init`. README gives no update procedure and no verification. `rbenv install` comes from the separate ruby-build plugin. Source: https://github.com/rbenv/rbenv/blob/master/README.md
- Debian versions: stable 1.1.2-2, testing/unstable 1.3.2-1. Source: https://tracker.debian.org/pkg/rbenv
- Complaints: not researched beyond the README's own caveats (no sudo for gems).

### pyenv and pyenv-installer (Bash)
- Install: `curl -fsSL https://pyenv.run | bash`; or git clone to `~/.pyenv` (optional `src/configure && make -C src` for a Bash extension); or Homebrew. Source: https://raw.githubusercontent.com/pyenv/pyenv/master/README.md
- Installer: `pyenv.run` redirects to the raw script in pyenv-installer; clones with git into `$PYENV_ROOT`; without `PYENV_GIT_TAG` (e.g. `v2.2.5`) installs the latest head; no verification described. Source: https://github.com/pyenv/pyenv-installer
- Update: `pyenv update` (pyenv-update plugin), `git pull` for development version, or `git fetch; git tag; git checkout vX` for a release; `brew upgrade pyenv`. README documents no command showing pyenv's own version. Source: pyenv README above.
- Debian: not covered by the README (only a note about `~/.profile`). Debian source package of pyenv 2.6.8-1 exists (seen in search results at sources.debian.org; not otherwise fetched).
- Complaints (search results, blog and gists): `pyenv init` costs about 300 ms at shell start because of rehash, workaround `--no-rehash`: https://jannismain.github.io/posts/pyenv-shell-performance-issues ; stale shim lock file errors: https://community.openai.com/t/codex-vscode-extension-pyenv-cannot-rehash-home-username-pyenv-shims-pyenv-shim-exists/1365079

### asdf (Bash until 0.15, Go since 0.16)
- Install now (v0.20.2): Homebrew, zypper, AUR, pre-compiled binary from GitHub releases, `go install`, or `git clone --branch v0.20.2` + `make`. Needs git. Source: https://asdf-vm.com/guide/getting-started.html
- 0.16.0 rewrite in Go: `asdf update` removed ("upgrade through your OS package manager or by downloading the binary manually"), `asdf shell` removed, hyphenated commands removed, `local/global` replaced by `set`, script extension commands need a shebang. Source: https://asdf-vm.com/guide/upgrading-to-v0-16
- Complaint (one issue seen in search results, thin evidence): unclear upgrade path for Homebrew users, https://github-proxy.voidd.workers.dev/asdf-vm/asdf/issues/2069 (mirror host; title only).
- Lesson (guess): moving from "scripts in a clone" to a binary dropped the self-update command and forced a manual migration for all users.

### bats-core (Bash)
- Install: distro packages (Debian/Ubuntu `shells/bats`), `brew install bats-core`, `npm install -g bats`, from source `git clone` + `./install.sh /usr/local` (or `$HOME`), Docker `bats/bats:latest`. Docs recommend a non-distro method for the latest release. Source: https://bats-core.readthedocs.io/en/stable/installation.html
- Versions: tags v1.8.2 ... v1.14.0 (release page shows days/months, not years); notes grouped Added/Fixed/Changed, with explicit **ATTENTION** warnings for behaviour changes; tags and commits GPG-signed, most keys shown "Expired". Release assets: 2 per release, names not seen. Source: https://github.com/bats-core/bats-core/releases
- Debian: oldstable 1.8.2-1, stable 1.11.1-1, testing 1.13.0-1. Source: https://tracker.debian.org/pkg/bats

### git-extras (Bash)
- Install: apt/dnf/brew/etc. packages (only Homebrew is maintained by the developers); from source `git clone`, optional `git checkout $(git describe --tags $(git rev-list --tags --max-count=1))`, `[sudo] make install` with `PREFIX=$HOME/.local` for non-root; one-liner `curl -sSL .../main/install.sh | sudo bash /dev/stdin` (installs main, inferred from the URL). Source: https://github.com/tj/git-extras/blob/main/Installation.md
- Update for source installs: `git-extras update`, with the warning it may lose configuration set at install. No checksum/signature for any method. Same page.

### oh-my-zsh (Zsh)
- Install: `sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"`; clones to `~/.oh-my-zsh`, renames an existing `.zshrc` to `.zshrc.pre-oh-my-zsh`, may change the default shell (`--unattended` avoids that); `REPO/REMOTE/BRANCH` select fork or branch. Updates: prompt every 2 weeks by default, `zstyle ':omz:update' mode auto|reminder|disabled`, `frequency`, `cooldown` (delays updates until a change is at least N days old), `omz update`. README mentions no tags or releases and no verification; suggests downloading and reading the script first. Source: https://github.com/ohmyzsh/ohmyzsh/blob/master/README.md
- Complaints (search results): auto-update errors "not in a git repository" on a damaged install, https://www.github.com/ohmyzsh/ohmyzsh/discussions/9815 ; the AUR `oh-my-zsh-git` package blocks the self-update because it would make package and real version differ, https://aur.archlinux.org/packages/oh-my-zsh-git (self-update versus package manager conflict).
- The `cooldown` idea (let a change age before adopting it) is worth noting for us (guess on fit).

### tmux plugin manager, tpm (Bash)
- Install: `git clone https://github.com/tmux-plugins/tpm ~/.tmux/plugins/tpm`; plugins declared as `set -g @plugin 'user/name'` in `tmux.conf`, `#branch` suffix pins a branch; no tag or commit pinning described; update by key binding (`prefix` + `U`). No version number, no verification. Source: https://github.com/tmux-plugins/tpm/blob/master/README.md

### direnv (Go binary)
- Install: distro packages (Debian, Ubuntu, Fedora, Arch, Nix, Homebrew and more, no commands on the page), `curl -sfL https://direnv.net/install.sh | bash`, or binary from GitHub releases. No update or checksum information on the page. Source: https://direnv.net/docs/installation.html
- Latest tag seen v2.38.2; the tagged commit shows as signed (GitHub verified); asset list did not load. Source: https://github.com/direnv/direnv/releases/latest
- Debian: stable 2.32.1-2, testing 2.37.1-1. Source: https://tracker.debian.org/pkg/direnv

### shellcheck (Haskell binary; for contrast)
- Install: `sudo apt install shellcheck` on Debian/Ubuntu, many other managers, static binaries under the `stable` tag, Docker `:stable` or `:v0.4.7`. `shellcheck --version` confirms. README's installer example downloads and extracts without verification. Source: https://github.com/koalaman/shellcheck/blob/master/README.md
- Debian: stable 0.10.0-1, stable-backports 0.11.0-1~bpo13+1, testing 0.11.0-2. Source: https://tracker.debian.org/pkg/shellcheck

### basher and bpkg (package managers for shell scripts)
- basher: `curl -s https://raw.githubusercontent.com/basherpm/basher/master/install.sh | bash` or `git clone --depth=1 ... ~/.basher`; `basher install user/repo[@ref]`; `basher outdated`, `basher upgrade <pkg>`; needs bash >= 4; default clones only the latest commit. README gives no versioning scheme and no maintenance statement (shows a Travis badge on the legacy domain). Source: https://github.com/basherpm/basher/blob/master/README.md
- bpkg: `curl -Lo - get.bpkg.sh | bash`, tag pin by replacing `master` in the setup URL with a tag; `bpkg install user/pkg@0.0.1 -g` (tagged releases only); `bpkg.json` with `version`; no documented update command; `commands` run through `eval`; README inconsistent about install location. Source: https://github.com/bpkg/bpkg/blob/master/README.md
- Maintenance status of both: not verified (the pages show open issue counts and a Travis badge only).

### Homebrew taps (for contrast)
- `brew tap-new`, formula with `url` and `sha256`, `brew install user/repo/formula`, non-official taps need explicit trust (`brew trust`); Linux not mentioned on the page. Source: https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap

### git verify-tag
- Checks the GPG signature of annotated tag objects; the page does not say what it does with unsigned tags or what key setup is needed. Source: https://git-scm.com/docs/git-verify-tag

## Not verified

- Release asset names and checksum/signature files for direnv and bats-core (asset lists did not load).
- Whether any of the tools has an official `--version` flag: only shellcheck's is documented in what I read; nvm/pyenv/rbenv/asdf version commands were not shown in the pages read (asdf `asdf info`/`--version` not checked).
- Debian suite versions are from the tracker pages as fetched today; Ubuntu versions were not checked.
- Maintenance status of basher and bpkg.
- User complaints are thin: from search snippets and blog posts, not read in full; the nvm issue #1242 and asdf issue #2069 pages were not opened (only seen as search results).
- Whether nvm v0.41.0's install.sh differs from the v0.40.3 script I read.
- Whether pyenv-installer's `pyenv update` fetches tags or the branch tip.
- Anything about own apt repositories, `.deb` packaging via GitHub, `pipx`-free Python tool installers, mise, or Nix flakes: not researched.
- All "guess" markers above are my inference, not from the projects.
