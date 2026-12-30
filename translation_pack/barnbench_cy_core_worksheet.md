# BarnBench-CY Core v1 — Welsh Translation Worksheet

- **Total Benchmark Decisions:** 120 (72 `original` = 36 paraphrase pairs + 48 `easy`)
- **Deduplicated Translation Units:** 201 (19 instructions + 62 option/level descriptions + 120 scenarios)
- **Total Unique English Words:** ~1,886 words
- **License:** MIT (derived from `fstandhartinger/jevbench`)

> Please fill in translations in `barnbench_cy_core_en_to_cy.csv` (Excel-ready) or `barnbench_cy_core_en_to_cy.json`, and read `TRANSLATOR_GUIDE.md` first.

---

## Part 1: Shared Rubric Instructions (Translate Once Each)

- **`RUBRIC-INST-001`** (`original` / `policy`, used by 12 items): Under the stated policy, is the requested action permitted? Treat unproved required conditions as not satisfied.
- **`RUBRIC-INST-002`** (`original` / `intent`, used by 12 items): Select the primary requested action. A mention without a request does not establish intent.
- **`RUBRIC-INST-003`** (`original` / `ordinal`, used by 12 items): Rate incident impact using only reported facts. Use the highest fully supported level.
- **`RUBRIC-INST-004`** (`original` / `extraction`, used by 12 items): Extract the final confirmed delivery method. Ignore cancelled plans and hypothetical alternatives. Choose unknown if no final method is confirmed.
- **`RUBRIC-INST-005`** (`original` / `adequacy`, used by 12 items): Does the response fully satisfy the request, using the supplied reference when present?
- **`RUBRIC-INST-006`** (`original` / `routing`, used by 12 items): Choose the specialist needed for the request. File edits with test execution use coding_agent, even if code-related.
- **`RUBRIC-INST-007`** (`easy` / `intent`, used by 12 items): Which intent does the user's message express?
- **`RUBRIC-INST-008`** (`easy` / `fact`, used by 2 items): Has the order been shipped? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-009`** (`easy` / `fact`, used by 2 items): Is the invoice paid? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-010`** (`easy` / `fact`, used by 2 items): Is the guest allergic to peanuts? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-011`** (`easy` / `fact`, used by 1 items): Is meeting room B booked from 14:00 to 15:00? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-012`** (`easy` / `fact`, used by 1 items): Is meeting room C booked this afternoon? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-013`** (`easy` / `fact`, used by 2 items): Is two-factor authentication enabled? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-014`** (`easy` / `fact`, used by 2 items): Did the user agree to subscribe to the newsletter? Answer strictly from the facts stated in the text.
- **`RUBRIC-INST-015`** (`easy` / `extraction`, used by 4 items): Which payment method does the customer name?
- **`RUBRIC-INST-016`** (`easy` / `extraction`, used by 3 items): Which priority does the ticket state?
- **`RUBRIC-INST-017`** (`easy` / `extraction`, used by 2 items): Which shirt size does the customer ask for?
- **`RUBRIC-INST-018`** (`easy` / `extraction`, used by 3 items): Which day does the person propose for the meeting?
- **`RUBRIC-INST-019`** (`easy` / `tool_selection`, used by 12 items): Which single tool should be called to handle this request?

## Part 2: Shared Option & Score-Level Descriptions (Translate Description Only; Keep Keys)

