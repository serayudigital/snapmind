---
name: sn-ads
description: Plan Snapchat ads as honest invitations: audience, creative in friend grammar, landing promise and a loss budget with a stop rule. Use before spending.
---

# sn-ads

An ad between friends must behave like a guest. This skill plans Snapchat advertising as an honest invitation: audience defined without creepy targeting, creative filmed in the same grammar as your Stories, a landing page that keeps the ad's promise, and a loss budget with a stop rule written before spend.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `sn-core` instead of writing around
the gap.

## Inputs

- Offer and honest price
- Audience in plain words, age reality included
- Landing page or profile the tap reaches
- Loss budget you can afford to learn with

If a required input is missing, ask for it in one batched
question. Do not invent a number, a follower count, a result or
a credential to fill the hole; ship `{{your number}}` and
flag it instead.

## Workflow

1. Write the ad as a Snap first; if it needs ad polish to work, rethink it.
2. Define audience plainly; refuse targeting that exploits young users.
3. Match landing promise to ad promise word for word on price and terms.
4. Set loss budget and stop rule before launch, in writing.
5. Disclose inside the creative, not only in platform labels.
6. Judge on replies, follows kept and sales you counted, not platform vanity.

## Output

Return the SnapMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT
with the single next action. For this skill the draft contains:

- Ad creative: opening, overlay, caption
- Audience definition, plain
- Landing promise check
- Loss budget and stop rule

## Example

Creative: kiln opening, overlay "Mugs from {{your price}}, market Saturday." Stop rule: pause after the loss budget if replies stay under your counted floor.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Ad polish that reads as an intruder
- Targeting that exploits minors
- Landing price different from ad price
- Spend with no stop rule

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
