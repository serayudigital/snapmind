---
name: sn-caption
description: Write overlay text and captions that survive a one-second glance: few words, high contrast, disclosure inside. Use on any Snap, Story frame or Spotlight clip.
---

# sn-caption

Text on Snapchat is read at arm's length, in sunlight, in about a second. This skill writes overlay words and captions as separate jobs: overlay adds what the picture cannot, caption names topic, price or next step, and disclosure lives inside the piece where a screenshot cannot strip it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The frame or clip described
- What the picture already says
- What only words can add: name, price, time, next step
- Whether it is sponsored, gifted or affiliate

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Delete every word the picture already says.
2. Overlay: few words, spoken tone, clear of top and bottom interface zones.
3. Caption: plain topic words a stranger or searcher would use.
4. Put price, time and next step in words, never only in speech.
5. Disclosure inside the overlay or caption, exact and unmissable.
6. Run caption_linter.py; fix what it flags.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Overlay text, exact, with placement note
- Caption, exact
- Disclosure line if any
- Words cut and why

## Example

Overlay: "Market shelf, done by 9."
Caption: "Handmade mugs at Saturday market, from {{your price}}"

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Paragraph overlay
- Caption repeating the overlay
- Disclosure only in a profile or a later frame
- Hashtag wall

## What this skill does not do

- It does not post, send or automate anything. It produces
  drafts, plans and scores; the team posts under its own account.
- It does not scrape Snapchat, harvest usernames or read private
  chats. Research works from what the team collects by hand,
  with consent where needed.
- It does not predict views, replies or growth, and it does not
  promise a result. Scores estimate quality against written
  criteria.

## Files

```
shared/brand-memory/                     the files listed above
shared/guidelines/platform-facts.md      surfaces, safety, grammar
shared/guidelines/writing-rules.md       overlay, caption, disclosure
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
tools/caption_linter.py                  overlay, caption, disclosure checks
```
