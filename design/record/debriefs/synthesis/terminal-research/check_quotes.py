"""Look up every quoted passage of the research files in the text copies of the sources.

    python3 -I check_quotes.py FILE.md [FILE.md ...]

An aid for the check, written by the session that wrote the files: it does not judge anything.
For each passage between straight double quotes of at least 12 characters it prints the line of
the file, the source ids named on that line (S02, S13, ...), and the copies in pages/ that hold the
passage. A passage with " ... " in it is looked up as parts that must follow each other in one copy.
White space is collapsed and a line-end hyphen of a manual page is joined before comparing; nothing
else is changed, so a different kind of quotation mark or a changed capital letter is a miss.
A passage that itself contains a double quote is cut short by this script: check those by hand.
"""
import re
import sys
from pathlib import Path

PAGES = Path(__file__).resolve().parent / "pages"


def norm(text: str) -> str:
    text = re.sub(r"‐\n\s*", "", text)
    return re.sub(r"\s+", " ", text)


def main():
    copies = {p.stem.split("-")[0].upper(): norm(p.read_text()) for p in sorted(PAGES.glob("s*.txt"))}
    hits = misses = 0
    for name in sys.argv[1:]:
        for number, line in enumerate(Path(name).read_text().splitlines(), 1):
            ids = sorted(set(re.findall(r"\bS\d\d\b", line)))
            for quote in re.findall(r'"([^"]{12,})"', line):
                parts = [norm(p).strip() for p in quote.split(" ... ") if p.strip()]
                found = []
                for ident, text in copies.items():
                    at = 0
                    for part in parts:
                        at = text.find(part, at)
                        if at < 0:
                            break
                        at += len(part)
                    else:
                        found.append(ident)
                named = [i for i in found if i in ids]
                state = "HIT" if named else ("ELSEWHERE" if found else "MISS")
                hits += state == "HIT"
                misses += state != "HIT"
                print(f"{state}\t{Path(name).name}:{number}\tnamed {','.join(ids) or '-'}\tfound in {','.join(found) or '-'}\t{quote[:90]}")
    print(f"\n{hits} found in a source named on the same line; {misses} not (see MISS and ELSEWHERE)")


if __name__ == "__main__":
    main()
