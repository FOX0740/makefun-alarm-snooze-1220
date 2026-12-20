#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Entry for the make.fun competition
``u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31``.

The brief gives the alarm clock one line after the fifth snooze:
the funniest text it would send, one line under 140 characters,
judged head to head.  The rules explicitly ask for a specific,
relatable detail -- the blanket, the cold floor, the meeting about
to be missed, the promises made last night -- rather than a generic
wake-up joke.  The sealed gate accepts UTF-8 text of 1 to 139
characters that is not only white space.

Comedy notes, because one line is all structure:

* "Fifth snooze" opens mid-argument: the clock is not introducing
  itself, it is filing a report.  The count does the setup work a
  whole paragraph would otherwise need.
* "Last night you hired me to save you from yourself" splits the
  sleeper into two people -- the ambitious night self who set the
  alarm and the morning self now negotiating with it -- and puts
  the clock in the awkward middle as the employee caught between
  two bosses giving opposite orders.
* "The blanket is lying" personifies the real opponent.  Everyone
  knows that warm, reasonable voice arguing for nine more minutes,
  and naming it a liar is the relatable detail the brief asks for.
* The closer is a deadline, not a moral: "standup starts in nine
  minutes" makes the cost concrete and quietly notes that one more
  snooze is exactly the length of the remaining margin.

The program is deliberately tiny and deterministic: Python 3
standard library only, no network, no randomness, no input.  It
writes the line to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one line, 123 characters.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "Fifth snooze: last night you hired me to save you from "
    "yourself — the blanket is lying, and standup starts in "
    "nine minutes."
)

# Gate limits from RULES.txt: UTF-8 text of 1 to 139 characters.
MIN_CHARS = 1
MAX_CHARS = 139

# Cues the brief rewards: the fifth snooze itself, the promise
# made last night, and the meeting about to be missed.
REQUIRED_CUES = ("fifth snooze", "last night", "blanket", "standup")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line and the
    specific details that make the text recognisably the alarm
    clock's fifth-snooze message and no other.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # One sentence: the only sentence-ending punctuation is the
    # final full stop, so the text cannot sprawl into a second beat.
    assert text.endswith("."), "entry should end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    # No doubled spaces or stray padding: a clock this precise
    # about minutes should at least send a tidy text.
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"entry is missing the cue {cue!r}"
    # Read-back check: the text must open with the snooze count,
    # so the judge feels the fifth snooze before anything else.
    assert text.startswith("Fifth snooze:"), (
        "entry should open with the fifth-snooze count"
    )


def main() -> int:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform, and
    # the trailing newline is the usual text-file courtesy; the
    # judged line itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
