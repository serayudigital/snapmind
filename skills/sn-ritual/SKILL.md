---
name: sn-ritual
description: Design recurring Snapchat rituals friends build habits around: a named weekly moment with a reply shape. Use when contact only happens when you want to sell.
---

# sn-ritual

Rituals are why friends open your Story on purpose. This skill designs a named, repeatable moment - kiln Friday, market shelf, question hour - with a shape friends recognise, a reply they can give in seconds, and a host who shows up when promised.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- A real recurring moment in your week
- Pillar it serves
- Reply shape friends can give fast
- Weeks you can honestly keep it

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Name the ritual in words friends would repeat.
2. Fix its day and rough hour; predictability is the point.
3. Give it a three-frame shape: opening, moment, reply question.
4. Host visibly: answer replies inside the ritual window.
5. Rest it openly on off weeks instead of faking it.
6. Count replies per ritual; retire what friends stop answering.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Ritual name, day, shape
- Opening and reply question, exact
- Hosting window
- Counts to keep and retire rule

## Example

Kiln Friday: shelf before, first mug out, "Team glaze or team raw?" Replies answered Friday morning.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Ritual with no real recurring moment
- Shape that changes every week
- Reply question nobody can answer fast
- Faked ritual on off weeks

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
