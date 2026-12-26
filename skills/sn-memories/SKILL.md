---
name: sn-memories
description: Curate Memories and Saved Stories as the account's memory: what is kept, titled, consented and retired. Use when the archive is a drawer nobody opens.
---

# sn-memories

Ephemeral content still leaves an archive, and the archive is what strangers and future you will judge. This skill curates Memories and Saved Stories deliberately: proof, process and safety lines kept and titled like questions, consent rechecked, stale offers retired before they mislead.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Saved Stories and Memories as they stand
- Offers and prices currently live
- Consent records for faces kept
- Questions strangers keep asking

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Title Saved Stories like the questions strangers ask.
2. Keep proof, process, offer and safety line; retire the rest.
3. Recheck consent for every face kept public; remove what lapsed.
4. Kill stale prices and dead offers before they mislead a buyer.
5. Order the set as a stranger's path: who, proof, offer, safety.
6. Date the next curation review.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Curated set with titles and order
- Retired items, listed
- Consent recheck results
- Next review date

## Example

Set: "Who we are", "Kiln Fridays", "Prices and market", "Stay safe: our money line". Retired: last season's price Story.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Stale price still saved
- Faces kept beyond consent
- Archive nobody can navigate
- Safety line buried or missing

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
