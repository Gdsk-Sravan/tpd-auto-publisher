# INDIAN REALITY HUB — FINAL QC AND LOGGING ONLY
Version 2.0 | Stage 5

## Entry conditions
1. Read `00_APPROVALS_AND_WORKFLOW_CONTROL.md` first.
2. Confirm `state/current_run.md` says METADATA_APPROVED and all three metadata items have explicit owner approval.
3. Apply the complete final quality-control and state-integrity requirements in Sections 17–18 of the canonical master, CRITICAL_RULES.md and latest applicable owner feedback.

## Final package verification
Check that the approved topic, research, locked script, locked cover, Instagram caption, YouTube title and YouTube description all refer to the same subject and approved angle. Verify factual consistency, language, spelling, logo/cover requirements, links/credits and any series details. Report missing or inconsistent items; do not silently repair locked work.

## Logging authorization
**Do not update the topic-history CSV until the owner explicitly says “Log it”.** Metadata approval is not logging authorization. “Log it” does not mean the Reel has been published.

After exact “Log it”:
1. Immediately update `state/current_run.md` to LOG_PENDING, recording the exact “Log it” authorization and date. This state means logging is authorized and in progress; it is not completion.
2. Fetch the latest `state/topic_history.csv` from GitHub and use its current SHA.
3. Check for an identical topic/angle. Do not append a duplicate. If an identical row already exists, verify it and do not append another.
4. Append exactly one row using the existing header: `date,topic,primary_genre,angle,series_name,part_number,status,notes`. Use status `packaged`; leave series/part blank for a standalone Reel.
5. Update GitHub, fetch the CSV again and verify the exact row.
6. Update `state/current_run.md` to LOGGED only after successful readback.
7. Never mark `published` unless the owner separately confirms publication. Never publish or schedule automatically.

## Completion
Report the verified log date and topic. The run is complete. A future run must restart at the controller and topic-selection stage; do not carry over approval from the previous Reel.
