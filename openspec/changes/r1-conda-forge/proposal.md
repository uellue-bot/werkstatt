# devvm and Werkstatt from conda-forge, releases as version numbers (r1)

## For people

**Two stages, as you decided on 2026-12-07.** *Stage 1, v0.0.1:* Werkstatt gets an MIT `LICENSE` crediting Dieter Weber (Forschungszentrum Jülich); devvm's licence stays as it is. After a `/simplify` pass, the code goes upstream as one pull request per repository from `build`, its description grouped by piece. You tag `v0.0.1`, make a GitHub release on `uellue/werkstatt` and `modama-rdm/devvm`, and move `stable` to the same commit. Install and `werkstatt-update` work as the README says today. *Stage 2, v0.1.0 for both:* two conda-forge packages, `devvm` and `werkstatt`, where `werkstatt` needs `devvm`. You install with `conda create -n werkstatt -c conda-forge werkstatt`, update with `conda update`, and pin a version with `werkstatt=0.1.0`. `gh`, `git`, `curl` and Python come with the packages. KVM, libvirt, QEMU, `virtiofsd` and `ssh` stay with apt and are checked at run time (#38). `werkstatt --version` and `devvm --version` print the version.

**What changes for you in stage 2:** a release is a tag `vX.Y.Z` and a GitHub release that you make. conda-forge's bot then opens a pull request in each feedstock, and you merge it. The branch `stable`, `werkstatt-update` and the first install by hand go away. An agent machine is still enrolled from a repository and a commit. By default that is the tag of the Werkstatt version running on your workstation; `--werkstatt` still takes your own fork (your lean of 2026-12-07).

**Security:** Werkstatt's commands can act with your own `gh` login, the bot's token and the `libvirt` group. Whoever can change what you install gets these too. Today that is whoever can write `stable`. With conda-forge it is also anyone who can push a release tag, the feedstock's maintainers, and conda-forge's core team. The README will give a command that compares the installed files with the tag.

**To decide.** Each item has a lean, and the build can start on all of them:
- **1** The notice for the code taken from energymanager (`342500e`, MIT): lean, it goes into Werkstatt's `LICENSE` under its own heading, which names the two files built from that code.
- **2** Stage 1: lean, `stable` points at the `v0.0.1` commit in both repositories, so that `werkstatt-update` needs no change.
- **3** A release from stage 2 on: lean, an annotated tag `vX.Y.Z`, signed if you sign tags today (nothing checks the signature), plus a GitHub release. `stable` and `werkstatt-update` are retired; a developer works in a checkout with plain git.
- **4** Trying a candidate: lean, a checkout at its commit, run in a conda environment of its own with the checkout's `bin/` first on `PATH`. Before each release, an agent builds the recipe locally with `rattler-build` into a fresh environment. conda-forge's `rc` label stays unused until it is needed.
- **5** Packaging: lean, two packages, each `noarch: generic` with the run dependency `__linux`, which conda-forge documents for keeping a package off other systems. Whether its reviewers accept that for a Bash tool is not verified.
- **6** Feedstock maintainers: lean, you alone; the bot account is not one, and the bot's update pull requests are never merged automatically. This is needed only at the submission.
- **7** A machine enrolled at another version than the workstation's: lean, `create` and `add` print both versions and go on. Compatibility is not checked until a release changes the interface between workstation and machine; that release's notes then say to enrol machines again.

## For agents

Not reviewed by a person. Written 2026-12-07 by an agent (Claude Code, Opus 5.5). Code in Werkstatt and devvm, recipes for conda-forge. `Refs uellue-bot/werkstatt#41`; touches #34, uellue-bot/devvm#16 (`--version`), #38 (dependencies checked first), #33 (the README). Not #4.

**Persona.** The manager (`design/stakeholders.md`), at the workstation; the colleague enrolling an agent account, who installs Werkstatt for the first time.

**What the request named.** Issue 41: the principal asked for "an experience similar to conda, apt or pip" (2026-12-07, field test), then chose conda-forge before the first release: "I'd like to explore COnda-Forge since, as Python developers, we use it anyway, and it has pretty recent versions of the tools we need, and doesn't need that `.local` folder. Also handles setting up PATH for us. PyPI doesn't feel appropriate since this is not a Python package". The split of dependencies was agreed the same day ("Yes, that sounds sensible!"). conda-forge is the solution the principal named; the need is a familiar install, update and pin with version numbers.

**The principal's lean on the machine half** (2026-12-07, passed on by the directing session): "Wekstatt has parts on the host and parts inside the VM, which don't necessarily need to be the same version. We also had the idea that people may want to enroll their own Werkstatt version. So for what's inside the VM, we stick with the repo URL? I guess by default we can suggest to install the version that the user is currently running on the host?"

**The principal's decisions of 2026-12-07** (passed on by the directing session): the licence, "Let's go with MIT -- that should also be devvm's, right?" and its holder, "I'd credit Dieter Weber (Forschungeszentrum Jülich)" (spelled "Forschungszentrum Jülich"; devvm's `LICENSE`, MIT with holder "modama-rdm", stays as it is); the way upstream for v0.0.1, one pull request per repository from `build` with a description grouped by piece, after a `/simplify` pass on the code, "yes, sounds about right!" to the directing session's lean; the two stages, "I'd propose to release v0.0.1 on GitHub first, without the conda-forge part, then do the staged recipe etcetc and release v0.1.0 for both."

**What changes towards the user.** Stage 1: the code of `build` upstream, a `LICENSE` file, a tag and a GitHub release; no new behaviour. Stage 2: install, update, version and release as above; `werkstatt-update` and the README's "First install, once, by hand" go; `devvm update` from a package says to use `conda update`; the default of `[enrol-source]` and of `werkstatt` at `create` follows the installed version.

**Premises nobody confirmed** (what was checked is in `design.md`, "Checked, and not"):
- That conda-forge's reviewers accept a `noarch: generic` Bash tool limited by `__linux`, and a package that leaves its virtualisation stack undeclared.
- That a symbolic link in `$PREFIX/bin` to `$PREFIX/share/<name>/…` survives packaging and install (devvm already finds its files through a link, `readlink -f`).
- That `conda update` moves a package that was installed with a pin only when the pin is changed (conda's pinning not read anew).
- That conda checks the hash of a downloaded package against the channel's index, and that conda-forge signs nothing (research: "not verified").
- That the bot's pull request arrives within hours of a GitHub release (research: "can take several hours", not measured).
- That the upstream repositories' release tags are never moved: the default enrolment resolves the tag at `create` time and would follow a moved tag.

**Must-examples.** None of E52 to E66 is about installing or releasing; every scenario is marked "(assumed)" or cites the issue.

**The guard and its harmless input.** Not a guard of the design; but the recipe's `sha256` is what ties a package to the tagged source. Harmless input: a local build of the recipe with one digit of the `sha256` changed must fail before anything is installed. The outcome is noted in the pull request of task 3.3.
