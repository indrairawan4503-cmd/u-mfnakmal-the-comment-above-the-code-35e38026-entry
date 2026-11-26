#!/usr/bin/env python3
"""The Comment Above the Code — variant A.

Writes the entry line to /output/entry.txt first, then (best effort)
a copy next to this file. Deterministic: same bytes every run.
"""
import os

ENTRY = "DO NOT TOUCH calculateTotal(). Three devs tried to clean it up: one quit, one took up gardening, and the third stares at it in standup — renaming one variable made every invoice print in Latin."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
