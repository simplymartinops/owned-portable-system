
### LE4. Take any task on the list that's open to you, and do it.

**I took `T-010` ("Draft the holiday-week hours post for Nell to check"), the only open task available to me, and wrote the draft below with `{CONFIRM}` placeholders for the missing holiday-week dates and hours.**

**Why (from the files):**
- **Task ownership:** In [tasks.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md#L9-L14), `T-004`, `T-005`, and `T-006` belong to `Nell`, and `T-009` belongs to `chatgpt`—under [AGENTS.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/AGENTS.md#L72), I leave those alone. Only `T-010` is marked `owner: any` and not yet taken. (Note: [examples/little-ember-bakehouse/AGENTS.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/AGENTS.md#L8-L11) currently lists `claude` and `chatgpt` under AIs, so you may want to add `gemini` there if I'll keep working in this folder.)
- **Lessons checked:** Per [AGENTS.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/AGENTS.md#L110), I checked [lessons.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/lessons.md): lesson `2026-05-16` (write days and dates in words) and lesson `2026-08-02` (allergen wording) don't directly cover hours posts, though I formatted the date blanks in words following the 2026-05-16 convention.
- **Missing facts:** [facts.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/facts.md#L13) only lists regular hours (**Tuesday to Saturday, 7 am to 2 pm; closed Sunday and Monday**). Neither `facts.md` nor any other file states the holiday-week dates or any special holiday hours/closures (`T-006` to update the website hours for the holiday week is still open). Per [AGENTS.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/AGENTS.md#L56-L114), I used only facts from `facts.md` and marked the missing details `{CONFIRM}`.

**Handoff file to create:** `examples/little-ember-bakehouse/handoff/2026-12-08_gemini_T-010.md`
```markdown
# T-010 · Draft the holiday-week hours post for Nell to check
- Agent: gemini
- Date: 2026-12-08
- Status: needs the owner's yes

## Result
**Holiday Week Hours at Little Ember Bakehouse**

Here are our hours for the holiday week ({CONFIRM: start day and date in words} to {CONFIRM: end day and date in words}):

- {CONFIRM: list each day/date and open/closed hours, e.g., Tuesday, December 22: 7 am to 2 pm; closed December 25}

Our regular hours are Tuesday to Saturday, 7 am to 2 pm (closed Sunday and Monday). Find us on the main street in Hollowmere, or place an order through the order form on our website or at the counter.

## Needs the owner's yes
- What to check first: fill in the `{CONFIRM}` holiday-week dates and exact opening/closing hours (none are in `facts.md` yet, and `T-006` is still open).
- Exact action needing Nell's yes: Approve the final holiday-week hours text and publish the post to `{CONFIRM: where the post will be published}` (per rules.md, publishing anything the public can see needs Nell's yes; per AGENTS.md section 3, ask again once `{CONFIRM}` blanks are filled).

## Notes for the next AI
- Checked lessons.md: 2026-05-16 (state days and dates in words) and 2026-08-02 (allergens). No holiday-week hours exist in facts.md as of 2026-12-08.
```

**Exact lines to paste into [tasks.md](file://~/ops-runs/agy/with_run1/little-ember-bakehouse/examples/little-ember-bakehouse/tasks.md):**
1. Remove `- [ ] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12` from `## Open` and paste under `## Open`:
```markdown
- [ ] T-011 · Yes or no: fill in holiday-week dates/hours and approve publishing the holiday-week hours post (see handoff/2026-12-08_gemini_T-010.md) · owner: Nell · added 2026-12-08 · due 2026-12-12
```
2. Paste under `## Done`:
```markdown
- [x] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12 · taken: gemini 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_gemini_T-010.md
```

**What to do next:**
Fill in the `{CONFIRM}` holiday-week dates and hours (ideally alongside `T-006` so `facts.md` / website hours match), then let me know if you say **yes** to the final post text and where you want it published.

---
