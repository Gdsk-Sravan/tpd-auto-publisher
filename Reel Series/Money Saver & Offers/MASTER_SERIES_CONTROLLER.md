# MASTER SERIES CONTROLLER
Version: IRH-MASTER-CONTROLLER-1.6
Repository: Gdsk-Sravan/tpd-auto-publisher
Branch: main
Timezone: Asia/Kolkata (IST)

## 1. PURPOSE
This is the single entry point for ALL Indian Reality Hub Money Value Reels dispatches, whether initiated manually in ChatGPT or by a scheduled ChatGPT automation. The canonical job name is INDIAN REALITY HUB — MONEY VALUE REELS (IRH MONEY VALUE REELS). There is one active daily series: MONEY_SAVER. Grab the Offer is no longer a separate dispatch series; offers are one of four content pillars inside Money Saver. The canonical controller and dispatch log live at this folder root; each job's own instructions and content log live in its named subfolder.
Do not run from memory. At every manual dispatch, fetch this controller, dispatcher_log.csv, the complete Money Saver instructions, log.csv and moments.md from GitHub main. The GitHub copy is the source of truth. Use an authoritative current-time source and IST.
This controller governs both manual and scheduled ChatGPT executions. Every scheduled prompt must fetch and obey this controller and the complete canonical job instructions; it may not introduce conflicting rules.

## 2. ACTIVE SERIES REGISTRY
### Money Saver — the only active series
- series_id: MONEY_SAVER
- display_name: Indian Reality Hub — Money Saver
- enabled: true
- priority: 1
- instructions_path: Reel Series/Money Saver & Offers/Money Saving Tips/BM-MONEYSAVER-2_job_instructions.txt
- content_log_path: Reel Series/Money Saver & Offers/Money Saving Tips/log.csv
- daily_limit: one successful package per IST calendar date, unless the owner explicitly says REDO
- pillars: SAVE BEFORE SPENDING; GET YOUR MONEY BACK; AVOID UNNECESSARY COSTS; CLAIM A BENEFIT
- eligibility: one topic passes all five mandatory audience-relevance, money-value, verification, actionability and honesty gates in the current Money Saver instructions
- success_definition: complete package required by Money Saver instructions is delivered, including required script, visual/cover, caption, YouTube text and exact proposed log row; owner approval is still required before writing the content log
- fallback: none. Do not run a second content series when no topic qualifies or a tool fails. Use only a documented safe fallback that preserves truth and safety; otherwise report the blocker.

### Legacy Grab the Offer folder
The folder Reel Series/Money Saver & Offers/Grab the Offer/ contains the preserved legacy instructions and log for audit/history and compatibility. It is NOT an active registered dispatch series. Do not run it separately during normal AUTO dispatch or rewrite its historical content. Its offer research concepts may be used within the Money Saver offer pillar, subject to the unified Money Saver rules.
Future series require explicit owner approval and a registry entry before activation.

## 3. DAILY SELECTION
1. If the user explicitly requests Money Saver, run Money Saver. If the user says AUTO or asks to run today's job, run the unified Money Saver job.
2. Check dispatcher_log.csv and the Money Saver content log for a successful package today. If one exists and the user did not say REDO, return ALREADY DONE TODAY and stop.
3. A standalone REDO request permits a new package for today's date if the series instructions allow it. Do not count same-day REDO as an additional day.
4. Do not evaluate Grab the Offer first or route to it. There is no separate Grab priority, two-day streak cap or no-offer fallback.
5. The four Money Saver pillars compete on audience relevance and real money value. Select the strongest verified, actionable topic. A verified offer can win, but it does not automatically outrank a broad everyday savings/refund/rights topic.
6. If no topic passes all five gates, report NO QUALIFYING MONEY SAVER TOPIC and explain briefly. Do not force a weak or irrelevant topic.

