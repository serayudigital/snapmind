#!/usr/bin/env python3
"""AI-fingerprint detector for Snapchat text.

Counts slop phrases, announcement grammar and sentence sameness.
A receipt for the human pass, not a verdict on authorship.

Usage: python3 tools/detector.py draft.txt
Exit code: 0, or 2 on no input.
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")
ANNOUNCE = ("announcing", "excited to share", "thrilled to",
            "we are pleased", "check out our", "don't miss",
            "dont miss", "limited time")


def detect(text, slop):
    low = text.lower()
    hits = [p for p in slop if p in low]
    announce = [a for a in ANNOUNCE if a in low]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    lengths = [len(re.findall(r"[A-Za-z']+", s)) for s in sentences]
    avg = sum(lengths) / len(lengths) if lengths else 0
    samey = len(lengths) >= 3 and \
        max(lengths) - min(lengths) <= 3
    score = min(100, len(hits) * 18 + len(announce) * 12 +
                (15 if samey else 0) + (10 if avg > 20 else 0))
    return {"score": score, "slop_hits": hits,
            "announce_hits": announce, "avg_sentence_words": round(avg, 1),
            "samey_sentences": samey}


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    text = sys.stdin.read() if args[0] == "-" else \
        open(args[0], encoding="utf-8").read()
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    slop = json.load(open(SLOP, encoding="utf-8"))["phrases"]
    result = detect(text, slop)
    print("AI-fingerprint score: %d/100" % result["score"])
    print("Average sentence: %.1f words" % result["avg_sentence_words"])
    if result["slop_hits"]:
        print("Slop: " + ", ".join(result["slop_hits"]))
    if result["announce_hits"]:
        print("Announcement grammar: " + ", ".join(result["announce_hits"]))
    if result["samey_sentences"]:
        print("Sentences all the same length; vary the rhythm.")
    print("Weakest point: " + (
        "slop phrases" if result["slop_hits"] else
        "announcement grammar" if result["announce_hits"] else
        "sentence rhythm" if result["samey_sentences"] else
        "none flagged; read it aloud as the person on camera"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
