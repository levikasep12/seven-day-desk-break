#!/usr/bin/env python3
"""Entry program for the Seven-Day Desk-Break Plan.

One routine per day, five minutes or less, no equipment:
gentle stretches, eye rest, posture resets, and a breathing
finish. Every movement stays in a safe, beginner-friendly
range with no bouncing or forcing. The script checks all
seven days are present before writing entry.txt.
"""

import os
from pathlib import Path

PLAN = """Seven-Day Desk-Break Plan (5 minutes a day, no equipment; move gently, never bounce or force a stretch)

Mon - Neck and shoulders: slow neck half-circles x4 each way, shoulder rolls x8, then squeeze shoulder blades together 5 seconds x4.
Tue - Eyes and breath: look at something 6 metres away for 20 seconds x3, then breathe in 4 counts, out 6 counts, for 2 minutes.
Wed - Spine: seated cat-cow x6, gentle seated twist 20 seconds each side, finish standing tall with arms overhead for 20 seconds.
Thu - Hips and legs: stand and march in place 1 minute, calf raises x12 holding the desk, gentle hip circles x6 each way.
Fri - Wrists and chest: wrist circles x8 each way, prayer stretch 20 seconds, open arms wide and breathe deeply x5.
Sat - Posture reset: wall angels x8 (back flat to a wall, arms slide up slowly), chin tucks x8, shake everything out for 30 seconds.
Sun - Full reset: 2 minutes slow walking, 1 minute gentle side bends, 2 minutes box breathing (in 4, hold 4, out 4, hold 4). Stop any movement that hurts; mild stretch is the goal, never pain."""

MAX_CHARS = 1600


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    for day in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"):
        if day not in cleaned:
            raise ValueError(f"the plan lost {day}")
    if "never bounce" not in cleaned:
        raise ValueError("the plan lost its safety note")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the plan runs to {len(cleaned)} characters")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(PLAN) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
