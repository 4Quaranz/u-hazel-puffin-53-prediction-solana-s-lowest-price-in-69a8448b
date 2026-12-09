#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours (make.fun bounty).

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Basis (CoinGecko, checked 9 Dec 2026 ~08:35 WIB, before this entry was
written): SOL $59.75 now, 24h range $58.76-$60.69 (+1.17%); over the last
7 days SOL crashed from $70.46 to a $56.57 low and is now consolidating
just under $60. The call below is baked in as a constant: the program
reads nothing from the network, the git history, or any file it does not
ship, so its output is identical on every run.

Call: $57.85. SOL was rejected at the $60.69 24h high after the
$70.46 -> $56.57 weekly crash, and the bounce is fading under $60, so the
next leg down tags $57.85 before buyers step in.
"""

import os

# One line, 1-180 chars: "$<price> — <short reason>". The em dash separates
# the number the judge scores first from the reasoning it scores next.
PREDICTION = (
    "$57.85 \u2014 SOL rejected at $60.69 after crashing from $70.46 to "
    "$56.57 this week; the bounce is fading under $60, so the next leg "
    "down tags $57.85 before buyers step in."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    line = PREDICTION.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry line is {len(line)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
