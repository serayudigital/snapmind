#!/usr/bin/env python3
"""The seven-dimension score for a Snapchat draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the opening overlay or first
line a friend reads. Optional lines "Surface: story",
"Audience: close friends", "Link: url", "Disclosure: ..." and
"Location: town only, posted after leaving" are read as those
parts; the rest is the body.

Scores estimate quality against written criteria. They do not
predict views, replies, or growth.

Usage:
    python3 tools/content_scorer.py draft.txt --type story --keywords "kiln,friday"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["snap", "story", "spotlight", "lens", "profile", "chat",
         "ad", "generic"]

FIXES = {
    "first_frame": "Open on the moment itself, readable without sound in about a second.",
    "real_moment": "Show something actually happening, not an announcement of it.",
    "brevity": "Cut every frame or line that only fills time.",
    "no_warmup": "Remove the greeting, logo intro or throat-clearing before the moment.",
    "vertical_frame": "Put the subject in the safe middle of a vertical frame.",
    "readable_overlay": "Few overlay words, high contrast, clear of top and bottom interface zones.",
    "light_and_face": "Light the face or subject so it reads at small size.",
    "lens_fit": "Let the lens serve the moment instead of hiding it.",
    "sequence": "Order frames so each adds one new thing a friend can follow.",
    "payoff": "Make the ending pay what the opening promised.",
    "tap_rhythm": "Cut frames that repeat; each frame earns the next tap.",
    "ending": "Close cleanly or invite one easy reply in the last frame.",
    "friend_tone": "Write like one friend, not an announcement to a crowd.",
    "reply_invite": "Invite one reply a friend can give in seconds.",
    "streak_honesty": "Treat streaks as habit, never farm or guilt them.",
    "audience_fit": "Match the piece to friends, close friends or public, and say which.",
    "location_privacy": "Remove exact or live location of any person, background included; delay place posts.",
    "young_audience": "Remove anything inviting a minor to meet, pay, share location or keep secrets.",
    "scam_defence": "Refuse password and code requests and warn followers by name.",
    "consent_people": "Get and record consent from every face on camera.",
    "voice": "Sound like the people in voice.md, not an announcement.",
    "recognizability": "Add the detail only this account would include.",
    "consistency": "Make profile, Story and Spotlight tell one story.",
    "restraint": "Value first; help even when nothing is being sold.",
    "offer_clarity": "Say what is offered, for whom, at what honest price or effort.",
    "free_line": "Keep the free rhythm whole; offers must be additional.",
    "path": "One clear next step, no detours or dark patterns.",
    "support": "Name support and refund paths staffed by a reachable person.",
}

CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "mind blown", "shocking", "secret they",
             "what happened next", "wait for it", "huge announcement",
             "big things coming", "don't miss out", "dont miss out",
             "grab yours now")
SCAM = ("send me the code", "send the code", "verification code",
        "login code", "send your password", "verify your account here",
        "you have won", "claim your prize", "double your money",
        "double your crypto", "gift card payment", "seed phrase",
        "free followers", "free streaks")
BAIT = ("follow for follow", "f4f", "streak for streak", "sfs",
        "send to 10", "share to 5", "tag 5 friends",
        "comment to enter", "keep the streak or else",
        "don't break our streak", "dont break our streak")
LOCATION_RISK = ("my exact location", "live location", "i am at home",
                 "come to my house", "my school is", "meet me at",
                 "share your location", "turn on your location",
                 "snap map me", "find me on the map")
YOUNG_RISK = ("don't tell your parents", "dont tell your parents",
              "keep this secret", "meet me alone", "send pics",
              "send pictures of yourself", "how old are you really")
ACTION_WORDS = ("reply", "tap", "choose", "pick", "vote", "answer",
                "check", "open", "send", "write", "join", "save",
                "swipe", "tell me")
DATE_WORDS = ("monday", "tuesday", "wednesday", "thursday", "friday",
              "saturday", "sunday", "tomorrow", "tonight", "today")
CONCRETE = (r"\b(snap|story|spotlight|lens|filter|streak|chat|"
            r"profile|market|kiln|studio|shelf|frame|reply|"
            r"friday|saturday|morning)\b")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "partner post", "paid partnership")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "partner offer", "promo code", "gifted by")
AUDIENCE_WORDS = ("close friends", "friends", "public", "followers",
                  "strangers", "subscribers")
CONSENT_WORDS = ("consent", "agreed", "permission", "said yes",
                 "guardian")
SAFETY_WORDS = ("ghost mode", "never ask", "stay safe",
                "posted after leaving", "town only")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_brand(brand_dir):
    out = {"never": [], "prohibited": []}

    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]

    grab("voice.md", "Words I would never say out loud", "never")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out


def parse_draft(text):
    lines = [l.rstrip() for l in text.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    meta = {"surface": "", "audience": "", "link": "",
            "disclosure": "", "location": ""}
    body_lines = []
    for line in lines[1:]:
        low = line.lower()
        matched = False
        for key in meta:
            if low.startswith(key + ":"):
                meta[key] = line.split(":", 1)[1].strip()
                matched = True
                break
        if not matched:
            body_lines.append(line)
    return title, "\n".join(body_lines).strip(), meta


def signals(text, title, body, meta, keywords):
    low = text.lower()
    title_low = title.lower()
    words = re.findall(r"[A-Za-z']+", text)
    title_words = re.findall(r"[A-Za-z']+", title)
    sentences = [s for s in re.split(r"[.!?]+", body) if s.strip()]
    warning = "never ask" in low
    return {
        "low": low, "words": len(words),
        "chars": len(text.strip()),
        "title_chars": len(title),
        "title_words": len(title_words),
        "avg_sent": (len(re.findall(r"[A-Za-z']+", body)) /
                     len(sentences)) if sentences else 99,
        "has_number": bool(re.search(r"\d", text)),
        "keyword_title": sum(1 for k in keywords if k and k in title_low),
        "keyword_body": sum(1 for k in keywords if k and k in low),
        "clickbait": any(c in low for c in CLICKBAIT),
        "scam": any(s in low and not (warning and s in
                    ("verification code", "login code",
                     "send the code", "send me the code"))
                    for s in SCAM),
        "bait": any(b in low for b in BAIT),
        "location_risk": any(x in low for x in LOCATION_RISK),
        "young_risk": any(x in low for x in YOUNG_RISK),
        "action": sum(1 for a in ACTION_WORDS if a in low),
        "date": any(d in low for d in DATE_WORDS) or
                bool(re.search(r"\d{1,2}(:\d{2})?\s?(am|pm)\b", low)),
        "surface_named": bool(meta["surface"]),
        "audience_named": bool(meta["audience"]) or
                          any(a in low for a in AUDIENCE_WORDS),
        "location_stated": bool(meta["location"]) or
                           any(x in low for x in SAFETY_WORDS),
        "consent_named": any(c in low for c in CONSENT_WORDS),
        "question": "?" in text,
        "concrete": len(re.findall(CONCRETE, low)),
        "url": bool(meta["link"]) or
               bool(re.search(r"https?://|www\.", low)),
        "disclosed": bool(meta["disclosure"]) or
                     any(d in low for d in DISCLOSURE),
        "sponsored_hint": any(h in low for h in SPONSORED_HINT),
        "shouting": bool(re.search(r"\b[A-Z]{4,}\b", title)),
        "firsthand": bool(re.search(r"\b(i|my|we|our)\b", low)),
        "free_words": "free" in low,
        "price": bool(re.search(r"(\$|£|€|rp\.?)\s?\d", low)),
        "hashtags": len(re.findall(r"#\w+", text)),
        "frames": len(re.findall(r"\bframe\s*\d", low)),
        "wall": any(len(p) > 500 for p in text.split("\n\n")),
        "warmup": bool(re.search(
            r"^(hey guys|hello everyone|welcome back|hi everyone)\b",
            title_low)),
    }


def component_score(name, sig, dtype):
    s = sig
    if name == "first_frame":
        v = 90 if s["title_words"] <= 10 else \
            70 if s["title_words"] <= 16 else 45
        if s["keyword_title"]:
            v = min(100, v + 10)
        if s["clickbait"] or s["shouting"]:
            v -= 35
    elif name == "real_moment":
        v = 45 + min(35, s["concrete"] * 7) + (20 if s["firsthand"] else 0)
    elif name == "brevity":
        v = 90 if s["words"] <= 90 else 70 if s["words"] <= 160 else 45
        if s["wall"]:
            v -= 25
    elif name == "no_warmup":
        v = 35 if s["warmup"] else 90
    elif name == "vertical_frame":
        v = 55 + (25 if s["surface_named"] else 0) + \
            (20 if "vertical" in s["low"] or "frame" in s["low"] else 0)
    elif name == "readable_overlay":
        v = 90 if s["title_chars"] <= 60 else \
            65 if s["title_chars"] <= 100 else 40
        if s["hashtags"] > 3:
            v -= 20
    elif name == "light_and_face":
        v = 55 + (45 if any(x in s["low"] for x in
                            ("window light", "face", "hands", "close-up",
                             "close up")) else 0)
    elif name == "lens_fit":
        v = 80 if dtype != "lens" else \
            45 + (30 if "lens" in s["low"] else 0) + \
            (25 if s["concrete"] else 0)
    elif name == "sequence":
        v = 45 + min(40, s["frames"] * 14) + (15 if s["date"] else 0)
        if dtype in ("snap", "chat", "profile"):
            v = max(v, 70)
    elif name == "payoff":
        v = 50 + (25 if s["has_number"] else 0) + \
            (25 if any(x in s["low"] for x in
                       ("done", "result", "survived", "finished",
                        "after")) else 0)
    elif name == "tap_rhythm":
        v = 85 if not s["wall"] and s["avg_sent"] <= 16 else 50
    elif name == "ending":
        v = 50 + (30 if s["question"] else 0) + \
            (20 if s["action"] else 0)
    elif name == "friend_tone":
        v = 55 + (25 if s["firsthand"] else 0) + \
            (20 if s["avg_sent"] <= 14 else 0)
        if s["shouting"]:
            v -= 25
    elif name == "reply_invite":
        v = 45 + (30 if s["question"] else 0) + \
            min(25, s["action"] * 9)
    elif name == "streak_honesty":
        v = 25 if s["bait"] else 85
    elif name == "audience_fit":
        v = 45 + (35 if s["audience_named"] else 0) + \
            min(20, s["concrete"] * 4)
    elif name == "location_privacy":
        v = 15 if s["location_risk"] else \
            95 if s["location_stated"] else 60
    elif name == "young_audience":
        v = 10 if s["young_risk"] else 90
    elif name == "scam_defence":
        v = 15 if s["scam"] else \
            95 if "never ask" in s["low"] else 65
    elif name == "consent_people":
        v = 95 if s["consent_named"] else 55
    elif name == "voice":
        v = 60 + (25 if s["firsthand"] else 0) + \
            (15 if s["avg_sent"] <= 14 else 0)
    elif name == "recognizability":
        v = 45 + min(40, s["concrete"] * 8) + \
            (15 if s["keyword_body"] else 0)
    elif name == "consistency":
        v = 55 + (25 if s["surface_named"] else 0) + \
            (20 if s["audience_named"] else 0)
    elif name == "restraint":
        v = 85 if not s["sponsored_hint"] or s["disclosed"] else 45
    elif name == "offer_clarity":
        v = 45 + (30 if s["price"] or s["free_words"] else 0) + \
            (25 if s["concrete"] else 0)
    elif name == "free_line":
        v = 90 if s["free_words"] else 60
    elif name == "path":
        v = 45 + min(35, s["action"] * 12) + (20 if s["url"] else 0)
    elif name == "support":
        v = 90 if any(x in s["low"] for x in
                      ("refund", "support", "reply mornings",
                       "message us", "help")) else 55
    else:
        v = 60
    return max(0, min(100, round(v)))


def fail_overrides(text, sig, dtype, brand):
    fails = []
    low = sig["low"]
    if "{{" in text and "}}" in text:
        fails.append("unfilled placeholder")
    for phrase in brand["prohibited"]:
        if phrase and phrase in low:
            fails.append("prohibited claim: " + phrase)
    if sig["scam"]:
        fails.append("scam pattern")
    if sig["location_risk"]:
        fails.append("exact or live location disclosure")
    if sig["young_risk"]:
        fails.append("young-audience unsafe invitation")
    if sig["bait"]:
        fails.append("streak or follow bait")
    if sig["clickbait"]:
        fails.append("clickbait opening")
    if (sig["sponsored_hint"] or dtype == "ad") and not sig["disclosed"]:
        fails.append("sponsored content without disclosure")
    return fails


def score(text, dtype, keywords, dims, brand):
    title, body, meta = parse_draft(text)
    sig = signals(text, title, body, meta, keywords)
    dimensions = []
    total = 0.0
    weakest = None
    for dim in dims["dimensions"]:
        comps = []
        dim_score = 0.0
        for comp in dim["components"]:
            value = component_score(comp["id"], sig, dtype)
            comps.append({"id": comp["id"], "weight": comp["weight"],
                          "score": value})
            dim_score += value * comp["weight"] / 100.0
            if weakest is None or value < weakest["score"]:
                weakest = {"dimension": dim["name"], "id": comp["id"],
                           "score": value,
                           "fix": FIXES.get(comp["id"], "Improve this component.")}
        dimensions.append({"id": dim["id"], "name": dim["name"],
                           "weight": dim["weight"],
                           "score": round(dim_score, 1),
                           "components": comps})
        total += dim_score * dim["weight"] / 100.0
    fails = fail_overrides(text, sig, dtype, brand)
    never_hits = [w for w in brand["never"] if w and w in sig["low"]]
    verdict = "FAIL" if fails else \
        "STRONG" if total >= 80 else \
        "SOLID" if total >= 65 else \
        "WEAK" if total >= 50 else "REWRITE"
    return {"type": dtype, "total": round(total, 1), "verdict": verdict,
            "dimensions": dimensions, "weakest": weakest,
            "fail_overrides": fails, "never_word_hits": never_hits}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("draft")
    ap.add_argument("--type", default="generic", choices=TYPES)
    ap.add_argument("--keywords", default="")
    ap.add_argument("--dimensions", default=DEFAULT_DIMS)
    ap.add_argument("--brand-dir", default=DEFAULT_BRAND)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = read_input(args.draft)
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    with open(args.dimensions, encoding="utf-8") as f:
        dims = json.load(f)
    brand = parse_brand(args.brand_dir)
    keywords = [k.strip().lower() for k in
                re.split(r"[,\s]+", args.keywords) if k.strip()]
    result = score(text, args.type, keywords, dims, brand)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("SnapMind score: %.1f %s (type: %s)" %
              (result["total"], result["verdict"], result["type"]))
        for dim in result["dimensions"]:
            print("  %-12s %5.1f  (weight %d)" %
                  (dim["name"], dim["score"], dim["weight"]))
            for comp in dim["components"]:
                print("    %-20s %3d" % (comp["id"], comp["score"]))
        w = result["weakest"]
        print("Weakest component: %s / %s (%d)" %
              (w["dimension"], w["id"], w["score"]))
        print("Fix: " + w["fix"])
        if result["never_word_hits"]:
            print("Never-word hits: " + ", ".join(result["never_word_hits"]))
        for fail in result["fail_overrides"]:
            print("FAIL override: " + fail)
    return 1 if result["fail_overrides"] else 0


if __name__ == "__main__":
    sys.exit(main())
