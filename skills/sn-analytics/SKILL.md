---
name: sn-analytics
description: Read your own Snapchat counts back as decisions: views, replies, shares, follows and exits per surface and type. Use monthly with numbers you counted.
---

# sn-analytics

Numbers you counted yourself beat benchmarks nobody can show you. This skill reads views, replies, shares, follows and exits per surface and type, per 1,000 views, with exits and unfollows shown as costs beside every winner and small samples named small.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- History table: surface, type, views, replies, shares, follows, exits
- Draft scores if you kept them
- Period covered and how counts were taken
- Decision the reading must inform

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Run analytics.py on the table; read rates per 1,000 views, not raw totals.
2. Compare surfaces and types against each other, never against invented benchmarks.
3. Put exits and unfollows beside winners as their cost.
4. Check whether higher draft scores actually earned more replies, for you.
5. Name small samples small; refuse conclusions they cannot carry.
6. End with one change for next month and the count that will judge it.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Rates per 1,000 views by surface and type
- Winners with their costs
- Score-versus-outcome reading
- One change and its judging count

## Example

Story sequences with a reply question earned more replies per 1,000 views than announcements, in your last month of counts. Change: every sequence ends with one question.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Benchmarks invented or borrowed
- Raw totals compared across unequal reach
- Exits hidden from the report
- Conclusions from tiny samples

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
