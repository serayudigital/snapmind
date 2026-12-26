---
name: sn-story
description: Build a 24-hour Story sequence that earns every tap: opening promise, building frames, payoff and one reply. Use when one Snap cannot hold the small story.
---

# sn-story

A Story is a row of taps a friend can abandon at any frame. Each frame must earn the next. This skill sequences a small true story across a day: an opening that promises, middle frames that build without repeating, and a payoff that cashes the promise before the 24 hours run out.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The small story and its payoff, in two sentences
- Frames you can honestly film today
- Pillar it belongs to
- The one reply the ending invites

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Write the payoff first, then the opening that honestly promises it.
2. Sequence frames so each adds one new thing: state, tension, work, result.
3. Cut any frame that repeats the previous one in different words.
4. Place overlay text so a tapper who joins mid-sequence still follows.
5. End on the payoff plus one reply question, not a sales block.
6. Run beats.py on the sequence, then score the whole.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Frame list in order, each with shot and overlay
- Opening promise and payoff, quoted
- Reply invitation, exact
- Frames cut and why

## Example

Frame 1: empty shelf. Overlay: "Market day. This shelf by 9."
Frame 2: glazing, hands only. Overlay: "Last batch in."
Frame 3: full shelf. Overlay: "Done. Which row first?"

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Opening promise the payoff does not cash
- Five frames of the same angle
- Sales block stapled to the end
- Sequence so long the payoff lands after friends leave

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
