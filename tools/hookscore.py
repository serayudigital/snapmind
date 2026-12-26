#!/usr/bin/env python3
"""Rank opening lines for a Snap, Story or Spotlight clip.

One opening per line. Families come from shared/knowledge/hooks.json
shapes: real-moment, before-after, question, number, confession.
Scores estimate opening quality against written criteria; they do
not predict views or replies.

Usage: python3 tools/hookscore.py openers.txt --keywords "kiln friday"
Exit code: 0, or 2 on no input.
"""
import argparse
import re
import sys

CLICKBAIT = ("you won't believe", "you wont believe", "wait for it",
             "mind blown", "shocking", "secret they", "huge announcement",
             "big things coming", "don't miss out", "dont miss out")
WARMUP = ("hey guys", "hello everyone", "welcome back", "hi everyone",
          "so today", "in this video")
CONCRETE = (r"\b(snap|story|spotlight|lens|streak|market|kiln|studio|"
            r"shelf|mug|frame|reply|friday|saturday|morning|today)\b")


def family(line):
    low = line.lower()
    if "?" in line:
        return "question"
    if re.search(r"\d", line):
        return "number"
    if any(x in low for x in ("wrong", "failed", "cracked", "broke",
                              "mistake", "sorry")):
        return "confession"
    if any(x in low for x in ("before", "after", "by 9", "wait for",
                              "empty", "full")):
        return "before-after"
    return "real-moment"


def score_line(line, keywords):
    low = line.lower()
    words = re.findall(r"[A-Za-z']+", line)
    score = 50
    reasons = []
    if 3 <= len(words) <= 10:
        score += 20
        reasons.append("readable in a glance")
    elif len(words) > 16:
        score -= 20
        reasons.append("too long for one glance")
    if any(k in low for k in keywords):
        score += 12
        reasons.append("carries a keyword")
    if re.search(CONCRETE, low):
        score += 12
        reasons.append("concrete moment")
    if "?" in line:
        score += 8
        reasons.append("invites a reply")
    if re.search(r"\d", line):
        score += 6
        reasons.append("counted number")
    if any(c in low for c in CLICKBAIT):
        score -= 40
        reasons.append("clickbait the payoff must cash")
    if any(low.startswith(w) for w in WARMUP):
        score -= 25
        reasons.append("warm-up before the moment")
    if re.search(r"\b[A-Z]{4,}\b", line):
        score -= 15
        reasons.append("shouting")
    return max(0, min(100, score)), family(line), reasons


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("openers")
    ap.add_argument("--keywords", default="")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.openers == "-" else \
        open(args.openers, encoding="utf-8").read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        print("No opening lines.", file=sys.stderr)
        return 2
    keywords = [k.lower() for k in re.split(r"[,\s]+", args.keywords) if k]
    ranked = sorted(((score_line(l, keywords), l) for l in lines),
                    key=lambda x: -x[0][0])
    for (score, fam, reasons), line in ranked:
        print("%3d  %-12s %s" % (score, fam, line))
        if reasons:
            print("     " + "; ".join(reasons))
    best = ranked[0]
    print("Weakest opening: %s (%d). Fix: put the real moment first, "
          "few words, no warm-up." % (ranked[-1][1], ranked[-1][0][0]))
    print("Best family here: " + best[0][1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
