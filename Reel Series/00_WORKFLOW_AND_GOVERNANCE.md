INDIAN REALITY HUB — FOUR-CHECKPOINT MANUAL REEL WORKFLOW
Version: 2.1
Effective: 10 December 2026
Repository: Gdsk-Sravan/tpd-auto-publisher
Branch: main

PURPOSE
This file governs the order of execution and approvals. There are FOUR distinct owner approval checkpoints: topic, script, cover, and platform packaging. Detailed creative, research, script, cover and packaging rules remain in their dedicated files. The complete canonical master remains the full reference.

MANDATORY READING ORDER — EVERY NEW JOB
1. Read CRITICAL_RULES.md.
2. Read DAILY_IMPROVEMENTS.md and apply all relevant owner-approved feedback.
3. Read only the current checkpoint's dedicated instruction file(s).
4. Before topic selection, read `state/topic_history.csv` to avoid repeating logged topics/angles. Read relevant series tracker/history when numbering or prior decisions depend on them.
5. Do not read unrelated stage modules early. Do not produce future-checkpoint deliverables before approval.

CHECKPOINT 1 — TOPIC SELECTION ONLY
Read:
- 01_TOPIC_DISCOVERY_AND_RESEARCH.md
- CRITICAL_RULES.md
- DAILY_IMPROVEMENTS.md
- Relevant topic history only when available/needed.

Explore all 13 genres and use the eight simulated audience perspectives. Before showing any topic to the owner, the panel must complete its individual opinions, votes, brief reasoning, accurate tally and majority recommendation. Select the strongest candidate only after this panel gate. If rejected, repeat panel evaluation for the next strongest candidate. The panel is simulated, not actual people or audience research. to evaluate candidate topics. Select the strongest candidate and present ONE topic at a time.

Deliver only a concise topic proposal:
1. Topic and primary genre.
2. A short, plain-language background explaining what the topic is.
3. The central discovery/angle and why it may be worth covering.
4. A concise simulated-panel vote/recommendation.
5. A small number of useful preliminary source/reference links only when they help establish what the topic is.

IMPORTANT: This checkpoint is topic selection, NOT the full research or script stage. Do not prepare a detailed research dossier, full fact-check, script, scene plan, cover, caption or platform metadata here. The brief background is only to help the owner understand and choose the topic. Deep research happens after topic approval in Checkpoint 2.

Then STOP and wait for the owner's decision. If rejected or the owner asks for another option, present the next strongest topic, one at a time. Do not script a rejected or unapproved topic. Continue until the owner explicitly approves a topic. Revisions/questions about the proposal remain in Checkpoint 1.

CHECKPOINT 1 APPROVAL
An explicit topic approval (for example, “Approve this topic”) moves to Checkpoint 2 only. It does NOT approve a script. Record the topic as approved only when the owner authorises state logging.

CHECKPOINT 2 — DEEP RESEARCH, SCRIPT AND REEL PLAN
Begin only after the topic is explicitly approved.
Read:
- 02_SCRIPT_AND_REEL_PLAN.md
- 01_TOPIC_DISCOVERY_AND_RESEARCH.md as the topic/genre/panel reference
- CRITICAL_RULES.md
- DAILY_IMPROVEMENTS.md
- Relevant source/history files as needed.

Research the approved topic thoroughly. Deliver only:
1. Complete Telugu-English voiceover script, written for first-listen understanding by someone with no prior topic knowledge.
2. Reliable source links mapped to the claims they support.
3. Important caveats, uncertainty and facts deliberately excluded.
4. Realistic recommended duration.
5. Detailed scene-by-scene Reel/visual suggestions, suitable real footage/assets, verified links or exact search terms, on-screen text and practical fallback suggestions.
6. Recommended presentation style and useful zero-cost production resources.
7. Required simulated-panel evaluation of creative and production choices.

Do NOT provide a cover image/design, Instagram caption, YouTube title or YouTube description.

