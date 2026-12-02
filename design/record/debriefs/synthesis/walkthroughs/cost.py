"""Cost of a Claude Code session and its sub-agents at list price, for the walk-through mission (private).

    python3 cost.py [SESSION-ID-OR-PREFIX]      default: the newest session of the skills project

Reuses plugins/kaizen/scripts/usage.py (tokens counted once per API message). Prints one line per
transcript with the models recorded in it, and the sum. Prices per million tokens are the list prices
of the claude-api skill's table (cached 2026-11-03); the price of a cache write is ASSUMED at twice
the input price (not in that table). A model without a price is listed and counted as 0.
"""
import sys
from pathlib import Path

SKILLS = Path("/home/dev/work/skills")
sys.path.insert(0, str(SKILLS / "plugins/kaizen/scripts"))
from usage import summarise  # noqa: E402
from transcript import resolve, subagent_files  # noqa: E402

# model: (input, output, cache read) in dollars per million tokens
PRICES = {
    "claude-fable-5-2": (8.0, 40.0, 0.20),
    "claude-opus-5-5": (4.0, 20.0, 0.20),
    "claude-opus-4-8": (5.0, 25.0, None),
    "claude-sonnet-5-5": (2.0, 10.0, 0.10),
    "claude-haiku-5-5": (0.10, 0.50, None),
}
CACHE_WRITE_FACTOR = 2.0  # assumption
CACHE_READ_FACTOR = 0.1  # used where the table gives no cache-read price; assumption


def cost(tokens: dict) -> tuple[float, list[str]]:
    total, unknown = 0.0, []
    for model, c in tokens.items():
        if model == "<synthetic>":
            continue
        if model not in PRICES:
            unknown.append(model)
            continue
        inp, out, read = PRICES[model]
        read = inp * CACHE_READ_FACTOR if read is None else read
        total += (
            c.get("input_tokens", 0) * inp
            + c.get("output_tokens", 0) * out
            + c.get("cache_read_input_tokens", 0) * read
            + c.get("cache_creation_input_tokens", 0) * inp * CACHE_WRITE_FACTOR
        ) / 1e6
    return total, unknown


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    session = resolve(sys.argv[1] if len(sys.argv) > 1 else None, SKILLS)
    rows = [("session " + session.stem[:8], summarise(session))]
    rows += [("agent " + f.stem.replace("agent-", "")[:17], summarise(f)) for f in subagent_files(session)]
    grand = 0.0
    print("| Transcript | Models recorded | Output tokens | Cost |\n|---|---|---:|---:|")
    for name, s in rows:
        usd, unknown = cost(s["tokens"])
        grand += usd
        models = ", ".join(m.replace("claude-", "") for m in s["tokens"] if m != "<synthetic>")
        out = sum(c.get("output_tokens", 0) for m, c in s["tokens"].items() if m != "<synthetic>")
        note = " (no price: " + ", ".join(unknown) + ")" if unknown else ""
        print(f"| {name} | {models}{note} | {out:,} | ${usd:.2f} |")
    print(f"| **all** | | | **${grand:.2f}** |")


if __name__ == "__main__":
    main()
