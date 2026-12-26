---
name: sn-spotlight
description: Plan a Spotlight video for strangers: first frame that stops the swipe, vertical craft, plain caption, honest payoff. Use for public discovery, not friend closeness.
---

# sn-spotlight

Spotlight is the one public stage here, and strangers owe you nothing. The first frame must stop a thumb that has never seen your face. This skill builds short vertical video for discovery while keeping the friend grammar that makes Snapchat itself: real moment, no ad polish, payoff inside the clip.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The moment a stranger would stop for
- Pillar and topic in plain words for the caption
- What the payoff is, inside the clip
- Music or sound choice and its rights basis

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Open on the strongest frame, not the chronological start.
2. State the topic in overlay words a stranger understands without context.
3. Build one turn: before to after, problem to fix, question to answer.
4. Caption in plain topic words, no hashtag wall, disclosure inside if paid.
5. End cleanly; a loop that feels intentional beats a trailing fade.
6. Score as a stranger would: no loyalty assumed.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Shot list with first frame described
- Overlay and caption, exact
- Sound choice and rights note
- Disclosure line if sponsored

## Example

First frame: cracked mug held to camera. Overlay: "The kiln said no."
Turn: same shelf, three survivors lifted one by one.
Caption: "Pottery kiln opening, three mugs survived"

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Friend-only context strangers cannot follow
- Clickbait opening the clip does not pay
- Hashtag wall instead of a caption
- Borrowed sound or footage without a rights basis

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
