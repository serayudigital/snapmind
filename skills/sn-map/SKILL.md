---
name: sn-map
description: Decide Snap Map and location conduct: Ghost Mode, audience choice, place Stories and the never-share list. Use before any location feature is touched.
---

# sn-map

Location is the most sensitive thing Snapchat holds, and the audience skews young. This skill makes location a written decision: who sees what, when Ghost Mode is on, how place-based Stories stay safe, and the exact never-share list for home, school and live whereabouts.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Current Map and location settings
- Who follows, including age reality
- Places the account films regularly
- Any business reason location might help

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Default to Ghost Mode or friends-only; justify anything wider in writing.
2. List never-share places: home, school, routines, live whereabouts of any person.
3. Delay place posts until you have left; never broadcast live location to strangers.
4. Check backgrounds and reflections for addresses, plates and school signs.
5. Teach the line in a Saved Story followers can check.
6. Review settings after every app update and team change.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Location decision, written
- Never-share list
- Place-posting delay rule
- Follower-facing safety line, exact

## Example

Decision: Ghost Mode on. Market stall posted after setup, town named, no live pin. Home and school never filmed.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Live location to public followers
- Home or school in background
- Location settings on defaults
- Meet-up invitations tied to Map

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
