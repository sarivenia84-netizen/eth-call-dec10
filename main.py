#!/usr/bin/env python3
"""Write the make.fun "ETH Tomorrow: Sharpest Price Call Wins" entry.

The call combines a bearish direction and $1,352 target, an FOMC-driven
liquidation catalyst, and a $1,467 daily-close invalidation level. The entry
line is written to /output/entry.txt. Set MAKEFUN_OUTPUT_DIR to override the
destination directory.
"""

import os
from pathlib import Path

DIRECTION_AND_TARGET = "ETH dumps to $1,352 on Dec 10"
CATALYST_CLAUSE = (
    "as crowded longs (Binance long/short 1.92) liquidate after the FOMC decision;"
)
INVALIDATION_CLAUSE = "wrong if ETH daily-closes above $1,467."
ENTRY_LINE = " ".join(
    (DIRECTION_AND_TARGET, CATALYST_CLAUSE, INVALIDATION_CLAUSE)
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
