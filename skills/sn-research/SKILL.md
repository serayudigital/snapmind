---
name: sn-research
description: Learn what friends and followers want from material you collect yourself: reply language, questions, exits and saves counted by hand. Use before planning pillars or offers.
---

# sn-research

The best Snapchat research is already in your replies, if consent and counting are honest. This skill turns hand-collected material - reply words, repeated questions, Story exits, Spotlight comments you read yourself - into decisions, without scraping or reading private chats you were not part of.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Replies and questions you collected, with consent where needed
- Counts you saw yourself: views, exits, replies
- Neighbour accounts watched publicly by hand
- The decision this research must inform

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Count repeated reply words and questions; quote only with permission.
2. Mark where Story sequences lose people, frame by frame, from your counts.
3. Note neighbour formats as grammar, and what is theirs not to copy.
4. Separate friend signals from stranger signals; they answer different questions.
5. Rank findings by how often they appeared, not how exciting they feel.
6. End with the decision each finding changes.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Findings ranked by frequency, with counts
- Reply language, quoted with permission
- Exit points by frame
- Decision each finding changes

## Example

Counted over two weeks: price asked in replies 14 times, location of market asked 9 times. Decision: price and market place move into overlay text.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Scraping or harvesting usernames
- Quoting private chats without permission
- Invented audience statistics
- Copying a neighbour's signature format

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