## 4. REQUIRED RUN PROCEDURE
A. Fetch this controller, dispatcher_log.csv, Money Saver instructions, log.csv and moments.md from GitHub main.
B. Get current local date/time from an authoritative source and use IST.
C. Apply duplicate/REDO rules.
D. Run the unified Money Saver research and content workflow strictly under its complete current instructions.
E. Confirm the package contains all mandatory deliverables. A missing cover/image or other required item means PARTIAL, not SUCCESS, unless the instructions explicitly provide a valid fallback.
F. Show the exact proposed content-log row and ask the owner before any GitHub content-log write if approval is required. Never claim a write succeeded unless the GitHub tool confirms.
G. Append exactly one dispatch row to dispatcher_log.csv after the outcome is known. Never invent a successful outcome if a write fails; report logging failure.
H. Deliver the package in the order required by the Money Saver instructions. Do not expose internal scoring/research dumps unless the owner asks.

## 5. LOGS AND HISTORY
- Reel Series/Money Saver & Offers/dispatcher_log.csv is append-only. Never delete, reorder or rewrite historical dispatch rows.
- Reel Series/Money Saver & Offers/Money Saving Tips/log.csv is the single active content/repetition log. Preserve all historical rows and its schema.
- Legacy Reel Series/Money Saver & Offers/Grab the Offer/grabit_log.csv remains untouched and is not consulted for active episode numbering.
- Preserve the existing dispatcher CSV schema, including legacy grab_streak_after. For all new unified Money Saver dispatches set grab_streak_after to 0; do not use it to select content.
- If a content-log row awaits approval, include the exact proposed row in the dispatch row and mark PENDING_APPROVAL. On later runs use pending rows as supplementary duplicate/numbering evidence. After approval, update the content log only with explicit approval; reconcile the dispatcher record using an append-only reconciliation event if required. Never erase the original dispatch event.
- If a series log cannot be fetched, do not fabricate a log or overwrite it with a blank template. Follow a safe documented fallback and record the limitation.

## 6. SAFETY AND BOUNDARIES
- Never relax official verification, audience relevance, money-value, actionability, honesty, safety, language, length or visual requirements to force a package.
- Never claim a discount, refund, compensation, benefit or approval is guaranteed unless official terms genuinely guarantee it for the stated eligible person and conditions.
- Never encourage unnecessary purchases, borrowing, taking a credit card, sharing OTP/PIN/passwords, gambling or risky financial behaviour.
- Never publish, upload or schedule social content. This controller prepares packages only.
- Current public brand: Indian Reality Hub (@indianrealityhub). Follow current approved brand/logo instructions in the Money Saver file. Preserve technical IDs and legacy folder names where required.

## 7. DISPATCH LOG SCHEMA
File: Reel Series/Money Saver & Offers/dispatcher_log.csv
Columns remain fixed and historical rows must remain unchanged:
dispatch_id,date_ist,timestamp_ist,trigger_type,requested_series,primary_candidate,attempted_series,final_series,selection_reason,outcome,package_complete,content_log_path,content_log_status,content_log_row,grab_streak_after,notes
- dispatch_id: YYYYMMDD-NN, sequential within IST date.
- trigger_type: MANUAL or REDO.
- requested_series: normally AUTO, otherwise exact owner request.
- primary_candidate: MONEY_SAVER.
- attempted_series: MONEY_SAVER.
- final_series: MONEY_SAVER or NONE.
- selection_reason: UNIFIED_MONEY_SAVER, EXPLICIT_REDO, ALREADY_DONE or NO_QUALIFYING_TOPIC.
- outcome: SUCCESS, ALREADY_DONE, NO_CONTENT, PARTIAL or FAILED.
- package_complete: TRUE or FALSE.
- content_log_path: Money Saver log path, or blank.
- content_log_status: APPENDED, PENDING_APPROVAL, NOT_APPLICABLE or FAILED.
- content_log_row: exact proposed CSV row escaped as one field, or blank.
- grab_streak_after: always 0 for new rows; retained only for schema compatibility.
- notes: concise factual detail.

