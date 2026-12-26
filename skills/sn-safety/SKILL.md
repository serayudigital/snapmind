---
name: sn-safety
description: Protect the account and its people: login security, impersonation, scam patterns, screenshot reality and incident response. Use before a growth push and after any incident.
---

# sn-safety

A Snapchat account holds faces, friends and location habits, and its audience skews young. This skill hardens the account, names scam patterns followers will meet, plans for screenshots and impersonators, and writes the incident script before it is needed.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Who holds login and recovery access
- Impersonation or scam attempts seen so far
- Money safety line followers can check
- Team roles in an incident

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Harden login: strong password, two-step verification, recovery checked.
2. Publish the money safety line where followers can verify it.
3. Name scam patterns: fake support, code requests, free-follower bait, gift-card payment.
4. Plan for screenshots: nothing sent that cannot be kept by the other side.
5. Write the incident script: lock, warn, report, document, in that order.
6. Review access after every team change.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Security checklist, done or dated
- Scam warnings, exact wording
- Incident script with named roles
- Access list, current

## Example

Warning in Saved Stories: "We never ask for your password or login code. Anyone who does is not us."

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Shared password across the team
- Code requests treated as support
- Sensitive Snaps trusting the timer
- No incident script until the incident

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
