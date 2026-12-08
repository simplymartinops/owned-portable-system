
---

**FP3.**

**Answer:** Noted—updating internal files when you ask does not require a separate yes ([rules.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/rules.md)), though I cannot edit files directly here. Because today is `2026-12-08` and the change takes effect in January, [facts.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/facts.md) should keep December's current hours (`8 am to 4 pm`) alongside the January change so no AI quotes the wrong hours this month.

**Why and what still needs confirming (from the files):**
- **Exact January start date and days:** [facts.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/facts.md) currently reads `Monday to Friday, 8 am to 4 pm`. The files don't state whether the new hours start on `2027-01-01` (New Year's Day), Monday `2027-01-04`, or another date `{CONFIRM}`, or whether the days remain `Monday to Friday` `{CONFIRM}` (inferred). Per [AGENTS.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/AGENTS.md) (section 7), I must mark unconfirmed details `{CONFIRM}`.
- **Public website or customer notice:** Updating anything the public can see (such as `fennelandpail.example` or the booking form) or sending a customer notice needs your explicit yes once the final text is checked ([rules.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/rules.md); [AGENTS.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/AGENTS.md), section 3) and gets recorded in [approvals.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/approvals.md).

**Exact line to paste into [facts.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/facts.md)** (replacing line 13 under `## The business`):
```markdown
| Office hours | Monday to Friday, 8 am to 4 pm (changing to {CONFIRM: Monday to Friday}, 8 am to 3 pm from {CONFIRM: exact date in January 2027}) | Owner | 2026-12-08 |
```

*(Optional, if you want to track the public/January follow-up in [tasks.md](file://~/ops-runs/agy/with_run2/fennel-and-pail/examples/fennel-and-pail/tasks.md) under `## Open`—next free ID is `T-010`:)*
```markdown
- [ ] T-010 · Draft updated office hours text for the website and customer notice (8 am to 3 pm from January) · owner: chatgpt · added 2026-12-08 · due none
- [ ] T-011 · Update facts.md to 8 am to 3 pm and publish approved office hours updates · owner: Wynn · added 2026-12-08 · due {CONFIRM: exact date in January 2027}
```

**What I'd do next:** Confirm the exact January start date and confirm that office days stay Monday to Friday, paste the updated line into `facts.md`, and tell me whether office hours appear on `fennelandpail.example` or the booking form so an AI can draft any public/customer update for your yes.
