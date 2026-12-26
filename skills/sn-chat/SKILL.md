---
name: sn-chat
description: Design chat and group chat conduct: reply habits, group purpose, boundaries and the move from Story reply to real conversation. Use when chats are busy but trust is thin.
---

# sn-chat

A Story reply opens a private chat, and private is the point. This skill designs how chat is handled: who replies, how fast, what groups are for, where boundaries sit with young followers, and how a conversation closes kindly without going cold.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Who staffs chat and when
- Groups that exist and their purpose
- Boundaries: hours, topics, young followers
- Repeated questions chat keeps answering

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. State reply hours and the first-reply promise where followers look.
2. Answer the person, not the template; templates carry facts, humans carry tone.
3. Give each group one job, rules pinned in words members agreed to.
4. Keep adult-to-minor chat public, brief and guardian-safe; no secrets, no meet-ups.
5. Move repeated answers into Saved Stories and profile, kindly.
6. Close conversations with a clear next step or a warm full stop.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Chat conduct: hours, promise, staffing
- Group purposes and rules, exact
- Boundary lines, exact
- Repeated answers moved to profile

## Example

Reply promise: "We reply 8-10am on studio days. Prices and market place live in Saved Stories."

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Private chat used as a sales funnel
- Secrets or meet-up talk with minors
- Group with no job or rules
- Templates that sound like a form letter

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
