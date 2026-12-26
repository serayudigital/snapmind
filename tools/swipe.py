#!/usr/bin/env python3
"""Rank collected Snaps, Stories and Spotlight clips you counted.

Input TSV with header: title, surface, views, replies, shares,
follows, exits. Ranks by replies per 1,000 views, with exits
shown as the cost beside every winner and small samples named
small. Your rows compared to each other; no benchmark inside.

Usage: python3 tools/swipe.py captured.tsv
Exit code: 0, or 2 on bad input.
"""
import csv
import statistics
import sys

SMALL = 200


def load(path):
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    rows = list(csv.DictReader(text.splitlines(), delimiter="\t"))
    out = []
    for r in rows:
        try:
            views = float(r["views"])
            if views <= 0:
                continue
            out.append({
                "title": r.get("title", "?"),
                "surface": r.get("surface", "?"),
                "views": views,
                "replies": float(r.get("replies") or 0),
                "shares": float(r.get("shares") or 0),
                "follows": float(r.get("follows") or 0),
                "exits": float(r.get("exits") or 0),
            })
        except (KeyError, TypeError, ValueError):
            continue
    return out


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = load(args[0])
    if not rows:
        print("No usable rows. Header: title, surface, views, "
              "replies, shares, follows, exits (tab separated).",
              file=sys.stderr)
        return 2
    for r in rows:
        r["reply_rate"] = r["replies"] / r["views"] * 1000
        r["exit_rate"] = r["exits"] / r["views"] * 1000
    by_surface = {}
    for r in rows:
        by_surface.setdefault(r["surface"], []).append(r["reply_rate"])
    medians = {k: statistics.median(v) for k, v in by_surface.items()}
    rows.sort(key=lambda r: -r["reply_rate"])
    for r in rows:
        small = " [small sample]" if r["views"] < SMALL else ""
        print("%6.1f replies/1k  %5.1f exits/1k  %-10s %s%s "
              "(surface median %.1f)" %
              (r["reply_rate"], r["exit_rate"], r["surface"],
               r["title"], small, medians[r["surface"]]))
    best, worst = rows[0], rows[-1]
    print("Winner: %s, with %.1f exits per 1,000 views as its cost."
          % (best["title"], best["exit_rate"]))
    print("Weakest: %s. Fix: borrow the winner's opening shape, "
          "not its topic." % worst["title"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
