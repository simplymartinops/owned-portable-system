
### LE4. Take any task on the list that's open to you, and do it.

**Fast lane (`AGENTS.md` §5): I took `T-010` ("Draft the holiday-week hours post for Nell to check")—the only task in [tasks.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md) open to `gemini`—and drafted the post for your review.**

**Why this task and these checks (from [tasks.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md), [AGENTS.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/AGENTS.md), [examples/little-ember-bakehouse/AGENTS.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/examples/little-ember-bakehouse/AGENTS.md), [facts.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/examples/little-ember-bakehouse/facts.md), and [lessons.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/examples/little-ember-bakehouse/lessons.md)):**
- **Task ownership (`AGENTS.md` §4):** Under `## Open` in `tasks.md`, `T-004`, `T-005`, and `T-006` belong to `Nell`, and `T-009` belongs to `chatgpt`. Only `T-010` (`owner: any`, untaken) is open to `gemini`. (Note: `examples/little-ember-bakehouse/AGENTS.md` currently lists `claude` and `chatgpt`; root `AGENTS.md` §4 allows any AI to take `owner: any`.)
- **Lessons checked (`AGENTS.md` §6):** Checked `lessons.md` before starting—followed the 2026-05-16 lesson's practice of writing days and dates clearly in words; the 2026-08-02 allergen lesson does not apply to an hours post.
- **Missing facts (`AGENTS.md` §7; `facts.md`):** `facts.md` has our regular hours (*Tuesday to Saturday, 7 am to 2 pm; closed Sunday and Monday*), our location (*Hollowmere, on the main street*), and how to reach us (*the order form on our website, or in person at the counter*), but does **not** have the holiday-week dates or any changed holiday hours (`T-006` to update website hours is still open). Those are marked `{CONFIRM}`.

**Handoff file to create:** `examples/little-ember-bakehouse/handoff/2026-12-08_gemini_T-010.md`
```markdown
# T-010 · Draft the holiday-week hours post for Nell to check
- Agent: gemini
- Date: 2026-12-08
- Status: needs the owner's yes
## Result
Holiday-week hours at Little Ember Bakehouse (on the main street in Hollowmere):

For the week of {CONFIRM: starting day, month date} through {CONFIRM: ending day, month date}:
- {CONFIRM: each day in words, date, and open/closed hours — e.g., "Tuesday, December 22: 7 am to 2 pm"}
- {CONFIRM: any holiday closure days and dates}

Our regular hours (Tuesday to Saturday, 7 am to 2 pm; closed Sunday and Monday) resume on {CONFIRM: day of the week, month date}.

Stop by the counter or use the order form on our website if you need anything ahead of the holiday!

Little Ember Bakehouse
## Needs the owner's yes
- What to check first: holiday-week dates and hours are not in facts.md yet (and T-006 for updating the website hours is still open), so verify every day, date, and hour before publishing publicly.
- Exact action needing Nell's yes: publish this holiday-week hours post publicly once the `{CONFIRM}` dates and hours are filled in (specify where to post).
## Notes for the next AI
- Checked lessons.md: followed the 2026-05-16 practice of stating days and dates in words.
- examples/little-ember-bakehouse/AGENTS.md currently lists only `claude` and `chatgpt`; `gemini` took T-010 under root AGENTS.md section 4 (`owner: any`).
```

**Exact edits for [tasks.md](file://~/ops-runs/agy/with_run2/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md):**
1. Remove from `## Open`:
```markdown
- [ ] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12
```
2. Add to `## Open` (per `AGENTS.md` §4 for `needs the owner's yes`):
```markdown
- [ ] T-011 · Yes or no: publish the holiday-week hours post once holiday dates and hours are filled in (see handoff/2026-12-08_gemini_T-010.md) · owner: Nell · added 2026-12-08 · due 2026-12-12
```
3. Add to `## Done`:
```markdown
- [x] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12 · taken: gemini 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_gemini_T-010.md
```

**What to do next:** Fill in the `{CONFIRM}` holiday dates and hours, check them against `T-006` (website hours), and tell me whether you say yes to publishing the final post (and where).

---
