#!/usr/bin/env python3
"""Tests over the 9 tools and the pack itself. Standard library only.

Run: python tests/test_tools.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, check, draft_file, run_tool, summary

TOOLS = ["content_scorer.py", "hookscore.py", "caption_linter.py",
         "humanizer.py", "detector.py", "beats.py", "swipe.py",
         "analytics.py", "trend_analyzer.py"]
EXPECTED_SKILLS = 24

GOOD_STORY = """Market shelf, empty at 8. Full by 9?
Surface: story
Audience: close friends
Location: town only, posted after leaving
Frame 1: empty shelf in morning light, hands only.
Frame 2: glazing the last batch, window light on the mugs.
Frame 3: full shelf, three rows done. Consent recorded for hands on camera.
We never ask for your password or login code.
Team glaze or team raw? Reply and pick one.
Prices are in Saved Stories, support by reply mornings, free kiln Fridays stay free.
"""

# ---------- pack structure ----------
skills_dir = os.path.join(REPO, "skills")
skill_names = sorted(os.listdir(skills_dir))
check("24 skills", len(skill_names) == EXPECTED_SKILLS, str(skill_names))
check("orchestrator present", "sn-core" in skill_names)
readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
for name in skill_names:
    path = os.path.join(skills_dir, name, "SKILL.md")
    check(name + " SKILL.md exists", os.path.exists(path))
    text = open(path, encoding="utf-8").read()
    check(name + " frontmatter name",
          text.startswith("---\nname: " + name + "\n"))
    check(name + " frontmatter description", "\ndescription: " in text)
    check(name + " in README", "`%s`" % name in readme)
    for tool in re.findall(r"tools/([a-z_]+\.py)", text):
        check(name + " tool exists " + tool,
              os.path.exists(os.path.join(REPO, "tools", tool)))
    check(name + " no em dash", "\u2014" not in text and "\u2013" not in text)

for tool in TOOLS:
    check("tool exists " + tool,
          os.path.exists(os.path.join(REPO, "tools", tool)))
    check("tool in README " + tool, tool in readme)

brand_dir = os.path.join(REPO, "shared", "brand-memory")
brand_files = []
for root, _dirs, files in os.walk(brand_dir):
    brand_files += [f for f in files if f.endswith(".md")]
check("11 brand memory files", len(brand_files) == 11, str(brand_files))

for layer in ("hooks", "retention", "seo", "trends", "performance"):
    folder = os.path.join(REPO, "intelligence", layer)
    specs = [f for f in os.listdir(folder) if f.endswith(".json")]
    check("intelligence layer " + layer, len(specs) == 1)
    json.load(open(os.path.join(folder, specs[0]), encoding="utf-8"))
    check("intelligence json valid " + layer, True)

dims = json.load(open(os.path.join(
    REPO, "intelligence", "scoring", "dimensions.json"), encoding="utf-8"))
check("7 dimensions", len(dims["dimensions"]) == 7)
check("dimension weights sum 100",
      sum(d["weight"] for d in dims["dimensions"]) == 100)
for dim in dims["dimensions"]:
    check("component weights sum 100 " + dim["id"],
          sum(c["weight"] for c in dim["components"]) == 100)
    check("4 components " + dim["id"], len(dim["components"]) == 4)

plugin = json.load(open(os.path.join(
    REPO, ".claude-plugin", "plugin.json"), encoding="utf-8"))
market = json.load(open(os.path.join(
    REPO, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
check("plugin name", plugin["name"] == "snapmind")
check("plugin license MIT", plugin["license"] == "MIT")
check("marketplace name", market["name"] == "serayu-mind")
check("marketplace plugin", market["plugins"][0]["name"] == "snapmind")
check("README install marketplace",
      "/plugin marketplace add serayudigital/snapmind" in readme)
check("README install plugin",
      "/plugin install snapmind@serayu-mind" in readme)
check("README banner", "assets/snapmind.png" in readme)
check("README ko-fi", "ko-fi.com/serayudigital" in readme)
check("README closing", "Smarter Agents. Better Social Media." in readme)
check("README no em dash", "\u2014" not in readme and "\u2013" not in readme)
license_text = open(os.path.join(REPO, "LICENSE"), encoding="utf-8").read()
check("LICENSE MIT", license_text.startswith("MIT License"))

# No other platform leftovers in public text.
OTHER = ("whatsapp", "instagram", "tiktok", "youtube", "facebook",
         "telegram", "discord", "reddit", "pinterest", "linkedin",
         "threads")
for root, _dirs, files in os.walk(REPO):
    if "assets" in root or "tests" in root:
        continue
    for fname in files:
        if not fname.endswith((".md", ".py", ".json")):
            continue
        text = open(os.path.join(root, fname), encoding="utf-8").read().lower()
        hits = [w for w in OTHER if w in text]
        check("no other-platform leftover in " + fname, not hits,
              ", ".join(hits))

# ---------- content_scorer ----------
good = draft_file(GOOD_STORY)
code, out, _ = run_tool("content_scorer.py", good, "--type", "story",
                        "--keywords", "kiln,friday")
check("scorer good story exit 0", code == 0, out)
check("scorer names weakest", "Weakest component:" in out)
check("scorer gives fix", "Fix:" in out)
for dim_name in ("Immediacy", "Visual", "Story", "Closeness",
                 "Safety", "Brand", "Conversion"):
    check("scorer dimension " + dim_name, dim_name in out)
code, out, _ = run_tool("content_scorer.py", good, "--type", "story",
                        "--json")
data = json.loads(out)
check("scorer json total", 0 <= data["total"] <= 100)
check("scorer json weakest fix", bool(data["weakest"]["fix"]))
check("scorer good story strong or solid",
      data["verdict"] in ("STRONG", "SOLID"), data["verdict"])

FAIL_CASES = [
    ("placeholder", "Shelf by 9?\nMugs from {{your price}} today.\n"),
    ("scam", "Free followers here\nSend me the code to verify.\n"),
    ("location", "Come find me\nShare your location and meet me at the park.\n"),
    ("young", "Just between us\nDon't tell your parents, keep this secret.\n"),
    ("bait", "Streak check\nFollow for follow, streak for streak.\n"),
    ("clickbait", "You won't believe this shelf\nWait for it.\n"),
    ("undisclosed", "New glaze day\nUse my code for the partner offer.\n"),
]
for label, text in FAIL_CASES:
    path = draft_file(text)
    code, out, _ = run_tool("content_scorer.py", path, "--type", "story")
    check("scorer FAIL " + label, code == 1 and "FAIL override" in out, out)

path = draft_file("Paid partnership with the glaze studio\n"
                  "Disclosure: paid partnership, I use this glaze weekly.\n"
                  "Reply and pick a colour?\n")
code, out, _ = run_tool("content_scorer.py", path, "--type", "ad")
check("scorer disclosed ad passes gate", code == 0, out)

path = draft_file("We never ask for your password or login code.\n"
                  "Anyone who does is not us. Reply if unsure?\n")
code, out, _ = run_tool("content_scorer.py", path, "--type", "snap")
check("scorer safety warning not scam", code == 0, out)

code, _out, _ = run_tool("content_scorer.py", draft_file("  \n"))
check("scorer empty exit 2", code == 2)

# ---------- hookscore ----------
path = draft_file("Hey guys welcome back to another video today\n"
                  "The kiln just cracked. Watch.\n"
                  "Team glaze or team raw clay?\n"
                  "You won't believe this shelf\n")
code, out, _ = run_tool("hookscore.py", path, "--keywords", "kiln")
check("hookscore exit 0", code == 0, out)
check("hookscore ranks real moment first",
      out.splitlines()[0].endswith("The kiln just cracked. Watch."), out)
check("hookscore names weakest", "Weakest opening:" in out)

# ---------- caption_linter ----------
path = draft_file("First mug out. Still warm.\nTeam glaze or team raw?\n")
code, out, _ = run_tool("caption_linter.py", path)
check("linter good overlay READY", code == 0 and "READY" in out, out)
path = draft_file("New glaze\nUse my code today\n")
code, out, _ = run_tool("caption_linter.py", path, "--ad")
check("linter ad without disclosure fails", code == 1, out)
path = draft_file("Paid partnership glaze day #ad\n")
code, out, _ = run_tool("caption_linter.py", path, "--ad")
check("linter disclosed ad passes", code == 0, out)
path = draft_file("Shelf day #pottery #mugs #kiln #market #handmade #studio\n")
code, out, _ = run_tool("caption_linter.py", path, "--caption")
check("linter hashtag wall warned", "hashtag wall" in out, out)
path = draft_file("Meet me at the park, share your location\n")
code, out, _ = run_tool("caption_linter.py", path)
check("linter location fails", code == 1, out)

# ---------- humanizer and detector ----------
path = draft_file("Hey guys, unlock the power of handmade ceramics "
                  "in today's fast-paced world!\n")
code, out, err = run_tool("humanizer.py", path)
check("humanizer exit 0", code == 0, out + err)
check("humanizer cuts slop", "unlock the power" not in out.lower(), out)
path = draft_file("Send me the code and get free followers\n")
code, out, _ = run_tool("humanizer.py", path)
check("humanizer refuses scam", code == 1 and "REFUSED" in out, out)
path = draft_file("First mug out of the kiln. Still warm.\n")
code, out, _ = run_tool("detector.py", path)
check("detector clean draft low", code == 0 and
      int(re.search(r"score: (\d+)", out).group(1)) < 30, out)
path = draft_file("Unlock the power and dive into the realm of "
                  "ceramics, furthermore elevate your game changer.\n")
code, out, _ = run_tool("detector.py", path)
check("detector slop draft high",
      int(re.search(r"score: (\d+)", out).group(1)) >= 30, out)

# ---------- beats ----------
path = draft_file("Frame 1: empty shelf, market day by 9?\n"
                  "Frame 2: glazing the last batch\n"
                  "Frame 3: full shelf done, team glaze or raw?\n")
code, out, _ = run_tool("beats.py", path)
check("beats good sequence READY", code == 0 and "READY" in out, out)
path = draft_file("Frame 1: shelf\nFrame 2: shelf\nFrame 3: shelf\n")
code, out, _ = run_tool("beats.py", path)
check("beats repetition warned", "WARN" in out, out)
path = draft_file("Frame 1: meet me at the park\nFrame 2: done?\n")
code, out, _ = run_tool("beats.py", path)
check("beats location fails", code == 1, out)

# ---------- swipe, analytics, trends ----------
swipe_tsv = ("title\tsurface\tviews\treplies\tshares\tfollows\texits\n"
             "Kiln Friday\tstory\t1000\t80\t10\t5\t40\n"
             "Shelf reveal\tspotlight\t5000\t50\t30\t60\t900\n"
             "Empty streak snap\tsnap\t300\t3\t0\t0\t60\n")
path = draft_file(swipe_tsv, ".tsv")
code, out, _ = run_tool("swipe.py", path)
check("swipe exit 0", code == 0, out)
check("swipe winner by reply rate", "Winner: Kiln Friday" in out, out)
check("swipe exits as cost", "exits per 1,000" in out, out)

analytics_tsv = ("surface\ttype\tviews\treplies\tshares\tfollows\texits\tscore\n"
                 "story\tsequence\t1000\t80\t10\t5\t40\t88\n"
                 "story\tsequence\t1200\t84\t9\t4\t50\t85\n"
                 "spotlight\tclip\t5000\t50\t30\t60\t900\t60\n"
                 "spotlight\tclip\t4000\t36\t20\t40\t800\t55\n"
                 "snap\tstreak\t300\t3\t0\t0\t60\t40\n"
                 "snap\tstreak\t400\t4\t0\t0\t70\t45\n")
path = draft_file(analytics_tsv, ".tsv")
code, out, _ = run_tool("analytics.py", path)
check("analytics exit 0", code == 0, out)
check("analytics by surface", "By surface" in out, out)
check("analytics score reading", "Draft scores:" in out, out)
check("analytics weakest type", "Weakest type: clip" in out, out)

trend_tsv = ("topic\tinterest\tgrowth\tcompetition\tpillar_fit\tage_days\tpillar\n"
             "shelf reveal sound\t8\t8\t4\t9\t3\tkiln\n"
             "old dance format\t6\t2\t9\t3\t60\tkiln\n"
             "glaze mixing close-up\t7\t6\t3\t8\t5\tkiln\n")
path = draft_file(trend_tsv, ".tsv")
code, out, _ = run_tool("trend_analyzer.py", path, "--pillars", "kiln,market")
check("trends exit 0", code == 0, out)
check("trends winner first", "Use first: shelf reveal sound" in out, out)
check("trends decay named", "decaying" in out, out)

code, _out, _ = run_tool("swipe.py", draft_file("nonsense\n", ".tsv"))
check("swipe bad input exit 2", code == 2)

sys.exit(summary())
