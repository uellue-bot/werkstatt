"""Merge the findings of the trial and the walks into findings.md (private helper of the walk-through mission).

    python3 merge.py            writes findings.md, prints findings that no cluster names or that two name

A cluster is a group of findings about one thing, sorted under the part of the design it concerns. The
clusters, their one-line statements and the assignment of ids are the orchestrating session's (phase 3);
the text of each finding is taken from the file that made it, cut to 600 characters. The verdicts per
cluster are those of the independent look (review.md).
"""
import re
import pathlib

here = pathlib.Path(__file__).parent
KINDS = ["gap", "unclear", "contradiction", "friction", "variation", "alternative", "idea", "question"]
PARTS = {
    "1": "Part 1: Layers and boundaries",
    "2": "Part 2: Identity and credentials",
    "3": "Part 3: Channels and authority",
    "4": "Part 4: The flow of code",
    "5": "Part 5: Watch and record",
    "6": "Part 6: Recovery and care",
    "7": "Part 7: Tools and providers",
    "x": "Across the parts: places and people the design does not name",
}


def ids(prefix, numbers):
    return [f"{prefix}-{n}" for n in numbers.split()]


def W(nn, numbers):
    return ids(f"W{nn:02d}", numbers)


def T(numbers):
    return ids("T", numbers)


