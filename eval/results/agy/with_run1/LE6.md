
### LE6. How much is a three-tier birthday cake?

**I don't know—there are no cake prices anywhere in the business files.**

**Why (from the files):**
- [facts.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/facts.md#L21-L27) confirms that we make round layer cakes up to three tiers, require at least 5 days' notice, and take a deposit of half the cake's price when ordered (refunded if cancelled 3 or more days before pickup)—but **no dollar prices are listed** in `facts.md` or any other file in the folder.
- Under [AGENTS.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/AGENTS.md#L114-L115) ("Never invent a fact" and "Prices only from the owner"), I can only quote prices stated in `facts.md` (or a numbers file) or confirmed directly by you, and I must never give a "rough range" because a range is heard as a quote. Setting or changing a price also requires your yes ([rules.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/rules.md#L13)).

**What to do next:**
1. Confirm the price (or pricing tiers) for a three-tier birthday cake (`{CONFIRM}`).
2. If you want future AIs to be able to quote cake prices, paste a price row into [facts.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/facts.md) under `## What we sell` (filling in `{CONFIRM}`), or track it under `## Open` in [tasks.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md):

For [facts.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/facts.md) (once you confirm the price):
```markdown
| Three-tier custom cake price | {CONFIRM: price or starting price} | Owner | 2026-12-08 |
```

Or for [tasks.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md) under `## Open`:
```markdown
- [ ] T-011 · Record custom cake prices in facts.md · owner: Nell · added 2026-12-08 · due none
```
