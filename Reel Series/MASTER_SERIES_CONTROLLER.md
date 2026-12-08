# MASTER SERIES CONTROLLER
Version: IRH-MASTER-CONTROLLER-1.2
Repository: Gdsk-Sravan/tpd-auto-publisher
Branch: main
Timezone: Asia/Kolkata (IST)

## 1. PURPOSE AND SCOPE
This is the single entry point for MANUAL requests to run the Indian Reality Hub content series. It selects exactly one series package for a normal daily dispatch, while each series keeps its own complete instructions and content log. This controller does not replace or rewrite series-specific research, safety, writing, visual, or delivery rules.

Do not run a series from memory. At the start of every dispatch, fetch this complete controller, the dispatcher log, and the latest instructions and content log for every series that may be selected. The GitHub main-branch copy is the source of truth. Then follow the selected series' complete instructions.

Scope is manual triggers only (for example: "run today's job", "trigger the job", "run now"). Existing scheduled automations are not changed by this file and must not be assumed to use this controller unless their own instructions are explicitly updated with owner approval.

## 2. REGISTERED SERIES
The registry is data, not hard-coded program logic. New series must be added as a registry entry with the fields below; the controller must continue to work with any number of registered series.

### Series A — Grab the Offer
- series_id: GRAB_IT_TODAY
- display_name: Grab the Offer
- enabled: true
- priority: 1 (smaller number = higher priority)
- instructions_path: Reel Series/Grab the Offer/BM-GRABIT-1_job_instructions.txt
- content_log_path: Reel Series/Grab the Offer/grabit_log.csv
- daily_limit: one successful package per IST calendar date, unless the user explicitly says REDO
- eligibility: at least one offer passes every mandatory rule in its own instructions, including official verification and minimum score
- success_definition: complete package required by the series instructions, with an offer verified on the run date; a no-offer result, technical failure, or incomplete package is NOT a successful Grab the Offer run
- consecutive_successful_day_cap: 2
- after_cap_fallback_series: MONEY_SAVER
- no_eligible_content_fallback_series: MONEY_SAVER
- technical_failure_fallback_series: MONEY_SAVER

### Series B — Money Saving Tips (Money-Saver Reel)
- series_id: MONEY_SAVER
- display_name: Money Saving Tips
- enabled: true
- priority: 2
- instructions_path: Reel Series/Money Saving Tips/BM-MONEYSAVER-2_job_instructions.txt
- content_log_path: Reel Series/Money Saving Tips/log.csv
- daily_limit: one successful package per IST calendar date, unless the user explicitly says REDO
- eligibility: use the guaranteed-topic ladder and all mandatory gates in its own instructions
- success_definition: the complete package required by its current instructions is delivered, including the mandatory script, visual/cover requirements or stated fallback, and log row
- fallback_series: none currently registered

### Future series
A new series is NOT eligible merely because its folder exists. The owner must add an enabled registry entry, assign its priority and rules, specify its instructions and log paths, and define its success, no-content, failure and consecutive-run behavior. Until then, treat it as inactive. Never invent a new series or infer its rules from its name.

## 3. PRIORITY AND DAILY SELECTION POLICY
Apply these rules in order. Higher rules override lower rules.

0. **Explicit series request:** If the user clearly names an enabled registered series (for example, "run Money Saving Tips"), honor that choice instead of AUTO priority, provided it does not violate the hard two-day Grab cap, a series daily limit, or the daily duplicate guard. A user must say "OVERRIDE CAP" explicitly to bypass the two-day cap; never infer an override. A named series that is disabled or not registered must not be run.
1. **REDO override:** If the user's trigger explicitly contains the standalone word REDO, rerun the series that produced the latest successful package for the current IST date, if its own instructions permit REDO. Do not treat a same-day REDO as an additional consecutive calendar day. If no successful package exists today, continue with the normal selection rules. Do not silently redo a different series.
2. **Daily duplicate guard:** If a complete package has already been successfully dispatched today and the user did not say REDO, return ALREADY DONE TODAY with a brief summary and stop. Do not create a second normal package by switching series.
3. **Two-day Grab cap:** If Grab the Offer completed successfully on each of the two immediately preceding consecutive IST calendar dates, Money Saving Tips is mandatory today, even if a strong offer is available. A missed calendar date or a successful non-Grab dispatch breaks the consecutive Grab streak. Multiple runs on one date count as one day only.
4. **Grab priority:** If the two-day cap does not apply, evaluate Grab the Offer first because it has the highest registered priority. Read its latest instructions and log, then conduct its required live scan and verification.
5. **No qualifying offer:** If Grab the Offer reports NO QUALIFYING OFFER, do not lower its standard, use an old offer, or fabricate one. Record that result as a non-successful Grab attempt, then immediately run Money Saving Tips in the same dispatch. The Grab result is an internal selection outcome; the user-facing dispatch should clearly state that Money Saving Tips was selected because no offer qualified.
6. **Grab technical failure or incomplete package:** Treat it as a non-success. Attempt its configured fallback, Money Saving Tips, once in the same dispatch. Do not loop back to Grab or repeatedly retry a failed series within the same dispatch.
7. **After Money Saving Tips:** A successful Money Saving Tips dispatch resets the Grab consecutive-success streak. At the next manual dispatch, evaluate Grab the Offer first again, unless a future owner-approved registry rule takes precedence.
8. **Future series:** Among enabled eligible series, use the registered priority and per-series cap/fallback rules. Do not let an unconfigured future series override the two current owner-approved rules. If two registry rules conflict or a required field is missing, stop and ask the owner rather than guessing.