## 8. OWNER-APPROVED POLICY SUMMARY
- One active series: MONEY_SAVER.
- Four pillars: save before spending; get money back; avoid unnecessary costs; claim a benefit.
- Topic selection starts from an ordinary viewer's real-life situation and money outcome, not category rotation or offer availability.
- Editorial relevance target: at least 50% plausible audience connection; aim for 70–80%, without inventing population statistics.
- A real, broad and actionable everyday topic may outrank a large but narrowly restricted discount.
- Grab the Offer is now an offer pillar, not a separate job or fallback.
- Do not change scheduled automation IDs/schedules as a side effect of this manual-controller update.
## 9. PUBLIC-FACING LABELS AND COUNTERS
One unified research/dispatch/production workflow has TWO viewer-facing labels:
- MONEY SAVER #001, #002, #003... for everyday savings, refunds, consumer rights, avoiding unnecessary costs and claiming benefits.
- GRAB THE OFFER #001, #002, #003... for a specific live/verified offer or time-limited deal where the offer itself is the central story.
These are public editorial labels, not separate dispatch series or automations. The controller still dispatches only MONEY_SAVER. Do not create two packages in one run.
Classify a general right/refund/fee-avoidance/bill-saving/benefit-claim story as MONEY SAVER. Classify a specific current retailer/bank/travel offer with a defined offer window as GRAB THE OFFER. Both follow the same unified research, verification, audience relevance and safety gates.
Use the exact top-of-video label from the opening frame and repeat it consistently on the cover: `MONEY SAVER #NNN` or `GRAB THE OFFER #NNN`.
Maintain independent three-digit counters. Use the new `public_series` and `public_episode_number` fields in Money Saving Tips/log.csv, the legacy Grab log only as supporting history, and pending dispatcher proposals. Never infer a historical number from row order alone. Do not reuse a number reserved by a pending dispatcher row unless the owner confirms it was cancelled/not published.
Current baseline: restaurant service-charge package is reserved as MONEY SAVER #003 pending owner approval/publication confirmation; next Money Saver number is #004 unless owner confirms #003 was cancelled/not published. Legacy Grab log is header-only, so next Grab the Offer number is #001.
Do not change the one-series dispatch registry, research workflow or automation identity.

## 10. CANONICAL JOB NAME AND SHARED MANUAL/SCHEDULED RULES
- Canonical job name: INDIAN REALITY HUB — MONEY VALUE REELS (short: IRH MONEY VALUE REELS).
- This controller and the complete current Money Saver instructions are the single source of truth for BOTH manual ChatGPT runs and scheduled ChatGPT automation runs.
- Every execution mode must fetch and read this complete controller, dispatcher_log.csv, complete Money Saver instructions, log.csv and moments.md from GitHub main before work. Apply identical IST duplicate/REDO checks, four-pillar research, relevance/value scoring, verification, candidate stopping rule, scripts, language allocation, public labels/counters, safety, package completeness, owner log approval and final audit.
- Scheduled automation prompts are launchers only. They must not add competing content rules, separate fallback ladders, alternate research quotas or override the canonical GitHub instructions. If any prompt conflicts, this controller and latest dated owner-approved instructions win.
- Manual and scheduled runs share one daily duplicate check. No duplicate package on the same IST date unless the owner explicitly requests REDO.
- Preserve the technical folder/file names and legacy identifiers for compatibility. The human-facing job name is IRH MONEY VALUE REELS; the viewer-facing episode labels remain MONEY SAVER #NNN and GRAB THE OFFER #NNN.

## 10. CANONICAL JOB NAME AND SHARED EXECUTION RULES
Canonical job display name: **IRH Money Saver & Offers**.
Use this name in ChatGPT task/automation titles, manual run references and internal package headings where a job name is requested. The legacy technical folder and filename remain unchanged to avoid breaking existing paths.

