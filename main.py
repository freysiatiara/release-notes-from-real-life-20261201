#!/usr/bin/env python3
"""Release Notes From Real Life — writes the single chosen changelog line.

Deterministic: the same line on every run. Stdlib only, no network.
Output path follows the harness convention: ENTRY_OUTPUT env var, then
OUTPUT_DIR / MAKEFUN_OUTPUT_DIR, then /output/entry.txt.
"""

import os

ENTRY = "v4.2 - Snooze cap raised to 6 per morning. Breaking change: the alarm is now officially a suggestion."


def resolve_output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    line = ENTRY
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.strip() == line and "\n" not in line, "entry must be one line"
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == line, "written entry does not match"
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
