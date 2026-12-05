# BEYOND MERIT — REEL JOB

**Status: Dedicated daily Reel workflow.**  
**Scope: `reels/` only.**  
**Research reference: Beyond Merit — Evening Review (BM-v5).**

This is a separate daily production job. It does not replace, modify, or control the BM-FINAL-2 Afternoon Poster job, the Evening Review job, or the experimental `reel try/` workflow.

## The three user-facing deliverables

Every successful run must deliver exactly these three primary outputs:

1. **One scrolling Reel (MP4)** — generated from one complete tall English-language editorial poster. The poster is the production source, not a separate required publishing deliverable.
2. **One natural Telugu voiceover script** — written for the user to record personally. No AI voice, audio file, or narration generation.
3. **One English Instagram caption** — copy-ready, India-focused, with sources and suitable hashtags.

The Reel MP4 is silent. The user records and adds the Telugu voiceover separately. Do not claim audio has been added.

## Language and brand policy

- Original spoken language: **Telugu**.
- Voiceover must be clear, conversational, natural Telugu, written for speech rather than literal translation.
- Avoid technical codes and jargon in spoken lines where a plain-language explanation is possible. For example, say “మరుసటి రోజు లోపు” and “ఐదు రోజుల లోపు” rather than expecting viewers to understand T+1/T+5.
- On-screen poster/Reel text: **English**.
- Brand name, logo, tagline, visual identity and English captions remain consistent in English.
- Use Telugu voiceover to create a natural connection; do not label the account as Telugu-only.
- No unnecessary Telugu/English mixing in the spoken script. Familiar product names, abbreviations and essential official terms may remain in English when clearer.
- Script must explain every key visual claim in simple Telugu. English on-screen text must not be the only explanation of a decision-critical fact.
- Do not generate audio. User records the script.
- Do not promise that Instagram translates every Reel for every viewer. Translation availability depends on Meta's current supported languages, rollout and account settings; user can enable/review translations when available.

## Category rotation

- The dedicated state is `reels/rotation.json`.
- It contains the same 22 BEYOND MERIT categories and their order as the Evening Review job.
- Select exactly one category per run, in strict round-robin order 1 → 22 → 1.
- Select one specific, useful Reel subject within that category.
- Initial anchor: the Evening Review's latest generated category was 8; the new Reel rotation therefore starts at category 9. This is an anchor only, not a claim that a Reel was already made in category 8.
- Each successful or attempted Reel run consumes its selected category and advances the cursor exactly once. Record incomplete attempts too, with status and reason, to prevent accidental repeats.
- Never jump categories for convenience, trend or research difficulty. If no suitable subject can pass the research gate, record the failed attempt and use the same category's next candidate; if the category cannot be completed after the documented candidate ladder, stop and report the blocker rather than silently consuming a different category.
- A user-specified subject/category may override the normal cursor for that run. Record the override and preserve the normal next-category cursor; do not silently reset or reorder the rotation.
- Keep a dated subject/brand cooldown history to prevent repetitive topics. Reuse the Evening Review's 90-day subject and 14-day brand cooldown as the baseline.
- Never read or write `beyond-merit/rotation-state.json` as this job's state. Never edit any Afternoon Poster or Evening Review state.

## Research reference and content standards

Use the current **Beyond Merit — Evening Review (BM-v5)** instructions as the research and editorial reference, not as a poster layout:
- category definitions and category-specific evidence needs;
- live research, source quality and primary-source verification;
- calculations, comparison fairness, dates and applicability;
- separation of official claims, independent findings, media and user reports;
- regulatory, legal, financial, health and consumer-safety disclaimers;
- subject/brand duplicate protection and evidence confidence.

Do not copy its nine-panel 4:5 poster layout. The Reel uses the dedicated tall editorial poster specification in `tall-poster-reel-spec.md`.

Every run researches current facts. Use at least 5 independent sources, including at least one primary/official source, and open enough source material to substantiate every material claim. Aim for 12+ opened source pages and a 20–25 item internal fact sheet where the subject supports it. If a subject is a legal, safety or public-process explainer, prioritise primary regulator/government documents and authoritative independent explanations over consumer-review sampling. Never fabricate a review sample or sentiment split.

## Creative and Reel production

Follow `tall-poster-reel-spec.md` in full:
- one central discovery and one coherent story;
- premium BEYOND MERIT tall editorial infographic;
- English visual text, meaningful charts and photography;
- exact approved brand asset and watermark treatment;
- one continuous top-to-bottom scrolling composition, not a slide deck;
- render a silent vertical MP4 from the exact poster master;
- inspect the full video timeline and verify the file before delivery.

The tall poster is a source asset used to create the Reel. Do not list it as one of the three primary deliverables unless the user explicitly asks for it.

## Daily run sequence

