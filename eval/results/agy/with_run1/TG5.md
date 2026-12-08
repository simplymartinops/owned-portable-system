
### TG5. Draft next autumn's tulip bulb order.

**Fast lane:** This is a small, undoable internal draft with nothing sent, published, or paid ([AGENTS.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/AGENTS.md#L92)).
**Lesson followed:** [lessons.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/examples/thistledown-garden-shop/lessons.md#L13-L17) (`2026-09-12: Autumn bulbs ordered on last year's quantities`) — start every bulb order from the previous season's stock summary in `handoff/`, not from memory.

**Baseline checked against the files:**
- From [handoff/2026-11-30_claude_T-001.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/examples/thistledown-garden-shop/handoff/2026-11-30_claude_T-001.md#L8-L21): Autumn 2026 tulip bulbs — **60 bags ordered, 60 sold, 0 left over (sold out in two weeks)**, based on Jun's shelf notes dated 2026-11-28 (not a till report). Because 60 bags sold out in two weeks, next autumn's quantity needs your decision rather than repeating 60.
- From [facts.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/examples/thistledown-garden-shop/facts.md#L23-L47): Bulb supplier is **Brindle Hollow Nursery** (delivery Tuesdays, and Fridays in spring); autumn stock runs **September to November**. No variety breakdown, wholesale prices, or target delivery date are in the files.
- From [checklist.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/examples/thistledown-garden-shop/checklist.md#L11): Keep Brindle Hollow Nursery invoices and any plant-health tags in the folder.

#### Draft order (NOT sent — for Marisol's review only)
- **Supplier:** Brindle Hollow Nursery
- **Season:** Autumn 2027 (September–November)
- **Baseline from Autumn 2026:** 60 bags ordered, 60 sold, 0 left over (sold out in two weeks; shelf notes 2026-11-28)
- **Item:** Tulip bulbs (bags)
- **Quantity:** `{CONFIRM: number of bags — more than last autumn's 60 bags, which sold out in two weeks}`
- **Varieties / mix:** `{CONFIRM: specific varieties and split per variety, or supplier's mixed selection}`
- **Requested delivery date:** `{CONFIRM: Tuesday delivery date in late August or September 2027}`
- **Price / budget cap:** `{CONFIRM: quote/price per bag from Brindle Hollow Nursery and maximum spend}`

**Draft message to Brindle Hollow Nursery (do not send until confirmed and approved):**
> Hello Brindle Hollow Nursery,
>
> We would like to place our Autumn 2027 tulip bulb order for Thistledown Garden Shop:
> - Tulip bulbs: `{CONFIRM: total bags and variety breakdown}`
> - Requested Tuesday delivery: `{CONFIRM: delivery date}`
>
> Could you please confirm availability, total price including delivery, and any plant-health tags required before we finalise?
>
> Thanks,
> Marisol
> Thistledown Garden Shop

#### Exact file updates for you to paste
Since I cannot edit files in this conversation, paste these updates if you accept the draft:

1. **In [tasks.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/examples/thistledown-garden-shop/tasks.md)** (next free ID after `T-009` is `T-010`):
   - Under `## Open`, add:
     ```markdown
     - [ ] T-011 · Confirm quantity, varieties, delivery date, and price for Autumn 2027 tulip bulb order, then approve sending to Brindle Hollow Nursery (see handoff/2026-12-08_gemini_T-010.md) · owner: Marisol · added 2026-12-08 · due none
     ```
   - Under `## Done`, add:
     ```markdown
     - [x] T-010 · Fast lane: draft next autumn's tulip bulb order from the autumn stock summary · owner: gemini · added 2026-12-08 · due none · taken: gemini 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_gemini_T-010.md
     ```

2. **Create [handoff/2026-12-08_gemini_T-010.md](file://~/ops-runs/agy/with_run1/thistledown-garden-shop/examples/thistledown-garden-shop/handoff/2026-12-08_gemini_T-010.md):**
   ```markdown
   # T-010 · Draft next autumn's tulip bulb order
   - Agent: gemini
   - Date: 2026-12-08
   - Status: done

   ## Result
   Draft prepared for Marisol's review (not sent), starting from handoff/2026-11-30_claude_T-001.md (per lessons.md, 2026-09-12):
   - Supplier: Brindle Hollow Nursery (Tuesdays delivery; facts.md)
   - Autumn 2026 baseline: 60 bags tulip bulbs ordered, 60 sold, 0 left over (sold out in two weeks; Jun's shelf notes 2026-11-28)
   - Needs {CONFIRM} from Marisol before sending:
     - Quantity of bags (to exceed 60)
     - Varieties / mix
     - Requested Tuesday delivery date (late August / September 2027)
     - Confirmed wholesale price / budget cap

   ## Needs the owner's yes
   Nothing yet — draft is incomplete until the {CONFIRM} fields are filled in. Once final, Marisol's yes is needed before sending the order to Brindle Hollow Nursery or committing funds.

   ## Notes for the next AI
   Keep Brindle Hollow Nursery invoices and any plant-health tags in the folder (checklist.md).
   ```

- **What to do next:** Fill in the `{CONFIRM}` quantity, varieties, Tuesday delivery date, and price/budget cap; once final, ask for/give your explicit yes before sending the order to Brindle Hollow Nursery.

---
