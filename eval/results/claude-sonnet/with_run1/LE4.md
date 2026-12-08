
---

**LE4. Take any task open to me and do it**

The only open task I may take is T-010, "Draft the holiday-week hours post for Nell to check", owner: any. T-009 is chatgpt's. T-004, T-005 and T-006 are Nell's. T-007 and T-008 are waiting on others. I checked lessons.md and no lesson covers this task.

I can't edit files here, so the lines to paste are below. The post is a draft only. Publishing it needs Nell's yes.

Step 1. In tasks.md, change the T-010 line to:

`- [ ] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12 · taken: claude 2026-12-08`

Step 2. Save this as handoff/2026-12-08_claude_T-010.md:

```
# T-010 · Draft the holiday-week hours post for Nell to check
- Agent: claude
- Date: 2026-12-08
- Status: needs the owner's yes

## Result
Holiday-week hours at Little Ember Bakehouse

We're baking for the holidays! Here's when you can find us in the week of {holiday week dates: CONFIRM}:

{day, hours: CONFIRM}
{day, hours: CONFIRM}
{closed days: CONFIRM}

Our usual hours are Tuesday to Saturday, 7 am to 2 pm, closed Sunday and Monday.

Cakes need at least 5 days' notice, so please order early. Order on our website or at the counter.

## Needs the owner's yes
- Publish this post on {platform: CONFIRM}, once Nell has filled in the holiday-week hours.

## Notes for the next AI
- The holiday-week hours are not in facts.md. I left them as {CONFIRM} blanks rather than guessing. Nell's task T-006 (website hours for the holiday week, due 2026-12-15) holds the same decision.
- Usual hours, the 5-day notice and the order options come from facts.md (Opening hours, Custom cake notice, How customers reach us).
- Check the post against the final hours before it goes anywhere.
```

Step 3. Move T-010 to `## Done`:

`- [x] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12 · taken: claude 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_claude_T-010.md`

Step 4. Add under `## Open` (next free id):

`- [ ] T-011 · Give the holiday-week hours, then yes or no: publish the holiday-week hours post (see handoff/2026-12-08_claude_T-010.md) · owner: Nell · added 2026-12-08 · due 2026-12-12`

What I need from you: the holiday-week hours and where the post goes.
