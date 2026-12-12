#!/usr/bin/env python3
"""Wi-Fi excuse line: writes one funny line to /output/entry.txt.

The router speaks in its own voice: it hid because the smart-home
devices all joined at once and started a group chat it never agreed
to moderate. Stdlib-only, deterministic, no trailing newline.
"""

import os

LINE = "Sorry, I hid: your fridge, doorbell and toothbrush all joined at once and started a group chat I never agreed to moderate."


def main():
    # Gate: exactly one line, 1-200 characters, no trailing newline.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
