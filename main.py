#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Prints exactly one line: the sharpest one-line BTC close call for tomorrow.
The call names an exact BTC/USD close for tomorrow plus one specific,
numbered catalyst (the 6.3% difficulty cut easing miner selling), with spot
ETF inflows carrying price through the $47,560 resistance level.

Gate: UTF-8, 1-160 characters, one sentence, no trailing newline.
"""

import sys

LINE = (
    "Bitcoin closes tomorrow at $48,150 as the 6.3% difficulty cut eases "
    "miner selling and spot ETF inflows carry it through $47,560 resistance."
)


def main() -> None:
    # sys.stdout.write (not print) so the output has no trailing newline,
    # exactly matching the 1-160 character gate.
    sys.stdout.write(LINE)


if __name__ == "__main__":
    main()
