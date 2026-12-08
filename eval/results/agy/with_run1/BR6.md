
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
