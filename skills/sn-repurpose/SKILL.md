---
name: sn-repurpose
description: Turn one honest moment into Snap, Story and Spotlight versions without faking spontaneity: what changes per surface, what stays true. Use when filming once for several surfaces.
---

# sn-repurpose

The same moment can serve friends and strangers, but not in the same cut. This skill plans one filming session with three honest versions: the friend Snap, the Story sequence and the Spotlight clip, each with its own opening, while the facts and consent stay identical across all three.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- The moment and when it really happens
- Surfaces needed and their order
- Consent scope for each surface
- What must never be restaged

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Film the real moment once, vertical, with clean audio and light.
2. Cut the friend version first: context friends already have.
3. Build the Story sequence around the day's arc, not the clip alone.
4. Reopen the Spotlight version on the strongest frame for strangers.
5. Check consent covers public use, not only friends.
6. Score each version separately; a pass on one is not a pass on all.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Filming plan for the single session
- Three versions: opening, overlay, caption each
- Consent scope per surface
- What was not restaged, stated

## Example

Moment: kiln opening at 8am.
Snap: first mug out, to close friends.
Story: empty shelf to full shelf by 9.
Spotlight: cracked mug first, survivors after.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Restaging a candid moment and calling it live
- Public use beyond the consent given
- Identical caption pasted to every surface
- Friend context leaked to strangers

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
