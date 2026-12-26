#!/usr/bin/env python3
"""The AI-fingerprint pass for Snapchat text.

Removes slop phrases from shared/knowledge/slop.json, shortens
announcement grammar, and keeps prices, disclosure and safety
lines intact. Refuses to polish scam, bait or location-unsafe
drafts: those go back failed, not nicer.

Usage: python3 tools/humanizer.py draft.txt
Exit code: 1 when the draft is refused, 0 otherwise, 2 on no input.
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")
REFUSE = ("send me the code", "send your password", "login code",
          "free followers", "follow for follow", "my exact location",
          "live location", "don't tell your parents",
          "dont tell your parents", "meet me alone")
REPLACEMENTS = [
    (r"\bin order to\b", "to"),
    (r"\bdue to the fact that\b", "because"),
    (r"\ba lot of\b", "many"),
    (r"\bjust wanted to say\b", ""),
    (r"\bhey guys,?\s*", ""),
    (r"\bhello everyone,?\s*", ""),
]


def humanize(text, slop):
    low = text.lower()
    refused = [r for r in REFUSE
               if r in low and not ("never ask" in low and
                                    r in ("login code",
                                          "send me the code"))]
    if refused:
        return None, refused, []
    out = text
    cut = []
    for phrase in slop:
        pattern = re.compile(re.escape(phrase), re.IGNORECASE)
        if pattern.search(out):
            cut.append(phrase)
            out = pattern.sub("", out)
    for pattern, repl in REPLACEMENTS:
        out = re.sub(pattern, repl, out, flags=re.IGNORECASE)
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r"\s+([,.!?])", r"\1", out)
    out = "\n".join(l.strip() for l in out.splitlines())
    out = re.sub(r"\n{3,}", "\n\n", out).strip()
    if out:
        out = out[0].upper() + out[1:]
    return out, [], cut


def main(argv=None):
    if len(argv if argv is not None else sys.argv[1:]) != 1:
        print(__doc__)
        return 2
    path = (argv or sys.argv[1:])[0]
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    slop = json.load(open(SLOP, encoding="utf-8"))["phrases"]
    out, refused, cut = humanize(text, slop)
    if refused:
        print("REFUSED: this draft trips a safety line (%s). "
              "It goes back failed, not polished."
              % ", ".join(refused))
        return 1
    print(out)
    if cut:
        print("\nSlop cut: " + ", ".join(cut), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
