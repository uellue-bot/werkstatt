# Design: devvm and Werkstatt from conda-forge (r1)

Not reviewed by a person. "Proposal" means an agent's proposal in this change; "P" a decision or lean of the principal's with its date, as issue 41 and the directing session record it. Facts about conda-forge come from `design/research/conda-forge.md` (R) or were read for this change (below).

## Context

Today a release is the tip of `stable`; neither `uellue/werkstatt` nor `modama-rdm/devvm` has a branch `stable` or any tag (`git ls-remote --tags --heads`, 2026-12-07). `werkstatt-update` moves two clones under `~/.local/share` and guards them with `git fsck`, because a candidate's code may have run in them (change `2-update-command`). Werkstatt's commands on the workstation read none of the repository's other files: what goes into a machine is fetched by devvm from a repository at a commit (`--enrol-remote`, `--enrol-commit`) and unpacked there (`d7-6-enrolment-interface`, row I3). devvm finds `defaults.env`, `cloud-init/` and `guest/` next to its own resolved path (`HERE=$(dirname "$(readlink -f …)")`, `devvm` line 12).

## Decisions

| # | Decision | Who decided | Reversible |
|---|---|---|---|
| 1 | Two stages: v0.0.1 as a tag and a GitHub release, installed as today; then v0.1.0 of both through conda-forge. | P, 2026-12-07 | yes |
| 2 | Werkstatt is MIT-licensed, like devvm; its `LICENSE` credits "Dieter Weber (Forschungszentrum Jülich)". devvm's `LICENSE` stays as it is. | P, 2026-12-07 | no, once released |
| 2a | Stage 1 goes upstream as one pull request per repository from `build` (Werkstatt to `uellue/werkstatt`, devvm to `modama-rdm/devvm`), after a `/simplify` pass on the code, its description grouped by piece from the branch's log and diff; not a clean series per change. The principal opens or merges it. | P, 2026-12-07 ("yes, sounds about right!") | yes, until merged |
| 3 | The energymanager notice (copyright line and MIT permission notice of `uellue-bot/energymanager` at `342500e`) stands in Werkstatt's `LICENSE` under a heading that names the two files built from it: `enrolment/reading-helper/werkstatt-reading-guard` and `enrolment/reading-helper/werkstatt-read`. Their existing header lines point to it. One place, which travels with the tree into machines and with the package (`about.license_file`). | proposal | yes |
| 4 | Stage 1: `stable` is moved to the commit of `v0.0.1` in both repositories, so `werkstatt-update` and the README's first install work unchanged; `werkstatt-update` fetches no tags and is not touched. | proposal (directing session's lean) | yes |
| 5 | A release from stage 2 on: version `X.Y.Z`, annotated tag `vX.Y.Z`, GitHub release, all made by the principal; agents draft the release notes from the log and diff. The two repositories version independently; `werkstatt` declares the lowest `devvm` it needs. | habit: P (issue 41); the rest proposal | yes |
| 6 | Declared from conda-forge: `gh`, `git`, `curl`, `python`; `werkstatt` also `devvm`. Not declared, checked at run time: KVM, the libvirt daemon, `virsh`, `virt-install`, `qemu`, `virtiofsd`, `ssh`. | P, 2026-12-07 ("Yes, that sounds sensible!") | yes |
| 7 | Each package `noarch: generic` with the run dependency `__linux`. A per-platform build with `skip: not linux` (as apptainer) is the fallback if reviewers ask. | proposal | yes |
| 8 | Layout in `$PREFIX`: the tree's files under `share/devvm/` and `share/werkstatt/`, the commands as links in `bin/`. devvm needs no change to find its files; Werkstatt's host commands read only `share/werkstatt/VERSION`. Only what runs on the workstation is installed: devvm's script, `defaults.env`, `cloud-init/`, `guest/`; Werkstatt's `bin/werkstatt`, `bin/werkstatt-code-files` and `LICENSE`. `enrolment/` is not installed: machines get it from the repository. | proposal | yes |
| 9 | `--version`: the recipe's build writes the version to `share/<name>/VERSION`; the command prints `werkstatt 0.1.0`. From a checkout (no such file) it prints `git describe --tags --always --dirty` of the checkout and says "from a checkout". No network access. | #34, devvm#16 for the option; the form proposal | yes |
| 10 | The machine side stays a repository address and a commit, so that a user can enrol a fork. | P, 2026-12-07 (lean, quoted in the proposal) | yes |
| 11 | The default enrol source is `https://github.com/uellue/werkstatt@vX.Y.Z` for the installed version, resolved with `git ls-remote` to its commit as today (`resolve` in `bin/werkstatt`) and shown as the full id. `site.env` keeps `WERKSTATT_ENROL_SOURCE` only when the user typed one; empty means "the installed version", so a `conda update` moves later machines along. From a checkout, the default is the checkout's `HEAD` commit at the project's repository; devvm's fetch stops if that repository lacks it. Rejected: writing the commit into the package at build time (a GitHub archive has no `.git`; `export-subst` would do it, not verified for GitHub's archives). | the default: P, 2026-12-07; how: proposal | yes |
| 12 | Host and machine at different versions: `create` and `add` print the host's version and the machine's enrolment commit when they differ, and go on. `add` keeps re-enrolling at the commit devvm stored, as today. The interface (row I3's call and the parameter file's keys) changes only in a release whose notes say so and tell to run `devvm -n NAME setup-dev --enrol-commit …`; no compatibility check is built before such a release exists. `werkstatt-done` is always the machine's own version. | proposal (no case yet: kaizen "nothing for cases nobody has hit") | yes |
| 13 | `werkstatt-update`, the branch `stable`, the README's first install by hand and `refs/werkstatt-update/*` are retired in stage 2. `devvm update` from a package prints `installed by conda: conda update devvm` and changes nothing; from a clone it stays. The change `2-update-command` is superseded at stage 2; whether it is archived or withdrawn is the principal's. | proposal | yes |
| 14 | A candidate is a checkout at its commit, run in a conda environment of its own holding the dependencies, with the checkout's `bin/` (devvm: the checkout) first on `PATH`; the preferred place stays a VM [D 94: 235]. Before a release, the repository's `recipe/recipe.yaml` is built with `rattler-build` against the candidate's archive and installed into a fresh environment. The `rc` label of conda-forge is not used. | proposal | yes |
| 15 | Each repository keeps `recipe/recipe.yaml` (v1, as staged-recipes asks), used for the local build and copied into the staged-recipes pull request. The feedstock's copy is the one conda-forge builds; a test compares the two at each release. | proposal | yes |
| 16 | The principal opens the staged-recipes pull request from their own account and is the only maintainer; the bot account is not one; `bot: automerge` stays off. Agents prepare it on a fork; nothing on `conda-forge/*` is done by an agent (plan, section 6, lists no such act). | proposal | yes |

