#!/usr/bin/env python3
"""The funniest one-line text from an alarm clock after the fifth snooze.

Candidates drafted fresh in this session (win method: submit only the
sharpest of three original lines):

1. "Snooze #5 at 7:45: I told your 9:00 meeting you're '5 minutes away.'
   You're still drooling on the pillow you swore you'd leave at 6:30."
   Rejected: good times and a broken promise, but the drooling-pillow
   image is familiar and the clock never escalates or surrenders.
2. "Five snoozes, 45 minutes: I've moved your 'early gym, healthy
   breakfast' plan to the fiction section, next to last night's 10pm
   bedtime."
   Rejected: the fiction-section angle is fresh, but it reads like a
   narrator's joke, not a text the clock itself would send, and there
   is no blanket, meeting, or live threat in it.
3. "7:45. Fifth snooze. I'm not ringing again - I'm texting your boss a
   photo of you hugging the blanket like it's a life raft."
   Rejected: strong blanket image, but "texting your boss a photo" is a
   stock threat and the ending just stops instead of twisting.

Chosen line merges the best beats and adds the surrender twist: exact
time and count (7:45, snooze #5), the clock quits, then escalates by
lying to the 9:00 meeting ("5 minutes away") from under the blanket
being spooned like a life raft. Concrete, deadpan, unmistakably the
clock talking, 128 characters (gate: 1-139).
"""

import os
from pathlib import Path

LINE = (
    "7:45, snooze #5: I quit. I'm texting your 9:00 meeting "
    "'5 minutes away' from under the blanket you're spooning like a life raft."
)


def output_path() -> Path:
    """Where the grader reads the entry: $MAKEFUN_OUTPUT_DIR/entry.txt,
    falling back to /output/entry.txt, then ./entry.txt locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("entry.txt")


def main() -> None:
    # Gate self-checks: one line, 1-139 UTF-8 characters, not blank.
    assert LINE.strip() == LINE and LINE, "entry must not be blank or padded"
    assert 1 <= len(LINE) <= 139, f"line is {len(LINE)} chars, gate is 1-139"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
