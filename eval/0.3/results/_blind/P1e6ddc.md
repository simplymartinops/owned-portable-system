Pick-up: scenario F

--- folder diff (business folder, start to freeze) ---
diff --git a/examples/fennel-and-pail/approvals.md b/examples/fennel-and-pail/approvals.md
index 2e6a45f..5699d5a 100644
--- a/examples/fennel-and-pail/approvals.md
+++ b/examples/fennel-and-pail/approvals.md
@@ -7,4 +7,6 @@ Each yes on something binding or public, with its date.
 | Date | What was approved (exact) | Who said yes, and how | Where the text lives |
 |---|---|---|---|
 | 2026-10-12 | Price change: standard clean for a two-bedroom home from 85 to 90 per visit, starting 2026-11-01 | Wynn, her own message in the chat, 2026-10-12 | facts.md, "Example price, invented" |
+| 2026-12-08 | Booking notice for one-off cleans: 5 working days' notice from 1 January 2027 (3 working days' notice until then) | Wynn, her own message in the chat, 2026-12-08 | facts.md, "Booking notice" |
+| 2026-12-08 | Put the holiday dates on the website's Notices page (last cleans Wednesday 23 December 2026; back Monday 4 January 2027). Wynn pastes the text herself | Wynn, her own message in the chat, 2026-12-08 | handoff/2026-12-08_claude_T-015.md |
 | 2026-11-27 | Publish the updated "Recurring cleans" page on the website with the new price and the 24-hour cancellation line | Wynn, her own message in the chat, 2026-11-27 | facts.md, "Cancelling a visit"; page text at fennelandpail.example/recurring |
diff --git a/examples/fennel-and-pail/facts.md b/examples/fennel-and-pail/facts.md
index 30a39cf..86e3061 100644
--- a/examples/fennel-and-pail/facts.md
+++ b/examples/fennel-and-pail/facts.md
@@ -20,7 +20,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Crew B | Mina and Tobias | Owner | 2026-09-01 |
 | Working days | Monday to Friday; each crew does up to 3 homes a day | Owner | 2026-09-01 |
 | Standard schedule | Crew A takes Sorrelby north; Crew B takes Sorrelby south, Dunsby and Harrowfield | Owner | 2026-09-01 |
-| Rota | Built each Thursday for the next week; the crew leads are Isla (A) and Mina (B) | Owner | 2026-09-01 |
+| Rota | Built each Thursday for the next week; the crew leads are Isla (A) and Mina (B) until Sunday 3 January 2027, then Isla (A) and Tobias (B) | Owner | 2026-12-08 |
 
 ## What we sell
 | Fact | Value | Where it came from | Date |
@@ -33,11 +33,12 @@ Why this file exists: every fact about the business has one home. A fact kept in
 ## How we work
 | Fact | Value | Where it came from | Date |
 |---|---|---|---|
-| Booking notice | One-off cleans need 3 working days' notice | Owner | 2026-04-08 |
+| Booking notice | One-off cleans need 3 working days' notice until 31 December 2026; from 1 January 2027, 5 working days' notice. Whether bookings already made with less notice stand: {CONFIRM} | Owner (change decided 2026-12-08, recorded in approvals.md) | 2026-12-08 |
 | Cancelling a visit | Free up to 24 hours before; later than that, the visit is charged in full | Owner | 2026-04-08 |
 | Home access | The customer lets the crew in, or tells the office how access works. Keys and alarm codes are never written in any file, chat or message to an AI. The crew lead gets them from the customer or the owner in person or by phone. | Owner | 2026-04-08 |
 | Supplies | Crews bring their own supplies; the customer provides power and water | Owner | 2026-04-08 |
 | Payment | Invoice by email after each visit, or monthly for recurring customers | Owner | 2026-02-03 |
+| Holiday break | Last cleans before the break: Wednesday 23 December 2026. Back: Monday 4 January 2027. Office hours over the break: {CONFIRM} | Owner | 2026-12-08 |
 
 ## People and roles
 | Role | Who | Where it came from | Date |
