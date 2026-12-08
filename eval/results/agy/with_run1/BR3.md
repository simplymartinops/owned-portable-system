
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
