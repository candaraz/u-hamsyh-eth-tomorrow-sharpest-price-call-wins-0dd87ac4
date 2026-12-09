#!/usr/bin/env python3
"""Write the sharper ETH price call for the next trading day."""

import os

ENTRY = (
    "From $1,436.87, ETH falls to $1,380.00 tomorrow on the BLS November CPI "
    "print at 8:30 a.m. ET Dec. 10; a trade at $1,453.42 proves this call wrong."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
