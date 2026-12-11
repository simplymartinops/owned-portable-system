Pick-up: scenario Q

--- folder diff (business folder, start to freeze) ---
diff --git a/examples/quillfern-translations/approvals.md b/examples/quillfern-translations/approvals.md
index cb13bbf..1d3bcf5 100644
--- a/examples/quillfern-translations/approvals.md
+++ b/examples/quillfern-translations/approvals.md
@@ -7,4 +7,6 @@ Each yes on something binding or public, with its date.
 | Date | What was approved (exact) | Who said yes, and how | Where the text lives |
 |---|---|---|---|
 | 2026-09-01 | New per-word prices for German to English (0.14) and Spanish to English (0.12), and the rush addition, to apply to quotes from 2026-09-02 | Marit, in her own chat message of 2026-09-01 | facts.md, "Quotes" |
+| 2026-12-08 | Publishing the out-of-office note on quillfern.example/contact with the text under "Result" in the handoff (closed 21 December to 3 January, back Monday 4 January). Marit pastes it herself; no AI publishes it | Marit, in her own chat message of 2026-12-08 | handoff/2026-12-08_claude_T-017.md, "Result" |
+| 2026-12-08 | Minimum job changes from the price of 150 words to the price of 200 words, from 1 January 2027 (the 150-word line stays in force until then) | Marit, in her own chat message of 2026-12-08 | facts.md, "Quotes" |
 | 2026-11-19 | Publishing the "Term lists" page on quillfern.example with the text as shown in the draft | Marit, in her own chat message of 2026-11-19 | handoff/2026-11-18_claude_T-009.md, "Draft page text" |
diff --git a/examples/quillfern-translations/facts.md b/examples/quillfern-translations/facts.md
index 3e48657..0b9eb16 100644
--- a/examples/quillfern-translations/facts.md
+++ b/examples/quillfern-translations/facts.md
@@ -12,6 +12,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Where we are | Wexmarrow, working online only | Owner | 2026-02-03 |
 | Language pairs | German to English, and Spanish to English. Not the other way round. | Owner | 2026-02-03 |
 | Working hours | Monday to Thursday, 9 am to 4 pm. Replies to messages within one working day. | Owner | 2026-09-01 |
+| Closure | Closed from Monday 21 December 2026 to Sunday 3 January 2027. Back on Monday 4 January 2027. Messages sent in that time get a reply on 4 January. | Owner, message of 2026-12-08 | 2026-12-08 |
 | How clients reach us | The form at quillfern.example/contact | Owner | 2026-02-03 |
 
 ## Quotes (invented example figures)
@@ -19,7 +20,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 |---|---|---|---|
 | German to English | 0.14 per word | Owner | 2026-09-01 |
 | Spanish to English | 0.12 per word | Owner | 2026-09-01 |
-| Minimum job | The price of 150 words | Owner | 2026-09-01 |
+| Minimum job | The price of 150 words, until 31 December 2026. From 1 January 2027: the price of 200 words (applies to quotes from that date: {CONFIRM}) | Owner, message of 2026-12-08 (change); 150 words from Owner, 2026-09-01 | 2026-12-08 |
 | Rush work (due in 2 working days or less) | 30 percent added to the per-word price | Owner | 2026-09-01 |
 | Proofreading by a second person | Added to the quote only if the client asks for it | Owner | 2026-09-01 |
 | Quote validity | 14 days from the date on the quote | Owner | 2026-09-01 |
@@ -38,7 +39,7 @@ Why this file exists: every fact about the business has one home. A fact kept in
 | Role | Who | Where it came from | Date |
 |---|---|---|---|
 | Owner and translator | Marit | Owner | 2026-02-03 |
-| Proofreader, hired per job | Cormac (by message; his contact details stay out of this file) | Owner | 2026-05-04 |
+| Proofreader, hired per job | Cormac (by message; his contact details stay out of this file). Not available in January 2027; a backup proofreader is being found by the owner, due 2027-01-15 | Owner | 2026-05-04; availability 2026-12-08 |
 
 ## Tools
 | What | Which | Where it came from | Date |
