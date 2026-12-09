#!/usr/bin/env python3
"""Entry for the make.fun "ETH Tomorrow: Sharpest Price Call Wins" competition.

Writes the entry line to /output/entry.txt. Set MAKEFUN_OUTPUT_DIR to override
the destination directory.
"""

import os
from pathlib import Path

ENTRY_LINE = "ETH dumps to $1,352 on Dec 10 as crowded longs (Binance long/short 1.92) liquidate after the FOMC decision; wrong if ETH daily-closes above $1,467."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