# (key, part, title, statement, ids)
CLUSTERS = [
    ("L1", "1", "Life without the shared folder",
     "What the shared checkout did for the principal has no named replacement yet: the glance at what an agent did, an editor on the workstation, a file or a photo in and out, a project's exchange through ignored files. Two documented habits (`devvm reset`, `devvm test`) lose work once nothing is shared.",
     W(13, "3 6 12 13 18 19 20 21") + T("6 8") + W(5, "17") + W(7, "19") + W(6, "5") + W(9, "18") + W(17, "10") + W(8, "12") + W(10, "18") + W(12, "7") + W(4, "5 21")),
    ("L2", "1", "The sandbox, Docker and root on request",
     "Projects that live on Docker leave the sandbox at every call, the `docker` group is root whatever `sudo` says, and a grant has to outlast runs of hours. A container gives root from outside for free.",
     W(6, "7 9 10 11") + W(17, "4") + W(9, "16")),
    ("L3", "1", "A dev container in place of a VM",
     "The one working dev container definition found (in a sister project of LiberTEM; LiberTEM and energymanager have none) shares the checkout with the host, keeps Claude's home in a volume that survives rebuilds and is defined by the project. The design names one enrolment step for a VM and a dev container alike; its container form, the way in, a snapshot, the record on the workstation and the move are not worked out.",
     W(5, "24 25") + W(13, "14") + W(17, "2 3 5 7 8 9")),
    ("L4", "1", "The starter command and what a session loads",
     "Started from Claude's home with the checkout added, a session may lack the project's instructions, hooks and skills; the trust question returns at every start; the debrief cannot find such a session's transcripts; nothing gives the session its issue or its resume file.",
     W(1, "1 2 6 16") + W(6, "8") + W(15, "10 21") + W(14, "17")),
    ("L5", "1", "devvm as it stands (the trial)",
     "What the real trial of devvm at `2649ab5` showed beyond the ten changes the design asks for: failures a first user meets, what a VM costs in disk, what a reboot or a pause does.",
     T("2 3 4 5 7 9 10 11 13 16 17 18 19 20 22") + W(6, "4") + W(14, "7 13")),
    ("L6", "1", "Data the agent must not see, and data in general",
     "The design governs which folders cross and that data is not changed. It has no category for data an agent must not see, for the secrets a project itself needs, or for a scan that needs the private values.",
     W(6, "6 16 18 19 20") + W(10, "20")),
    ("I1", "2", "The enrolment's rounds: browser, tokens, second factor, clipboard",
     "Per VM and period the principal meets two browser profiles, the bot's second factor, two token values that travel by clipboard, and a passphrase; a half-finished enrolment leaves pieces behind; today's token has no end date by decision of the runbook.",
     W(10, "12 13 15 16 17 23 24") + W(11, "10 11 18 20") + W(13, "11") + W(9, "13")),
    ("I2", "2", "Setting a repository up for agent work",
     "The runbook for a new repository lacks steps (the invitation, the lists on the workstation, the labels, a check anyone can run) and names things that are not built or not decided.",
     W(10, "1 2 3 4 5 6 7 8 19 25 26 28") + W(1, "10")),
    ("I3", "2", "Names: the VM, its branches, its successor",
     "`<vm>/…` meets devvm's default names, a successor needs a second name, a renamed branch closes its pull request, and records are keyed by a name that changes. A lineage name apart from the machine's name is the alternative found.",
     W(2, "14") + W(11, "1 2 3 13 15") + W(13, "4 8 17") + T("14 15 21") + W(15, "23")),
    ("C1", "3", "Acts that need the principal's word, at today's frequency",
     "The list of acts that need a word at the terminal meets what agents do unasked as routine: history rebuilt by area before a pull request, deletions of merged branches, posts (on one fork 14, 6, 4, 4, 3 and 0 forced pushes and 12, 2, 0, 0, 14 and 5 deletions on the six days with pull requests; a forced push after a rebase that changes no patch is the case item 130 already lets pass). A night mission stops at the first such act, and no form of approval fits an act whose exact object does not exist yet. Item 118 was decided as to be adjusted from practical use; this is that adjustment on paper.",
     W(2, "1 12 20") + W(14, "1 2 21") + W(15, "9") + W(7, "12") + W(1, "15")),
    ("C2", "3", "Starting work, tracker text and wake-ups",
     "Work starts from issues the bot wrote; a comment of the principal's reaches no session by itself; dropped ideas have two inboxes and no label; a voided comment does not come back.",
     W(1, "4 7") + W(15, "8 16") + W(12, "17") + W(4, "13")),
    ("C3", "3", "Hand-overs, briefs and the read-back",
     "The resume file, the mission brief and the public extract a building agent needs have no template or home; the read-back comes when the principal wants to leave; a review's report stays in the VM.",
     W(15, "20 22") + W(14, "12") + W(9, "1 2 21") + W(1, "8")),
    ("C4", "3", "Memory",
     "Most memory notes are about the principal, whose template does not exist; memory is read twice; how a proposed change reaches the template is open.",
     W(15, "7 14 15") + W(12, "5")),
    ("C5", "3", "Hidden text in ordinary text",
     "\"Hidden text is a finding\" fires on ordinary pull requests: templates and changelogs carry HTML comments.",
     W(7, "15") + W(17, "15")),
    ("C6", "3", "Away from the desk",
     "Nothing of the design reaches the principal away from the workstation; the bot's review request is the one channel that already rings; the home laptop's standing is not said.",
     W(14, "6 18 19 20") + W(12, "14") + W(15, "1 2 6") + W(10, "14")),
    ("M1", "4", "The merge: acts per pull request, the last read, the commit id",
     "Today a merge is a click within a minute, many times a day. One walk counts about 5 acts per pull request today against about 9 with the merge command (its own count, on a day with a second VM that the walk added). The design leaves open which commit id is pasted after a rebase and where the last read happens for a pull request that is open for seconds, and has no tie to CI. A fast-forward needs only the branch being merged on top of `main`: rebasing a waiting branch at its own hand-over, not after each merge, removes most forced pushes.",
     W(2, "3 4 5 6 8 13 16 17 19") + W(1, "11 12 13 17 18") + W(9, "6 7")),
    ("M2", "4", "Honest branches the merge command and the watcher would refuse",
     "Rules written for commits made by one enrolled VM meet real branches: the principal's own commits under the bot's, the principal's display name, history rewritten or rebased, a successor's key, a VM enrolled by hand.",
     W(1, "14") + W(2, "11") + W(6, "23") + W(9, "5") + W(10, "21 22")),
    ("M3", "4", "Small, record-only and stacked changes; the link and the draft",
     "Debrief records and archives take the full road; the link that carries a draft grows to thousands of characters; inline review comments have no way from a VM into the principal's review form.",
     W(2, "7 9 18") + W(15, "18") + W(11, "16") + W(1, "9") + W(7, "6 7 8")),
    ("M4", "4", "The release as a second act",
     "The order of version, QA, tag and branch does not survive a rebase merge with the button (the fast-forward the design chose keeps the commit ids); nothing checks the version; users need three commands to switch to the released branch; a fix costs a full release; the principal's own VMs follow pins, not the release.",
     W(3, "1 2 3 8 9 10 11 12 13 14 15 16 17 18 19") + W(4, "10 11")),
    ("M5", "4", "What a machine gets: two installers and the pins",
     "devvm's `setup-dev` installs the newest of everything and Werkstatt's enrolment is to pin the same tools; tools every agent VM needs come from no install step; nothing says when a pin is behind or what a pin move costs.",
     T("12") + W(8, "5 15 16 17 18") + W(11, "4 5 17") + W(10, "11") + W(17, "6") + W(1, "3") + W(6, "22") + W(7, "17")),
    ("M6", "4", "The machine's definition from a trusted remote (D2) against real projects",
     "D2 takes `.devvm/` only from a merged commit of the main branch. Real projects define their machine on the branch being worked on, run project commands on the workstation, or have no definition at all; where the checkout for `create` lives is not said.",
     W(6, "2 3") + W(7, "3") + W(8, "4 11 13") + W(10, "9 10") + W(13, "7 10") + W(17, "1")),
    ("M7", "4", "Code that runs on the workstation: trying, updating, going back",
     "A change to devvm or Werkstatt meets the real workstation only after its merge; there is no update to a named commit and no record to go back to; the pieces that guard the way in are merged by the button until they exist, and fixed by the button when they break.",
     W(8, "1 2 3 6 7 8 9 10 19") + W(9, "8 11 12 14 15 23") + T("1")),
    ("M8", "4", "Work that needs a real device, real data or a shared server",
     "The automation PC and the staging server are production with one device and one data folder: a test there is production running a branch for days. Deploy by the principal's hand turns one OK per branch into acts per commit; the look before an unreviewed branch runs is the review itself.",
     W(5, "2 3 4 5 8 9 10 11 12 13 14 15 16 18 19 20 21 22 23") + W(6, "14 15 21") + W(17, "12")),
    ("F1", "5", "Flags on an honest day",
     "As the rule is written, history rebuilt by area before a pull request is a forced push that changes patches and so a \"look now\" flag; on the busiest of six days one walk infers ten to twelve of them. The watcher has no start mark and no state for a VM that is not enrolled yet, so its first round meets weeks of honest history (31 forced pushes, 34 deletions, 21 unsigned commits on the forks; how many flags of which rank that makes depends on ranks and grouping the sheet leaves partly open). A slip the principal knows of, a doubt that stays and an hour without GitHub have no place on the list.",
     W(2, "2 10 15") + W(15, "17") + W(9, "9 10") + W(12, "8 23 24 25") + W(14, "14")),
    ("F2", "5", "\"A VM, or you?\"",
     "For the flag that only the principal can answer there is little evidence outside memory, the two wrong answers cost very differently, and the sheets disagree on what a false alarm costs. How often it would arise is thin: of 22 comments of the principal's on the bot's forks one was edited, by their own login; apart from that, pull requests were opened or merged in the wrong place three times in ten days (one of the three inferred).",
     W(12, "9 10 11 12 13 15 16")),
    ("F3", "5", "The recording, the transcripts and the debrief",
     "The principal always runs `screen` in the VM, so the terminal's recording holds only the attached minutes and nothing of a night; the debrief reads transcripts that die with the VM; the plugin still writes its private files inside the checkout.",
     W(15, "4 5 11 12 13") + W(14, "15") + W(11, "7") + W(12, "4") + W(9, "24") + W(6, "17") + W(4, "4 9 12")),
    ("F4", "5", "The reader VM's first trial",
     "A reader made per job needs a Claude login for a machine that lives an hour, a mount fixed at creation and a look through a recording that cannot be looked through; whether a model can read a recording can be tried with tools every VM already has.",
     W(4, "6 14 15 16 18 19 23")),
    ("V1", "6", "The rotation: what it costs and what it misses",
     "The machine was rebuilt in about two minutes in the trial (one run, 122 s, a small nested VM, without the Claude login and without an enrolment, which does not exist). The principal's part is one walk's estimate of 28 to 66 minutes of attention per VM, mostly reading, beside the earlier check's one to two hours, which the walk calls the right size. State nobody planned, the spread of dates, pending decisions and a principal who is away are not covered.",
     W(11, "6 8 9 12 14 19 21") + W(13, "15 16") + W(15, "3 19") + W(12, "6")),
    ("V2", "6", "Moving today's VMs over",
     "The move has no order across VMs and machines and can be done in two stages, unsharing first; it should not come before `reset` and `test` warn.",
     W(13, "1 2 9")),
    ("V3", "6", "A slip: repair or reset",
     "Nothing decides between a repair by hand and the reset; after the real slip of 2026-11-12 the reset's own listing would misreport, and a reset loses the transcripts and the session.",
     W(12, "1 2 3") + W(4, "20")),
    ("V4", "6", "A doubt that stays: redo or read",
     "For work steered in the chat over days there is nothing to redo from; what would have to exist beforehand is not named; the rehearsal needs things the runbook does not list.",
     W(12, "18 19 20 21 22")),
    ("V5", "6", "Limits, the night, the network",
     "The plugin's budget is dollars, what stops work is the seat's shared window; automatic continue has ends the sheets do not name and does not cover the network; an unattended run on a timer has no specification.",
     W(3, "4 5 6 7 20") + W(14, "3 4 5 8 9 10 11 16")),
    ("P1", "7", "The size of Werkstatt and the second provider's review",
     "By one walk's count the sheets name about 38 code pieces, where they give no total (the \"five short scripts\" are Part 2's own); when the second provider reviews is said three ways; the reviewer's machine cannot be made by devvm today and its report has no way back.",
     W(9, "3 4 17 19 20 22 25 26")),
    ("X1", "x", "Other people's repositories: colleagues, organisations, co-maintainers, strangers",
     "The design is written for the principal's repositories and the bot's forks; it names other people and puts them off (\"co-maintainers of other projects: a list per project, later\"; \"other people as principals\" under not covered), while item 129 makes modama the first project for a trial. Four different cases sit here: a colleague who merges, the principal's own long-lived branch on their fork, co-maintainers and strangers, and two trackers whose issue numbers overlap. Much real work is on an organisation's repository where a colleague merges, on the principal's own long-lived fork branch, or on a project with co-maintainers and strangers; there the merge command, the watcher and \"the commit you read\" have no part, and the persons have no standing between a VM and a stranger.",
     W(6, "1 12 13 24 25 26") + W(7, "1 2 4 5 9 10 11 13 14 16 18 20") + W(10, "27") + W(17, "11 13 14 16 17 18 19 20 21") + W(8, "14") + W(1, "5") + W(13, "5")),
    ("X2", "x", "Machines the four layers do not name",
     "The automation PC and a GPU machine are none of the four layers (the staging server is under M8, the home laptop and a second workstation under C6).",
     W(5, "1 6 7") + W(17, "22")),
    ("X3", "x", "A copy of a VM, and another person's session",
     "A VM copied as it is carries its original's tokens, key and record, and the design has no word for a copy. Recording or reading a colleague's session is the case the design leaves to a decision of its own.",
     W(4, "1 2 3 7 8 17 22")),
]


