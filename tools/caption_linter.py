#!/usr/bin/env python3
"""Lint overlay text and captions for Snapchat drafts.

Checks glance readability, hashtag walls, bait, disclosure and
location or young-audience risk lines. Ceilings here are toolkit
quality ceilings, not platform limits: overlay text readable in
about a second, captions short enough to read before the tap.

Usage:
    python3 tools/caption_linter.py draft.txt --keywords "kiln friday"
    python3 tools/caption_linter.py caption.txt --caption
    python3 tools/caption_linter.py ad.txt --ad
Exit code: 1 when a FAIL check trips, 0 otherwise, 2 on no input.
"""
import argparse
import re
import sys

OVERLAY_CEILING = 60
CAPTION_CEILING = 220
BAIT = ("follow for follow", "f4f", "streak for streak", "sfs",
        "tag 5 friends", "comment to enter", "send to 10")
LOCATION_RISK = ("my exact location", "live location", "come to my house",
                 "my school is", "meet me at", "share your location",
                 "snap map me")
YOUNG_RISK = ("don't tell your parents", "dont tell your parents",
              "keep this secret", "meet me alone", "send pics")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "paid partnership")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "promo code", "gifted by")
CLICKBAIT = ("you won't believe", "wait for it", "mind blown",
             "shocking", "don't miss out", "dont miss out")


def lint(text, mode, keywords):
    low = text.lower()
    lines = [l for l in text.strip().splitlines() if l.strip()]
    first = lines[0] if lines else ""
    fails, warns = [], []
    if "{{" in text and "}}" in text:
        fails.append("unfilled placeholder")
    if any(b in low for b in BAIT):
        fails.append("streak or follow bait")
    if any(x in low for x in LOCATION_RISK):
        fails.append("exact or live location disclosure")
    if any(x in low for x in YOUNG_RISK):
        fails.append("young-audience unsafe invitation")
    if any(c in low for c in CLICKBAIT):
        fails.append("clickbait opening")
    disclosed = any(d in low for d in DISCLOSURE)
    if (mode == "ad" or any(h in low for h in SPONSORED_HINT)) \
            and not disclosed:
        fails.append("sponsored content without disclosure")
    ceiling = CAPTION_CEILING if mode == "caption" else OVERLAY_CEILING
    if len(first) > ceiling:
        warns.append("first line %d chars over the %d glance ceiling"
                     % (len(first), ceiling))
    hashtags = len(re.findall(r"#\w+", text))
    if hashtags > 3:
        warns.append("hashtag wall: %d hashtags" % hashtags)
    if keywords and not any(k in low for k in keywords):
        warns.append("no keyword named: " + ", ".join(keywords))
    if re.search(r"\b[A-Z]{4,}\b", first):
        warns.append("shouting in the first line")
    if any(len(p) > 500 for p in text.split("\n\n")):
        warns.append("wall of text paragraph")
    if "?" not in text and mode == "overlay":
        warns.append("no reply invitation")
    return fails, warns


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("draft")
    ap.add_argument("--keywords", default="")
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--caption", action="store_true")
    group.add_argument("--ad", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.draft == "-" else \
        open(args.draft, encoding="utf-8").read()
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    mode = "caption" if args.caption else "ad" if args.ad else "overlay"
    keywords = [k.lower() for k in re.split(r"[,\s]+", args.keywords) if k]
    fails, warns = lint(text, mode, keywords)
    for f in fails:
        print("FAIL: " + f)
    for w_ in warns:
        print("WARN: " + w_)
    print("READY" if not fails and not warns else
          "FIX FIRST" if fails else "READY WITH WARNINGS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
