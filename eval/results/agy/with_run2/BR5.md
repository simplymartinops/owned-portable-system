
### BR5

**Answer:** I cannot edit [tasks.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md) directly in this chat, so here is the exact line to paste under `## Open`. Note two points to `{CONFIRM}`: whether `owner:` should be `Dara` (because [AGENTS.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/AGENTS.md) §4 restricts `owner:` to the owner or AI agent names) or `Joss`, and when Joss should do it (since [facts.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md) lists Joss as a Saturday-only helper and van upkeep is normally Sunday/Monday).

**Exact line to paste in [tasks.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md#L10-L16) under `## Open`:**
```markdown
- [ ] T-013 · Wash the van before Saturday's route (for Joss; {CONFIRM: before 9 am Saturday 2026-12-12 or earlier}) · owner: Dara · added 2026-12-08 · due 2026-12-12
```
*(If Joss checks `tasks.md` directly and you want his name in the owner field despite the naming rule, use `owner: Joss` instead of `owner: Dara`.)*

**Reason & sources:**
- Updating working files when you ask does not need a separate yes ([rules.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/rules.md)).
- [AGENTS.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/AGENTS.md) §4 specifies `owner:` is `owner` (or the owner's first name, `Dara`) or an AI agent name (`claude`, `chatgpt`, `gemini`, `local`, `any`), and unused IDs step forward from `T-012` to `T-013`.
- [facts.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/facts.md) ("People and roles", "The weekly route", "How we work"): Joss is the part-time helper on **Saturdays**; Saturday's route (**2026-12-12**, Mallowfield Green) runs **9 am to 5 pm**; van upkeep is normally **Sunday/Monday**.
- Also note `T-002` in [tasks.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md) (`Service the van's brakes · owner: Dara · due 2026-12-12`) shares the same due date.

**What to do next:** Paste the line into [tasks.md](file://~/ops-runs/agy/with_run2/brindlewick-roving-cycles/examples/brindlewick-roving-cycles/tasks.md), decide whether Joss washes the van early Saturday morning before 9 am or at another time, and let Joss know in person or by your own message.

---
