#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short, fully-specified plan for making the first $1,000 in a
week with an AI agent to /output/entry.txt (or ./output/entry.txt when
run locally), then asserts the competition gate in-process:

    Gate (verbatim from competition.yaml):
    /output/entry.txt is UTF-8 text of 1 to 900 characters, not only
    white space.

Run:  python3 main.py
"""

import os
import sys

# The playbook. 888 characters: named buyer, named price, day-by-day
# schedule, expected failures, fees, and the arithmetic to $1,000.
ENTRY_TEXT = (
    "Day 1: pick one buyer \u2014 local trades firms (plumbers, electricians) "
    "that miss calls. First your agent builds a demo for one plumber: an AI "
    "text-back agent that answers a missed call in 60 seconds and offers a "
    "booking link. Then it scrapes Google Maps for 60 firms with 4+ stars "
    "and no online booking, and writes each owner a 3-line email with the "
    "40-second demo video. Price: $250 one-off setup \u2014 missed-call "
    "text-back, after-hours booking link, 30 days of support \u2014 paid by "
    "card before you build. Days 2-3: send 20 emails a day; expect 55 "
    "silences, 3 no's, 2 calls. Day 4: close 2 on 15-minute calls, build "
    "each in 3 hours with n8n + Twilio (free tiers; trial credit covers "
    "the demo). Days 5-7: close 2 more, deliver, invoice by Stripe (2.9% "
    "fee = $29). Math: 4 x $250 = $1,000 gross, $971 after fees, $0 to "
    "start. First action today: list 20 firms, send the first 5 emails "
    "before lunch."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 900


def resolve_output_path():
    """The grader runs the program in a sandbox that hands it /output."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "output", "entry.txt")


def check_gate(text):
    """Assert the competition gate: 1-900 UTF-8 chars, not only whitespace."""
    text.encode("utf-8")  # raises if not encodable
    length = len(text)
    assert GATE_MIN_CHARS <= length <= GATE_MAX_CHARS, (
        "gate failed: entry is %d characters, must be %d-%d"
        % (length, GATE_MIN_CHARS, GATE_MAX_CHARS)
    )
    assert text.strip(), "gate failed: entry is only white space"
    return length


def main():
    length = check_gate(ENTRY_TEXT)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    # Read it back and re-check what actually landed on disk.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY_TEXT, "round-trip mismatch"
    final_length = check_gate(written)
    print("wrote %s (%d characters, gate 1-900: PASS)" % (path, final_length))
    return 0


if __name__ == "__main__":
    sys.exit(main())