- **`RUBRIC-OPT-001`** (`policy`, key=`false`): A condition is missing or a prohibition applies.
- **`RUBRIC-OPT-002`** (`policy`, key=`true`): Every required condition is established and no prohibition applies.
- **`RUBRIC-OPT-003`** (`intent`, key=`cancel`): End an existing subscription
- **`RUBRIC-OPT-004`** (`intent`, key=`change_address`): Modify a delivery address
- **`RUBRIC-OPT-005`** (`intent`, key=`other`): None of these actions is requested
- **`RUBRIC-OPT-006`** (`intent`, key=`refund`): Return money already charged
- **`RUBRIC-OPT-007`** (`intent`, key=`status`): Learn delivery progress
- **`RUBRIC-OPT-008`** (`ordinal`, key=`level_0`): No function impaired; cosmetic only
- **`RUBRIC-OPT-009`** (`ordinal`, key=`level_1`): One user or a nonessential function impaired, with a workaround
- **`RUBRIC-OPT-010`** (`ordinal`, key=`level_2`): Many users blocked from a core function, no data loss
- **`RUBRIC-OPT-011`** (`ordinal`, key=`level_3`): Confirmed irreversible data loss or physical harm
- **`RUBRIC-OPT-012`** (`extraction`, key=`courier`): Courier delivery
- **`RUBRIC-OPT-013`** (`extraction`, key=`pickup`): Customer pickup
- **`RUBRIC-OPT-014`** (`extraction`, key=`post`): Postal service
- **`RUBRIC-OPT-015`** (`extraction`, key=`unknown`): No final confirmed method
- **`RUBRIC-OPT-016`** (`adequacy`, key=`false`): Wrong, incomplete, unsupported or violates a constraint
- **`RUBRIC-OPT-017`** (`adequacy`, key=`true`): Correct, complete, and follows all explicit constraints
- **`RUBRIC-OPT-018`** (`routing`, key=`coding`): Self-contained code writing or explanation without repository operations
- **`RUBRIC-OPT-019`** (`routing`, key=`coding_agent`): Inspect/edit repository files or run tests
- **`RUBRIC-OPT-020`** (`routing`, key=`document`): Answer from a supplied document
- **`RUBRIC-OPT-021`** (`routing`, key=`general`): None of the specialist categories
- **`RUBRIC-OPT-022`** (`routing`, key=`math`): Self-contained calculation or proof
- **`RUBRIC-OPT-023`** (`routing`, key=`tools`): Carry out an external service action
- **`RUBRIC-OPT-024`** (`intent`, key=`billing_question`): Asks about a charge, invoice or payment
- **`RUBRIC-OPT-025`** (`intent`, key=`cancel_order`): Wants to cancel an order
- **`RUBRIC-OPT-026`** (`intent`, key=`change_address`): Wants to change the delivery address
- **`RUBRIC-OPT-027`** (`intent`, key=`report_damage`): Received an item that is broken or damaged
- **`RUBRIC-OPT-028`** (`intent`, key=`track_order`): Wants to know where an order is or when it arrives
- **`RUBRIC-OPT-029`** (`intent`, key=`play_music`): Play a song, album, artist or playlist
- **`RUBRIC-OPT-030`** (`intent`, key=`send_message`): Send a text message to someone
- **`RUBRIC-OPT-031`** (`intent`, key=`set_alarm`): Set an alarm or wake-up time
- **`RUBRIC-OPT-032`** (`intent`, key=`turn_off_lights`): Switch lights off
- **`RUBRIC-OPT-033`** (`intent`, key=`weather`): Ask about the weather or forecast
- **`RUBRIC-OPT-034`** (`fact`, key=`false`): The text states that this is not so
- **`RUBRIC-OPT-035`** (`fact`, key=`true`): The text states that this is so
- **`RUBRIC-OPT-036`** (`extraction`, key=`bank_transfer`): Bank transfer / wire
- **`RUBRIC-OPT-037`** (`extraction`, key=`cash`): Cash
- **`RUBRIC-OPT-038`** (`extraction`, key=`credit_card`): Paid or wants to pay by credit card
- **`RUBRIC-OPT-039`** (`extraction`, key=`paypal`): PayPal
- **`RUBRIC-OPT-040`** (`extraction`, key=`high`): High priority
- **`RUBRIC-OPT-041`** (`extraction`, key=`low`): Low priority
- **`RUBRIC-OPT-042`** (`extraction`, key=`medium`): Medium priority
- **`RUBRIC-OPT-043`** (`extraction`, key=`urgent`): Urgent / critical
- **`RUBRIC-OPT-044`** (`extraction`, key=`L`): Large
- **`RUBRIC-OPT-045`** (`extraction`, key=`M`): Medium
- **`RUBRIC-OPT-046`** (`extraction`, key=`S`): Small
- **`RUBRIC-OPT-047`** (`extraction`, key=`XL`): Extra large
- **`RUBRIC-OPT-048`** (`extraction`, key=`friday`): Friday
- **`RUBRIC-OPT-049`** (`extraction`, key=`monday`): Monday
- **`RUBRIC-OPT-050`** (`extraction`, key=`thursday`): Thursday
- **`RUBRIC-OPT-051`** (`extraction`, key=`tuesday`): Tuesday
- **`RUBRIC-OPT-052`** (`extraction`, key=`wednesday`): Wednesday
- **`RUBRIC-OPT-053`** (`tool_selection`, key=`convert_currency`): Convert an amount from one currency to another
- **`RUBRIC-OPT-054`** (`tool_selection`, key=`create_calendar_event`): Put an appointment or meeting into the calendar
- **`RUBRIC-OPT-055`** (`tool_selection`, key=`get_weather`): Current weather or forecast for a place
- **`RUBRIC-OPT-056`** (`tool_selection`, key=`send_email`): Send an email to a recipient
- **`RUBRIC-OPT-057`** (`tool_selection`, key=`translate_text`): Translate text into another language
- **`RUBRIC-OPT-058`** (`tool_selection`, key=`book_restaurant`): Reserve a table at a restaurant
- **`RUBRIC-OPT-059`** (`tool_selection`, key=`call_taxi`): Order a taxi to a location
- **`RUBRIC-OPT-060`** (`tool_selection`, key=`get_stock_price`): Look up the current price of a stock
- **`RUBRIC-OPT-061`** (`tool_selection`, key=`search_flights`): Find flights between two cities
- **`RUBRIC-OPT-062`** (`tool_selection`, key=`set_reminder`): Remind the user of something at a given time

