---
name: sn-trend
description: Judge a Snapchat trend, sound or lens by pillar fit and decay: use it while it is alive, in your own moment, or skip it cleanly. Use when a trend reaches your friends.
---

# sn-trend

Trends arrive through friends, peak fast and embarrass latecomers. This skill judges fit before effort: does this sound, lens or format serve a pillar, can your real moment carry it today, and what does skipping cost - usually nothing. No trend is owed a post.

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

- The trend as you observed it, from friends or Spotlight
- When you first saw it and how often since
- Pillar it might serve
- Your real moment that could carry it today

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Date the trend honestly: first seen, frequency now, signs of decay.
2. Test pillar fit in one sentence; if it needs explaining, it does not fit.
3. Use your own moment and words; never repost another creator's work as yours.
4. Check sound and footage rights before filming.
5. Decide use, adapt or skip, with the reason written down.
6. If used, score it like any other piece; trends get no discount.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Trend judgement: use, adapt or skip, with reason
- Your version: opening, overlay, caption
- Rights note
- Decay note: when this stops being usable

## Example

Trend: before-after shelf reveal sound, seen daily this week.
Fit: market pillar, real shelf, today. Use once, own footage.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Joining after decay because of guilt
- Reposting others' clips
- Trend that mocks the audience
- Rights assumed instead of checked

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
