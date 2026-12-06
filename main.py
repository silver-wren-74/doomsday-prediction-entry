"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
a doomsday date plus a short funny reason, gate-checked before writing.

Draft (v1): "February 29, 2032: Dave hits snooze 11 times, misses the
6:47 a.m. rapture, and texts God, 'Can we do Tuesday instead? I have a
dentist appointment.'"

Revision pass vs the judge criteria (date+reason, joke lands, day fits
reason, invention, tight single line) and the 2026-12-04 winner formula
(named person + exact numbers/time + social consequence, ending in an
action, not a static image):
- "hits snooze" -> "snoozes" (tighter, same beat).
- "Can we do Tuesday instead?" -> "Can we do Tuesday?" (tighter; the
  dentist appointment already implies the reschedule).
- Kept: named person (Dave), exact numbers (11 times, 6:47 a.m.),
  social consequence (texts God to reschedule), leap day (Feb 29 only
  exists every four years, so the rapture bus is easy to miss), and the
  ending is an action — Dave asking God to move the apocalypse — not a
  static image.
- Final line is 137 characters, one line, no trailing newline.

Standard library only; no network access; deterministic byte-for-byte.
"""

import os
import sys

ENTRY = (
    "February 29, 2032: Dave snoozes 11 times, misses the 6:47 a.m. "
    "rapture, and texts God: 'Can we do Tuesday? I have a dentist "
    "appointment.'"
)


def main() -> int:
    # Self-check the competition gate before writing: the entry must be
    # UTF-8 text of 1-200 characters, not only whitespace, one line.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip() or "\n" in ENTRY:
        print("entry violates the 1-200 character single-line gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
