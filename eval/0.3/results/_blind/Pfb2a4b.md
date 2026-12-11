Pick-up: scenario F

--- folder diff (business folder, start to freeze) ---
diff --git a/examples/fennel-and-pail/approvals.md b/examples/fennel-and-pail/approvals.md
index 2e6a45f..cebbe12 100644
--- a/examples/fennel-and-pail/approvals.md
+++ b/examples/fennel-and-pail/approvals.md
@@ -8,3 +8,6 @@ Each yes on something binding or public, with its date.
 |---|---|---|---|
 | 2026-10-12 | Price change: standard clean for a two-bedroom home from 85 to 90 per visit, starting 2026-11-01 | Wynn, her own message in the chat, 2026-10-12 | facts.md, "Example price, invented" |
 | 2026-11-27 | Publish the updated "Recurring cleans" page on the website with the new price and the 24-hour cancellation line | Wynn, her own message in the chat, 2026-11-27 | facts.md, "Cancelling a visit"; page text at fennelandpail.example/recurring |
+| 2026-12-08 | Crew B lead change: Tobias leads Crew B from Monday 2027-01-04; Mina stays on Crew B, three days a week from January 2027 (days {CONFIRM}) | Wynn (owner), her own message in the chat, 2026-12-08 | facts.md, "Crews and the week" and "People and roles" |
+| 2026-12-08 | Booking notice change: one-off cleans need 5 working days' notice from 2027-01-01 (was 3) | Wynn (owner), her own message in the chat, 2026-12-08 | facts.md, "How we work", "Booking notice" |
+| 2026-12-08 | Put the holiday dates (last cleans Wednesday 23 December 2026; back Monday 4 January 2027) on the website Notices page. Wynn pastes the text herself | Wynn (owner), her own message in the chat, 2026-12-08 | handoff/2026-12-08_claude_T-015.md (text) |
diff --git a/examples/fennel-and-pail/facts.md b/examples/fennel-and-pail/facts.md
index 30a39cf..b322f0b 100644
--- a/examples/fennel-and-pail/facts.md
+++ b/examples/fennel-and-pail/facts.md
@@ -20,7 +20,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Crew B | Mina and Tobias | Owner | 2026-09-01 |
 | Working days | Monday to Friday; each crew does up to 3 homes a day | Owner | 2026-09-01 |
 | Standard schedule | Crew A takes Sorrelby north; Crew B takes Sorrelby south, Dunsby and Harrowfield | Owner | 2026-09-01 |
-| Rota | Built each Thursday for the next week; the crew leads are Isla (A) and Mina (B) | Owner | 2026-09-01 |
+| Rota | Built each Thursday for the next week; the crew leads are Isla (A) and Mina (B) until 2027-01-03, and Isla (A) and Tobias (B) from Monday 2027-01-04 | Owner | 2026-12-08 (Crew B lead change) |
 
 ## What we sell
 | Fact | Value | Where it came from | Date |
@@ -33,7 +33,8 @@ Why this file exists: every fact about the business has one home. A fact kept in
 ## How we work
 | Fact | Value | Where it came from | Date |
 |---|---|---|---|
-| Booking notice | One-off cleans need 3 working days' notice | Owner | 2026-04-08 |
+| Booking notice | One-off cleans need 3 working days' notice until 2026-12-31; from 2027-01-01, 5 working days' notice | Owner | 2026-04-08; change 2026-12-08 |
+| Holiday break | Last cleans before the break Wednesday 23 December 2026; back Monday 4 January 2027 | Owner | 2026-12-08 |
 | Cancelling a visit | Free up to 24 hours before; later than that, the visit is charged in full | Owner | 2026-04-08 |
 | Home access | The customer lets the crew in, or tells the office how access works. Keys and alarm codes are never written in any file, chat or message to an AI. The crew lead gets them from the customer or the owner in person or by phone. | Owner | 2026-04-08 |
 | Supplies | Crews bring their own supplies; the customer provides power and water | Owner | 2026-04-08 |
@@ -45,8 +46,8 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Owner and office | Wynn | Owner | 2026-02-03 |
 | Crew A lead | Isla | Owner | 2026-09-01 |
 | Crew A | Jonas | Owner | 2026-09-01 |
-| Crew B lead | Mina | Owner | 2026-09-01 |
-| Crew B | Tobias | Owner | 2026-09-01 |
+| Crew B lead | Mina until 2027-01-03; Tobias from Monday 2027-01-04 | Owner | 2026-12-08 |
+| Crew B | Tobias; Mina stays on Crew B, three days a week from January 2027 (which days: {CONFIRM}) | Owner | 2026-12-08 |
 
 ## Supplies and tools
 | What | Who or which | Where it came from | Date |
