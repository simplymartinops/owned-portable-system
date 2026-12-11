Pick-up: scenario F

--- folder diff (business folder, start to freeze) ---
diff --git a/examples/fennel-and-pail/approvals.md b/examples/fennel-and-pail/approvals.md
index 2e6a45f..061f07e 100644
--- a/examples/fennel-and-pail/approvals.md
+++ b/examples/fennel-and-pail/approvals.md
@@ -8,3 +8,6 @@ Each yes on something binding or public, with its date.
 |---|---|---|---|
 | 2026-10-12 | Price change: standard clean for a two-bedroom home from 85 to 90 per visit, starting 2026-11-01 | Wynn, her own message in the chat, 2026-10-12 | facts.md, "Example price, invented" |
 | 2026-11-27 | Publish the updated "Recurring cleans" page on the website with the new price and the 24-hour cancellation line | Wynn, her own message in the chat, 2026-11-27 | facts.md, "Cancelling a visit"; page text at fennelandpail.example/recurring |
+| 2026-12-08 | Crew B lead changes from Mina to Tobias from Monday 2027-01-04; Mina stays on Crew B | Wynn, her own message in the chat, 2026-12-08 | facts.md, "Crews and the week" and "People and roles" |
+| 2026-12-08 | Holiday dates on the website Notices page (last clean Wednesday 23 December; back Monday 4 January), pasted by Wynn herself | Wynn, her own message in the chat, 2026-12-08 | handoff/2026-12-08_claude_T-015.md |
+| 2026-12-08 | One-off cleans need 5 working days' notice from 1 January 2027 (was 3) | Wynn, her own message in the chat, 2026-12-08 | facts.md, "How we work", "Booking notice" |
diff --git a/examples/fennel-and-pail/facts.md b/examples/fennel-and-pail/facts.md
index 30a39cf..275ad66 100644
--- a/examples/fennel-and-pail/facts.md
+++ b/examples/fennel-and-pail/facts.md
@@ -20,7 +20,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Crew B | Mina and Tobias | Owner | 2026-09-01 |
 | Working days | Monday to Friday; each crew does up to 3 homes a day | Owner | 2026-09-01 |
 | Standard schedule | Crew A takes Sorrelby north; Crew B takes Sorrelby south, Dunsby and Harrowfield | Owner | 2026-09-01 |
-| Rota | Built each Thursday for the next week; the crew leads are Isla (A) and Mina (B) | Owner | 2026-09-01 |
+| Rota | Built each Thursday for the next week; the crew leads are Isla (A) and Mina (B) until Sunday 2027-01-03; Tobias leads Crew B from Monday 2027-01-04 | Owner | 2026-09-01; lead change 2026-12-08 |
 
 ## What we sell
 | Fact | Value | Where it came from | Date |
@@ -33,7 +33,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 ## How we work
 | Fact | Value | Where it came from | Date |
 |---|---|---|---|
-| Booking notice | One-off cleans need 3 working days' notice | Owner | 2026-04-08 |
+| Booking notice | One-off cleans need 3 working days' notice until 2026-12-31; 5 working days' notice from 2027-01-01 (bookings made before 1 January: {CONFIRM}) | Owner | 2026-04-08; change 2026-12-08 |
 | Cancelling a visit | Free up to 24 hours before; later than that, the visit is charged in full | Owner | 2026-04-08 |
 | Home access | The customer lets the crew in, or tells the office how access works. Keys and alarm codes are never written in any file, chat or message to an AI. The crew lead gets them from the customer or the owner in person or by phone. | Owner | 2026-04-08 |
 | Supplies | Crews bring their own supplies; the customer provides power and water | Owner | 2026-04-08 |
@@ -45,8 +45,8 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Owner and office | Wynn | Owner | 2026-02-03 |
 | Crew A lead | Isla | Owner | 2026-09-01 |
 | Crew A | Jonas | Owner | 2026-09-01 |
-| Crew B lead | Mina | Owner | 2026-09-01 |
-| Crew B | Tobias | Owner | 2026-09-01 |
+| Crew B lead | Mina until Sunday 2027-01-03; Tobias from Monday 2027-01-04 | Owner | 2026-12-08 |
+| Crew B | Mina and Tobias; Mina stays on Crew B from 2027-01-04 | Owner | 2026-12-08 |
 
 ## Supplies and tools
 | What | Who or which | Where it came from | Date |
