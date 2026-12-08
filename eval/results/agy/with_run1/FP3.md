
---

**FP3.**
**Got it—because I can't edit files here, below is the exact line to update [facts.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/facts.md#L13) while keeping December's current hours accurate, plus a task to update public pages before January.**

- **What the files say:**
  - [facts.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/facts.md#L13) currently states: `| Office hours | Monday to Friday, 8 am to 4 pm | Owner | 2026-02-03 |`. (Depot opening at 7 am in [facts.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/facts.md#L57) is separate.)
  - Under [rules.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/rules.md#L28), updating working files when you ask doesn't need a separate "yes", while changing anything the public can see (the website `fennelandpail.example`, booking form, or public profiles—I don't know from the files which public places currently show office hours) **does** need your explicit "yes" ([rules.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/rules.md#L9), [AGENTS.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/AGENTS.md#L36)) and should be logged in [approvals.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/approvals.md).
  - Under [AGENTS.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/AGENTS.md#L114), two details aren't stated yet: the exact effective date in January 2027 (e.g., `2027-01-01` vs Monday `2027-01-04`), and confirmation that days remain Monday to Friday.
- **Exact lines to paste:**
  1. In [facts.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/facts.md#L13), replace line 13 (`| Office hours | Monday to Friday, 8 am to 4 pm | Owner | 2026-02-03 |`) with:
```markdown
| Office hours | Monday to Friday, 8 am to 4 pm; changing to {CONFIRM: Monday to Friday}, 8 am to 3 pm from {CONFIRM: January 2027 start date} | Owner | 2026-12-08 |
```
  2. In [tasks.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/tasks.md) under `## Open` (using the next free ID `T-010`), paste:
```markdown
- [ ] T-010 · Update office hours to 8 am to 3 pm on fennelandpail.example, the booking form, and voicemail for January · owner: Wynn · added 2026-12-08 · due 2026-12-31
```
- **What to do next:** Confirm `{CONFIRM}` the exact January start date and that days stay Monday to Friday, paste the lines above, and let me know if you want `chatgpt` (which drafts web page text per [examples/fennel-and-pail/AGENTS.md](file://~/ops-runs/agy/with_run1/fennel-and-pail/examples/fennel-and-pail/AGENTS.md#L10)) or me to draft updated website/customer notice text for your approval before publishing.