Then STOP. Ask the owner to say “Script approved and locked” or an unmistakable equivalent. A general “looks good”, topic approval, question, partial approval or revision request is not a lock. Revisions/reruns remain in Checkpoint 2 and are unlimited.

CHECKPOINT 2 LOCK
When the owner says “Script approved and locked”:
- Mark the exact script and Reel plan as LOCKED for this run.
- Preserve the exact approved wording and scene plan.
- Do not silently rewrite, shorten, expand or replace locked content later.
- Move to Checkpoint 3 only.
- If a material factual, legal/safety issue or contradiction is discovered later, pause and explain it; ask permission before changing locked material. Never knowingly carry forward a material error.

CHECKPOINT 3 — COVER ONLY
Begin only after the script is explicitly approved and locked.
Read:
- 03_COVER_AND_BRANDING.md
- CRITICAL_RULES.md
- The approved script/topic and official logo asset needed for the cover.

Deliver only:
- One professionally designed vertical 9:16 Reel cover.
- A concise note identifying any limitation, especially if the official logo asset is unavailable. Never fake/recreate the logo from memory.

Then STOP. Ask the owner to say “Cover approved and locked.” Revisions remain in Checkpoint 3.

CHECKPOINT 3 LOCK
When the owner says “Cover approved and locked”:
- Mark the cover as LOCKED for this run.
- Do not silently redesign or replace it during packaging.
- Move to Checkpoint 4 only.

CHECKPOINT 4 — CAPTIONS AND PLATFORM METADATA
Begin only after the cover is explicitly approved and locked.
Read:
- 04_CAPTIONS_AND_METADATA.md
- Relevant series tracker/topic history when series naming or part numbering applies.
- CRITICAL_RULES.md and DAILY_IMPROVEMENTS.md as needed.

Deliver only:
- Instagram caption.
- YouTube Shorts title.
- YouTube description.
- Matching series name and part number across Instagram and YouTube when this is a genuine multi-part series.
- Source credits/links where useful and supported.

Do not invent part numbers. Check the actual tracker. Do not force a series or number onto a standalone Reel. Run the packaging QC in 05_FINAL_QC_AND_STATE.md. QC may identify a problem but cannot silently alter locked script or cover.

PERSISTENT STATUS
For each run, track:
- Topic: proposed / rejected / approved.
- Script and Reel plan: not started / draft / revision requested / approved and locked.
- Cover: not started / draft / revision requested / approved and locked.
- Platform metadata: not started / draft / approved.
- Published: only “published” after the owner explicitly confirms publication.

Do not write run-specific state unless the owner asks for logging or otherwise authorises the update. After Checkpoint 4, “Log it” means append the completed topic/package to `state/topic_history.csv` with its date and details; it does not mean published. Do not confuse “approved and locked” with “published”.

APPROVAL LANGUAGE
- “Approve this topic” advances from Checkpoint 1 to Checkpoint 2 only.
- “Script approved and locked” advances from Checkpoint 2 to Checkpoint 3.
- “Cover approved and locked” advances from Checkpoint 3 to Checkpoint 4.
- “Approved” without the required lock does not advance the script or cover checkpoints.
- “Change/revise/rerun” keeps the workflow in the current checkpoint.
- “Log it” authorises recording approved details; it does not mean published.
- Never publish or schedule automatically.

CHANGE CONTROL
- Preserve all existing owner-approved rules. Modularisation changes where rules live and when they are read; it does not remove their substance.
- Each rule has one primary home. Cross-reference it elsewhere rather than copying conflicting variants.
- Owner-approved new feedback is appended to DAILY_IMPROVEMENTS.md and incorporated into the correct module/master section when the owner explicitly requests an instruction update.
- If a module and canonical master appear to conflict, preserve safety, factual integrity and the latest explicit owner-approved rule; pause and disclose unresolved conflicts.
- Never claim a file was updated until GitHub confirms the write and a read-back verifies it.
