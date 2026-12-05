#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact price call plus one sentence of concrete reasoning to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

# Live market context (checked 2026-12-06 ~03:25 WIB, Kraken daily candles):
# BTC crashed from ~$59k to a $40,702 low on 5 Dec, closed 5 Dec at $43,351
# after closing 4 Dec at $45,432; the 5 Dec rally was rejected at $46,172.
# Call: a relief push back toward the 4 Dec close, capped below the
# rejection high. The text is 209 characters, inside the gate's 1-240 range,
# with exactly one price and one sentence of reasoning.
ENTRY = (
    "Bitcoin closes at $44,250 on 7 December as dip buyers who defended the "
    "$40,702 low on 5 December push price back toward the $45,432 4 December "
    "close, while sellers cap rallies below the $46,172 rejection high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
