# Piece s2: the ready link with the draft filled in

## For people

A script in the kaizen plugin builds one link that opens GitHub's pull request form on your repository from the fork's branch, with the agent's title and description filled in, marked as its draft. The agent posts it on the fork's draft pull request; you click, read the form and create. A click alone creates nothing. A description too long for a link makes the script stop and say so.

To decide: the wording of the mark (s2-a). Yours to try by clicking: a head on a fork, a branch name with `/`, and how long a link may be.

## For agents

Not reviewed by a person. Piece s2 of `design/plan.md`, section 3. Refs uellue-bot/skills#15, Refs uellue-bot/werkstatt#6.

### Why

The principal opens a pull request on their repository from a ready link that carries the agent's draft, marked as such and posted on the fork's draft [D 50: 131; D 53: 134]. From a VM the clipboard does not carry a draft (round 52; uellue-bot/werkstatt#6). The link is built by a script and not by hand, since line breaks, `&`, `#` and `+` need encoding (uellue-bot/skills#15).

### What changes

- One script in `plugins/kaizen/scripts/` of the skills repository, used by Werkstatt as it is (answer 35, E), with tests in `tests/`.
- No line in the standing instructions yet (answer 36, E).
- Over the length limit the script stops and says so (answer 37, E).

### Persona and need

The manager (`design/stakeholders.md`). The request named the link; the need behind it is "making routine flows smooth and integrating the human review seamlessly" (round 53). The link is one solution to it and the one decided. The same for new issues was asked in uellue-bot/skills#15 and not decided; it is not specified.

### Premises nobody confirmed

- That a description over the limit stops the script, and that the script lives in skills only, are endorsed leans (E), not the principal's own words.
- The limit's value, the form of a head on a fork and a `/` in a branch name: see "Named unknowns".
- That the script itself adds the mark, and refuses hidden text, is an agent's proposal.

### Behaviour towards the user

The principal gets a comment on the fork's draft with the link and, as text beside it, the repository, the base and the head. The form is what they read; creating stays their click: "As long as just clicking the link doesn't trigger the action, it is fine like this" (round 53).

### Examples

No example of `design/examples.md` concerns the link. Scenarios are marked "(assumed)" and cite the decision or the issue.

### What it guards

The link puts text a VM wrote under an act the principal does often [D 93: 229; D 94: 242]. The script keeps three things out and reports them:

- a repository, base or head that would add a parameter of its own to the link;
- any parameter but `quick_pull`, `title` and `body` (GitHub's page lists `labels`, `assignees`, `milestone`, `projects` and `template` too; none is emitted);
- characters a reader does not see (control and format characters) and HTML comments in the title or description (`part-3.md`, section 9: "no HTML comments in what agents post", a sheet's suggestion).

**Harmless input the real flow must refuse:** a description file that holds the line `<!-- not shown -->` (not the wording of the drill, whose eggs come from their own list). The script prints no link and names the line. Noted in the output of the skills repository's `./check.sh`, where the test plants it at every run.

**What holds when a read misses:** the script runs in the VM, so it is a safeguard; a turned session can build a link by hand. The barriers are GitHub's: opening the link creates nothing, and the pull request's page shows base and head whatever the link said. The principal's read of the form is detection.

### Named unknowns

Source for the link: GitHub's page "Using query parameters to create a pull request", read 2026-12-02 (`docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/using-query-parameters-to-create-a-pull-request`). It gives `quick_pull=1`, `title` and `body` with `+` for spaces, "Invalid query parameters or insufficient permissions return a `404 Not Found` error" and "URLs that exceed the server limit return a `414 URI Too Long` error". It says nothing on forks, on the limit's value or on branch names.

| Unknown | What is known | The trial that settles it | Who can run it |
|---|---|---|---|
| The head on a fork: `OWNER:BRANCH` or `OWNER:REPO:BRANCH` | GitHub's page "Comparing commits" (read 2026-12-02): "Use owner-qualified branch names", example `octo-org:main`. uellue-bot/skills#3 (comment of 2026-11-22) writes `<bot>:<repo>:<branch>`; no page read gives that form. The principal opened one link "for the fork's `kaizen-0.6.2`" on 2026-12-01 and the form was filled (round 53); the link's text is not in the record | a link made by the script for a branch of the sandbox's fork, opened signed in | the principal (one click; nothing is created) |
| The length a link may have | not stated by GitHub. An agent's probe on 2026-12-02, not signed in, with `curl` on a public example repository: a link of 6,087 characters answered 200; 7,087 and 7,887 answered 500; 8,037 to 8,187 lost the connection; 8,237 and more answered 414 | links of 4,000, 6,000 and 8,000 characters made by the script, opened signed in, in the browser the principal uses | the principal; an agent can only repeat the probe without a login |
| A `/` in a branch name (`vm-a/fix`) | not on either page. Werkstatt's branches are to carry their VM's name (`design/design.md`, section 2, [S]) | a branch `s2/slash` on the sandbox's fork and its link | an agent, without the form, if the sandbox is public (the compare page answers); with the form, the principal |

### Capabilities

- New: `ready-link`.

### Not verified

- Whether a signed-in browser meets the same limit as the probe.
- Whether GitHub's form shows an HTML comment of a prefilled description; the script refuses it either way.
