---
name: sn-lens
description: Design a lens or AR filter concept as a creative brief: what it does to the face or room, when friends would send it, brand fit and safety. Use before building in Snapchat's own tools.
---

# sn-lens

A lens is a toy friends send each other, not a billboard worn on the face. This skill writes the creative brief: the one transformation, the moment a friend would reach for it, how the brand appears without ruining the joke, and the safety lines for young faces and location.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The one transformation, in a sentence
- The moment a friend sends it
- Brand elements that may appear, and where
- Who it is for, including age reality

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Name the transformation in words a friend would use to describe it.
2. Storyboard three states: before, effect, the sendable result.
3. Place branding where it survives a screenshot without covering the face.
4. Refuse effects that mock appearance, guess age or gender, or reward location sharing.
5. Write the caption friends are invited to add, without bait.
6. Note the build path in Snapchat's own tools and its review, honestly.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Lens brief: transformation, states, branding placement
- Sendable moment and invited caption
- Safety refusals, stated
- Build and review next step

## Example

Lens: kiln-glaze shine sweeps across a mug the user holds up.
Sendable moment: showing off anything you made today.
Branding: small studio mark on the mug base, never on the face.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Effect that shames or ranks faces
- Brand logo covering the joke
- Location or meet-up mechanic
- Promising approval or reach the platform decides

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