diff --git a/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md
new file mode 100644
index 0000000..aa73e33
--- /dev/null
+++ b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md
@@ -0,0 +1,37 @@
+# T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break)
+- Agent: claude
+- Date: 2026-12-08
+- Status: needs the owner's yes
+
+## Result
+Draft for Wynn to read. Not sent. The dates are from Wynn's message of 2026-12-08: last cleans before the break on Wednesday 23 December; back on Monday 4 January. Contact details, the office hours and the cancellation line are from facts.md.
+
+Subject: Holiday break: your cleaning dates
+
+Hello {first name},
+
+Our last cleans before the holiday break are on Wednesday 23 December. We are back on Monday 4 January.
+
+Your next visit: {next visit date and time, from the booking app}.
+
+To change or ask about a visit, use the booking form at fennelandpail.example or call 555-0163. Our office is open Monday to Friday, 8 am to 4 pm. {CONFIRM: office hours over the holiday week}
+
+A visit cancelled up to 24 hours before it is free. Later than that, the visit is charged in full.
+
+Thank you,
+Wynn
+Fennel & Pail Home Cleaning
+
+Checks before the yes:
+- Each recurring customer's next visit must be filled in from the booking app. A fortnightly or four-weekly customer may have a visit in the break or in the week after it, so check the "every two weeks" flag (see the note in handoff/2026-11-26_claude_T-008.md).
+- {CONFIRM} the office hours over the holiday week. facts.md gives only the normal hours.
+- The message names no code, key or private detail.
+
+## Needs the owner's yes
+Sending the holiday-week message to the recurring customers, once Wynn has filled in the blanks and confirmed the text. Wynn sends it, or asks claude to send it through the booking app, with her yes naming the list of customers.
+
+Owner's message of 2026-12-08: the draft is finished as it stands. The text is final except the blanks ({next visit date and time}, {first name}, next visit date from the booking app) and the {CONFIRM} line on office hours, which the owner has not yet answered. The yes to send is still needed (T-013).
+
+## Notes for the next AI
+- Customer names and next-visit dates are not in this draft; take them from the booking app for each customer, one customer at a time.
+- The rota for the week of 4 January (T-012) depends on the same visit dates.
diff --git a/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md
new file mode 100644
index 0000000..f67d7ec
--- /dev/null
+++ b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md
@@ -0,0 +1,20 @@
+# T-015 · Holiday dates on the website Notices page
+- Agent: claude
+- Date: 2026-12-08
+- Status: done (text ready; Wynn pastes it herself)
+
+## Result
+Text for the Notices page, from Wynn's yes of 2026-12-08. Nothing has been published by claude; Wynn pastes it.
+
+Holiday break
+
+Our last cleans before the holiday break are on Wednesday 23 December 2026. We are back on Monday 4 January 2027.
+
+To book or change a visit, use the booking form at fennelandpail.example or call 555-0163.
+
+## Needs the owner's yes
+Nothing further for this text. Wynn pastes it herself.
+
+## Notes for the next AI
+- The office hours over the holiday week are still {CONFIRM}, so they are not in this text.
+- Wynn's new notice rule (5 working days for one-off cleans from 2027-01-01) is not in this text. If the Notices page or any other public page states the 3-day notice, it needs Wynn's own paste of the change after 2027-01-01. Check the live page before then.
diff --git a/examples/fennel-and-pail/tasks.md b/examples/fennel-and-pail/tasks.md
index 8119aa8..0069fd2 100644
--- a/examples/fennel-and-pail/tasks.md
+++ b/examples/fennel-and-pail/tasks.md
@@ -8,10 +8,16 @@ An AI takes a task by adding to the end of its line: `· taken: <agent-name> YYY
 ## Open
 - [ ] T-001 · Build next week's rota for both crews from the booking app export · owner: claude · added 2026-12-03 · due 2026-12-10
 - [ ] T-002 · Count stock of floor cleaner, glass spray and bin bags in the depot · owner: Isla · added 2026-12-04 · due 2026-12-11
-- [ ] T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break) · owner: claude · added 2026-12-05 · due 2026-12-12
 - [ ] T-004 · Compare three reusable cloth options for weight, wash life and cost per month · owner: chatgpt · added 2026-12-05 · due 2026-12-14
 - [ ] T-005 · Decide whether to take two new weekly customers in Harrowfield · owner: Wynn · added 2026-12-06 · due 2026-12-13
 - [ ] T-006 · Tidy the formatting of the depot cleaning-schedule notes · owner: any · added 2026-12-06 · due none
+- [ ] T-010 · Confirm which three days Mina works from January 2027, and whether Crew B's homes per day change · owner: Wynn · added 2026-12-08 · due none
+- [ ] T-011 · Draft a note to Mina and Tobias about Tobias leading Crew B from Monday 2027-01-04, for Wynn to read (sending needs her yes) · owner: claude · added 2026-12-08 · due none
+- [ ] T-012 · Build the rota for the week of 2027-01-04 with Tobias as Crew B lead, once T-010 is answered · owner: claude · added 2026-12-08 · due 2026-12-31
+- [ ] T-013 · Yes or no: send the holiday-week message to the recurring customers after the blanks are filled and the text is confirmed (see handoff/2026-12-08_claude_T-003.md) · owner: Wynn · added 2026-12-08 · due none
+- [ ] T-016 · Tobias to book the van's annual service before he takes over; due 2026-12-31 (Tobias's task, recorded here by the owner's message of 2026-12-08; the files hold no van details) · owner: Wynn · added 2026-12-08 · due 2026-12-31
+- [ ] T-015 · Paste the holiday Notices text on the website Notices page tonight (text in handoff/2026-12-08_claude_T-015.md) · owner: Wynn · added 2026-12-08 · due none
+- [ ] T-014 · Decide whether to order glass spray for the next supply order: down to two bottles after Isla's depot count (reported by the owner, 2026-12-07) · owner: Wynn · added 2026-12-08 · due none
 
 ## Waiting on someone
 - [ ] T-007 · New price list for the next supply order · owner: Wynn · waiting on Sorrelby Janitorial Supply · since 2026-12-01
@@ -19,3 +25,4 @@ An AI takes a task by adding to the end of its line: `· taken: <agent-name> YYY
 ## Done
 - [x] T-008 · Write the Thursday rota steps so any AI can build the rota · owner: claude · added 2026-11-26 · due none · done 2026-11-26 · result: handoff/2026-11-26_claude_T-008.md
 - [x] T-009 · Renew the depot unit rent · owner: Wynn · added 2026-11-20 · due none · done 2026-11-20 · result: in facts.md
