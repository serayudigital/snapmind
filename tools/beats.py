#!/usr/bin/env python3
"""Check a Story sequence, Spotlight beat sheet or ritual shape.

Input: one frame or beat per line, optionally "Frame 1: ...".
Checks opening promise, repetition, payoff and reply invitation.
Toolkit quality checks, not platform rules.

Usage: python3 tools/beats.py sequence.txt
Exit code: 1 when a FAIL check trips, 0 otherwise, 2 on no input.
"""
import re
import sys

PAYOFF = ("done", "result", "survived", "finished", "after", "full",
          "revealed", "answer")
REPLY = ("?", "reply", "choose", "pick", "vote", "tell me", "team ")
BAIT = ("follow for follow", "streak for streak", "tag 5 friends")
LOCATION_RISK = ("my exact location", "live location", "meet me at",
                 "come to my house", "my school is")


def check(lines):
    text = "\n".join(lines)
    low = text.lower()
    fails, warns = [], []
    if any(b in low for b in BAIT):
        fails.append("streak or follow bait in the sequence")
    if any(x in low for x in LOCATION_RISK):
        fails.append("exact or live location disclosure")
    if "{{" in text and "}}" in text:
        fails.append("unfilled placeholder")
    if len(lines) < 2:
        warns.append("only one frame; a sequence needs a turn")
    if len(lines) > 12:
        warns.append("%d frames; friends tap away before the payoff"
                     % len(lines))
    first_words = set(re.findall(r"[a-z']+", lines[0].lower()))
    for i in range(1, len(lines)):
        words = set(re.findall(r"[a-z']+", lines[i].lower()))
        if words and len(words & first_words) / max(1, len(words)) > 0.8 \
                and i > 1:
            warns.append("frame %d repeats the opening" % (i + 1))
    seen = {}
    for i, line in enumerate(lines):
        key = re.sub(r"[^a-z ]", "", line.lower()).strip()
        if key in seen:
            warns.append("frame %d duplicates frame %d"
                         % (i + 1, seen[key] + 1))
        seen[key] = i
    if not any(p in lines[-1].lower() for p in PAYOFF):
        warns.append("last frame shows no payoff")
    if not any(r in low for r in REPLY):
        warns.append("no reply invitation in the sequence")
    if any(len(l) > 140 for l in lines):
        warns.append("a frame line is too long to read before the tap")
    return fails, warns


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    text = sys.stdin.read() if args[0] == "-" else \
        open(args[0], encoding="utf-8").read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        print("No sequence lines.", file=sys.stderr)
        return 2
    fails, warns = check(lines)
    print("Frames: %d" % len(lines))
    for f in fails:
        print("FAIL: " + f)
    for w_ in warns:
        print("WARN: " + w_)
    print("READY" if not fails and not warns else
          "FIX FIRST" if fails else "READY WITH WARNINGS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
