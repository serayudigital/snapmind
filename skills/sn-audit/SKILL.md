---
name: sn-audit
description: Audit the whole Snapchat presence from your own counts and eyes: surfaces, rhythm, safety, dead weight. Use quarterly or when replies thin out.
---

# sn-audit

An audit reads the account as friends and strangers actually meet it. This skill walks every surface with your own counts beside it: profile, Story rhythm, Spotlight grid, chat load, streak load, location settings, and the dead weight to cut so presence gets lighter and better.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Counts by surface for the last month, by hand
- Profile and Saved Stories as strangers see them
- Streak and chat load in minutes
- Location and privacy settings as they stand

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Score each surface on replies earned per hour spent.
2. Read the profile as a stranger; list the five-second verdict.
3. Check safety lines: location, young audience, money line, consent records.
4. Name dead weight: empty streaks, silent groups, stale Saved Stories.
5. Choose three fixes maximum, owned and dated.
6. Set the next audit date before closing this one.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Surface verdicts with counts
- Safety check results
- Dead weight cut list
- Three fixes, owned and dated

## Example

Story earns replies, Spotlight earns follows, streaks cost 40 minutes for no replies. Fix one: release empty streaks this week.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Audit from platform vanity alone
- Twenty fixes, none owned
- Safety settings assumed, not opened
- Dead weight kept from guilt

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
