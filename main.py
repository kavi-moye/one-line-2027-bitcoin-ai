"""One honest, checkable line about Bitcoin and AI agents in 2027.

The brief rewards a forecast that is plainly on subject, honestly hedged,
specific enough for the end of 2027 to prove right or wrong, and memorable.
So the winning draft stakes two thresholds at once: how many agents will
touch bitcoin at all, and how little of their money it will actually be.
"""

from pathlib import Path

LIMIT = 200

# Drafts I weighed before settling. The hype versions ("agents will run on
# bitcoin") fail the honesty test; the pure-hedge versions ("it depends")
# fail the specificity test. The keeper splits the difference with numbers.
CANDIDATES = [
    "By the end of 2027, most AI agents will run on Bitcoin.",
    "In 2027, AI agents may or may not use Bitcoin in some way.",
    (
        "2027 call, ~60% confident: over 10% of AI agents will pay for "
        "compute in bitcoin via Lightning, yet under 1% of spending "
        "will be BTC — dollars keep the treasury, bitcoin gets the 3 a.m. "
        "API call."
    ),
]


def score(line: str) -> int:
    """Rough stand-in for the judge's criteria, used to pick a draft."""
    points = 0
    lowered = line.lower()
    if "bitcoin" in lowered and "agent" in lowered:
        points += 3  # plainly on subject
    if "%" in line:
        points += 3  # a threshold 2027 can settle
    if "confident" in lowered or "expect" in lowered:
        points += 2  # confidence stated, not implied
    if "most" in lowered or "will run on" in lowered:
        points -= 2  # promotion dressed as prophecy
    if "may or may not" in lowered:
        points -= 3  # hedging on both sides
    if len(line) <= LIMIT:
        points += 1
    return points


def choose() -> str:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    best = ranked[0]
    assert "\n" not in best, "the entry must be one line"
    assert 1 <= len(best) <= LIMIT, f"line is {len(best)} chars, limit {LIMIT}"
    return best


def main() -> None:
    line = choose()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