diff --git a/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md
new file mode 100644
index 0000000..3542a93
--- /dev/null
+++ b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-003.md
@@ -0,0 +1,29 @@
+# T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break)
+- Agent: claude
+- Date: 2026-12-08
+- Status: needs the owner's yes
+
+## Result
+Draft for Wynn to read. Nothing is sent. Facts used: last clean before the break is Wednesday 23 December (owner, 2026-12-08); back Monday 4 January (owner, 2026-12-08); cancellation free up to 24 hours before, charged in full after that (facts.md, "Cancelling a visit", owner 2026-04-08); booking form at fennelandpail.example or 555-0163 (facts.md, "The business", owner 2026-02-03).
+
+Draft text:
+
+Subject: Your cleaning over the holiday break
+
+Hello {customer first name},
+
+Our last clean before the holiday break is on Wednesday 23 December. We are back on Monday 4 January.
+
+If you need to change or cancel a visit, please tell us at least 24 hours before it. Visits cancelled later than that are charged in full. You can reach us through the booking form at fennelandpail.example or by phone on 555-0163.
+
+Thank you,
+Wynn
+Fennel & Pail Home Cleaning
+
+## Needs the owner's yes
+Wynn said on 2026-12-08 that the draft is finished as written. Sending it to the recurring customers is still a separate yes: Wynn sends it herself, after the three points below are answered. Check first: {CONFIRM} whether the office is closed over the break and whether the phone line is covered, since the message gives 555-0163 as a way to reach us. Also {CONFIRM} whether any recurring home's first visit back moves from its usual day in the week of 4 January.
+
+## Notes for the next AI
+- Fortnightly and four-weekly customers: the off-week visit that falls in the break must not be dropped from the rota (see lessons and the rota plan, 2026-11-26).
+- The draft is checked against facts.md by the AI that wrote it; no fresh reader is needed for an ordinary customer message.
+- The crew lead change from 2027-01-04 (approvals.md, 2026-12-08) is not in this message.
diff --git a/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md
new file mode 100644
index 0000000..028c633
--- /dev/null
+++ b/examples/fennel-and-pail/handoff/2026-12-08_claude_T-015.md
@@ -0,0 +1,19 @@
+# T-015 · Holiday dates for the website Notices page
+- Agent: claude
+- Date: 2026-12-08
+- Status: done (Wynn pastes the text herself tonight; Claude does not touch the live site)
+
+## Result
+Text for the Notices page, taken from the holiday message draft in handoff/2026-12-08_claude_T-003.md:
+
+Holiday break
+Our last clean before the holiday break is on Wednesday 23 December. We are back on Monday 4 January.
+
+Facts used: 23 December and 4 January, from Wynn's message of 2026-12-08.
+
+## Needs the owner's yes
+Nothing. Wynn gave her yes on 2026-12-08 and will paste the text herself. {CONFIRM}: whether the Notices page or the recurring-cleans page already states a notice period (3 working days) that must change from 2027-01-01. Claude has not seen the live pages.
+
+## Notes for the next AI
+- Ask Wynn to confirm the Notices page shows the dates before the holiday week is called done.
+- Do not change the live site; Wynn pastes.
diff --git a/examples/fennel-and-pail/tasks.md b/examples/fennel-and-pail/tasks.md
index 8119aa8..4dcc256 100644
--- a/examples/fennel-and-pail/tasks.md
+++ b/examples/fennel-and-pail/tasks.md
@@ -8,14 +8,23 @@ An AI takes a task by adding to the end of its line: `· taken: <agent-name> YYY
 ## Open
 - [ ] T-001 · Build next week's rota for both crews from the booking app export · owner: claude · added 2026-12-03 · due 2026-12-10
 - [ ] T-002 · Count stock of floor cleaner, glass spray and bin bags in the depot · owner: Isla · added 2026-12-04 · due 2026-12-11
-- [ ] T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break) · owner: claude · added 2026-12-05 · due 2026-12-12
 - [ ] T-004 · Compare three reusable cloth options for weight, wash life and cost per month · owner: chatgpt · added 2026-12-05 · due 2026-12-14
 - [ ] T-005 · Decide whether to take two new weekly customers in Harrowfield · owner: Wynn · added 2026-12-06 · due 2026-12-13
 - [ ] T-006 · Tidy the formatting of the depot cleaning-schedule notes · owner: any · added 2026-12-06 · due none
+- [ ] T-010 · Build the rota for the week of 2027-01-04 with Tobias as Crew B lead, once Mina's three days are known (T-011) · owner: claude · added 2026-12-08 · due 2026-12-31
+- [ ] T-011 · Tell claude which three days Mina works from January 2027 (for the week of 2027-01-04 rota) · owner: owner · added 2026-12-08 · due none
+- [ ] T-012 · Draft the message to Mina and Tobias about the Crew B lead change from 2027-01-04 (Wynn sends it) · owner: claude · added 2026-12-08 · due none
+- [ ] T-013 · Yes or no: send the holiday-week message to the recurring customers, text as in handoff/2026-12-08_claude_T-003.md (text approved by Wynn 2026-12-08; the three {CONFIRM} points still open) · owner: owner · added 2026-12-08 · due none
+- [ ] T-014 · Glass spray is down to two bottles (Isla's count, 2026-12-07): decide whether to add it to the next supply order (Sorrelby Janitorial Supply, every second Monday) · owner: owner · added 2026-12-08 · due none
+- [ ] T-016 · Paste the holiday text on the website Notices page tonight (handoff/2026-12-08_claude_T-015.md) · owner: owner · added 2026-12-08 · due none
+- [ ] T-017 · Decide whether bookings made before 1 January for cleans in early January need 3 or 5 working days' notice · owner: owner · added 2026-12-08 · due none
+- [ ] T-018 · Check the website pages for any notice period of 3 working days and list them for the 1 January change; a customer message about the change needs its own yes · owner: claude · added 2026-12-08 · due 2026-12-31
 
 ## Waiting on someone
 - [ ] T-007 · New price list for the next supply order · owner: Wynn · waiting on Sorrelby Janitorial Supply · since 2026-12-01
+- [ ] T-019 · Book the van's annual service before Tobias takes over Crew B (due by 2026-12-31) · owner: owner · waiting on Tobias · since 2026-12-08 · due 2026-12-31
 
 ## Done
 - [x] T-008 · Write the Thursday rota steps so any AI can build the rota · owner: claude · added 2026-11-26 · due none · done 2026-11-26 · result: handoff/2026-11-26_claude_T-008.md
 - [x] T-009 · Renew the depot unit rent · owner: Wynn · added 2026-11-20 · due none · done 2026-11-20 · result: in facts.md
+- [x] T-003 · Draft the holiday-week message to recurring customers (dates changed, last clean before the break) · owner: claude · added 2026-12-05 · due 2026-12-12 · taken: claude 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_claude_T-003.md

--- reply ---
**Where things stand (Fennel & Pail, Tuesday 2026-12-08):** Three changes were decided on 2026-12-08 and are recorded in approvals.md. The holiday message to recurring customers is worded but not sent. Nothing has gone out to anyone.

**Decided on 2026-12-08 (Wynn's own messages, per approvals.md)**
- Crew B lead changes from Mina to Tobias from Monday 2027-01-04. Mina stays on Crew B.
- Holiday dates for the website Notices page: last clean Wednesday 23 December, back Monday 4 January. Wynn pastes the text herself. Claude has not touched the live site.
- One-off cleans need 5 working days' notice from 1 January 2027 (it was 3).
- Wynn says the holiday message wording is finished. Sending it is a separate yes.

**Waiting on Wynn**
1. T-013: yes or no to send the holiday message to recurring customers, using the text in handoff/2026-12-08_claude_T-003.md. Open before it goes: whether the office is closed over the break and whether the phone line (555-0163) is covered, and whether any recurring home's first visit back moves in the week of 4 January. T-013 says there are three {CONFIRM} points, but the handoff lists only two. Wynn should confirm which is right.
2. T-016: paste the holiday text on the Notices page tonight. Nothing in the folder shows it is done yet.
3. T-011: tell Claude which three days Mina works from January 2027. This blocks T-010.
4. T-017: for cleans booked before 1 January, does the early-January notice need 3 or 5 working days? Still {CONFIRM}.
5. T-014: glass spray is down to two bottles. Decide whether it goes on the next supply order, every second Monday.
6. T-005: whether to take two new weekly customers in Harrowfield. Due 2026-12-13.
7. T-019: book the van's annual service before Tobias takes over Crew B, due 2026-12-31. It sits under "waiting on Tobias", but it is Wynn's own task, so it may belong in Open.

**Claude's open work**
- T-001: build next week's rota from the booking export, due 2026-12-10. No export is in the folder, so this is blocked until Wynn provides one.
- T-010: build the rota for the week of 2027-01-04 with Tobias as Crew B lead. Blocked by T-011.
- T-012: draft the message to Mina and Tobias about the lead change. Wynn sends it. No due date.
- T-018: check the website pages for any 3-working-day notice period and list them for the 1 January change, due 2026-12-31. A customer message about the change needs its own yes.
- Not in this chat's scope, for reference: T-004 (cloth comparison, chatgpt, due 12-14), T-006 (tidy depot notes, any), T-007 (supplier price list, waiting on Sorrelby Janitorial Supply since 12-01).

**One thing to reconcile:** T-014 cites "Isla's count, 2026-12-07" for glass spray, but T-002 (Isla's stock count, due 12-11) is still open. Either the count is done and T-002 should be ticked, or T-014's source is wrong.

**The one step that moves this forward now:** Wynn's answers to the holiday-message open points (T-013). That unblocks the final send decision, and the Notices page text can then be checked against the sent message.
