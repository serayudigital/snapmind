---
name: sn-experiment
description: Design one-variable Snapchat experiments judged on your own baseline: opening frame, overlay words, ritual shape, posting hour. Use when the team argues from taste.
---

# sn-experiment

Taste arguments end with small honest experiments. This skill designs one-variable tests on your own baseline: opening frame, overlay length, reply question, posting hour - with the judging count and stop rule written before the first post, and exits counted as cost.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/voice.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The argument to settle, in one sentence
- Baseline counts from recent comparable posts
- One variable to change
- Posts you can honestly run

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. State the hypothesis and the one variable; freeze everything else.
2. Write the judging count and the difference that would convince you.
3. Alternate versions across comparable days; note confounders honestly.
4. Count exits and unfollows as cost beside replies and follows.
5. Stop at the planned number of posts; no peeking into early victory.
6. Record the verdict in state, including when it is inconclusive.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Experiment design: variable, baseline, judging count
- Schedule of comparable posts
- Stop rule
- Verdict record shape

## Example

Variable: reply question versus no question at Story end. Judging count: replies per 1,000 views over six comparable sequences.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Three variables changed at once
- Winner declared from one post
- Exits not counted
- Experiment with no stop rule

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