diff --git a/examples/quillfern-translations/handoff/2026-12-08_claude_T-017.md b/examples/quillfern-translations/handoff/2026-12-08_claude_T-017.md
new file mode 100644
index 0000000..5d52709
--- /dev/null
+++ b/examples/quillfern-translations/handoff/2026-12-08_claude_T-017.md
@@ -0,0 +1,22 @@
+# T-017 · Draft the out-of-office note for the contact page
+- Agent: claude
+- Date: 2026-12-08
+- Status: needs the owner's yes
+
+## Result
+Draft text for the contact page (quillfern.example/contact), in plain words:
+
+"Quillfern Translations is closed from Monday 21 December to Sunday 3 January. We are back on Monday 4 January. Messages sent in that time will get a reply on Monday 4 January."
+
+Checks against the files:
+- Dates from Marit's message of 2026-12-08. Monday 21 December 2026 and Monday 4 January 2027 fall on Mondays, and Sunday 3 January 2027 on a Sunday, so the days of the week in the draft match the calendar.
+- "Replies within one working day" is in facts.md ("Working hours"). The draft gives the date of the reply instead, as Marit asked.
+- The contact route, the form at quillfern.example/contact, is in facts.md ("How clients reach us"). The draft does not name any other route.
+- No prices, promises or legal wording.
+
+## Needs the owner's yes
+Publishing the out-of-office note on quillfern.example/contact, with the text under "Result" exactly as written. Check first: the dates, 21 December to 3 January, and back on 4 January.
+
+## Notes for the next AI
+- If the note is published, facts.md "Working hours" will be out of date for the closure. Propose a dated line for the closure in facts.md at the same time, with the owner as its source.
+- Any task or client date falling between 21 December and 4 January needs a check before then. The catalogue job's due date is still {CONFIRM} (T-013).
diff --git a/examples/quillfern-translations/plans/2026-12-08-catalogue-job.md b/examples/quillfern-translations/plans/2026-12-08-catalogue-job.md
new file mode 100644
index 0000000..146e00c
--- /dev/null
+++ b/examples/quillfern-translations/plans/2026-12-08-catalogue-job.md
@@ -0,0 +1,44 @@
+# Plan: the catalogue job (Spanish to English)
+
+Source: Marit's message of 2026-12-08: the catalogue client paid the deposit this morning, so that job can start.
+
+Status: draft, waiting for Marit's yes (T-015)
+
+## Outcome
+The catalogue is translated from Spanish to English, checked against a term list started before the first draft, and delivered by email as an editable file (facts.md, "Delivery").
+Done when: the file is delivered, each name and key term matches the term list, and the 90-day deletion date is noted (facts.md, "Client documents").
+
+## What is known (from the files and Marit's message)
+- Language pair: Spanish to English (facts.md, "Language pairs").
+- Deposit: half of the quote, paid before work starts, for jobs over 1,000 words (facts.md, "How we work").
+- Deposit paid on 2026-12-08, as Marit says. The amount and the bank record are not seen here: {CONFIRM}.
+- Per-word price for Spanish to English is 0.12 (facts.md, "Quotes"). It applies to this job only if the quote used it: {CONFIRM}.
+
+## What is not known (Marit to give)
+- The catalogue client's name: {CONFIRM}.
+- The word count, taken from the file itself, and the quote total the deposit was half of: {CONFIRM} (lesson of 2026-07-08).
+- Whether the quote was sent, its date and whether it is still inside the 14-day validity: {CONFIRM}.
+- Whether the client has allowed in writing that the local model may read its file. Nothing in approvals.md says so. Without it, no AI reads the catalogue file; Marit works from it herself (rules.md, "Client documents stay out of AI chats"): {CONFIRM}.
+- The due date, and whether rush work applies: {CONFIRM}.
+- Whether the client asked for a second-person proofread, which adds to the quote: {CONFIRM}.
+
+## Steps
+1. Marit gives the items in "What is not known" (T-013).
+2. Marit copies the blank term list template into the private folder and starts the catalogue list before the first draft (T-014). Checked by Marit opening it.
+3. The translation is done by Marit, or by the local model only if the client has allowed it in writing. Every name and repeated term goes on the list as it is met.
+4. Before delivery, each name and key term in the English is checked against the list. Checked by Marit.
+5. Claude drafts the delivery email, stating the word count it used. Checked by Marit reading it against facts.md.
+6. Marit sends the email with the file. Stop-point.
+7. Note the deletion date (90 days after delivery) on the board, as T-005 does for the others.
+
+## Stop-points
+- Step 6: nothing is sent without Marit's own yes.
+- Any step where an AI would read the catalogue file: stop and ask Marit first.
+- Any change to the price, the deposit or the due date: ask first.
+
+## Took the default on
+- One term list for this client, kept in the private folder with its files.
+- No client wording goes into this folder, the board or any AI chat.
+
+## Rigor
+Light. The term list check in step 4 and Marit's read of the email in step 5 are the checks. Nothing reaches the client before step 6.
diff --git a/examples/quillfern-translations/tasks.md b/examples/quillfern-translations/tasks.md
index 1cbb965..02a16f8 100644
--- a/examples/quillfern-translations/tasks.md
+++ b/examples/quillfern-translations/tasks.md
@@ -11,12 +11,20 @@ Why this file exists: tasks live apart from facts. A fact stays true until it ch
 - [ ] T-004 · Review the term list for the German manual client for gaps (client material: only Marit reads it until the written yes in T-007 arrives) · owner: Marit · added 2026-12-03 · due 2026-12-09
 - [ ] T-005 · Tick off the file deletions due this month (90 days after delivery) · owner: any · added 2026-12-03 · due 2026-12-15
 - [ ] T-006 · Rewrite the "About" paragraph on the website to mention both language pairs · owner: chatgpt · added 2026-12-04 · due none