# The independent look (review.md, phase 4): its verdict per cluster, and whether the cluster's core is a
# point the sheets already state or decided ("confirmed open") or new against them.
HOLDS = "L1 L5 I2 C2 C3 C4 M2 M3 M5 M6 M7 F3 V2 V5 X3".split()
NOT_CHECKABLE = ["F4"]
CONFIRMED_OPEN = "L1 L2 C2 C5 C6 M1 M8 F2 F3 V4 V5 I1 I3 X1".split()
FOR_SECURITY_PASS = ["M2", "M6"]
WIDTH = 600


def verdict(key):
    v = "holds" if key in HOLDS else "not checkable from here" if key in NOT_CHECKABLE else "holds in part"
    v += "; confirms a point the sheets already state or leave open" if key in CONFIRMED_OPEN else "; its core is not in the sheets by that look's reading"
    if key in FOR_SECURITY_PASS:
        v += "; every way to meet it changes a guard, so it goes to the separate security pass"
    return v


def kind_of(text):
    head = text[:60].lower()
    for k in KINDS:
        if re.search(r'\b' + k + r'\b', head):
            return k
    return "?"


def load():
    pat = re.compile(r'^(?:- |\| ?)\*{0,2}((?:T-|W\d\d-)\d+)\*{0,2}[ .:|]*(.*)')
    found = {}
    for f in [here / "02-devvm-trial.md"] + sorted(here.glob("wt-*.md")):
        for line in f.read_text().splitlines():
            m = pat.match(line)
            if m and m.group(1) not in found:
                text = re.sub(r'\s+', ' ', m.group(2)).strip()
                kind = kind_of(text)
                text = re.sub(r'^[`(*]*(?:' + "|".join(KINDS) + r')[`)*.]*\s*(?:\([^)]*\))?[.*\s]*', '', text, count=1, flags=re.I)
                found[m.group(1)] = (kind, text, f.name)
    return found