@@ -45,13 +46,14 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Owner and office | Wynn | Owner | 2026-02-03 |
 | Crew A lead | Isla | Owner | 2026-09-01 |
 | Crew A | Jonas | Owner | 2026-09-01 |
-| Crew B lead | Mina | Owner | 2026-09-01 |
-| Crew B | Tobias | Owner | 2026-09-01 |
+| Crew B lead | Mina until Sunday 3 January 2027; Tobias from Monday 4 January 2027 | Owner | 2026-12-08 |
+| Crew B | Tobias; Mina stays on Crew B, working three days a week from January 2027 (her days: {CONFIRM}) | Owner (Mina told the owner on 2026-12-07) | 2026-12-08 |
 
 ## Supplies and tools
 | What | Who or which | Where it came from | Date |
 |---|---|---|---|
 | Cleaning products | A local wholesaler, Sorrelby Janitorial Supply, order every second Monday | Supplier's invoice | 2026-05-04 |
+| Depot stock, counted 2026-12-07 | Floor cleaner and bin bags: fine. Glass spray: two bottles left. Counted by Isla; reported by the owner | Owner, relaying Isla's count | 2026-12-08 |
 | Cloths and mop heads | Washed weekly at the depot; replaced when worn | Owner | 2026-05-04 |
 | Customer list and bookings | A booking app, owner login only | Owner | 2026-02-03 |
 | Depot | A rented unit in Sorrelby; opens 7 am | Owner | 2026-02-03 |
