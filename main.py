#!/usr/bin/env python3
"""Instant Noodles Yelp Review - round 4 polish.

Three original candidates were drafted in-session:

A. "One star: he plated me at 7:14 p.m. with tweezed spring onions,
   filmed my steam for 212 followers, then ate me cold at 9:03 -
   I wasn't supper, I was content with a fork in it."
   Rejected: sharp, but the social-media angle is likely crowded in
   this field and the grievance is thinner than a long betrayal.

B. "One star: at 3:04 a.m. I steamed beside him while he typed,
   deleted, and sent his resignation to Priya, then he thanked the
   kettle - I wasn't dinner, I was the witness he never named."
   Rejected: poignant and specific, but the slight (thanking the
   kettle) is small and the twist lands sad rather than funny.

C. The furniture line below. Chosen: the freshest scene (eleven
   months of unpaid household service), concrete beats in order
   (door, wobbling table, 12:06 on moving day, eaten standing up),
   and an earned identity twist saved for the last five words.

Round 3 lesson applied: a concrete grievance scene with named
times and an identity-twist punchline climbed to 375 of 2875.
This round keeps that DNA with a completely fresh scene and none
of the round 1-3 wording.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "One star: eleven months I held Marcus's door open and levelled "
    "his wobbling table; at 12:06 on moving day he boiled me, ate "
    "standing up \u2014 I wasn't lunch, I was furniture he could eat."
)

BEATS = [
    "One star:",
    "eleven months",
    "held Marcus's door open",
    "wobbling table",
    "12:06 on moving day",
    "standing up",
    "furniture he could eat.",
]

BANNED = [
    "flavour packet",
    "eggs",
    "pantry",
    "bland",
    "Tuesday",
    "Friday",
    "Maya",
    "behind the rice",
    "emergency plan",
    "bank app",
    "pot over",
    "backup plan",
    "content with a fork",
    "witness he never named",
    "resignation",
]


def check(entry):
    problems = []
    if "\n" in entry or "\r" in entry:
        problems.append("entry is not one line")
    if not entry.endswith("."):
        problems.append("entry does not end with a full stop")
    if entry.count(".") != 1:
        problems.append("entry is not one sentence")
    words = entry.split()
    if len(words) != 35:
        problems.append(f"word count {len(words)} != pinned 35")
    position = -1
    for beat in BEATS:
        found = entry.find(beat)
        if found < 0:
            problems.append(f"missing beat: {beat!r}")
        elif found <= position:
            problems.append(f"beat out of order: {beat!r}")
        else:
            position = found
    if not entry.endswith(BEATS[-1]):
        problems.append("punchline is not last")
    lowered = entry.lower()
    for phrase in BANNED:
        if phrase.lower() in lowered:
            problems.append(f"banned trope present: {phrase!r}")
    return problems


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path(__file__).with_name("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("gate failed: read-back is not byte-exact", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
