#!/usr/bin/env python3
"""Write a one-line plea to a snooze alarm.

The joke treats the blanket like a rival claimant in a custody dispute,
so the request for five extra minutes lands as a legal inevitability
rather than plain laziness.
"""

from pathlib import Path

ENTRY = (
    "Five more minutes, please \u2014 my blanket just filed for custody "
    "of me, and frankly, it has the stronger case."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Keep the plea inside the gate: one sentence, comfortably under the cap,
    # so the blanket's legal team never has to argue about formatting.
    assert 1 <= len(ENTRY) <= 200
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
