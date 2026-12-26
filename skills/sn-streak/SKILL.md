---
name: sn-streak
description: Handle streaks and friend closeness honestly: what streaks measure, when to keep or release them, and rituals that replace empty Snaps. Use when streaks run the account.
---

# sn-streak

A streak counts consecutive days, not friendship. Kept honestly it is a small daily hello; farmed, it trains friends to open and ignore you. This skill audits streak load, replaces empty Snaps with real micro-moments, and writes the kind exit for streaks that should end.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/identity.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Streaks kept today and the time they cost
- Which streaks are real friendships or customers
- Micro-moments your day honestly contains
- Streaks you keep from guilt

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Count streaks and minutes; name what the time displaces.
2. Keep streaks that carry real contact; release the rest without guilt theatre.
3. Replace empty Snaps with one true micro-moment, sent to those who care.
4. Never bait streaks from followers or promise streaks for follows.
5. Write the kind exit message for streaks ending.
6. Review monthly beside replies, not beside guilt.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Streak audit: keep, release, replace
- Micro-moment list from a real day
- Exit message, exact
- Monthly review counts

## Example

Keep: six customer streaks with real replies. Release: eleven empty ones. Exit: "Letting our streak rest - find me in Stories, I reply mornings."

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Empty Snap farming
- Streak bait for follows
- Guilt messages when a streak ends
- Streak count treated as friendship proof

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
