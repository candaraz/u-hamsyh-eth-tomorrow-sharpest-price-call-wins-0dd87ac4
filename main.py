#!/usr/bin/env python3
"""Write the ETH price call for the next trading day."""

import os

ENTRY = (
    "ETH falls to $1,380.00 tomorrow when BLS November CPI, due 8:30 a.m. ET "
    "Dec. 10, prints above 3.7% year over year; a trade at $1,467.20 proves "
    "this call wrong."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
