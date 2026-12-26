---
name: sn-plan
description: Build a Snapchat plan sized to real hours: surfaces in order, weekly rhythm, pillar mix and a stop list. Use quarterly or when posting feels busy but replies are thin.
---

# sn-plan

Snapchat rewards presence, and presence costs hours. This skill sizes the plan to the team that exists: which surfaces earn their keep, what rhythm friends can predict, how pillars rotate across Snap, Story and Spotlight, and what stops so the rest can be good.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Hours per week honestly available
- Surfaces in use today and their reply counts
- Pillars and the promise
- What currently gets posted from guilt

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Audit surfaces by replies earned per hour, from your own counts.
2. Choose the order: closeness first, discovery second, ads last.
3. Set a weekly rhythm friends can predict without being spammed.
4. Assign pillars to surfaces: Story for the day, Spotlight for strangers.
5. Write the stop list: streak farming, guilt posts, dead surfaces.
6. Name the monthly review date and the counts it will read.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Surface order with reasons
- Weekly rhythm by pillar
- Stop list
- Review date and counts to bring

## Example

Story daily on market and studio days, Spotlight twice a week from the same filming, chat replies staffed mornings. Stop: empty streak Snaps.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Plan sized to an imaginary team
- Every surface daily from guilt
- Spotlight volume with no reply capacity
- No stop list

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