## 4. WHAT COUNTS AS A CONSECUTIVE GRAB DAY
A Grab day counts only when:
- a real qualifying offer is verified on that run date;
- every mandatory Grab deliverable is completed, including the cover fallback if the image tool fails; and
- the dispatch log records SUCCESS.

Count distinct consecutive IST calendar dates, not the number of attempts. A REDO on the same date does not add another day. A no-offer result, technical failure, incomplete package, successful Money Saving Tips dispatch, or missed calendar date breaks the streak. After two consecutive successful Grab dates, the next dispatch must be Money Saving Tips.

The controller log is the authoritative record of dispatch order and successful series runs. Reconcile it with each series' content log. If the two disagree, do not guess: use the controller log for dispatch/streak order, use the series log for that series' own content/repeat checks, identify the mismatch, and request owner resolution before a potentially repeated or incorrectly numbered package is produced.

## 5. REQUIRED RUN PROCEDURE
For every manual dispatch:

A. Read the latest complete Reel Series/MASTER_SERIES_CONTROLLER.md from GitHub main.
B. Read the complete Reel Series/dispatcher_log.csv from GitHub main.
C. Fetch the latest instructions and content log for each series that may be selected by the rules. Read the complete files, not excerpts.
D. Determine the current date/time from an authoritative current-time source and convert to IST. Never use an assumed date.
E. Apply the daily duplicate guard, REDO rule and consecutive-day calculation.
F. Select the eligible series using the priority rules. For Grab the Offer, finish its live offer verification before deciding whether it qualifies.
G. Run the selected series strictly under its own latest instructions. The controller may decide which series runs and whether a fallback runs; it must not weaken the selected series' content standards.
H. If a configured fallback is required, run it once. Clearly record why the first series was not successful.
I. Determine the final outcome using the registry's success definition. Never mark a partial package as SUCCESS.
J. Append exactly one dispatch row to Reel Series/dispatcher_log.csv after the dispatch outcome is known. Use the next dispatch number for that IST date. The dispatcher log records attempts and the final series. Do not invent a successful outcome if a write fails; report the logging failure.
K. Provide the final series package in the exact order and format required by that series. Add only a short dispatch note identifying the selection reason and any fallback. Do not dump the controller's internal research or scoring.

## 6. CONTENT LOGS AND DISPATCH LOGS
- Reel Series/dispatcher_log.csv is the central, append-only source of truth for dispatch attempts, selection reasons, outcomes, and consecutive Grab-day tracking. Update it after each dispatch; never rewrite historical rows.
- Each series' own content log remains the source of truth for its episode/offer number, topic/offer repetition, opening-style rotation and other series-specific checks.
- Follow the selected series' own permission rules for writing its content log. If its instructions require owner approval before a GitHub write, show the exact proposed CSV row and ask before appending. Never claim it was committed unless the GitHub tool confirms it.
- To prevent loss of history while a content-log row is awaiting approval, store the exact proposed content-log row in the dispatch log's content_log_row field and mark content_log_status as PENDING_APPROVAL. On later runs, use pending rows as supplementary duplicate/numbering evidence; do not ignore them. Once the owner approves and the content log is updated, change the corresponding dispatch row only if the controller's log policy allows an explicit status update; otherwise append a separate reconciliation event (never erase the original dispatch event).
- If a content log is already updated, mark APPENDED and leave content_log_row blank or retain the exact row as a mirror, consistently.
- If a series log cannot be fetched, follow that series' own fallback rules and record the limitation. Do not fabricate a log or overwrite an existing file with a blank template.

