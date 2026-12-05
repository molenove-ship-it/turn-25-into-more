"""Turn $25 into more in 7 days: one line.

A single deterministic plan: buy lemonade supplies with the whole $25,
sell at $2 a cup by a busy park over the weekend, with a fallback location
and price cut if the first spot is slow. No input, no network, no randomness.
"""

import os

ENTRY = (
    "Day 1: spend $25 on lemons, sugar, cups and ice ($0.50 a cup, 50 cups). "
    "Sell fresh lemonade at $2 a cup by a busy park Saturday, target $100 by "
    "Sunday; if foot traffic is slow, move to the youth soccer fields and "
    "drop to $1.50."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Raise unless the entry passes the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} characters, must be 1-240")
    text.encode("utf-8")


def check_plan(text: str) -> None:
    """Raise unless the line still carries the whole plan: the stake, the
    unit economics, the target figure, the first-day start and the fallback."""
    for marker in ("$25", "$0.50", "$2", "$100", "Day 1", "if foot traffic"):
        if marker not in text:
            raise ValueError(f"entry lost its plan detail: {marker!r} missing")


def main() -> None:
    check_gate(ENTRY)
    check_plan(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
