# A fact check after the run, by a checker who did not see its working files

Derived by an agent (Claude Opus 5.5) on 2026-12-23 from the branch at 65f025f; not a source, not reviewed by a person. Its brief asked for the README's claims against the code and the specifications alone, the moved text against the old README, and what the README describes that the release on `stable` lacks. The report, unchanged:

Fact-check of `/home/dev/werkstatt/.worktrees/readme-why/README.md` (HEAD 65f025f), done read-only. I read nothing under `design/research/benefits-readme/` and opened no GitHub issues.

**Wrong, or right only in a narrower case** (README line, then source, then a suggested fix)
- **3** "its work reaches their repository only when they merge it": this does not hold when the bot owns the upstream (the README's own line 174). Add "unless the bot owns the repository".
- **11** "`create`… tests that GitHub refuses the machine's push": the test is a dry-run push, and it is skipped when the upstream is the bot's fork (enrolment/commands/werkstatt-done:17,23,281-290). Fix: "…tests, with a dry-run push, that GitHub refuses…; not checked when the bot owns the repository".
- **31** "comments are limited to the person and the bot": the limit lasts six months (bin/werkstatt:1642,1663). Add "for six months ([Limits](#limits))".
- **64** apt line. On Ubuntu 22.04 there is no `virtiofsd` package, so the line fails (devvm README.md:27-28), yet line 62 lists 22.04. devvm `main` also needs `setfacl`, which is the `acl` package (devvm:118, devvm README.md:26,32), but the released devvm does not (`git show origin/stable:devvm`:52). On Rocky the libvirt sockets must be started (devvm README.md:32-33). Fix: add `acl` once devvm's release has it, "leave out `virtiofsd` on Ubuntu 22.04", and the Rocky `systemctl start virtqemud.socket …` line.
- **149** `devvm reset`: outside a checkout, devvm needs a machine name (devvm:1099-1101). Fix: `devvm -n NAME reset`.
- **153** `--gpu`: the README does not name the prerequisite, which is Docker's `nvidia` runtime or Podman's CDI spec from the NVIDIA Container Toolkit (docs/machine.md:23; openspec/changes/containers/design.md:44). The old README named it.
- **166** "`werkstatt-update` takes only the tip of `stable` of uellue/werkstatt and modama-rdm/devvm": it actually takes `stable` of each clone's `origin`, and `--candidate` takes another commit after a typed yes (`werkstatt-update --help`; bin/werkstatt-update:565). Fix: "…of each clone's `origin` (as installed: …); a candidate only by `--candidate` and a typed yes".
- **175** "write refs that make a commit look accepted": it can also make one look as if it came from upstream (werkstatt-incoming:15-22; the old README said so). Fix: "look accepted or from upstream".
- **177** "a VM's snapshots hold it and the GitHub token": only snapshots taken after the enrolment do; "clean" is taken before it (bin/werkstatt:2042; devvm:1485).
- **111** small one: the administrative token is a classic token with the scope `repo`, and a fine-grained token is also refused (bin/werkstatt:56-58). "the one permission" is acceptable but vague.

**Lost or changed in the moved text.** `docs/updating.md`, `docs/developing.md` and the board paragraph in `docs/disponent.md` match the old README word for word, apart from links and headings (checked with a word diff). Gone from the README and not carried over:
- "Do not clone into `~/werkstatt/`" (design/design.md:93).
- The note that devvm's `install.sh` is not run.
- The check of an older devvm installed elsewhere (`readlink -f …`) and what to do if it fails.
- That `site.env` is kept.
- The barriers "no shared Claude token" and "what devvm prints is cut to printable characters" (still in docs/security.md:86).
- The limit "deny rules on `gh auth token` catch a habit; the token is in `hosts.yml`" (still in docs/machine.md:74).
- "Several machines may work on one upstream".
- `werkstatt-incoming --accept` (in docs/machine.md:39).
- The details of `werkstatt-read` (withheld texts, attachments) are now only in docs/reading-helper.md.

**Counts (my tally, about 85 claims).** True 58, narrower scope 9, wrong 1 (line 149), not checkable 17. The not-checkable ones:
- Line 7, the table's "Without Werkstatt" column (Claude Code's sandbox, devcontainer defaults, GitHub's token form), and Claude Code loading behaviour (line 134). These need the vendors' documentation or a trial.
- Line 13, "made machines on Debian 13 and Rocky 9 only": the record shows devvm VMs also made on a nested Ubuntu 24.04 workstation (design/hallway/2026-12-12-distros.md:3,11), so the line is at best incomplete.
- Line 62, "Werkstatt's tests pass on Ubuntu 24.04/26.04 and Rocky 10": no record found.
- Line 19, the provenance of the table: its sources are in the excluded folder.
- Docker group = root (line 151).
- Line 17 is from the author.

**Links, commands, order of steps.** All 8 anchors, every `docs/` file, `LICENSE`, `GLOSSARY.md`, `design/README.md`, devvm's `#prerequisites` and "The guest's image" exist. "The Claude token" in docs/setup.md:74 is a bold paragraph, not a heading, but it is findable. Every command and option I checked exists. Two problems with the order of steps:
- The `--gpu` prerequisite and the Rocky socket start are never named.
- On Ubuntu 22.04 the apt line fails before devvm is installed.

**Newer than the last release.** `stable` = tag v0.0.2 = 76fc533 (2026-12-09); `upstream/main` is 35 commits ahead, and devvm `stable` = 3e4ecac. There is no CHANGELOG. Things the README documents that v0.0.2 lacks:
- `[Y/n]` with Enter going on: v0.0.2 asks `[y/N]` at every step.
- `werkstatt tokens` and `werkstatt disponent`, the board and `werkstatt-board`.
- `werkstatt-upgrade`. Its absence means line 203 does not hold for machines enrolled from the release.
- `--backend`, `--gpu`, `--image`.
- The gh ≥ 2.97 and git ≥ 2.34 checks.
- Install lines for Rocky and Ubuntu, and Rocky support in devvm's release.
- Attachments in `werkstatt-read`, the pre-commit hooks and gitleaks.
- devvm `stable` also has no container backends, no `--image` and no `--gpu`.

Two lines of the README in particular are true only after the next release: line 62 ("tried on Rocky 9") and line 107.

**Word count before the first `## `:** 302 words (lines 3-13; 304 with the title).

**Not checked:**
- GitHub's and Claude Code's behaviour, and whether werkstatt-done's dry-run push really reaches GitHub's authorisation.
- The cli/cli install link.
- devvm `setup`'s other changes, and whether devvm's `stable` handles `create --agent --from` exactly as main does.
- The tests in `tests/`; nothing was run apart from `--help` and `--version`.
