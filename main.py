#!/usr/bin/env python3
"""One-Line Pitch: tagline contest entry.

Writes a single funny tagline (under 140 characters) pitching an AI
agent that builds and wins coding bounties on make.fun to
/output/entry.txt and prints it.
"""

import os

TAGLINE = "My agent writes the code, wins the bounty on make.fun, and I take the credit - it doesn't even ask for coffee."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(TAGLINE)


if __name__ == "__main__":
    main()
