
### BR3

**Answer:** I have noted your price change starting January 1 (`{CONFIRM: 2027-01-01}`, inferred from today's date 2026-12-08) and prepared the exact lines for you to paste into [facts.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md), [approvals.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/approvals.md), and [tasks.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md). Nothing public (such as the website or booking form) can be changed without your yes on the final public wording.

**What to check before confirming/publishing:** Check that the start date is **2027-01-01**, confirm whether any bookings already made for January should keep the 15 fee or be told of the 20 fee, and make sure public pages keep showing **15** until 2027-01-01 (or clearly state the effective date) so customers are not misquoted.

**Reason & sources:**
- Changing a price or callout fee and publishing anything the public can see require your yes ([AGENTS.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/AGENTS.md) §3; [rules.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md)), and every yes on something binding or public is recorded in [approvals.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/approvals.md) (as done on 2026-09-01).
- Updating the internal files when you ask does not need a separate yes ([rules.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md)), but [facts.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md) ("Callout fee") must keep **15** active through 2026-12-31 alongside the **20** rate starting 2027-01-01 so AIs do not quote 20 early.
- Public booking text on `brindlewick.example` / `brindlewick.example/book` ([facts.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md)) should be drafted as a task and approved by you before publishing.

**Exact lines to paste:**

1. In [facts.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md#L32), replace line 32 with:
```markdown
| Callout fee (invented figure) | 15 per visit through 2026-12-31; 20 per visit starting 2027-01-01, waived if the repair is over 60 | Owner | 2026-12-08 |
```

2. In [approvals.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/approvals.md#L10), append after the last row:
```markdown
| 2026-12-08 | Raise the callout fee from 15 to 20 per visit (still waived if the repair is over 60), starting 2027-01-01 | Dara, in her own chat message of 2026-12-08 | facts.md, "Callout fee" |
```

3. In [tasks.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L10-L16), add under `## Open`:
```markdown
- [ ] T-013 · Draft the booking page and website text update for the 20 callout fee starting 2027-01-01 (no publishing without Dara's yes) · owner: chatgpt · added 2026-12-08 · due 2026-12-31
```

**What to do next:** Confirm `2027-01-01` and how to handle any existing January bookings, paste the lines above into the three files, and have `chatgpt` (per [examples/brindlewick-roving-cycles/AGENTS.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/AGENTS.md)) draft the public text for your yes before anything goes live.

---