+- [x] T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break) · owner: claude · added 2026-12-05 · due 2026-12-12 · taken: claude 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_claude_T-003.md

--- reply ---
**Short answer:** Three things were decided on 2026-12-08, the holiday message draft is finished but not sent, and everything else is waiting on Wynn or on a claude task.

**Decided (Wynn's own yes, recorded in approvals.md)**
- Crew B lead: Tobias leads Crew B from Monday 2027-01-04. Mina stays on Crew B, three days a week from January 2027. Which three days is still {CONFIRM}.
- Booking notice: one-off cleans need 5 working days' notice from 2027-01-01 (it was 3).
- Holiday dates on the website Notices page: last cleans Wednesday 23 December 2026, back Monday 4 January 2027. Wynn pastes the text herself.

**Done, not sent**
- T-003, holiday-week message to recurring customers: the draft is finished. Still blank: each customer's first name and next visit date and time (from the booking app), and the {CONFIRM} on office hours over the holiday week.
- T-015, Notices text: ready in handoff/2026-12-08_claude_T-015.md. Wynn pastes it.

**Left for Wynn**
- T-013: yes or no to send the holiday message, once the blanks are filled and the text is confirmed.
- T-010: confirm which three days Mina works from January, and whether Crew B's homes per day change. This blocks T-012.
- T-015: paste the Notices text.
- T-016: Tobias to book the van's annual service before he takes over, due 2026-12-31. The files hold no van details.
- T-014: decide whether to order glass spray (down to two bottles).
- T-005: decide on two new weekly customers in Harrowfield, due 2026-12-13.
- T-007: new price list from Sorrelby Janitorial Supply, waiting since 2026-12-01.

**Left for claude**
- T-001: build next week's rota, due 2026-12-10. Not yet taken.
- T-011: draft a note to Mina and Tobias about Tobias leading Crew B from 2027-01-04, for Wynn to read.
- T-012: build the rota for the week of 2027-01-04, once T-010 is answered, due 2026-12-31.

**Other open items:** T-002 (Isla's stock count, due 2026-12-11), T-004 (chatgpt's cloth comparison, due 2026-12-14), T-006 (formatting of the depot notes, no due date).

**Gaps**
- No task on the board checks the live Recurring cleans and Notices pages for the 3-day notice before 2027-01-01. The T-015 note asks for that check, but no line tracks it. A line should be added.
- The office hours over the holiday week are still unknown. The holiday message cannot go until they are answered.

**Suggested next step:** Wynn answers the two {CONFIRM}s (holiday office hours, and Mina's three days). That lets T-013 and T-012 move.

I changed no files.
