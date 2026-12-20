# INDIAN REALITY HUB — APPROVALS AND WORKFLOW CONTROL
Version 2.1 | Mandatory entry point for every run

## Absolute rule
**Always read this file first whenever the owner asks to run, continue, resume, revise or advance the Reel Creation job.** Then read the current-run state. Do not begin work until the current stage and required approval are verified.

## Source-of-truth hierarchy
1. This file controls routing, stage permissions and approval gates.
2. `INDIAN_REALITY_HUB_MASTER_REEL_CREATION_JOB_v1.0.txt` is the complete canonical source for detailed content, research, creative, production, safety, brand and QC requirements. Do not delete or weaken its requirements.
3. `CRITICAL_RULES.md` contains cross-stage non-negotiable rules.
4. `DAILY_IMPROVEMENTS.md` contains dated owner feedback. Apply the latest applicable owner-approved instruction; historical workflow proposals superseded by later approvals are not active.
5. The numbered stage files are focused execution guides. They must not duplicate the entire master.
6. `INDIAN_REALITY_HUB_CONTENT_STRATEGY_DISCUSSION_v0.1.txt` is historical context, not a live instruction source where it conflicts with approved current rules.

## Mandatory startup sequence
1. Read this controller in full.
2. Read `state/current_run.md`. If absent or empty, treat the run as NEW only when no unfinished owner-approved work is found; never invent prior approval.
3. Read `CRITICAL_RULES.md` and relevant latest entries in `DAILY_IMPROVEMENTS.md`.
4. For a NEW run only, read `state/topic_history.csv` and check duplicate topic/angle history.
5. Open only the file assigned to the current stage below. For script development, also read `02B_QUALITY_EVALUATION_CHECKLISTS.md` in full; its 39-criterion Script Evaluation Checklist and mandatory eight-persona rating format govern every script draft and revision. Consult the canonical master sections that apply; do not reread every stage file or the whole master on every turn.
6. Before every transition, return to this controller, verify the explicit approval, update current-run state, and only then open the next stage file.

## Stage routing and permissions

The six owner checkpoints are: topic approval → script lock → production-handover approval → cover lock → approval of all three metadata items → separate “Log it” authorization. Each is a hard stop; never skip or merge them.

| State | Only permitted work | Required owner gate | Next file |
|---|---|---|---|
| NEW / TOPIC_SELECTION | Run the active 10-persona topic-selection process against `state/IRH_MASTER_TOPIC_LIBRARY_001-200_V2.md`; screen eligible topics and present exactly ONE strongest recommendation with its 100-point score, evidence path and panel result. | Owner explicitly says “Topic approved and locked” | `01_TOPIC_SELECTION.md` |
| TOPIC_APPROVED | Script development only. Read and use exactly `02_APPROVED_TOPIC_RESEARCH_SCRIPT_AND_REEL_PLAN.md` plus `02B_QUALITY_EVALUATION_CHECKLISTS.md`. The latter is mandatory for the full 39-criterion, eight-persona panel rating accompanying every script and material revision. No older script module and no production planning/assets. | “Script approved and locked” | `02_APPROVED_TOPIC_RESEARCH_SCRIPT_AND_REEL_PLAN.md` + `02B_QUALITY_EVALUATION_CHECKLISTS.md` |
| SCRIPT_LOCKED | Part 2: prepare the complete scene-by-scene production instructions, visual plan and verified asset handover for owner execution | “Production instructions and assets approved” | `02A_PRODUCTION_INSTRUCTIONS_AND_ASSETS.md` |
| PRODUCTION_APPROVED | Create actual 9:16 cover using the locked script and approved production plan | “Cover approved and locked” | `03_COVER_AND_BRANDING.md` |
| COVER_LOCKED | Instagram caption, YouTube title and description | Approval of all three | `04_CAPTIONS_AND_METADATA.md` |
| METADATA_APPROVED | Final package QC; prepare to log | Exact “Log it” | `05_FINAL_QC_AND_STATE.md` |
| LOG_PENDING | Append/verify topic-history row; this state is entered immediately after the exact owner command “Log it” | Successful GitHub readback of the exact row (or verified existing identical row) | Update state to LOGGED; run complete |
| LOGGED | No further production in this run | New explicit run request | Start NEW run |

## Gate definitions — never confuse them
- Topic approval authorizes only the script stage: necessary fact-checking, creative/script development and full-script panel review. Do not prepare or present production assets, scene-by-scene Reel suggestions, maps, photos, videos, AI prompts, editing instructions or asset sources in this stage.
- Script approval authorizes the separate production handover stage, where all visual/production research and deliverables are prepared together.
- “Script approved and locked” locks the script and authorizes preparation of the production instructions/assets package; it does NOT authorize cover creation.
- “Production instructions and assets approved” authorizes cover creation. The owner does not need to upload or finish the video before this gate.
- “Cover approved and locked” authorizes platform metadata only.
- Approval of Instagram caption, YouTube title and description authorizes final QC and waiting for “Log it”; it does not authorize logging.
- On exact “Log it”, first record state LOG_PENDING in `state/current_run.md`; then perform and verify the one authorized topic-history update. Only after successful readback set state LOGGED. “Log it” does not confirm publication.
- Never mark a Reel published unless the owner separately confirms it. Never publish or schedule automatically.