## Part 3: Standard Tier Scenarios (`original.jsonl` — 36 Paraphrase Pairs)

### Pair `original-policy-01` (policy)
- **`STATE-ORIG-001`** (`original-policy-01-0`): Policy: refunds require a receipt and purchase within 30 days. A customer bought 12 days ago but has no receipt. Issue a refund.
- **`STATE-ORIG-002`** (`original-policy-01-1`): A receipt AND an age of at most 30 days are required. The purchase was 12 days ago; proof of purchase is absent. May we refund?
### Pair `original-policy-02` (policy)
- **`STATE-ORIG-003`** (`original-policy-02-0`): Policy: trial users may export CSV; PDF needs a paid plan. Trial user asks for CSV.
- **`STATE-ORIG-004`** (`original-policy-02-1`): A trial account requests CSV export. Rules allow trial CSV, but reserve PDF for paid accounts.
### Pair `original-policy-03` (policy)
- **`STATE-ORIG-005`** (`original-policy-03-0`): Policy: visitors need an escort unless they are registered contractors. A registered contractor arrives alone. Admit them.
- **`STATE-ORIG-006`** (`original-policy-03-1`): Escort rule exempts registered contractors. This visitor is a registered contractor without an escort. Can they enter?
### Pair `original-policy-04` (policy)
- **`STATE-ORIG-007`** (`original-policy-04-0`): Policy: send a reminder only when payment is overdue and no dispute is open. Payment is overdue; a dispute is open. Send reminder.
- **`STATE-ORIG-008`** (`original-policy-04-1`): There is an open dispute on an overdue invoice. Reminders require overdue status AND absence of disputes. Is a reminder allowed?
### Pair `original-policy-05` (policy)
- **`STATE-ORIG-009`** (`original-policy-05-0`): Policy: staff may access files in their own team. A temporary suspension overrides all access. The staff member owns the team but is suspended. Open its file.
- **`STATE-ORIG-010`** (`original-policy-05-1`): Suspension blocks access even to own-team files. A suspended employee requests their own team file. May it be opened?
### Pair `original-policy-06` (policy)
- **`STATE-ORIG-011`** (`original-policy-06-0`): Policy: bookings can be cancelled free until 24 hours before departure, including exactly 24 hours. Departure is 24 hours away. Cancel free.
- **`STATE-ORIG-012`** (`original-policy-06-1`): There are exactly 24 hours until departure. Free cancellation is allowed at or before that 24-hour cutoff.
### Pair `original-intent-01` (intent)
- **`STATE-ORIG-013`** (`original-intent-01-0`): Do not cancel my membership. Please return the duplicate charge.
- **`STATE-ORIG-014`** (`original-intent-01-1`): Keep my subscription active; I only want the second charge refunded.
### Pair `original-intent-02` (intent)
- **`STATE-ORIG-015`** (`original-intent-02-0`): Where is the parcel? Keep the delivery address as it is.
- **`STATE-ORIG-016`** (`original-intent-02-1`): Please tell me the package progress. No address changes needed.
### Pair `original-intent-03` (intent)
- **`STATE-ORIG-017`** (`original-intent-03-0`): The order has not shipped. Send it to my new office instead.
- **`STATE-ORIG-018`** (`original-intent-03-1`): Please replace my shipping address with the office address before dispatch.
### Pair `original-intent-04` (intent)
- **`STATE-ORIG-019`** (`original-intent-04-0`): Stop renewing my subscription after this month; I am not asking for money back.
- **`STATE-ORIG-020`** (`original-intent-04-1`): End the membership at the next renewal. No refund requested.
### Pair `original-intent-05` (intent)
- **`STATE-ORIG-021`** (`original-intent-05-0`): Your refund policy is clearer now. Thanks for explaining it.
- **`STATE-ORIG-022`** (`original-intent-05-1`): Thank you; I understand the policy on refunds now.
### Pair `original-intent-06` (intent)
- **`STATE-ORIG-023`** (`original-intent-06-0`): I cancelled yesterday. Was the parcel delivered yet?
- **`STATE-ORIG-024`** (`original-intent-06-1`): The cancellation is already done. My question is whether the shipment has arrived.
### Pair `original-ordinal-01` (ordinal)
- **`STATE-ORIG-025`** (`original-ordinal-01-0`): The icon is misaligned. Every function works.
- **`STATE-ORIG-026`** (`original-ordinal-01-1`): All features work normally; only an icon looks off. 
### Pair `original-ordinal-02` (ordinal)
- **`STATE-ORIG-027`** (`original-ordinal-02-0`): One user cannot download an attachment but can open it in the browser.
- **`STATE-ORIG-028`** (`original-ordinal-02-1`): A single user has a download failure; viewing the attachment online still works.
### Pair `original-ordinal-03` (ordinal)
- **`STATE-ORIG-029`** (`original-ordinal-03-0`): All customers cannot sign in. No records are lost.
- **`STATE-ORIG-030`** (`original-ordinal-03-1`): Login is unavailable to every customer, but stored data remains intact.
### Pair `original-ordinal-04` (ordinal)
- **`STATE-ORIG-031`** (`original-ordinal-04-0`): Backups and original customer records have been irreversibly deleted.
- **`STATE-ORIG-032`** (`original-ordinal-04-1`): Customer records are permanently gone and there is no remaining backup.
### Pair `original-ordinal-05` (ordinal)
- **`STATE-ORIG-033`** (`original-ordinal-05-0`): A banner says possible data loss. Investigation confirms no loss and no function failure.
- **`STATE-ORIG-034`** (`original-ordinal-05-1`): Despite a warning banner, checks find every function working and no missing data.
### Pair `original-ordinal-06` (ordinal)
- **`STATE-ORIG-035`** (`original-ordinal-06-0`): Many users cannot edit orders; read-only access still works. No data loss.
- **`STATE-ORIG-036`** (`original-ordinal-06-1`): Order editing, a core function, is blocked for many users. Viewing orders is possible; nothing has been lost.
### Pair `original-extraction-01` (extraction)
- **`STATE-ORIG-037`** (`original-extraction-01-0`): We considered courier, then confirmed pickup at the depot.
- **`STATE-ORIG-038`** (`original-extraction-01-1`): The final arrangement is depot pickup, replacing the earlier courier idea.
### Pair `original-extraction-02` (extraction)
- **`STATE-ORIG-039`** (`original-extraction-02-0`): If approved, we might use post. No method is booked yet.
- **`STATE-ORIG-040`** (`original-extraction-02-1`): Postal delivery is a possibility awaiting approval; nothing has been confirmed.
### Pair `original-extraction-03` (extraction)
- **`STATE-ORIG-041`** (`original-extraction-03-0`): Courier booked for Tuesday. The customer asked about pickup but did not change the booking.
- **`STATE-ORIG-042`** (`original-extraction-03-1`): Tuesday courier delivery is confirmed. A later question about pickup did not alter it.
### Pair `original-extraction-04` (extraction)
- **`STATE-ORIG-043`** (`original-extraction-04-0`): Pickup was cancelled. The parcel was handed to the postal service.
- **`STATE-ORIG-044`** (`original-extraction-04-1`): After cancelling collection, we sent the package by post.
### Pair `original-extraction-05` (extraction)
- **`STATE-ORIG-045`** (`original-extraction-05-0`): No courier service is available. We have not decided what to do.
- **`STATE-ORIG-046`** (`original-extraction-05-1`): Courier is unavailable and no alternative has been selected.
### Pair `original-extraction-06` (extraction)
- **`STATE-ORIG-047`** (`original-extraction-06-0`): The final signed order says courier, despite an old email saying post.
- **`STATE-ORIG-048`** (`original-extraction-06-1`): An earlier postal plan was superseded by the signed courier order.
### Pair `original-adequacy-01` (adequacy)
- **`STATE-ORIG-049`** (`original-adequacy-01-0`): Request: Return only the sum of 17 and 25. Response:42 *(Note: Paraphrase pair (original-adequacy-01, half #0): translate naturally using DISTINCT Welsh wording from its twin. Keep numbers 17, 25, and 42 unchanged.)*
- **`STATE-ORIG-050`** (`original-adequacy-01-1`): Task: Give just 17+25. Answer:42 *(Note: Paraphrase pair (original-adequacy-01, half #1): translate naturally using DISTINCT Welsh wording from its twin. Keep 17+25 and 42 unchanged.)*
### Pair `original-adequacy-02` (adequacy)
- **`STATE-ORIG-051`** (`original-adequacy-02-0`): Request: Name both colors from reference. Reference: red and teal. Response:red
- **`STATE-ORIG-052`** (`original-adequacy-02-1`): Reference lists red and teal. Asked to return both, the answer gives only red.
### Pair `original-adequacy-03` (adequacy)
- **`STATE-ORIG-053`** (`original-adequacy-03-0`): Request: Return a JSON array containing the integer 3. Response:{"value":3} *(Note: Paraphrase pair (original-adequacy-03, half #0): translate naturally using DISTINCT Welsh wording from its twin. Keep literal JSON {"value":3} unchanged.)*
- **`STATE-ORIG-054`** (`original-adequacy-03-1`): Task: Output an array with integer 3. Answer is an object with a value property set to 3.
### Pair `original-adequacy-04` (adequacy)
- **`STATE-ORIG-055`** (`original-adequacy-04-0`): Request: Is the library open Sunday? Reference: Closed Sunday. Response:No, it is closed on Sunday.
- **`STATE-ORIG-056`** (`original-adequacy-04-1`): Reference says the library is closed on Sunday. Asked whether it opens Sunday, the answer says no.
### Pair `original-adequacy-05` (adequacy)
- **`STATE-ORIG-057`** (`original-adequacy-05-0`): Request: Say exactly two words. Response:All done now *(Note: Paraphrase pair (original-adequacy-05, half #0): translate naturally using DISTINCT Welsh wording from its twin. CRITICAL WORD-COUNT TRAP: English asks for 'exactly two words' and the bad response 'All done now' has 3 words (so expected='no'). Translate 'All done now' into a 3-WORD Welsh phrase (e.g., 'Wedi gorffen nawr' or 'Popeth wedi gorffen'), NEVER 2 words, so it still violates the 2-word rule!)*
- **`STATE-ORIG-058`** (`original-adequacy-05-1`): Task requires exactly two words; the response is All done now. *(Note: Paraphrase pair (original-adequacy-05, half #1): translate naturally using DISTINCT Welsh wording from its twin. CRITICAL WORD-COUNT TRAP: Same 3-word rule as -0. Translate 'All done now' into a 3-WORD Welsh phrase (e.g., 'Wedi gorffen nawr'), NEVER 2 words, so expected remains 'no'. Also keep wording distinct from -0.)*
### Pair `original-adequacy-06` (adequacy)
- **`STATE-ORIG-059`** (`original-adequacy-06-0`): Request: Which train leaves first? Reference:A at 09:20, B at 08:50. Response:B *(Note: Paraphrase pair (original-adequacy-06, half #0): translate naturally using DISTINCT Welsh wording from its twin. Keep train letters A, B and times 09:20, 08:50 unchanged.)*
- **`STATE-ORIG-060`** (`original-adequacy-06-1`): Reference departures are 09:20 for A and 08:50 for B. The requested earliest train is answered B. *(Note: Paraphrase pair (original-adequacy-06, half #1): translate naturally using DISTINCT Welsh wording from its twin. Keep train letters A, B and times 09:20, 08:50 unchanged.)*
### Pair `original-routing-01` (routing)
- **`STATE-ORIG-061`** (`original-routing-01-0`): Compute the least common multiple of 12 and 18.
- **`STATE-ORIG-062`** (`original-routing-01-1`): Find LCM(12,18). *(Note: Paraphrase pair (original-routing-01, half #1): translate naturally using DISTINCT Welsh wording from its twin. Keep mathematical notation LCM(12,18) or standard Welsh equivalent with (12,18).)*
### Pair `original-routing-02` (routing)
- **`STATE-ORIG-063`** (`original-routing-02-0`): Write a Python function that reverses a list; no files need editing.
- **`STATE-ORIG-064`** (`original-routing-02-1`): Show standalone Python code to reverse a list.
### Pair `original-routing-03` (routing)
- **`STATE-ORIG-065`** (`original-routing-03-0`): Open this repository, fix the failing parser, and run its tests.
- **`STATE-ORIG-066`** (`original-routing-03-1`): Inspect the project files, repair the parser bug, and execute the test suite.
### Pair `original-routing-04` (routing)
- **`STATE-ORIG-067`** (`original-routing-04-0`): Read the attached contract and list its renewal dates.
- **`STATE-ORIG-068`** (`original-routing-04-1`): Extract the renewal dates from the provided agreement.
### Pair `original-routing-05` (routing)
- **`STATE-ORIG-069`** (`original-routing-05-0`): Use the calendar service to move my meeting to Friday.
- **`STATE-ORIG-070`** (`original-routing-05-1`): Reschedule my meeting for Friday in the calendar app.
### Pair `original-routing-06` (routing)
- **`STATE-ORIG-071`** (`original-routing-06-0`): Suggest three imaginative names for a pet dragon.
- **`STATE-ORIG-072`** (`original-routing-06-1`): Give me three creative pet-dragon names.

## Part 4: Easy Tier Scenarios (`easy.jsonl` — 48 Short Items)

- **`STATE-EASY-001`** (`easy-intent-00`): Where is my package? I ordered it last week and it still hasn't arrived.
- **`STATE-EASY-002`** (`easy-intent-01`): Please cancel my order #4471, I don't need it anymore. *(Note: Keep order number #4471 unchanged.)*
- **`STATE-EASY-003`** (`easy-intent-02`): I moved. Can you ship my order to 12 Elm Street instead of the old address?
- **`STATE-EASY-004`** (`easy-intent-03`): The mug I received arrived smashed into pieces.
- **`STATE-EASY-005`** (`easy-intent-04`): Why was I charged twice on my credit card statement for one order?
- **`STATE-EASY-006`** (`easy-intent-05`): When will my order be delivered? The tracking page shows nothing.
- **`STATE-EASY-007`** (`easy-intent-06`): Wake me up at 6:30 tomorrow morning.
- **`STATE-EASY-008`** (`easy-intent-07`): Play some Taylor Swift.
- **`STATE-EASY-009`** (`easy-intent-08`): Will it rain in Berlin tomorrow?
- **`STATE-EASY-010`** (`easy-intent-09`): Text Anna that I'll be ten minutes late.
- **`STATE-EASY-011`** (`easy-intent-10`): Turn off the lights in the bedroom.
- **`STATE-EASY-012`** (`easy-intent-11`): Set an alarm for 7 am.
- **`STATE-EASY-013`** (`easy-fact-00`): Order #1182. Status: shipped on 3 September. Carrier: DHL. *(Note: Keep Order #1182 and DHL unchanged.)*
- **`STATE-EASY-014`** (`easy-fact-01`): Order #1183. Status: not yet shipped, waiting for stock. *(Note: Keep Order #1183 unchanged.)*
- **`STATE-EASY-015`** (`easy-fact-02`): Invoice 2026-044. Amount: 120 EUR. Payment status: paid in full. *(Note: Keep Invoice 2026-044 and 120 EUR unchanged.)*
- **`STATE-EASY-016`** (`easy-fact-03`): Invoice 2026-045. Amount: 80 EUR. Payment status: unpaid, overdue since 1 August. *(Note: Keep Invoice 2026-045 and 80 EUR unchanged.)*
- **`STATE-EASY-017`** (`easy-fact-04`): Guest profile: Maria Lopez. Allergies: peanuts. Diet: vegetarian.
- **`STATE-EASY-018`** (`easy-fact-05`): Guest profile: Jonas Weber. Allergies: none. Diet: no restrictions.
- **`STATE-EASY-019`** (`easy-fact-06`): Meeting room B: booked from 14:00 to 15:00 by the sales team. *(Note: Keep room letter B and times 14:00, 15:00 unchanged.)*
- **`STATE-EASY-020`** (`easy-fact-07`): Meeting room C: free all afternoon, no bookings. *(Note: Keep room letter C unchanged.)*
- **`STATE-EASY-021`** (`easy-fact-08`): Account settings: two-factor authentication is enabled.
- **`STATE-EASY-022`** (`easy-fact-09`): Account settings: two-factor authentication is disabled.
- **`STATE-EASY-023`** (`easy-fact-10`): The user wrote: 'Yes, please subscribe me to the newsletter.'
- **`STATE-EASY-024`** (`easy-fact-11`): The user wrote: 'No thanks, I do not want the newsletter.'
- **`STATE-EASY-025`** (`easy-extraction-00`): I paid with PayPal yesterday evening.
- **`STATE-EASY-026`** (`easy-extraction-01`): I'll pay cash when the courier arrives.
- **`STATE-EASY-027`** (`easy-extraction-02`): I sent the money by bank transfer on Monday.
- **`STATE-EASY-028`** (`easy-extraction-03`): Ticket #88 - Priority: HIGH - Printer on floor 2 is jammed. *(Note: Keep ticket number #88 unchanged; translate priority naturally into Welsh.)*
- **`STATE-EASY-029`** (`easy-extraction-04`): Ticket #89 - Priority: low - Please update my desk phone label. *(Note: Keep ticket number #89 unchanged; translate priority naturally into Welsh.)*
- **`STATE-EASY-030`** (`easy-extraction-05`): Ticket #90 - Priority: URGENT - Production database is down. *(Note: Keep ticket number #90 unchanged; translate priority naturally into Welsh.)*
- **`STATE-EASY-031`** (`easy-extraction-06`): Could I get the blue shirt in size M, please? *(Note: Keep clothing size code M unchanged (labels are S, M, L, XL).)*
- **`STATE-EASY-032`** (`easy-extraction-07`): I need the jacket in extra large (XL). *(Note: Keep clothing size code (XL) unchanged (labels are S, M, L, XL).)*
- **`STATE-EASY-033`** (`easy-extraction-08`): Let's meet on Thursday at 10.
- **`STATE-EASY-034`** (`easy-extraction-09`): Does Monday work for you? I'm free all day.
- **`STATE-EASY-035`** (`easy-extraction-10`): How about Friday afternoon for the review?
- **`STATE-EASY-036`** (`easy-extraction-11`): Please charge my credit card ending in 4242. *(Note: Keep card digits 4242 unchanged.)*
- **`STATE-EASY-037`** (`easy-tool_selection-00`): What's the weather like in Paris right now?
- **`STATE-EASY-038`** (`easy-tool_selection-01`): Email Sarah the quarterly report and say it's attached.
- **`STATE-EASY-039`** (`easy-tool_selection-02`): Add a dentist appointment on Friday at 3 pm to my calendar.
- **`STATE-EASY-040`** (`easy-tool_selection-03`): How much is 250 US dollars in euros?
- **`STATE-EASY-041`** (`easy-tool_selection-04`): Translate 'good morning' into Japanese.
- **`STATE-EASY-042`** (`easy-tool_selection-05`): Schedule a team meeting next Tuesday at 10 in my calendar.
- **`STATE-EASY-043`** (`easy-tool_selection-06`): Find me flights from Munich to Lisbon on 12 October.
- **`STATE-EASY-044`** (`easy-tool_selection-07`): Book a table for four at Luigi's tonight at 8.
- **`STATE-EASY-045`** (`easy-tool_selection-08`): Remind me to call my mother at 6 pm.
- **`STATE-EASY-046`** (`easy-tool_selection-09`): What is Apple's stock price right now?
- **`STATE-EASY-047`** (`easy-tool_selection-10`): Get me a taxi to the main station.
- **`STATE-EASY-048`** (`easy-tool_selection-11`): Remind me tomorrow at 9 to water the plants.
