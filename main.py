#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

Writes one line to output.txt inside MAKEFUN_OUTPUT_DIR (default '.')
and prints the same line to stdout. Deterministic, no arguments.
"""
import os

LINE = (
    "At 3% I begged for the charger, you held it at that one magic "
    "angle for nine minutes, then let go to scratch your nose — "
    "tell my unsaved draft I died loyal."
)


def main() -> None:
    # One line only, within the bounty's length limit, no padding.
    assert LINE == LINE.strip() and LINE
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "output.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