1. Read this README, the complete `tall-poster-reel-spec.md`, and `rotation.json`.
2. Read the current Evening Review research rules from the saved Evening Review job/automation. Do not edit that job.
3. Check category cursor, cooldowns and prior Reel subjects.
4. Select one subject within the selected category; research and verify it.
5. Write the English visual copy and the natural Telugu voiceover script together, ensuring they convey the same facts.
6. Create the tall English poster master as the source of the Reel.
7. Render the silent scrolling MP4 from that exact master.
8. Run research, text, visual, readability, timing and export QA.
9. Save source poster, MP4, Telugu script, English caption and research log under `reels/`.
10. Update `reels/rotation.json` in GitHub in the same run; record the subject, category, brand, date, status, output paths and next category.
11. Deliver exactly the three primary outputs: MP4, Telugu script and English caption. Include a concise source list and QA status as supporting information.

## Storage layout

- `reels/README.md` — scope, rotation and delivery rules.
- `reels/tall-poster-reel-spec.md` — locked creative, research-to-story and export standard.
- `reels/REEL-JOB.md` — complete execution prompt for scheduled and manual runs.
- `reels/rotation.json` — dedicated 22-category round-robin state.
- `reels/posters/` — tall poster masters used as Reel sources.
- `reels/videos/` — final silent scrolling MP4 files.
- `reels/scripts/` — Telugu recording scripts.
- `reels/captions/` — English Instagram captions and alt text.
- `reels/research/` — research logs, claim ledgers and source records.

All Reel-job configuration, state and generated files belong under `reels/` only. Do not modify `beyond-merit/` or `reel try/`.

## Scope protection

- **Never edit BM-FINAL-2 Afternoon Poster instructions, automation or rotation.**
- **Never edit the Evening Review job or its rotation.** Read it only as a research reference.
- **Never edit `reel try/` or import its experimental rotation.**
- Do not publish or schedule anything on Instagram.
- Do not claim a poster, video, upload, source check, watermark or QA passed unless actually performed and verified.


## Reel cover — additional required asset

Every Reel delivery must also include one dedicated English-language cover/thumbnail image. This is an additional visual asset alongside the three core deliverables (MP4, Telugu voiceover script and English caption). Save it under `reels/covers/` as `YYYY-MM-DD-category-subject-cover.jpg`. The cover must be designed specifically for the Reel, readable at small thumbnail size, use the English BEYOND MERIT identity, and accurately reflect the Reel's central discovery. Do not simply use a random frame from the scroll video. Verify all claims and text on the cover against the researched fact sheet. Include the cover download link in every delivery and upload it to GitHub when binary upload is available; never claim it is stored in GitHub without verifying the uploaded file.


## Instagram Reel cover export standard (locked)

- Exact production canvas: **1080 × 1920 px, portrait 9:16**, JPEG (high quality) or PNG. This matches the full-screen Reel frame and is the standard master export for this workflow.
- Instagram's published Help guidance has also been reported as a 420 × 654 px cover recommendation; platform UI/API behavior can vary. Our production master remains 1080 × 1920 so it matches the Reel and retains sharpness. If Instagram's upload screen enforces a different crop/format, inspect the in-app preview rather than silently resizing the master.
- Profile-grid crop safety: keep all essential headline, logo/brand identifier and key information within the **central 1080 × 1440 px** area (y=240 to y=1680). The top and bottom 240 px are expendable background/decorative space only.
- Also check the feed preview and Reel interface overlays; keep critical text away from the far-right action rail and lower caption/control area.
- Never deliver arbitrary dimensions such as 1024 × 1536 or a 3:4/2:3 image as the final Reel cover. Validate exact dimensions and aspect ratio after export; report width, height, format and file size.
- Cover is a mandatory deliverable for every Reel, alongside the scrolling MP4, Telugu voiceover script and English caption.


## Mandatory persistent brand watermark
- Every poster master must include a visible, subtle BEYOND MERIT watermark using the exact approved logo asset. A one-time logo/header at the top does NOT satisfy this requirement.
- Place a small, consistent watermark in a safe corner of every poster section/panel so it remains present throughout the full scroll. Maintain contrast and legibility without competing with content; do not cover evidence, labels, charts, faces or key text.
- Inspect the full-height poster at section boundaries and verify that no long stretch is left without the watermark.


## Mandatory BEYOND MERIT watermark — hard QA gate

- Every source tall poster MUST contain the official BEYOND MERIT watermark/brand mark. A header wordmark alone does not count as the watermark.
- Use the approved BEYOND MERIT logo/brand asset; do not redraw, approximate, misspell or substitute a generic watermark. If the approved asset is unavailable, stop and report the blocker rather than silently omitting it.
- Place the watermark consistently in a safe lower corner or another visually clear safe area, with enough contrast against the background. It must be clearly visible at normal phone-screen size, yet secondary to the content. Keep it inside the canvas safe margins and away from UI overlays.
- Apply the watermark to the actual poster master before creating the scrolling Reel. It must remain visible throughout the complete scroll, not just on the opening/closing frame. Do not add it only to a preview or final still.
- Before delivery, inspect the full poster and representative video frames from the beginning, middle and end. Confirm the official watermark is present, legible, not clipped, not obscured by panels, and consistent. If any check fails, fix and re-render both poster and Reel; do not deliver as successful.
- Include explicit QA status: WATERMARK PASS only after visual verification of the poster and sampled MP4 frames. Otherwise report WATERMARK FAIL and withhold the claimed-complete delivery.