## Trust, and what is lost

**Who can change what a user installs** (R, "Trust"): anyone who can push a tag to the upstream repository (the bot reads release pages and tags; in `modama-rdm/devvm` colleagues can write); the feedstock maintainers, who can change the recipe including source address and `sha256`; conda-forge's core team; conda-forge's build and upload infrastructure. Today: whoever can write `stable`, and GitHub.

**What stands in for `git fsck`:** a package is never a clone in which a candidate ran, so the threat `fsck` met (objects forged under their id by code that ran in the clone) does not arise for an installed package; a candidate's checkout is a developer's clone and gets no such check. The source is tied to the tag by the `sha256` in the recipe, which the build tool checks (rattler-build's reference: "A source may be verified with `sha256`"; a mismatch fails and reports the actual hash). The installing tool checks the package against the channel's index (premise, not read anew). The requirement "Checksums are confirmed every time … by the installing tool" (`design/requirements.md`, principal 2026-11-27) is met that way.

**Lost:** "only the principal moves `stable`" becomes "the principal merges the bot's pull request", and more parties can change the package; the release is not checked against a signed tag; conda-forge signs no package (R: not verified); hours between tag and availability (R).

**Security first.** The commands handle the bot's classic token (`~/.config/werkstatt/bot-token`, scope `repo` on all the bot's repositories), run `gh` with the principal's own login (write access to `uellue/*`), pass machine tokens, and drive libvirt (the `libvirt` group is close to root on the workstation). A compromised release or recipe gets all of it, as a compromised `stable` does today. What limits it: one maintainer, no automerge, the bot not a maintainer, the source hash in a reviewed pull request. What the user checks (README): `conda list --show-channel-urls werkstatt` names `conda-forge`; the version is a GitHub release of the upstream repository; and the installed files equal the tag's (`git clone --depth 1 --branch vX.Y.Z https://github.com/uellue/werkstatt "$dir"`, then `diff -r "$dir/bin/werkstatt" "$CONDA_PREFIX/share/werkstatt/bin/werkstatt"`, the same for each installed file). The environment's `python3`, `git` and `gh` come from conda-forge; `ssh` stays the system's (conda-forge's `git` declares no `openssh`, read in `git-feedstock/recipe/meta.yaml` 2026-12-07), so the system's `ssh_config` keeps applying.

## Checked, and not

- Read 2026-12-07: conda-forge's "noarch packages with OS-specific dependencies" (`docs/how-to/advanced/noarch.mdx` of `conda-forge/conda-forge.github.io`): variants "feature a dependency on the OS-specific virtual package such as `__linux` that make them not installable on other platforms"; by default noarch builds run on `linux_64` only.
- Read 2026-12-07: rattler-build's recipe reference on `sha256` (above); the staged-recipes `example-v1` recipe, which shows `https://github.com/<owner>/<repo>/archive/v${{ version }}.tar.gz` as the GitHub source.
- Looked up 2026-12-07: rattler-build's current release, v0.81.0 (2026-11-20), a new tool for developers (flagged).
- Not verified: reviewers' view of a noarch Bash tool and of undeclared host software; links in `$PREFIX/bin` through packaging; conda's pin and update behaviour; package hash checks and signing; the bot's delay; `export-subst` in GitHub's archives.

## Risks

- A moved release tag makes the default enrolment differ from the host's files; release tags are never moved, and the full commit is shown at `create`.
- The repository's recipe and the feedstock's drift; the compare test of decision 15 catches it at a release.
- A user with other channels before conda-forge gets another package of the same name; the README says to create the environment with `-c conda-forge` and strict priority (R, tips page).

## Questions for the principal

The seven of the proposal, each with a lean; none blocks, and the build may start on the leans. Answered on 2026-12-07: the licence and its holder (decision 2), the two stages (decision 1), the way upstream for v0.0.1 (decision 2a).

## Who builds, who reviews

`design/plan.md`, section 5: code and text without a guard, Sonnet 5.5; the security part (decisions 11, 12, 16 and the user's check) is reviewed on Fable 5.2 by an agent that did not write it.
