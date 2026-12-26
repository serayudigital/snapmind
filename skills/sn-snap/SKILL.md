---
name: sn-snap
description: Plan a single Snap that feels like a moment sent to a friend: real thing first, readable overlay, one reply invited. Use for daily Snaps to friends or a Story opener.
---

# sn-snap

A Snap is judged in about a second, by a friend, between other friends. It is not a poster and it is not an ad. This skill builds one honest moment: the real thing in the first frame, a few overlay words that add what the picture cannot, and an ending a friend can answer.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The real moment happening, in one sentence
- Who receives it: named friends, close friends or Story
- Who is on camera and their consent
- The one reply you hope for

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Name the moment before the camera opens; if nothing is happening, do not manufacture it.
2. Frame vertical, subject in the safe middle, light on the face or the work.
3. Write overlay text last, few words, only what the picture cannot say.
4. Check the background for exact location, school or home details, and other people's faces.
5. End with one easy reply invitation, or none if the moment is complete.
6. Score it; fix the weakest component before sending.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- The shot, described frame by frame
- Overlay text, exact
- Caption if any, exact
- Location and consent check, stated

## Example

Shot: hands lifting the first glazed mug from the kiln shelf, steam in window light.
Overlay: "First one out. Still warm."
Reply invite, spoken: "Team glaze or team raw?"

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Logo intro or greeting before the moment
- Overlay paragraph nobody can read before the tap
- A staged moment pretending to be candid
- Background that reveals home, school or live location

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