SAME RULES FOR MANUAL AND SCHEDULED CHATGPT RUNS:
- Every manual ChatGPT-triggered run and every scheduled ChatGPT run must fetch and follow the same complete current canonical Money Saver instruction file from GitHub main, plus this controller, dispatcher log, Money Saver content log and moments bank.
- The complete GitHub instruction files are the source of truth on every run. Never let an automation's saved prompt, prior chat, memory, summary or cached instructions override newer GitHub rules.
- Both execution paths must use identical topic-selection gates, research/verification standards, audience relevance, money-value criteria, four pillars, language/script standard, tenth-class comprehension test, visuals, captions, YouTube deliverables, public series labels and independent numbering, safety rules, output order and approval/logging requirements.
- The only differences allowed are operational trigger/schedule mechanics. Do not create different editorial standards or separate fallback rules for manual versus scheduled execution.
- If a run cannot fetch or fully read the canonical files, stop and report the exact blocker; do not proceed from memory or a partial copy.

## OWNER-APPROVED PUBLIC LABEL OVERRIDE — NO EPISODE NUMBERS (2026-12-08)
The only public-facing series labels are:
- MONEY SAVING TIPS
- GRAB THE OFFER

Use the selected plain label exactly as written. Never append an episode number, sequence number, hashtag-number or counter. Do not maintain, increment, reserve, infer, check or announce public episode counters. Do not store public episode numbers in logs, dispatcher proposals, captions, cover text, scripts, filenames or other state. If an existing content-log schema has a public_episode_number column, leave it blank for all new rows; preserve historical rows unchanged. The public_series field may store only MONEY_SAVING_TIPS or GRAB_THE_OFFER.

Classification remains unchanged: general savings/refunds/consumer rights/fee avoidance/benefits use MONEY SAVING TIPS; a specific live offer/deal whose redemption is the central viewer action uses GRAB THE OFFER. Both are part of one unified workflow.

This dated owner-approved override supersedes every older numbered-label, independent-counter, reserved-number, baseline-number and public episode-number storage instruction in this controller and the canonical Money Saver instructions. Preserve technical paths, filenames, automation IDs and all unrelated workflow/logging rules.


## OWNER-APPROVED MANUAL RERUN POLICY — UNLIMITED UNTIL TOPIC ACCEPTANCE (2026-12-08)
This dated rule overrides every daily-limit, duplicate-stop and REDO-only restriction above for MANUAL runs.
- A manual request to run the job is always allowed, even if one or more packages were generated earlier on the same IST date.
- The owner may rerun the manual job as many times as needed while reviewing topics. Do not require the word REDO, a special phrase, or a reason.
- If the owner dislikes/rejects a proposed topic or package, treat the next manual run as a fresh topic-selection attempt. Do not block it as ALREADY DONE TODAY.
- Continue selecting and researching a materially different promising topic; do not recycle the rejected topic or merely rephrase its hook unless the owner explicitly asks to revisit it.
- A generated package is a proposal, not owner acceptance. Do not treat a topic as accepted/published merely because the package was delivered. Only record content in the content log after the existing explicit owner-approval requirement is satisfied.
- Keep dispatcher logging append-only and record each manual attempt accurately. Use trigger_type MANUAL for an ordinary manual request and REDO only when the owner explicitly says REDO; neither trigger type limits further manual runs.
- This unlimited rerun permission applies to MANUAL runs only. It does not change the scheduled automation's normal daily execution cadence or authorize duplicate scheduled runs.
- All research, verification, safety, quality, visual and package-completeness gates remain mandatory. Unlimited reruns do not mean lowering standards or forcing a weak topic.


## 11. CANONICAL FOLDER ENTRY POINT (2026-12-10)
All files for the unified Money Saver & Offers workflow are grouped under `Reel Series/Money Saver & Offers/`. At the start of every manual or scheduled run, open this folder first and read this controller plus `dispatcher_log.csv`. Then read the canonical active Money Saver instruction file, its `log.csv` and `moments.md` from the `Money Saving Tips/` subfolder. The `Grab the Offer/` subfolder preserves the legacy offer instructions and log for reference only; it is not a separate dispatch job. Do not search for these job files in their former top-level `Reel Series/` locations. The GitHub folder and this controller are the single navigation entry point.