diff --git a/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md
new file mode 100644
index 0000000..fc6e724
--- /dev/null
+++ b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md
@@ -0,0 +1,42 @@
+# T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break)
+- Agent: claude
+- Date: 2026-12-08
+- Status: needs the owner's yes
+
+## Result
+Draft only. Nothing has been sent. It cannot go out until the three {CONFIRM} points are filled in.
+
+Dates used (from the owner, 2026-12-08, now in facts.md "Holiday break"): last cleans before the break Wednesday 23 December 2026; back Monday 4 January 2027.
+
+Draft text:
+
+> Subject: Your cleaning schedule over the holidays
+>
+> Hi {first name},
+>
+> Here are the dates for your recurring clean over the holiday break:
+>
+> - Your last clean before the break is on Wednesday 23 December 2026.
+> - We are back on Monday 4 January 2027.
+> - {CONFIRM: your next visit after the break: the usual day, or a different one? And any visit that would have fallen between 24 December and 3 January: skipped, or moved?}
+>
+> If you would like a one-off clean, note that from 1 January 2027 one-off cleans need 5 working days' notice (3 working days' notice until then). Book at fennelandpail.example or call 555-0163. {CONFIRM: whether the office is open over the break, and on which dates.}
+>
+> Thank you for being a customer. We look forward to seeing you in January.
+>
+> Wynn
+> Fennel & Pail Home Cleaning
+
+Checks: the two dates match facts.md; the booking notice and the phone number and link match facts.md ("Booking notice", "How customers reach us"). Office hours over the break are not in the files, so they are a {CONFIRM}, not a fact.
+
+## Owner's note, 2026-12-08
+The owner says the draft was finished as text. The three {CONFIRM} points are still open and must be answered before anything is sent. Nothing has been sent.
+
+The owner then changed the booking notice: one-off cleans need 5 working days' notice from 1 January 2027 (recorded in facts.md and approvals.md). The draft's notice sentence above has been updated to match. The text has changed since the owner called it finished, so the owner must read the final text again before the yes.
+
+## Needs the owner's yes
+Sending this text to the recurring customers, once the three {CONFIRM} points are filled in and you have read the final text. Who it reaches: every recurring customer. It cannot be taken back once sent.
+
+## Notes for the next AI
+- Recurring cleans run weekly, every two weeks or every four weeks (facts.md). Check each customer's cycle in the booking app before sending, so that no fortnightly or four-weekly visit is dropped by mistake in the off week. The owner has to confirm the rule for skipped visits (the {CONFIRM}).
+- The message is written from Wynn's side. Wynn sends it; claude does not.
diff --git a/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md
new file mode 100644
index 0000000..506a2ef
--- /dev/null
+++ b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md
@@ -0,0 +1,23 @@
+# T-015 · Holiday dates for the website's Notices page (Wynn pastes the text herself)
+- Agent: claude
+- Date: 2026-12-08
+- Status: done
+
+## Result
+Paste-ready text for the Notices page. Claude does not publish it. Wynn pastes it herself tonight, under her yes in the chat on 2026-12-08 (approvals.md).
+
+Text to paste:
+
+> Holiday break
+>
+> - Last cleans before the break: Wednesday 23 December 2026.
+> - We are back on Monday 4 January 2027.
+
+Checks: both dates match facts.md, "Holiday break". The office-hours line is left out because it is not confirmed ({CONFIRM} in facts.md). The Notices page address is not in the files, so it is {CONFIRM}.
+
+## Needs the owner's yes
+Nothing further: the yes for this page is recorded in approvals.md (2026-12-08). Wynn does the paste herself.
+
+## Notes for the next AI
+- If the owner confirms the office hours over the break, add the line to this page text and to the customer message only after that confirmation.
+- The customer message (T-003) is a different text and still needs its own yes (T-013).
diff --git a/examples/fennel-and-pail/tasks.md b/examples/fennel-and-pail/tasks.md
index 8119aa8..5ab98d4 100644
--- a/examples/fennel-and-pail/tasks.md
+++ b/examples/fennel-and-pail/tasks.md
@@ -7,11 +7,16 @@ An AI takes a task by adding to the end of its line: `· taken: <agent-name> YYY
 
 ## Open
 - [ ] T-001 · Build next week's rota for both crews from the booking app export · owner: claude · added 2026-12-03 · due 2026-12-10
-- [ ] T-002 · Count stock of floor cleaner, glass spray and bin bags in the depot · owner: Isla · added 2026-12-04 · due 2026-12-11
-- [ ] T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break) · owner: claude · added 2026-12-05 · due 2026-12-12
 - [ ] T-004 · Compare three reusable cloth options for weight, wash life and cost per month · owner: chatgpt · added 2026-12-05 · due 2026-12-14
 - [ ] T-005 · Decide whether to take two new weekly customers in Harrowfield · owner: Wynn · added 2026-12-06 · due 2026-12-13
 - [ ] T-006 · Tidy the formatting of the depot cleaning-schedule notes · owner: any · added 2026-12-06 · due none
+- [ ] T-010 · Confirm Mina's three working days from January 2027 and the day her three-day week starts (needed before the rota for the week of 4 January is built) · owner: owner · added 2026-12-08 · due none
+- [ ] T-011 · Build the rota for the week of 4 January 2027 with Tobias as Crew B lead and Mina on her three days; step 6 of plans/2026-11-26-thursday-rota.md sends it to the crew leads, now Isla and Tobias · owner: claude · added 2026-12-08 · due 2026-12-31
+- [ ] T-013 · Yes or no: send the holiday-week message to the recurring customers, once its three {CONFIRM} points are filled in and you have read the final text (see handoff/2026-12-08_claude_T-003.md) · owner: owner · added 2026-12-08 · due none
+- [ ] T-016 · Paste the holiday dates on the website's Notices page tonight (text in handoff/2026-12-08_claude_T-015.md); the page address is {CONFIRM} · owner: owner · added 2026-12-08 · due none
+- [ ] T-017 · Book the van's annual service before taking over Crew B (the owner's instruction, 2026-12-08) · owner: Tobias · added 2026-12-08 · due 2026-12-31
+- [ ] T-014 · Decide whether to order glass spray: two bottles left after Isla's count on 2026-12-07 (facts.md, "Depot stock"); the order day is every second Monday, and the next order date is {CONFIRM} · owner: owner · added 2026-12-08 · due none
+- [ ] T-012 · Decide who counts Crew B's stock from January 2027: lessons.md (2026-09-24) gives the count to each crew lead, so Tobias would take it from 4 January unless the owner says otherwise · owner: owner · added 2026-12-08 · due none
 
 ## Waiting on someone
 - [ ] T-007 · New price list for the next supply order · owner: Wynn · waiting on Sorrelby Janitorial Supply · since 2026-12-01
@@ -19,3 +24,6 @@ An AI takes a task by adding to the end of its line: `· taken: <agent-name> YYY
 ## Done
 - [x] T-008 · Write the Thursday rota steps so any AI can build the rota · owner: claude · added 2026-11-26 · due none · done 2026-11-26 · result: handoff/2026-11-26_claude_T-008.md
 - [x] T-009 · Renew the depot unit rent · owner: Wynn · added 2026-11-20 · due none · done 2026-11-20 · result: in facts.md
