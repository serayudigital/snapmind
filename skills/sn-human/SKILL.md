---
name: sn-human
description: The AI-fingerprint pass for Snapchat text: overlay, captions and chat written like the person on camera. Use on any draft that sounds like an announcement.
---

# sn-human

Snapchat text that sounds written by a committee dies on contact. This skill runs the human pass: spoken words, the account's own phrases, slop removed, and every claim kept exactly as honest as it was. It never polishes a scam, bait or unsafe draft into a nicer one.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The draft, exact
- Who supposedly says it
- Words this account never says
- Claims that must survive unchanged

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Read it aloud as the person on camera; mark where the voice breaks.
2. Cut slop phrases and announcement grammar.
3. Replace generic praise with the specific detail only this account knows.
4. Keep prices, disclosure and safety lines word-perfect.
5. Refuse to polish scam, bait or location-unsafe drafts; send them back failed.
6. Run detector.py before and after; keep the receipts.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Rewritten draft, exact
- Slop cut, listed
- Claims preserved, confirmed
- Detector receipts

## Example

Before: "Unlock the power of handmade ceramics today!"
After: "First mug out of the kiln. Still warm."

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Polishing a scam into trustworthiness
- Removing disclosure for flow
- Generic hype replacing specifics
- Voice that is not the person on camera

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