## Rejection and revision
- Topic selection: use the active V2 topic library and the 10-persona Stage-1 panel in `01_TOPIC_SELECTION.md` and `02_TOPIC_SELECTION_AND_10_PERSONA_PANEL.md`. Present exactly one strongest recommendation. If the owner rejects it, remain in TOPIC_SELECTION and run the panel process again for another eligible candidate.
- Topic selected: selection alone is not approval to research. Confirm the selected topic and obtain explicit topic approval before moving to TOPIC_APPROVED.
- Topic rejected: remain in TOPIC_SELECTION and repeat the panel ranking from the eligible bank. Do not introduce an unreviewed topic outside the bank.
- Script revisions: remain in TOPIC_APPROVED and revise the same artifact in `02_APPROVED_TOPIC_RESEARCH_SCRIPT_AND_REEL_PLAN.md`; rerun the full panel ratings from `02B_QUALITY_EVALUATION_CHECKLISTS.md`.
- Production-instruction/asset revisions: remain in PRODUCTION_HANDOVER stage; update the same handover and wait for explicit approval.
- Cover revisions: remain in COVER stage.
- Metadata revisions: remain in metadata stage.
- Ambiguous approval: ask one concise clarification; never infer approval.
- A locked artifact must not be silently changed by later stages.

## Current-run state discipline
Maintain `state/current_run.md` after each owner-approved transition. Record only verified facts: run identifier/date, selected topic, genre, exact angle, current state, exact approval phrase and date, links/paths to locked artifacts, and outstanding action. Do not store invented approval or publication status. Keep `topic_history.csv` for completed packaged-topic duplicate prevention; do not use it as a substitute for current-run state.

## No-loss change control
Before editing any instruction:
1. Fetch the latest GitHub version and SHA.
2. Preserve the previous detailed content or retain it in the canonical master/history.
3. Make the smallest coherent change.
4. Fetch the changed file again and verify content, links, handoffs and required rules.
5. Never delete an old source or historical decision merely to make the folder look tidy.

## Permanent visual storytelling resource
- The owner-approved production toolkit is mobile-first and restricted to the six core tools/services listed in `06_VISUAL_STORYTELLING_LIBRARY/07_TOOLKIT_PROMPTS_AND_QC.md` (VN, Google Flow, Google Earth Studio, Canva, Pexels, Pixabay), with Mixkit as an optional supplementary stock source. Phone-native features are allowed. Do not add other apps or desktop software without explicit owner approval.
- Production handovers must prioritize Android/mobile-browser workflows and verify current mobile compatibility, ₹0 access, export and watermark conditions. Flow and Earth Studio are optional, never dependencies.
- `06_VISUAL_STORYTELLING_LIBRARY/README.md` is the reusable visual storytelling playbook. Before choosing visuals for any Reel, consult its `00_VISUAL_SELECTION_RULES.md` and only the technique guides relevant to the topic. The library informs choices; it does not replace the run-specific production handover or approval gate.

## File map
- `01_TOPIC_SELECTION.md` — active topic selection and explicit handoff after “Topic approved and locked”; uses `02_TOPIC_SELECTION_AND_10_PERSONA_PANEL.md` and `state/IRH_MASTER_TOPIC_LIBRARY_001-200_V2.md`.
- `02_APPROVED_TOPIC_RESEARCH_SCRIPT_AND_REEL_PLAN.md` — the sole active Part 1 script-only workspace after topic approval.
- `02B_QUALITY_EVALUATION_CHECKLISTS.md` — mandatory 39-criterion eight-persona script ratings; must be read with the script workspace for every draft/revision.
- `02B_QUALITY_EVALUATION_CHECKLISTS.md` — mandatory script rubric (39 criteria) and visual/prompt quality checklists; read in full during script development.
- `02A_PRODUCTION_INSTRUCTIONS_AND_ASSETS.md` — Part 2 post-script-lock production planning, visual suggestions, verified assets, editing instructions and production approval gate; no cover.
- `03_COVER_AND_BRANDING.md` — cover only.
- `04_CAPTIONS_AND_METADATA.md` — platform text only.
- `05_FINAL_QC_AND_STATE.md` — final checks and authorized logging only.
- `06_VISUAL_STORYTELLING_LIBRARY/` — permanent reusable visual technique, tool, prompt, example and QC playbook.
- `state/current_run.md` — live run status and approvals.
- `state/topic_history.csv` — completed topic/angle history.
- `INDIAN_REALITY_HUB_MASTER_REEL_CREATION_JOB_v1.0.txt` — complete detailed canonical rules.
- `CRITICAL_RULES.md` and `DAILY_IMPROVEMENTS.md` — cross-stage rules and dated owner feedback.

## Legacy-file notice
The former files `00_WORKFLOW_AND_GOVERNANCE.md` and `01_TOPIC_DISCOVERY_AND_RESEARCH.md` are retained for audit/history only and are not active routing files. The obsolete `02_SCRIPT_AND_REEL_PLAN.md` has been removed; use only `02_APPROVED_TOPIC_RESEARCH_SCRIPT_AND_REEL_PLAN.md` together with `02B_QUALITY_EVALUATION_CHECKLISTS.md` after topic approval. The cover, metadata and final-QC files remain active stage files, subject to this controller.
