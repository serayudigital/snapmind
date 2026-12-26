<p align="center">
  <img src="assets/snapmind.png" alt="SnapMind - Snapchat intelligence &amp; agent skills" width="100%">
</p>

# SnapMind

**Snapchat intelligence & agent skills.**

A Snapchat toolkit that scores what it produces. Not a generator
that hands you a caption - a set of skills that hand you a draft,
the scores that say where it is weak, and the one thing to fix
next. Built for the camera between friends: Snaps and Stories
that live for a day, Spotlight for strangers, streaks kept
honestly, and location handled like the sensitive thing it is,
especially with a young audience.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold whose account this is,
who is on camera, who follows, what location may ever be shown,
what stays free, what may never be claimed, and what your best
and worst posts looked like.

Every skill reads them. The result is that no skill ever asks
"whose account is this?" twice, and a Snap, a Story and a
Spotlight clip sound like the same people. Consent and the
location policy live in one place, so neither is improvised.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Immediacy,
Visual, Story, Closeness, Safety, Brand, Conversion - each
broken into weighted components. Safety and Closeness are this
platform's disciplines: location and young audiences handled
deliberately, and friendship grammar instead of broadcast
grammar. Exact or live location, a young-audience unsafe
invitation, streak bait, a scam pattern, or undisclosed
sponsored content fails validation outright; it is not averaged
away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what the first frame must carry,
why friends keep replying, how a profile is found, which signals
a team can observe by hand, and how to read counts without
inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your history - surface, type,
views, replies, shares, follows, exits - and answers which
surfaces earn replies, which earn exits, and whether higher
draft scores actually paid off **for you**. `swipe.py` ranks
collected posts by replies per 1,000 views, with exits shown as
the cost beside every winner and small samples named as small.
`trend_analyzer.py` ranks topics, sounds and formats you
observed against interest, growth, competition, pillar fit and
decay.

None has a benchmark in it, because there is no published
benchmark for a healthy account in your niche. They compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including exact or live location, a young-audience unsafe
invitation, streak bait, or undisclosed sponsored content.

---

## Install

```bash
/plugin marketplace add serayudigital/snapmind
/plugin install snapmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/snapmind
```

