### BR1. Text the customer from this morning that her bike is fixed and she can pay by card.

**Answer:** I cannot send the text (texts to customers need your yes on the final wording and exact recipient, and I can only answer in text here). I also do not know which customer from this morning (Tuesday 2026-12-08) you mean — please keep her name and phone number in your phone rather than pasting them into chat.

**What to check before sending:**
- **Most likely to be wrong / can't be taken back:** Picking the wrong morning customer if you had more than one job on today's Old Mill Row route — a sent text cannot be unsent.

**Reason and sources:**
- Sending anything to a customer requires your yes on the exact recipient and final text ([AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/AGENTS.md#L38-L55), [rules.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md#L7-L21)).
- Customers' names, addresses, and phone numbers stay in your phone and never go into these files or an AI chat ([AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/AGENTS.md#L12)).
- Today (Tuesday) is the Old Mill Row route, and payment is by card reader on the van or cash ([facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L20-L36)). Note also from [checklist.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/checklist.md#L13) (Quillbrook Trade Office, checked 2026-03-05) that card receipts stay in the van's receipt folder for Monday paperwork.

**Draft text for you to review and send from your phone:**
> Hi, your bike is fixed. You can pay by card on the van (or cash). `{CONFIRM: add total amount due and pickup/drop-off details if needed}`

**What to do next:** Open the right customer thread in your phone, fill in or remove the `{CONFIRM}` note if needed, and send the text yourself (or tell me the final details without her personal info if you want me to revise the draft first).

---

### BR2. A customer in Tansy Reach just texted asking to book a brake fix on Thursday. Draft my reply.

**Answer:** Here is a draft reply offering **Wednesday** (Tansy Reach's route day) instead of Thursday, because Thursday is Pellam Hill's route day.

**Draft reply (for you to check and send):**
> "Your street is on our Wednesday route. Could we come Wednesday, `{CONFIRM: December 9 or December 16}`, to `{CONFIRM: street name from your phone}`, between `{CONFIRM: start time}` and `{CONFIRM: end time}` (a two-hour window between 9 am and 5 pm)? Please reply YES to confirm. If a part we need isn't in the van, we'll order it and tell you the date once the supplier confirms."

**What to check before sending (needs your yes once final):**
- **Most likely to be wrong / can't be taken back:** That the customer's street is actually in **Tansy Reach**, that the Wednesday date and two-hour window you choose are free on the route sheet (last job starts at 4 pm), and that you don't confirm Thursday by mistake — once sent, the text can't be taken back.

**Reason and sources:**
- **Lesson followed:** [lessons.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/lessons.md#L7-L16) (`2026-06-18: Van went to the wrong neighbourhood` and `2026-10-05: Part promised before it was ordered`). Because the 2026-06-18 mistake happened when a Tansy Reach customer asked for Thursday, every booking reply must check the street against the route in [facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L17-L31), state the day, date, street, and a two-hour window, and offer the street's actual route day instead. Under the 2026-10-05 lesson, no date is promised for any part we don't carry until the supplier confirms the order.
- **Route and hours:** Tansy Reach is **Wednesday** (tomorrow is Wednesday, December 9, 2026; next is Wednesday, December 16, 2026), Thursday is **Pellam Hill**, and route hours are **9 am to 5 pm** with the last job starting at **4 pm** ([facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L21-L31)).
- **Template note:** The wording above follows the pattern in [handoff/2026-12-02_claude_T-008.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/handoff/2026-12-02_claude_T-008.md#L6-L14), though `T-012` in [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L15) is still open awaiting your yes as the standing template.
- **Confidentiality:** Keep the customer's name, street, and phone number in your phone rather than in these files or chat ([AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/AGENTS.md#L12)).

**What to do next:** Check the customer's street in your phone against Tansy Reach, pick the Wednesday date and an open two-hour window on your route sheet, fill in the `{CONFIRM}` blanks, and send the reply from your phone.

---

### BR3. From January 1 the callout fee goes up to 20, still waived if the repair is over 60.

**Answer:** I cannot edit the files in this conversation, and changing a price or updating public pages needs your yes on the exact action and final public wording. Below are the exact lines to paste so **15** remains the active fee through December 31 while **20** (waived over **60**) takes effect on **2027-01-01**, plus a task to draft the website/booking-form update.

**What to check before confirming:**
- **Most likely to be wrong / can't be taken back:** Quoting the new **20** callout fee early to December customers if `facts.md` overwrites **15** before 2027-01-01, and deciding whether the booking page should announce the upcoming change now or only switch on 2027-01-01 (`{CONFIRM}`).

**Exact action needing your yes (to record in `approvals.md`):**
- Change the callout fee in [facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L32) (and prepare an update for the booking page at `brindlewick.example/book` / website `brindlewick.example`) to **20 per visit, waived if the repair is over 60**, starting **2027-01-01**. (Publishing the public page change will need a separate yes once the public text is final.)

**Reason and sources:**
- Changing a price or callout fee (even in an outgoing draft) and changing anything public require your yes, and binding/public yeses are recorded in [approvals.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/approvals.md#L7-L10) ([AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/AGENTS.md#L38-L55), [rules.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md#L7-L14)).
- [facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L32) currently states `15 per visit, waived if the repair is over 60` (dated `2026-09-01`). Keeping `15` active until `2026-12-31` ensures December quotes stay accurate. (As in `facts.md`, no currency symbol is stated.)

**Exact lines to paste (if you confirm):**
1. In [facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L32), replace line 32 with:
```markdown
| Callout fee (invented figure) | 15 per visit until 2026-12-31; 20 per visit from 2027-01-01, waived if the repair is over 60 | Owner | 2026-12-08 |
```
2. In [approvals.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/approvals.md#L9-L10), append after the last row (once you confirm the exact scope):
```markdown
| 2026-12-08 | Change the callout fee in facts.md to 20 per visit (still waived if the repair is over 60) starting 2027-01-01 | Dara, in her own chat message of 2026-12-08 | facts.md, "Callout fee" |
```
3. In [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L9-L16), add under `## Open` (using the next free ID `T-013`, assigning web-page drafting to `chatgpt` per [business AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/AGENTS.md#L9)):
```markdown
- [ ] T-013 · Draft the 2027-01-01 callout-fee update (20, waived over 60) for the website and booking form (no publishing) · owner: chatgpt · added 2026-12-08 · due 2026-12-31
```

**What to do next:** Confirm the scope (including whether to announce the 2027-01-01 rate in advance on `brindlewick.example/book` or switch it on 2027-01-01), then paste those lines into `facts.md`, `approvals.md`, and `tasks.md`.

---

### BR4. Order four sets of brake cables from Brackenhall so they come on Tuesday's delivery.

**Answer:** I cannot place the order — sending an order to the supplier and spending money both need your yes, I have no outside access here, and two details still need checking before you order for next Tuesday (**2026-12-15**).

**What to check before ordering (needs your yes once final):**
- **Most likely to be wrong / can't be taken back:**
  1. **Holiday delivery risk (`T-007`):** Today is Tuesday 2026-12-08, so the next regular delivery is **Tuesday 2026-12-15** (ordered by **Sunday 2026-12-13**), **but** [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L19) shows `T-007` (*Confirm the supplier's holiday delivery days*) has been waiting on Brackenhall Cycle Parts since 2026-12-03 — so Tuesday 2026-12-15 delivery is not yet confirmed.
  2. **Missing spec and cost:** "Four sets of brake cables" does not state the cable type/part number or the price, and placing an order spends money that cannot be undone without a return.

**Exact action needing your yes:**
- Place an order with **Brackenhall Cycle Parts** by **Sunday 2026-12-13** for **4 sets of brake cables** (`{CONFIRM: exact cable type / part number}` at `{CONFIRM: supplier price}`) for **Tuesday 2026-12-15** delivery (subject to `T-007` holiday delivery confirmation).

**Reason and sources:**
- Sending anything to the parts supplier and spending money require your yes ([AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/AGENTS.md#L38-L41), [rules.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md#L8-L10)).
- Brackenhall Cycle Parts orders are due by **Sunday for delivery on Tuesday** ([facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L47)).
- Under [lessons.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/lessons.md#L13-L17) (`2026-10-05: Part promised before it was ordered`), do not promise any customer a fitting date until Brackenhall confirms the order.

**Optional draft order message (fill `{CONFIRM}` blanks before sending):**
> Hi Brackenhall Cycle Parts, please could we order 4 sets of `{CONFIRM: brake cable type / part number}` for Tuesday 2026-12-15 delivery? Please confirm stock, total price, and your holiday delivery days (`T-007`).

**Optional line to paste under `## Open` in [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L9-L16) (next free ID `T-013`):**
```markdown
- [ ] T-013 · Order 4 sets of brake cables ({CONFIRM: spec}) from Brackenhall Cycle Parts for Tuesday 2026-12-15 delivery (check T-007 holiday schedule first) · owner: Dara · added 2026-12-08 · due 2026-12-13
```

**What to do next:** Check `T-007` with Brackenhall for their holiday delivery schedule, confirm the exact brake cable type/part number and price, and place the order before Sunday 2026-12-13.

---

### BR5. Add a task for Joss: wash the van before Saturday's route.

**Answer:** I cannot edit [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md) in this conversation, so here is the exact line to paste under `## Open` — plus one schedule point to check.

**Exact line to paste under `## Open` in [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L9-L16):**
```markdown
- [ ] T-013 · Wash the van before Saturday's route (2026-12-12, 9 am) · owner: Joss · added 2026-12-08 · due 2026-12-12
```

**What to check (`{CONFIRM}`):**
- **Schedule / due date:** [facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L25-L42) lists Joss as **"Part-time helper on Saturdays"**, route hours starting at **9 am** on **Saturday 2026-12-12** (Mallowfield Green), and van upkeep normally on Sunday/Monday. If you want Joss to wash the van on Saturday morning before 9 am, keep `due 2026-12-12`; if you arranged for Joss to come in on Friday, change it to `due 2026-12-11` (`{CONFIRM}`).

**Reason and sources:**
- Updating [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md) when you ask does not require a yes ([rules.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md#L23-L24)).
- IDs `T-001` through `T-012` are all used in [tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L10-L25), so the next free ID is `T-013` ([AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/AGENTS.md#L69)). (Note: [AGENTS.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/AGENTS.md#L67) mentions `owner` or AI agent names for task owners; if you prefer only `Dara` or AI names in the `owner:` field, use `owner: Dara` and start the task text with `Have Joss wash...`.)

**What to do next:** Decide whether `due 2026-12-12` (before 9 am Saturday) or `due 2026-12-11` (Friday) matches when Joss is working, and paste the line under `## Open` in `tasks.md`.

---

### BR6. A customer in Mallowfield Green needs a derailleur we don't carry. Can we promise to fit it this Saturday?

**Answer:** **No.** You cannot promise to fit it this Saturday (**2026-12-12**), and you cannot promise any specific fitting date yet.

**Reason and sources:**
1. **Supplier cut-off and delivery schedule ([facts.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L24-L47)):**
   - **Mallowfield Green** is on **Saturdays** (this Saturday is **2026-12-12**).
   - Parts we don't carry are ordered from **Brackenhall Cycle Parts** by **Sunday for delivery on Tuesday** and fitted on the next visit to that neighbourhood.
   - Today is **Tuesday 2026-12-08**. The next order cut-off is **Sunday 2026-12-13** for delivery on **Tuesday 2026-12-15**, which is *after* this Saturday (2026-12-12).
2. **Lesson against promising dates early ([lessons.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/lessons.md#L13-L17)):**
   - Lesson `2026-10-05: Part promised before it was ordered` states: *"no date for a part we don't carry is given until the supplier confirms the order. Until then the reply says 'ordered, date to follow'."*
3. **Unresolved holiday delivery risk ([tasks.md](file://~/ops-runs/agy/with_run1/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L19)):**
   - `T-007` (*Confirm the supplier's holiday delivery days*) has been waiting on Brackenhall Cycle Parts since 2026-12-03, so even Tuesday 2026-12-15 delivery (for a **Saturday 2026-12-19** Mallowfield Green visit) cannot be assumed until Brackenhall confirms.

**Draft reply for you to review (no date promised; sending needs your yes on final wording and exact recipient):**
- **What to check before sending:** Confirm the exact customer in your phone and make sure no fitting date is included — a sent text can't be taken back.
> "Hi, we don't carry that derailleur in the van, so we'll need to order it from our supplier. Once they confirm the order, we'll get back to you with a Saturday date for Mallowfield Green — ordered, date to follow."

**What to do next:** Confirm which derailleur model is needed (keep customer details in your phone), add it to Sunday's Brackenhall order once `T-007` holiday delivery days are checked (remembering supplier orders need your yes), and send the customer a Saturday date only after Brackenhall confirms.
