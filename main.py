#!/usr/bin/env python3
"""Toddler negotiation one-liner, emitted as entry.txt for the judges."""

import os
from pathlib import Path

LINE = "Three more peas? No. One more story or I tell Grandma you ate my cookie — and my eyes are just resting loudly."


def emit() -> Path:
    assert len(LINE) <= 120, "the toddler must stay inside the cap"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
    print(LINE)