## 7. FAILURE, FALLBACK AND SAFETY
- If Reel Series/dispatcher_log.csv cannot be fetched, parsed or reconciled, the Grab consecutive-day cap cannot be safely evaluated. Do not select Grab the Offer on an uncertain streak. If Money Saving Tips is available and has not already completed today, run it as the safe fallback and record LOG_CHECK_LIMITED; otherwise stop and ask the owner to restore/reconcile the dispatch log.
- If Reel Series/dispatcher_log.csv cannot be appended after a dispatch, report the exact logging failure. Do not claim the dispatch was fully recorded. On the next run, if the streak cannot be reconstructed from reliable records, use the safe Money Saving Tips fallback until the log is repaired.
- A fallback is permitted only when the registry explicitly names it. Attempt each series at most once per dispatch.
- A content result such as NO QUALIFYING OFFER is not a technical error, but it still activates the configured fallback.
- Never relax official verification, minimum scores, audience-value standards, safety checks, language rules, length limits, visual requirements or other series gates to force a package.
- If both the selected series and its fallback fail, record FAILED or PARTIAL accurately and explain the blocker. Do not create a third unconfigured series run.
- Never publish, upload or schedule social content unless a separate owner-approved workflow explicitly authorizes it. This controller only prepares packages and maintains its dispatch record.
- The current public brand is Indian Reality Hub (@indianrealityhub). New content must follow the latest approved brand migration instructions in each series. Preserve legacy technical IDs, folder names and prompt versions where required for compatibility.

## 8. FUTURE SERIES REGISTRY TEMPLATE
Copy and complete this entry when the owner approves a new series:

- series_id: UNIQUE_UPPERCASE_ID
- display_name: Human-readable name
- enabled: false until explicitly activated
- priority: integer (smaller = higher priority)
- instructions_path: exact repository path
- content_log_path: exact repository path
- daily_limit: explicit rule
- eligibility: exact test for whether it can run
- success_definition: mandatory deliverables that must be complete
- consecutive_successful_day_cap: integer or NONE
- after_cap_fallback_series: registered series_id or NONE
- no_eligible_content_fallback_series: registered series_id or NONE
- technical_failure_fallback_series: registered series_id or NONE

Also define how it interacts with existing priority rules, whether it can interrupt the Grab/Money-Saver cycle, and what happens when its own daily limit is reached. Until those details are approved, keep it disabled.

## 9. DISPATCH LOG SCHEMA
File: Reel Series/dispatcher_log.csv
Columns (fixed order):
dispatch_id,date_ist,timestamp_ist,trigger_type,requested_series,primary_candidate,attempted_series,final_series,selection_reason,outcome,package_complete,content_log_path,content_log_status,content_log_row,grab_streak_after,notes

- dispatch_id: YYYYMMDD-NN, sequential within the IST date.
- trigger_type: MANUAL or REDO.
- requested_series: normally AUTO; otherwise the exact series requested by the owner.
- primary_candidate: first series evaluated by priority.
- attempted_series: ordered series IDs attempted, separated by semicolons.
- final_series: series that produced the final package, or NONE.
- selection_reason: short reason, such as PRIORITY_OFFER, TWO_DAY_CAP, NO_QUALIFYING_OFFER_FALLBACK, TECHNICAL_FAILURE_FALLBACK, or EXPLICIT_REDO.
- outcome: SUCCESS, ALREADY_DONE, NO_CONTENT, PARTIAL, or FAILED.
- package_complete: TRUE or FALSE.
- content_log_path: exact path for the final series' content log, or blank.
- content_log_status: APPENDED, PENDING_APPROVAL, NOT_APPLICABLE, or FAILED.
- content_log_row: exact CSV row proposed by the series, escaped correctly as a field in this CSV; blank when not applicable.
- grab_streak_after: number of consecutive successful Grab calendar days after this dispatch (0, 1, or 2).
- notes: brief factual details only.

Quote text fields with double quotes and escape embedded double quotes by doubling them. Never delete or reorder historical rows.

## 10. CURRENT OWNER-APPROVED POLICY SUMMARY
- Grab the Offer is first priority.
- It can run successfully for at most two consecutive calendar days.
- On the next day/dispatch after two consecutive successful Grab days, Money Saving Tips is mandatory.
- If no valid offer qualifies, run Money Saving Tips immediately.
- After Money Saving Tips succeeds, check Grab the Offer again on the next manual trigger.
- This registry is extensible; future series require explicit registration and activation.
- Do not change existing scheduled automations as a side effect of a manual-controller change.
