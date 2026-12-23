#!/usr/bin/env python3
"""Funniest one-line excuse your elevator gave for stopping between floors.

Stdlib only. Drafted 14 candidates across several passes: man from 9
pressing every button, floor 13 that does not exist, toddler licking
buttons between 4 and 5, pressing 3 harder so the cable responds to
confidence, perfume on 11, stairs-are-faster man from 8, delivery bike
wedged in the doors, pizza ordered on the emergency phone, couple from
10 who only fight in the cab, kid on 7 pressing every floor then
getting out at 2, dog on 6 pressing Lobby with his nose, and the mop
bucket. Winner: the mop bucket -- a specific floor, a specific object,
nine stolen minutes, the ignored door alarm, first-person machine
voice, and the punchline saved for the last two words (with interest).
The ignored alarm is the machine-voice tell: only an elevator counts
its grievances in minutes it was held open. Runner-up: the toddler
who licks the buttons between floors 4 and 5.
"""
import os
import sys

LINE = (
    "Someone on 5 wedged my doors open with a mop bucket for nine "
    "minutes and ignored my alarm, so I stopped between 5 and 6 to "
    "take my nine back, with interest."
)


def main() -> None:
    # Gate: 1-160 chars, one line, no quotes around the whole line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and not LINE.startswith('"')
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
