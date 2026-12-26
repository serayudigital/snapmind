---
name: sn-profile
description: Audit the Public Profile as the front door strangers land on: photo, bio, Saved Stories, Spotlight grid and privacy settings. Use before a growth push or Creator Marketplace step.
---

# sn-profile

A stranger who taps through from Spotlight decides in seconds whether this account is for them, and whether it is safe. This skill audits the Public Profile as that front door: recognisable photo, honest bio, Saved Stories that prove the promise, and privacy settings chosen on purpose.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Current profile photo, bio and Saved Stories
- Spotlight grid as a stranger sees it
- Privacy and location settings as they stand
- The one next step a stranger should take

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Read the profile as a stranger: who, what, how often, in five seconds.
2. Rewrite the bio in plain words, including who it is not for.
3. Curate Saved Stories: proof, process, offer, safety line.
4. Check Spotlight first frames read without sound or context.
5. Set location, contact and story audience deliberately; write the choices down.
6. Score the profile draft; fix the weakest component.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Bio rewrite, exact
- Saved Stories set with titles
- Privacy choices, stated
- Next step wording, exact

## Example

Bio: "Mugs made in a small studio. Kiln openings, market days, honest prices. Replies mornings."

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Bio of hashtags and claims
- Saved Stories that are only offers
- Location settings left on defaults
- No visible safety or money line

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
