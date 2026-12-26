#!/usr/bin/env python3
"""Rank topics, sounds and formats you observed by hand.

Input TSV with header: topic, interest, growth, competition,
pillar_fit. Values are your own 0-10 judgements from observation,
not scraped data. Decay is judged by you: a trend seen daily for
weeks is scored down when --age-days says it is old.

Usage: python3 tools/trend_analyzer.py trends.tsv --pillars "kiln,market"
Exit code: 0, or 2 on bad input.
"""
import argparse
import csv
import sys


def load(path):
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    rows = []
    for r in csv.DictReader(text.splitlines(), delimiter="\t"):
        try:
            rows.append({
                "topic": r["topic"],
                "interest": float(r["interest"]),
                "growth": float(r["growth"]),
                "competition": float(r["competition"]),
                "pillar_fit": float(r["pillar_fit"]),
                "age_days": float(r.get("age_days") or 0),
                "pillar": (r.get("pillar") or "").strip().lower(),
            })
        except (KeyError, TypeError, ValueError):
            continue
    return rows


def trend_score(r, pillars):
    score = (r["interest"] * 3 + r["growth"] * 3 +
             r["pillar_fit"] * 3 + (10 - r["competition"]))
    if pillars and r["pillar"] and r["pillar"] not in pillars:
        score -= 15
    if r["age_days"] > 21:
        score -= min(25, (r["age_days"] - 21) * 1.5)
    return round(max(0, min(100, score)), 1)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("trends")
    ap.add_argument("--pillars", default="")
    args = ap.parse_args(argv)
    rows = load(args.trends)
    if not rows:
        print("No usable rows. Header: topic, interest, growth, "
              "competition, pillar_fit[, age_days, pillar] "
              "(tab separated).", file=sys.stderr)
        return 2
    pillars = [p.strip().lower() for p in args.pillars.split(",")
               if p.strip()]
    for r in rows:
        r["score"] = trend_score(r, pillars)
    rows.sort(key=lambda r: -r["score"])
    for r in rows:
        decay = " [decaying: %.0f days old]" % r["age_days"] \
            if r["age_days"] > 21 else ""
        print("%5.1f  %s%s" % (r["score"], r["topic"], decay))
    print("Use first: %s, in your own moment, while it is alive."
          % rows[0]["topic"])
    print("Weakest: %s. Fix: skip it cleanly; no trend is owed a post."
          % rows[-1]["topic"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
