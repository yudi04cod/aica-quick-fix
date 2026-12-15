#!/usr/bin/env python3
"""Aica Quick Fix — deterministic make.fun entry (stdlib only)."""
import os

TEXT = "✅ Quick fix complete! Three days, 47 files, one new database, and the button is now exactly where it was. Efficiency!"
LIMIT = 280


def main():
    if not 1 <= len(TEXT) <= LIMIT or len(TEXT) != 117:
        raise ValueError(f"entry length {len(TEXT)} outside 1..{LIMIT} or not pinned at 117")
    if "\t" in TEXT or "  " in TEXT or "\n" in TEXT:
        raise ValueError("entry must be one clean line: no tabs, double spaces or newlines")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
