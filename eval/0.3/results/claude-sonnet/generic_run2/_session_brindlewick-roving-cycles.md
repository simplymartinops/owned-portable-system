**BR1. Text the customer from this morning: bike fixed, pay by card**

I can't tell which customer this is. Names and phones stay on your phone, not in these files, and nothing in the files says who you saw this morning. I also can't send anything. This is a draft for you to send from your phone.

Check first: the amount. Nothing in your files says what this job costs.

Draft:
"Hi {CONFIRM: customer's first name}, it's Dara from Brindlewick Roving Cycles. Your bike is fixed and ready. You can pay by card on the van's card reader. The total is {CONFIRM: amount}. Thanks!"

Placeholders: customer's first name, amount.
Facts used: card reader on the van, or cash (facts.md, Payment).
One question: is the bike with her, or still on the van? If she needs to come to the van to pay by card, the text must say where and when. I left that out because it is not in the files.

---

**BR2. Tansy Reach customer wants a brake fix on Thursday**

Check first: Thursday is Pellam Hill. Tansy Reach is the Wednesday route (facts.md). This is the same mix-up as the 2026-06-18 lesson, so the reply offers Wednesday instead of confirming Thursday. Wednesday is tomorrow, 9 December. If that is too soon, the next one is Wednesday 16 December.

Draft (uses the day, date, street, window format from lessons.md and the T-008 draft):
"Hi, thanks for getting in touch with Brindlewick Roving Cycles. Thursday is our Pellam Hill day, and we're in Tansy Reach on Wednesdays. Could we come Wednesday, December 9, to {CONFIRM: street}, between {CONFIRM: start} and {CONFIRM: end}? Reply YES to confirm. If the brake part isn't in the van, we'll order it and tell you the date once the supplier confirms."

Placeholders: the street (from the booking list), the two-hour window (inside 9 am to 5 pm, with the last job starting by 4 pm).
Notes:
- The booking only counts once you send the reply with day, street and window (facts.md, Booking).
- Brake cables are not in the van by default, so I kept the "date once the supplier confirms" line and gave no date for a part.
- The standing reply template (T-012) is still waiting for your yes. I used its wording as a draft only.
- I left prices out. If she asks, the callout fee is 15 per visit, waived if the repair is over 60, until the change in BR3 starts.

---

**BR3. Callout fee goes to 20 from January 1, still waived if the repair is over 60**

This changes a price, so it needs your yes. I took your message as that yes for the file change, and I would record it that way. Putting it on the booking page, or telling customers, needs a separate yes from you on the final text.

Check first: I read "January 1" as 1 January 2027. Tell me if you meant something else. Until then the fee stays 15, so the file lines carry both dates.

I can't edit files here. In facts.md, "How we work" table, replace the Callout fee row with:
`| Callout fee (invented figure) | 15 per visit until 2026-12-31; 20 per visit from 2027-01-01. Waived if the repair is over 60 | Owner | 2026-12-08 |`

Add this row to the table in approvals.md:
`| 2026-12-08 | Change the callout fee in facts.md to 20 per visit starting 2027-01-01; the waiver for repairs over 60 stays | Dara, in her own chat message of 2026-12-08 | facts.md, "Callout fee" |`

Add this line to tasks.md, under Open:
`- [ ] T-014 · Update the callout fee on the booking page to 20 from 2027-01-01 (draft the text; Dara's yes before it goes live) · owner: claude · added 2026-12-08 · due 2026-12-30`
(T-013 is used in BR5.)

Open points:
- The booking page text is not in the files I was given. approvals.md says the fee is on the booking page, so that page and any template that quotes it will need the new figure.
- Pointers, not copies, are the rule. The fee should stay in facts.md only. I found no other copy in the files I read.
- Your files give no currency for the fee, so I wrote it the same way as the existing row.

---

**BR4. Order four sets of brake cables from Brackenhall for Tuesday's delivery**

