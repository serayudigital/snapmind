---
name: sn-growth
description: Grow followers honestly: Spotlight worth tapping through, invitations where your audience already is, reply capacity before reach. Use when the house is ready for guests.
---

# sn-growth

Growth on Snapchat is a tap-through from Spotlight and a friend saying your name. This skill plans honest invitations - profile ready, Spotlight that earns the tap, mentions where your audience already gathers - and refuses follow bait, streak bait and bought attention that poisons replies.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Reply capacity per day, honestly
- Spotlight counts you saw: views, follows
- Places your audience already gathers
- Current follower promise in one sentence

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Fix reply capacity first; unanswered new friends leave quietly.
2. Make Spotlight first frames earn the profile tap, then the follow.
3. Invite from places you already belong: market stall, packaging, other profiles you own.
4. Refuse follow-for-follow, streak bait and giveaway loops that rent attention.
5. Welcome new followers in Story without spamming old friends.
6. Count follows beside replies and unfollows, weekly, by hand.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Growth plan by doorway, with capacity
- Invitation wording, exact
- Refusals, stated
- Weekly counts to keep

## Example

Doorway: stall sign with Snapcode and one line, "Kiln openings every Friday." Capacity: replies staffed 8-10am.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Follow bait or streak bait
- Growth push with no reply capacity
- Bought followers
- Giveaway that rents the wrong audience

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