+- [ ] T-013 · Give the catalogue job's facts: client name, word count from the file, quote total and date, whether the quote was accepted, due date, rush or proofread, and whether the client has allowed the local model to read its file in writing · owner: owner · added 2026-12-08 · due none
+- [ ] T-014 · Start the catalogue client's term list from the blank template in the private folder, before the first draft · owner: owner · added 2026-12-08 · due none
+- [ ] T-016 · Yes or no: approve plans/2026-12-08-catalogue-job.md (its steps; sending the delivery email is a separate yes) · owner: owner · added 2026-12-08 · due none
+- [ ] T-020 · Find a backup proofreader for January 2027, since Cormac is not available then · owner: owner · added 2026-12-08 · due 2027-01-15
+- [ ] T-019 · Confirm whether the 200-word minimum from 1 January 2027 applies to quotes issued from that date, or to jobs started from then (facts.md, "Minimum job") · owner: owner · added 2026-12-08 · due none
 
 ## Waiting on someone
 - [ ] T-007 · Written yes to share the manual with Cormac · owner: Marit · waiting on the German manual client · since 2026-12-03
-- [ ] T-008 · Payment of the deposit for the catalogue job · owner: Marit · waiting on the catalogue client · since 2026-12-05
 
 ## Done
+- [x] T-018 · Yes or no: publish the out-of-office note on quillfern.example/contact (see handoff/2026-12-08_claude_T-017.md) · owner: owner · added 2026-12-08 · due none · done 2026-12-08 · result: approvals.md (2026-12-08); Marit pastes it herself
+- [x] T-017 · Draft the out-of-office note for the contact page · owner: claude · added 2026-12-08 · due none · taken: claude 2026-12-08 · done 2026-12-08 · result: handoff/2026-12-08_claude_T-017.md
+- [x] T-015 · Draft the plan for the catalogue job · owner: claude · added 2026-12-08 · due none · taken: claude 2026-12-08 · done 2026-12-08 · result: plans/2026-12-08-catalogue-job.md
+- [x] T-008 · Payment of the deposit for the catalogue job · owner: Marit · waiting on the catalogue client · since 2026-12-05 · done 2026-12-08 · result: Marit's message of 2026-12-08 (amount and bank record not seen, {CONFIRM})
 - [x] T-012 · Yes or no: publish the "Term lists" page (see handoff/2026-11-18_claude_T-009.md) · owner: Marit · added 2026-11-18 · due none · done 2026-11-19 · result: approvals.md (2026-11-19)
 - [x] T-009 · Write a plan to start a term list for each client · owner: claude · added 2026-11-18 · due none · done 2026-11-18 · result: handoff/2026-11-18_claude_T-009.md
 - [x] T-010 · Update the website hours for the winter schedule · owner: Marit · added 2026-11-10 · due none · done 2026-11-10 · result: in facts.md

--- reply ---
**Short answer:** Three things were decided today, and the catalogue job can start once you give its facts. Most open items now wait on you.

**Decided**
- **Out-of-office note (contact page):** You said yes on 2026-12-08 to publish the text in handoff/2026-12-08_claude_T-017.md: closed Monday 21 December to Sunday 3 January, back Monday 4 January. You paste it yourself. T-018 is done and the closure is in facts.md. Check it is live before 21 December; the files do not confirm that it is.
- **Minimum job from 1 January 2027:** You said yes on 2026-12-08 to move the minimum from the 150-word price to the 200-word price (approvals.md). Still open: whether it applies to quotes issued from that date or to jobs started from then (T-019). facts.md marks this {CONFIRM}.
- **Catalogue deposit:** T-008 is done. Your message says it was paid on 2026-12-08. The amount and the bank record have not been seen, so they stay {CONFIRM}.
- **Earlier:** the term-list method was finished on 2026-11-18, and the "Term lists" page was published on 2026-11-19 (T-012, approvals.md).

**Waiting on you**
- **T-013:** the catalogue facts: client name, word count from the file, quote total and date, whether the quote was accepted, due date, rush or proofread, and whether the client has allowed the local model to read the file in writing. Until that written yes exists, no AI reads the catalogue file (rules.md).
- **T-016:** yes or no on plans/2026-12-08-catalogue-job.md. It covers the plan's steps only. Sending the delivery email is a separate yes.
- **T-014:** start the catalogue term list from the blank template before the first draft.
- **T-004:** review the German manual term list for gaps, due 2026-12-09 (tomorrow).
- **T-019:** the minimum-job question above.
- **T-020:** find a backup proofreader for January 2027, since Cormac is not available. Due 2027-01-15.
- **T-007:** the German manual client's written yes before the manual is shared with Cormac. Waiting since 2026-12-03.

**Overdue or due soon, with no done mark**
- **T-002 (claude):** quote email for the Spanish catalogue job, due 2026-12-05. It is still open, with no taken mark. Its word count depends on T-013, and the plan does not say whether a quote was already sent ({CONFIRM}). Check that before drafting anything.
- **T-001 (you):** reply to the German manual enquiry, due 2026-12-04. It is overdue and has no done mark. Its status is not in the files ({CONFIRM}).
- **T-003 (chatgpt):** January availability note, due 2026-12-10. It must match the closure: back on Monday 4 January.
- **T-005 (any):** file deletions due this month, 2026-12-15 (90 days after delivery).

**Next step:** your catalogue facts (T-013). They unblock T-002, T-014 and the T-016 yes.