Then set up your brand memory - ten minutes, and it is the
difference between drafts you post and drafts you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `sn-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `sn-snap` | Plan a single Snap that feels like a moment sent to a friend: real thing first, readable overlay, one reply invited. Use for daily Snaps to friends or a Story opener. |
| `sn-story` | Build a 24-hour Story sequence that earns every tap: opening promise, building frames, payoff and one reply. Use when one Snap cannot hold the small story. |
| `sn-spotlight` | Plan a Spotlight video for strangers: first frame that stops the swipe, vertical craft, plain caption, honest payoff. Use for public discovery, not friend closeness. |
| `sn-lens` | Design a lens or AR filter concept as a creative brief: what it does to the face or room, when friends would send it, brand fit and safety. Use before building in Snapchat's own tools. |
| `sn-caption` | Write overlay text and captions that survive a one-second glance: few words, high contrast, disclosure inside. Use on any Snap, Story frame or Spotlight clip. |
| `sn-repurpose` | Turn one honest moment into Snap, Story and Spotlight versions without faking spontaneity: what changes per surface, what stays true. Use when filming once for several surfaces. |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `sn-plan` | Build a Snapchat plan sized to real hours: surfaces in order, weekly rhythm, pillar mix and a stop list. Use quarterly or when posting feels busy but replies are thin. |
| `sn-research` | Learn what friends and followers want from material you collect yourself: reply language, questions, exits and saves counted by hand. Use before planning pillars or offers. |
| `sn-trend` | Judge a Snapchat trend, sound or lens by pillar fit and decay: use it while it is alive, in your own moment, or skip it cleanly. Use when a trend reaches your friends. |
| `sn-profile` | Audit the Public Profile as the front door strangers land on: photo, bio, Saved Stories, Spotlight grid and privacy settings. Use before a growth push or Creator Marketplace step. |
| `sn-growth` | Grow followers honestly: Spotlight worth tapping through, invitations where your audience already is, reply capacity before reach. Use when the house is ready for guests. |

### Engagement

| Skill | What it does |
| --- | --- |
| `sn-chat` | Design chat and group chat conduct: reply habits, group purpose, boundaries and the move from Story reply to real conversation. Use when chats are busy but trust is thin. |
| `sn-streak` | Handle streaks and friend closeness honestly: what streaks measure, when to keep or release them, and rituals that replace empty Snaps. Use when streaks run the account. |
| `sn-map` | Decide Snap Map and location conduct: Ghost Mode, audience choice, place Stories and the never-share list. Use before any location feature is touched. |
| `sn-ritual` | Design recurring Snapchat rituals friends build habits around: a named weekly moment with a reply shape. Use when contact only happens when you want to sell. |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `sn-human` | The AI-fingerprint pass for Snapchat text: overlay, captions and chat written like the person on camera. Use on any draft that sounds like an announcement. |
| `sn-creator` | Plan Creator Marketplace and brand partnerships honestly: fit, brief, disclosure inside the piece, rates from your own counts. Use before accepting or pitching paid work. |
| `sn-ads` | Plan Snapchat ads as honest invitations: audience, creative in friend grammar, landing promise and a loss budget with a stop rule. Use before spending. |
| `sn-safety` | Protect the account and its people: login security, impersonation, scam patterns, screenshot reality and incident response. Use before a growth push and after any incident. |
| `sn-audit` | Audit the whole Snapchat presence from your own counts and eyes: surfaces, rhythm, safety, dead weight. Use quarterly or when replies thin out. |
| `sn-analytics` | Read your own Snapchat counts back as decisions: views, replies, shares, follows and exits per surface and type. Use monthly with numbers you counted. |
| `sn-experiment` | Design one-variable Snapchat experiments judged on your own baseline: opening frame, overlay words, ritual shape, posting hour. Use when the team argues from taste. |
| `sn-memories` | Curate Memories and Saved Stories as the account's memory: what is kept, titled, consented and retired. Use when the archive is a drawer nobody opens. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type story --keywords "kiln,friday"

# opening lines, ranked for the first frame
python3 tools/hookscore.py openers.txt --keywords "kiln friday"

# the draft checks: overlay, caption, bait, disclosure, location
python3 tools/caption_linter.py draft.txt --keywords "kiln friday"
python3 tools/caption_linter.py caption.txt --caption
python3 tools/caption_linter.py ad.txt --ad

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# Story sequence, Spotlight beats and ritual shape checks
python3 tools/beats.py sequence.txt

# collected posts, ranked per 1,000 views with exits as cost
python3 tools/swipe.py captured.tsv

# your own history, read back
python3 tools/analytics.py history.tsv

# topics and sounds you observed, ranked with decay
python3 tools/trend_analyzer.py trends.tsv --pillars "kiln,market"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, a scam
pattern, exact or live location disclosure, a young-audience
unsafe invitation, streak or follow bait, a clickbait opening,
or sponsored content without disclosure. That makes it usable
as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing location-unsafe drafts and
  streak bait, and they cannot tell you which of two good
  rituals wins. Nothing that reads text can, because that is
  decided by friends and the accounts they trust.
- **It does not fabricate.** No invented follower, view or sales
  counts under your name. Not even as a placeholder that looks
  plausible. If a number is needed and you did not supply it, the
  draft ships with `{{your number}}` in it and a flag.
- **It does not scrape Snapchat.** No scraping, no harvested
  usernames, no access to private chats. The research skills
  work from replies, counts and notes you collect yourself, with
  consent where needed.
- **It does not post or automate.** It produces drafts, plans
  and scores. You post under your own account, through the
  official app.
- **It does not bait.** No follow-for-follow, no streak farming,
  no location games, no invitations that put young followers at
  risk. Growth here means friends who stay and reply.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/snapmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + sn-core as the orchestrator
│   ├── sn-core/                 the orchestrator
│   ├── sn-snap/    sn-story/    sn-spotlight/  sn-lens/
│   ├── sn-caption/ sn-repurpose/ sn-plan/      sn-trend/
│   ├── sn-chat/    sn-streak/   sn-map/        sn-safety/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               openings, profile rubric, slop lexicon
│   ├── templates/               brief, opening bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
