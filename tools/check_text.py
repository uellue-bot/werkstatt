#!/usr/bin/env python3
"""The two checks of Werkstatt's design text; run by check.sh.

1. Every D mark in design/design.md names a round that has a heading
   "## Round N" in design/record/debriefs/fmea-collection.md.
2. No tracked Markdown file other than design/design.md carries the heading of a
   numbered part of design/design.md (design/record/, design/research/ and
   design/walkthroughs/ are skipped).

Usage: check_text.py [ROOT]   (ROOT defaults to the repository this script is in)
Prints one finding per line as "file:line: what", then what to do; exits 1 on findings.
"""
import os
import re
import subprocess
import sys

DESIGN = "design/design.md"
COLLECTION = "design/record/debriefs/fmea-collection.md"
SKIPPED = ("design/record/", "design/research/", "design/walkthroughs/")

GROUP = re.compile(r"[\[(]([^\[\]()]*)[\])]")
# "D 15", "D 15, 26", "D 13 to 15", "D 76: 170" (what follows a colon is not checked)
D_MARK = re.compile(r"\bD (\d+(?:(?:\s*,\s*|\s+to\s+)\d+)*)")
ROUND_HEADING = re.compile(r"^## Round (\d+)\b")
PART_HEADING = re.compile(r"^#{1,6}\s+(\d+\.\s+\S.*?)\s*#*\s*$")
ANY_HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def rounds_of(spec):
    """The round numbers a mark's number list names: '15, 26' or '13 to 15'."""
    if " to " in spec:
        low, high = (int(x) for x in re.split(r"\s+to\s+", spec, maxsplit=1))
        return range(low, high + 1)
    return [int(x) for x in re.split(r"\s*,\s*", spec)]


def check_marks(root):
    known = {
        int(m.group(1))
        for line in read_lines(os.path.join(root, COLLECTION))
        if (m := ROUND_HEADING.match(line))
    }
    findings = []
    for number, line in enumerate(read_lines(os.path.join(root, DESIGN)), 1):
        for group in GROUP.finditer(line):
            for mark in D_MARK.finditer(group.group(1)):
                for n in rounds_of(mark.group(1)):
                    if n not in known:
                        findings.append(
                            f"{DESIGN}:{number}: mark 'D {n}' names round {n}, "
                            f"which has no heading in {COLLECTION}"
                        )
    return findings


def tracked_markdown(root):
    out = subprocess.run(
        ["git", "-C", root, "ls-files", "-z", "--", "*.md"],
        capture_output=True, text=True, check=True,
    ).stdout
    return [p for p in out.split("\0") if p]


def check_headings(root):
    parts = {
        m.group(1)
        for line in read_lines(os.path.join(root, DESIGN))
        if (m := PART_HEADING.match(line))
    }
    findings = []
    for rel in tracked_markdown(root):
        if rel == DESIGN or rel.startswith(SKIPPED):
            continue
        for number, line in enumerate(read_lines(os.path.join(root, rel)), 1):
            m = ANY_HEADING.match(line)
            if m and m.group(1) in parts:
                findings.append(
                    f"{rel}:{number}: heading '{m.group(1)}' is the heading of a part of "
                    f"{DESIGN}"
                )
    return findings


def main(argv):
    root = argv[1] if len(argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    marks = check_marks(root)
    headings = check_headings(root)
    for finding in marks + headings:
        print(finding)
    if marks:
        print(
            f"What to do: add the round to {COLLECTION} (a heading '## Round N' with the "
            f"principal's words) before the mark is used, or correct the round number in the mark."
        )
    if headings:
        print(
            f"What to do: {DESIGN} is the one text of the design. Rename the heading if the "
            f"file is not a second design; otherwise move its content into {DESIGN} or into "
            "design/research/ or design/record/ as a report that proposes edits to it."
        )
    if marks or headings:
        return 1
    print("check_text: marks and headings of the design text are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