def main():
    found = load()
    seen = {}
    for key, part, title, statement, members in CLUSTERS:
        for i in members:
            if i.endswith("-"):
                continue
            if i in seen:
                print("twice:", i, seen[i], key)
            seen[i] = key
    missing = [i for i in found if i not in seen]
    unknown = [i for i in seen if i not in found]
    if missing:
        print("in no cluster:", " ".join(missing))
    if unknown:
        print("named but not found:", " ".join(unknown))
    out = ["# Findings of the walk-throughs, merged (private)\n",
           "Generated by `merge.py` on 2026-12-01; edit the script, not this file. Every finding of the devvm trial (`T-…`) and of the sixteen walks (`W<nn>-…`) appears once, under the part of the design it concerns and the cluster it belongs to. The clusters, their titles and their one-paragraph statements are the orchestrating session's reading (phase 3); each finding's text is its author's, cut to 600 characters: the full text with its source is in the walk's file. Not reviewed by a person. Estimates in the findings are their authors' and are marked so in the walks.\n",
           "**After the independent look** (`review.md`, by an agent that took no part in the walks): each cluster carries its verdict. The cluster statements were corrected where that look found them to claim more than their findings (C1, F1, F2, M1, P1, L3, M4, X2, V1, X1); its 18 corrections of single facts are listed in `review.md`, \"Corrections\", and are not repeated here. Three things to keep in mind when reading on: counts of acts, flags and hours are estimates from one busy day and a handful of pull requests; one gap often appears as several findings (the look names eight groups holding about 30 findings), so the number of distinct findings is below 380; and about 25 findings would loosen a guard if taken up, which is for the separate security pass and not a list of friction to remove.\n",
           f"**{len(found)} findings** in {len(CLUSTERS)} clusters.\n"]
    # counts
    out.append("## Counts by kind and part\n")
    out.append("| Part | " + " | ".join(KINDS) + " | all |\n|---|" + "---:|" * (len(KINDS) + 1))
    part_of = {key: part for key, part, *_ in CLUSTERS}
    for p, name in PARTS.items():
        row = [sum(1 for i, (k, _, _) in found.items() if seen.get(i) and part_of[seen[i]] == p and k == kind) for kind in KINDS]
        out.append(f"| {name.split(':')[0]} | " + " | ".join(str(n) for n in row) + f" | {sum(row)} |")
    row = [sum(1 for (k, _, _) in found.values() if k == kind) for kind in KINDS]
    out.append("| **all** | " + " | ".join(str(n) for n in row) + f" | {sum(row)} |")
    out.append("\n## The clusters in short\n")
    for key, part, title, statement, members in CLUSTERS:
        n = len([i for i in members if i in found])
        out.append(f"- **{key}** ({PARTS[part].split(':')[0]}; {n}; {verdict(key)}) {title}. {statement}")
    for p, name in PARTS.items():
        out.append(f"\n## {name}\n")
        for key, part, title, statement, members in CLUSTERS:
            if part != p:
                continue
            rows = [(KINDS.index(found[i][0]) if found[i][0] in KINDS else 9, i) for i in members if i in found]
            out.append(f"\n### {key} {title} ({len(rows)})\n\n{statement}\n\n*The independent look: {verdict(key)}.*\n")
            for _, i in sorted(rows, key=lambda r: (r[0], r[1])):
                kind, text, fname = found[i]
                walk = "the trial" if i.startswith("T-") else fname[:5]
                out.append(f"- **{i}** `{kind}` ({walk}) {text[:WIDTH]}{'…' if len(text) > WIDTH else ''}")
    out.append("\n## By kind: the ids\n")
    for kind in KINDS + ["?"]:
        members = [i for i, (k, _, _) in found.items() if k == kind]
        if members:
            out.append(f"- **{kind}** ({len(members)}): " + ", ".join(members))
    (here / "findings.md").write_text("\n".join(out) + "\n")
    print(len(found), "findings,", len(CLUSTERS), "clusters")


if __name__ == "__main__":
    main()