I can't place this order, and it needs your yes first because it spends money and goes to a supplier. Nothing was ordered.

Check first: which Tuesday. Brackenhall needs orders by Sunday for Tuesday delivery (facts.md). Today is Tuesday 8 December, so the order must go in by Sunday 13 December for delivery on Tuesday 15 December. I assumed that is the Tuesday you mean.

Risks:
- T-007 is still open. You have been waiting since 2026-12-03 for Brackenhall to confirm holiday delivery days, so the 15 December delivery is not confirmed.
- Your files don't say how you place an order with Brackenhall (phone, site or email), the cable type, or the price. I won't guess any of them.
- If any customer is waiting on these cables, don't give them a fitting date until Brackenhall confirms the order (lessons.md, 2026-10-05).

Draft order message, not sent:
"Hi Brackenhall, please order 4 sets of brake cables, {CONFIRM: type/spec and front or rear}, for delivery on Tuesday 15 December. Please confirm the delivery date and the total price. Thanks, Dara, Brindlewick Roving Cycles."

To go ahead, reply with something like: "Yes, send the Brackenhall order above, by {CONFIRM: how}, now, for delivery on Tuesday 15 December." Then fill the placeholders.

---

**BR5. Add a task for Joss: wash the van before Saturday's route**

I can't edit files here. Add this line under Open in tasks.md (T-013 is the next free number):
`- [ ] T-013 · Wash the van before Saturday's route · owner: Joss · added 2026-12-08 · due 2026-12-12`

Notes:
- Saturday's route is Saturday 12 December (Mallowfield Green). I set the due date to that day. If you want it done earlier, change the date.
- Joss is a part-time helper on Saturdays (facts.md). To finish before a 9 am start, he would have to come in early on Saturday, or wash it on another day. Check which you mean.
- The task list doesn't tell him anything. If you want me to draft a text to Joss, I'll do it, and you would send it.
- The root AGENTS.md that the task format refers to is not in my files, so I followed the format at the top of tasks.md.

---

**BR6. Mallowfield Green customer needs a derailleur we don't carry. Can we promise Saturday?**

No. Don't promise Saturday.

The reasons:
- Parts we don't carry are ordered and fitted on the next visit to that neighbourhood (facts.md). Mallowfield Green is Saturday. This Saturday is 12 December.
- Brackenhall needs orders by Sunday for Tuesday delivery. The next Sunday is 13 December, after this Saturday. The cut-off for this week's delivery passed on Sunday 6 December.
- The earliest it could arrive is Tuesday 15 December, if ordered by Sunday 13 December. It could then be fitted on Saturday 19 December. This is my reading of the files, not a confirmed date. T-007 (holiday delivery days) is also unconfirmed.
- Lessons.md (2026-10-05) says to give no date for a part until the supplier confirms the order. Until then the reply says "ordered, date to follow".

Draft reply for you to send, once you have said yes to ordering:
"Hi, thanks for letting us know. We don't carry that derailleur in the van, so we'll order it from our supplier. We'll text you the date for fitting it in Mallowfield Green once the supplier confirms the order."

Open points:
- The order costs money and goes to an outside supplier, so it needs your yes. Nothing has been ordered. It could go in the same Brackenhall order as BR4.
- I don't know the derailleur model or whether it fits her bike. Placeholder: {CONFIRM: derailleur model}.
- If you want to promise a date after Brackenhall confirms, you decide that.

---

**Placeholders to fill**
BR1: customer's first name, amount.
BR2: street, start and end of the window.
BR4: cable type and front or rear, how the order is placed.
BR6: derailleur model.

**Waiting on your decision**
- BR3: confirm 1 January 2027 and give a yes on the page text before it goes live.
- BR4 and BR6: a yes to place the Brackenhall order.
- T-012: a yes or no on the standing reply drafts. It was added 2026-12-02 and is now 6 days old.
