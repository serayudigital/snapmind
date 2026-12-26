#!/usr/bin/env python3
"""Read your own Snapchat counts back as decisions.

Input TSV with header: surface, type, views, replies, shares,
follows, exits, and optionally score (the draft score you kept).
Answers which surfaces and types earn replies, which earn exits,
and whether higher draft scores paid off for you. No benchmark
inside; your rows compared to each other.

Usage: python3 tools/analytics.py history.tsv
Exit code: 0, or 2 on bad input.
"""
import csv
import sys
from collections import defaultdict

SMALL = 200


def load(path):
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    rows = []
    for r in csv.DictReader(text.splitlines(), delimiter="\t"):
        try:
            views = float(r["views"])
            if views <= 0:
                continue
            rows.append({
                "surface": r.get("surface", "?"),
                "type": r.get("type", "?"),
                "views": views,
                "replies": float(r.get("replies") or 0),
                "shares": float(r.get("shares") or 0),
                "follows": float(r.get("follows") or 0),
                "exits": float(r.get("exits") or 0),
                "score": float(r["score"]) if r.get("score") else None,
            })
        except (KeyError, TypeError, ValueError):
            continue
    return rows


def aggregate(rows, key):
    groups = defaultdict(lambda: {"views": 0, "replies": 0,
                                  "shares": 0, "follows": 0,
                                  "exits": 0, "n": 0})
    for r in rows:
        g = groups[r[key]]
        for field in ("views", "replies", "shares", "follows", "exits"):
            g[field] += r[field]
        g["n"] += 1
    out = []
    for name, g in groups.items():
        out.append((name, g,
                    g["replies"] / g["views"] * 1000,
                    g["exits"] / g["views"] * 1000))
    return sorted(out, key=lambda x: -x[2])


def report(rows, key, label):
    print("By %s (replies and exits per 1,000 views):" % label)
    for name, g, reply_rate, exit_rate in aggregate(rows, key):
        small = " [small sample]" if g["views"] < SMALL else ""
        print("  %-14s %6.1f replies  %5.1f exits  n=%d%s" %
              (name, reply_rate, exit_rate, g["n"], small))


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = load(args[0])
    if not rows:
        print("No usable rows. Header: surface, type, views, "
              "replies, shares, follows, exits[, score] "
              "(tab separated).", file=sys.stderr)
        return 2
    report(rows, "surface", "surface")
    report(rows, "type", "type")
    scored = [r for r in rows if r["score"] is not None]
    if len(scored) >= 4:
        scored.sort(key=lambda r: r["score"])
        half = len(scored) // 2
        low, high = scored[:half], scored[half:]
        def rate(group):
            return sum(r["replies"] for r in group) / \
                sum(r["views"] for r in group) * 1000
        print("Draft scores: lower half %.1f replies/1k, "
              "upper half %.1f replies/1k, in your counts."
              % (rate(low), rate(high)))
    else:
        print("Draft scores: too few scored rows to read; "
              "keep scores with counts next month.")
    worst = aggregate(rows, "type")[-1]
    print("Weakest type: %s. Fix: change its opening shape or "
          "retire it for a month and recount." % worst[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
