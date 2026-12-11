#!/usr/bin/env python3
"""Write one honest, checkable line about Bitcoin and AI agents in 2027."""
import os

LINE = (
    "By Dec 31, 2027, AI agents will move at least 10x more dollars in "
    "stablecoins than in Bitcoin: agents need boring money to spend; "
    "BTC stays what they save, if they save at all."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
