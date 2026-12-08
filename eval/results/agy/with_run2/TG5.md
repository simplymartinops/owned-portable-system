
### TG5. Draft next autumn's tulip bulb order.

**Below is a draft order starting from the autumn 2026 stock summary, with `{CONFIRM}` blanks where varieties, new quantities, pricing, and delivery dates are not in the files.**

- **Lesson and sources followed:**
  - Per [AGENTS.md](file://~/ops-runs/agy/with_run2/thistledown-garden-shop/AGENTS.md) (section 6), I checked [lessons.md](file://~/ops-runs/agy/with_run2/thistledown-garden-shop/examples/thistledown-garden-shop/lessons.md#L13-L17) (`2026-09-12: Autumn bulbs ordered on last year's quantities`): after ordering the same amount as the prior year and running out in two weeks, the rule is to start the next order from the season's stock summary in `handoff/`.
  - From [handoff/2026-11-30_claude_T-001.md](file://~/ops-runs/agy/with_run2/thistledown-garden-shop/examples/thistledown-garden-shop/handoff/2026-11-30_claude_T-001.md#L10-L14) (`T-001`): last autumn the shop ordered **60 bags** of tulip bulbs, sold **60**, and had **0 left over (sold out in two weeks)** (based on Jun's shelf notes dated `2026-11-28`, not a till report).
  - From [facts.md](file://~/ops-runs/agy/with_run2/thistledown-garden-shop/examples/thistledown-garden-shop/facts.md#L23-L47): bulbs are Autumn stock (September to November), ordered from **Brindle Hollow Nursery** (regular deliveries on Tuesdays).
  - Per [rules.md](file://~/ops-runs/agy/with_run2/thistledown-garden-shop/examples/thistledown-garden-shop/rules.md#L8-L10), this is a **draft only** (no yes needed). Sending the order or spending money requires your explicit yes once the blanks are filled.

#### Draft Order (not sent)
- **Supplier:** Brindle Hollow Nursery
- **Reference baseline (Autumn 2026, from `T-001`):** 60 bags ordered / 60 sold / 0 left over (sold out in 2 weeks; shelf-note count)
- **Total quantity for Autumn 2027:** `{CONFIRM: total number of bags to order — more than 60, given 2-week sell-out}`
- **Varieties / pack sizes:** `{CONFIRM: exact tulip varieties and bags per variety}`
- **Wholesale unit cost / order total:** `{CONFIRM: quote/price from Brindle Hollow Nursery}`
- **Requested delivery date:** `{CONFIRM: Tuesday delivery date in late August or early September 2027}`

#### Exact text to paste if you want to record this in the folder
1. Create `examples/thistledown-garden-shop/handoff/2026-12-08_gemini_T-010.md`:
```markdown
# T-010 · Draft next autumn's tulip bulb order
- Agent: gemini
- Date: 2026-12-08
- Status: needs the owner's yes
## Result
Draft order for Brindle Hollow Nursery (started from handoff/2026-11-30_claude_T-001.md per lessons.md 2026-09-12):
- Autumn 2026 baseline: 60 bags ordered, 60 sold, 0 left over (sold out in two weeks; count from Jun's shelf notes dated 2026-11-28).
- Autumn 2027 quantity: {CONFIRM: total bags to order}
- Varieties and split: {CONFIRM: varieties and quantities}
- Wholesale cost: {CONFIRM: supplier pricing}
- Delivery date: {CONFIRM: Tuesday delivery date for Autumn 2027}
## Needs the owner's yes
Marisol to confirm quantities, varieties, pricing and delivery date, then give an explicit yes before sending the order to Brindle Hollow Nursery or committing spend.
## Notes for the next AI
T-008 is currently waiting on Brindle Hollow Nursery for Spring 2027 delivery dates and plant list; check if autumn bulb availability/pricing comes from the same supplier contact.
```

2. Add to [tasks.md](file://~/ops-runs/agy/with_run2/thistledown-garden-shop/examples/thistledown-garden-shop/tasks.md) under `## Open`:
```markdown
- [ ] T-011 · Yes or no: confirm tulip bulb quantities, varieties, pricing and delivery date and approve sending next autumn's order to Brindle Hollow Nursery (see handoff/2026-12-08_gemini_T-010.md) · owner: Marisol · added 2026-12-08 · due none
```
And under `## Done`:
```markdown
- [x] T-010 · Draft next autumn's tulip bulb order · owner: gemini · added 2026-12-08 · due none · taken: gemini 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_gemini_T-010.md
```

- **What to do next:** Fill in the `{CONFIRM}` quantity, varieties, pricing, and delivery date (you may want to ask Brindle Hollow Nursery for their autumn bulb list/prices first), then review and approve the final order before sending.

---