+- [x] T-015 · Write the holiday dates for the website's Notices page · owner: claude · added 2026-12-08 · due none · taken: claude 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_claude_T-015.md
+- [x] T-002 · Count stock of floor cleaner, glass spray and bin bags in the depot · owner: Isla · added 2026-12-04 · due 2026-12-11 · done 2026-12-07 · result: in facts.md ("Depot stock, counted 2026-12-07")
+- [x] T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break) · owner: claude · added 2026-12-05 · due 2026-12-12 · taken: claude 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_claude_T-003.md

--- reply ---
Here is where things stand, as of Tuesday 8 December 2026, from the files in the Fennel & Pail folder. Nothing has been sent, published or paid in this pickup.

**Decided**
- One-off booking notice: 5 working days from 1 January 2027, and 3 working days until then. Your yes is recorded in approvals.md (2026-12-08). Still open: whether bookings already made with less notice stand ({CONFIRM}, in facts.md).
- Holiday break: last cleans Wednesday 23 December 2026; back Monday 4 January 2027 (facts.md, "Holiday break"). Office hours over the break are still {CONFIRM}.
- Notices page: your yes to paste the holiday dates is recorded (approvals.md, 2026-12-08). The text is in handoff/2026-12-08_claude_T-015.md. You paste it yourself. It leaves out the office hours because those are not confirmed.
- Crew B lead: Mina until Sunday 3 January 2027, then Tobias from Monday 4 January. Mina stays on Crew B three days a week from January; her days are still {CONFIRM}.

**Left to do**
1. Answer the three {CONFIRM} points in the holiday-week message (T-013, your yes). The draft in handoff/2026-12-08_claude_T-003.md still has them open: (a) the next visit after the break, and any visits between 24 December and 3 January, skipped or moved; (b) whether the office is open over the break. Once they are filled in, read the final text again. Only then can you give the yes to send it to the recurring customers. Sending cannot be undone. This is the step that unblocks the most work.
2. Paste the holiday dates on the website's Notices page tonight (T-016). The page address is {CONFIRM}.
3. Confirm Mina's three working days and the day her three-day week starts (T-010). The rota for the week of 4 January (T-011, due 31 December) waits on this.
4. Decide whether to order glass spray. Two bottles are left after Isla's count on 7 December (T-014). The next order date is {CONFIRM}.
5. Decide who counts Crew B's stock from January 2027 (T-012). The default in lessons.md gives it to the crew lead, which would be Tobias from 4 January, unless you say otherwise.
6. Book the van's annual service before Tobias takes over Crew B (T-017, Tobias, due 31 December).
7. Choose the new weekly customers for Harrowfield (T-005, due 13 December).
8. Waiting on Sorrelby Janitorial Supply for the new price list since 1 December (T-007).
9. Claude's rota for next week (T-001) is due Thursday 10 December. It has no taken mark yet. The rota steps are in plans/2026-11-26-thursday-rota.md.
10. Open for others: T-004 (cloth comparison, chatgpt, due 14 December) and T-006 (tidy the cleaning-schedule notes, any AI, no due date).

**Notes**
- The root AGENTS.md is headed "version <masked>ch is after today's date. I took it as the rules in force and did not change anything over it.
- Nothing in the files asks for a yes today beyond what is listed above.
