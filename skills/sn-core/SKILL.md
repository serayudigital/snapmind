---
name: sn-core
description: Orchestrator for SnapMind. Routes any Snapchat request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any Snapchat task, or when the user is not sure which skill they need.
---

# sn-core

Snapchat is the camera between friends: Snaps and Stories that
live for a day, Spotlight for strangers, chat that opens from a
reply, and location that must be handled like the sensitive
thing it is. Every surface spends or earns the same closeness,
and the audience skews young. This orchestrator routes the work,
holds the context, and refuses to ship unscored drafts, unsafe
location, or bait.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Whose account is this, and who is on camera?
2. Who follows, including the honest age reality?
3. What do followers reliably get each week?
4. What location may ever be shown, and what never?
5. What must never be claimed, and what stays free forever?

An unfilled file is unset, never guessed at. A draft built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `sn-snap` | Plan a single Snap that feels like a moment sent to a friend: real thing first, readable overlay, one reply invited. |
| `sn-story` | Build a 24-hour Story sequence that earns every tap: opening promise, building frames, payoff and one reply. |
| `sn-spotlight` | Plan a Spotlight video for strangers: first frame that stops the swipe, vertical craft, plain caption, honest payoff. |
| `sn-lens` | Design a lens or AR filter concept as a creative brief: what it does to the face or room, when friends would send it, brand fit and safety. |
| `sn-caption` | Write overlay text and captions that survive a one-second glance: few words, high contrast, disclosure inside. |
| `sn-repurpose` | Turn one honest moment into Snap, Story and Spotlight versions without faking spontaneity: what changes per surface, what stays true. |
| `sn-plan` | Build a Snapchat plan sized to real hours: surfaces in order, weekly rhythm, pillar mix and a stop list. |
| `sn-research` | Learn what friends and followers want from material you collect yourself: reply language, questions, exits and saves counted by hand. |
| `sn-trend` | Judge a Snapchat trend, sound or lens by pillar fit and decay: use it while it is alive, in your own moment, or skip it cleanly. |
| `sn-profile` | Audit the Public Profile as the front door strangers land on: photo, bio, Saved Stories, Spotlight grid and privacy settings. |
| `sn-growth` | Grow followers honestly: Spotlight worth tapping through, invitations where your audience already is, reply capacity before reach. |
| `sn-chat` | Design chat and group chat conduct: reply habits, group purpose, boundaries and the move from Story reply to real conversation. |
| `sn-streak` | Handle streaks and friend closeness honestly: what streaks measure, when to keep or release them, and rituals that replace empty Snaps. |
| `sn-map` | Decide Snap Map and location conduct: Ghost Mode, audience choice, place Stories and the never-share list. |
| `sn-ritual` | Design recurring Snapchat rituals friends build habits around: a named weekly moment with a reply shape. |
| `sn-human` | The AI-fingerprint pass for Snapchat text: overlay, captions and chat written like the person on camera. |
| `sn-creator` | Plan Creator Marketplace and brand partnerships honestly: fit, brief, disclosure inside the piece, rates from your own counts. |
| `sn-ads` | Plan Snapchat ads as honest invitations: audience, creative in friend grammar, landing promise and a loss budget with a stop rule. |
| `sn-safety` | Protect the account and its people: login security, impersonation, scam patterns, screenshot reality and incident response. |
| `sn-audit` | Audit the whole Snapchat presence from your own counts and eyes: surfaces, rhythm, safety, dead weight. |
| `sn-analytics` | Read your own Snapchat counts back as decisions: views, replies, shares, follows and exits per surface and type. |
| `sn-experiment` | Design one-variable Snapchat experiments judged on your own baseline: opening frame, overlay words, ritual shape, posting hour. |
| `sn-memories` | Curate Memories and Saved Stories as the account's memory: what is kept, titled, consented and retired. |

If a request spans skills, sequence them: safety before growth,
profile before ads, audit before plan. Name the sequence and run
it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (share,
   teach, sell, gather, decide), surface named (Snap, Story,
   Spotlight, chat, lens, profile), audience named (friends,
   close friends, public).
2. **Research.** Replies, questions and counts from material the
   team collected by hand. No scraping, no harvested usernames,
   no invented follower counts.
3. **Generation.** The specialist drafts: Snap, sequence, clip,
   lens brief, caption, plan or offer.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for opening lines,
   `tools/caption_linter.py` for overlay, caption and disclosure.
   Components judged by reading are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten opening frame, not advice about openings. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, prohibited claim, scam pattern, exact or live
   location disclosure, young-audience unsafe invitation, streak
   or follow bait, clickbait opening, undisclosed sponsored
   content.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Immediacy, Visual, Story, Closeness, Safety, Brand, Conversion.
Weights and components live in
`intelligence/scoring/dimensions.json` and are editable. Safety
and Closeness are this platform's disciplines: location and
young audiences handled deliberately, and friendship grammar
instead of broadcast grammar. Scores estimate quality against
written criteria. They do not predict views, replies or growth,
and no skill may present them as if they do.

## Standing rules

- Numbers are the team's own or flagged `{{your number}}`.
- No exact or live location of any person, background included.
- Nothing invites a minor to meet, pay, share location or keep
  secrets from a guardian.
- Sponsored, gifted and affiliate content carries disclosure
  inside the piece, where a screenshot cannot strip it.
- Nothing is posted, sent or automated by these skills. Drafts,
  plans and scores only; the team posts under its own account.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      surfaces, safety, grammar
shared/guidelines/writing-rules.md       overlay, caption, disclosure
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
