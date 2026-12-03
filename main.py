#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — one-line entry.

The GPS speaks in first person at the moment it gives up:
setup (seventh U-turn on Route 66) -> twist (consider us divorced)
-> punchline (the new destination is wherever your pride finally parks).
"""

import os

ENTRY = (
    "After your seventh U-turn on Route 66, I'm done: "
    "consider us divorced, your new destination is "
    "wherever your pride finally parks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
