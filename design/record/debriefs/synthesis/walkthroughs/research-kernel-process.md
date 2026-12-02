# The Linux kernel's rules for the size and shape of changes, and for AI tools (private)

Written by the orchestrating session on 2026-12-02, for item 169 (round 76). Not reviewed by a person. The principal: "I'd like to draw inspiration from their process and policies and see how that feels."

## For people

- The kernel's rule is the one the principal remembered: one logical change per patch, each small enough for a one-line description, each leaving a kernel that builds and runs, at most "15 or so" posted at a time, then wait.
- The series that is posted is rebuilt from the work, on purpose: "not the path you took". That is what the agents here already do before a pull request ("history rebuilt by area"), and what the design's list of acts counts as a forced push that needs a word (finding b of the report). The two pull in opposite directions; which gives way touches a guard and is for the security pass.
- For AI tools the kernel has two short pages: a person signs and "takes full responsibility", the tool never signs and never sends anything itself, and the submitter says what the tool did. Here the first two are already so (the principal opens the pull request).
- The article the principal linked could not be read (the site refuses the fetch); what is below about it is from a search result's summary, not from the article.
- **Proposed trial (item 181):** hand the next larger change over as a series under five rules (section "What it could mean here"), and the principal says how it felt.

## For agents

### Sources, and how each was read

| Source | How read on 2026-12-02 |
|---|---|
| `Documentation/process/submitting-patches.rst`, section "Separate your changes" | downloaded: `https://docs.kernel.org/_sources/process/submitting-patches.rst.txt` |
| `Documentation/process/5.Posting.rst`, section "Patch preparation" | downloaded: `https://docs.kernel.org/_sources/process/5.Posting.rst.txt` |
| `Documentation/process/coding-assistants.rst` | downloaded: `https://raw.githubusercontent.com/torvalds/linux/master/Documentation/process/coding-assistants.rst` |
| `Documentation/process/generated-content.rst` | downloaded: the same place, `generated-content.rst` |
| Phoronix, "Linus Torvalds: 'Tell Your AI Companion To Get Its Act Together'", `https://www.phoronix.com/news/Linus-Torvalds-EXT4-AI-Big` | **not read**: HTTP 403. Only the title and a search engine's summary were seen. |

### Quotes

`submitting-patches.rst`, "Separate your changes":

- "Separate each **logical change** into a separate patch."
- "if your changes include both bug fixes and performance enhancements for a single driver, separate those changes into two or more patches. If your changes include an API update, and a new driver which uses that new API, separate those into two patches."
- "On the other hand, if you make a single change to numerous files, group those changes into a single patch."
- "each patch should make an easily understood change that can be verified by reviewers. Each patch should be justifiable on its own merits."
- "If one patch depends on another patch in order for a change to be complete, that is OK. Simply note **"this patch depends on patch X"** in your patch description."
- "take special care to ensure that the kernel builds and runs properly after each patch in the series. Developers using `git bisect` to track down a problem can end up splitting your patch series at any point"
- "If you cannot condense your patch set into a smaller set of patches, then only post say 15 or so at a time and wait for review and integration."

`5.Posting.rst`, "Patch preparation":

- "Only the most simple changes should be formatted as a single patch; everything else should be made as a logical series of changes."
- "The patch series you post will almost certainly not be the series of changes found in your working revision control system. Instead, the changes you have made need to be considered in their final form, then split apart in ways which make sense. The developers are interested in discrete, self-contained changes, not the path you took to get to those changes."
- "they should be conceptually small and amenable to a one-line description. Each patch should make a specific change which can be reviewed on its own and verified to do what it says it does."
- "do not mix different types of changes in the same patch."
- "if your patch series is interrupted in the middle, the result should still be a working kernel."
- "Do not overdo it, though. One developer once posted a set of edits to a single file as 500 separate patches [...] A single patch can be reasonably large as long as it still contains a single *logical* change."
- "It can be tempting to add a whole new infrastructure with a series of patches, but to leave that infrastructure unused until the final patch in the series enables the whole thing. This temptation should be avoided if possible [...] Whenever possible, a patch which adds new code should make that code active immediately."
- "Working to create the perfect patch series can be a frustrating process which takes quite a bit of time and thought after the "real work" has been done. When done properly, though, it is time well spent."

`coding-assistants.rst`:

- "AI agents MUST NOT add Signed-off-by tags. Only humans can legally certify the Developer Certificate of Origin (DCO). The human submitter is responsible for: Reviewing all AI-generated code [...] Taking full responsibility for the contribution"
- On bugs an assistant finds: "Indicate what could not be done. If the fix could not be built or tested, or if no reproducer could be produced, say so explicitly: maintainers currently waste too much time analyzing unverified reports and untested fixes." And: "the assistant must never send anything itself".

`generated-content.rst`:

- "These tools can increase the volume of contributions. At the same time, reviewer and maintainer bandwidth is a scarce resource."
- "Ensure that you understand your entire submission and are prepared to respond to review comments."
- "be transparent about the origin of content in cover letters and changelogs", with: which tools, the input or a summary of the prompts, which portions, how it was tested.
- "If tools permit you to generate a contribution automatically, expect additional scrutiny in proportion to how much of it was generated."
- "You are expected to understand and to be able to defend everything you submit. If you are unable to do so, then do not submit the resulting changes."

### The linked article (not read first-hand)

By a search engine's summary of Phoronix pages (to be checked by a person who can open the article): in the Linux 7.4 cycle an ext4 pull request sent as "fixes" carried over 41,000 new lines, mostly KUnit tests meant to validate AI-generated patches, plus such patches; Torvalds merged it under protest and asked that new development and test cases go on a separate branch for the merge window. Nothing here is a quote from the article.

### What it could mean here (the agent's proposal, nothing decided)

Rules for a hand-over, to try on one larger change:

- **One logical change per commit, one line says it.** The commit series is rebuilt from the work before the hand-over (already the habit, "by area"); kinds are not mixed (a fix, a move, a reformat, a new behaviour are separate commits).
- **Every commit passes the project's check** (`./check.sh` in `skills`), so that a series can be merged up to any point and bisected. Today only the branch's head is checked.
- **New code is used by the commit that adds it,** or by the next one in the same series; no scaffolding that waits.
- **At most about 15 commits per pull request;** a larger piece of work goes as several pull requests one after the other, each mergeable on its own, the next opened when the one before is merged (GitHub has no stacked pull requests across forks: case C27).
- **Fixes apart from new development and from new tests,** as separate pull requests (from the summary of the linked article; not verified).
- **The description says what the tool did and how it was tested** (the kernel's "cover letter"): the standing instructions already ask for the log and diff grouped by area; "what could not be built or tested" would be the addition.

What it costs, by what the walks found:

- More pull requests, so more merges: on the busiest day there were 11, each a click within a minute today (`00-cases.md`). Under the design each is a run of the merge command; ten small pull requests a day through it was among the steps furthest from today's work (`wt-02`). Smaller steps make the price per merge matter more.
- Rebuilding the series is a forced push on the fork each time. As the design is written that needs the principal's word and raises a flag (cluster C1, F1). This is the trade-off for the security pass; not judged here.
- A check per commit multiplies the check's time by the length of the series (`./check.sh` is short; devvm's e2e job took 268 s in the trial).
- The releases 0.4, 0.6.0 and 0.6.1 were 59 to 91 commits each (C01, C04, C06): under the rule of 15 they would have been four to six pull requests.

### Open

- Whether the kernel's maintainers' own handbooks (per subsystem) set limits on series from AI tools: not looked at.
- The article itself.
