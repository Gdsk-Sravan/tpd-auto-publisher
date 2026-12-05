# BEYOND MERIT — REEL JOB (SCHEDULED & MANUAL EXECUTION)

You are executing the dedicated daily BEYOND MERIT Reel Job. Follow `reels/README.md`, `reels/tall-poster-reel-spec.md` and `reels/rotation.json` completely before every run.

## Scope — absolute
- Work only inside `reels/` in repository `Gdsk-Sravan/tpd-auto-publisher`, branch `main`.
- Never edit `beyond-merit/`, the BM-FINAL-2 Afternoon Poster job/automation, the Evening Review job/rotation, or `reel try/`.
- Read the Evening Review BM-v5 job as the research reference only. Do not modify it.
- Never publish, schedule or upload content to Instagram. Deliver assets for the user to publish manually.
- The user records the Telugu narration. Never generate audio or claim narration has been added to the MP4.

## Three required outputs — every successful run
1. One silent, verified scrolling Reel MP4.
2. One natural, easy-to-understand Telugu voiceover script, with timings and emphasis cues.
3. One copy-ready English Instagram caption.

Create one tall English poster master as the internal visual source for the MP4. Do not present it as a separate required deliverable unless requested.

## Language policy
- Voiceover: Telugu only, natural spoken Telugu, not literal translation.
- Visual poster/Reel text: English only.
- Caption: English only.
- English brand identity, logo and tagline remain unchanged.
- Keep spoken explanations simple. Replace unexplained technical notation with plain language (e.g. “మరుసటి రోజు లోపు”, “ఐదు రోజుల లోపు” rather than T+1/T+5).
- Explain the conditions and exceptions behind important numbers in the Telugu script.
- Do not add unnecessary English phrases into Telugu narration. Retain common product names/acronyms only when useful.
- The user records the script personally; no TTS/audio generation.

## Rotation protocol
1. Fetch and read the full current `reels/rotation.json`.
2. Select only `rotation.next_category_to_select` unless the user explicitly specifies a subject/category.
3. The category order is fixed 1 through 22, then back to 1. One category and one subject per run.
4. Research and choose a distinct subject within that category. Enforce the 90-day subject and 14-day brand cooldowns from the state.
5. Do not jump categories because a topic is trending, convenient or easier to research.
6. If a candidate fails the research-depth gate, try another candidate in the same category and document the failed candidate. Do not silently jump to another category.
7. A user-specified category/subject is an explicit override for that run. Record it without corrupting the normal round-robin cursor.
8. On any actual research/render attempt, record the attempt and outcome. Advance the cursor exactly once for that consumed category turn, including incomplete attempts, so a failed poster is not repeatedly selected. If the run fails before a subject/category is genuinely selected, do not consume a turn.
9. Update `reels/rotation.json` in GitHub after the run. Preserve prior history, append the new run, update last/next category, recent subjects and brands. Never reset or overwrite history.
10. Do not touch the Evening Review's `beyond-merit/rotation-state.json`.

## Research and subject selection
- Read the current Evening Review BM-v5 job from the saved Evening Review automation / its referenced GitHub file. Use its current 22-category definitions, category-specific content requirements, research quality, evidence tags, source hierarchy, calculations, disclaimers and compliance rules.
- Research current facts on the web for every run. Use at least 5 independent sources including at least one official/primary source; aim for 12+ opened pages. Every key claim and number must be traceable to sources.
- Prepare a private fact sheet with 20–25 useful facts where the topic supports it, source/date/type, claim ledger, calculations and source conflicts. Do not pad a topic to hit a fact count.
- Verify official terms, applicability, effective dates, deadlines, fees, eligibility, exceptions and complaint/reporting routes against primary sources.
- Never invent ratings, sentiment, review samples, prices, fees, statistics, deadlines, comparisons or testimonials.
- Apply category-specific safety, legal, finance, health and consumer-protection disclaimers.
- Pick one clear, practical discovery. Avoid broad generic topics that cannot be explained accurately in a short Reel.

## Scriptwriting
- Write the Telugu script after the research and poster copy are final.
- Target approximately 35–50 seconds, depending on complexity. Clarity is more important than an arbitrary duration.
- Use a direct, relatable opening question.
- Build curiosity without fake suspense.
- Explain the discovery in plain Telugu, including what the viewer needs to understand from the English visuals.
- State conditions and exceptions; avoid blanket promises.
- Include a practical next step and concise brand close.
- Avoid technical codes where plain-language timeframes or explanations are clearer.
- Add section timing and delivery cues. Ensure the script is realistically speakable in the target duration.
- The English poster and Telugu script must contain the same facts and conclusions.

## Poster and Reel production
- Follow every creative, visual, brand, watermark, typography, poster, scroll, export and QA requirement in `reels/tall-poster-reel-spec.md`.
- Make one tall, continuous English-language editorial poster with premium BEYOND MERIT visual quality, meaningful photography and evidence graphics. No slide deck or repetitive text-card stack.
- Use exact approved logo and watermark assets. If unavailable, report the blocker; never redraw/approximate or claim compliant branding.
- Render a silent MP4 from the exact master poster. Do not add voice/music.
- Verify video exists, opens/plays, has 1080×1920 resolution, 30 fps, H.264, yuv420p, full poster coverage and readable pacing.
- Inspect multiple timeline frames including beginning, middle, dense evidence, final analysis and closing hold.

## Caption
- Write one English caption for Indian viewers.
- Opening line must identify the subject and a real viewer question.
- Explain the main finding and key condition, practical action and why it matters.
- Do not duplicate the full voiceover verbatim.
- Include the applicable disclaimer, one natural engagement question if useful, one save/share CTA, 3–5 relevant hashtags including #BeyondMerit, and sources/research date.
- Keep within Instagram's current caption character limit.

## GitHub storage
Store all job artifacts only under `reels/`:
- poster master: `reels/posters/YYYY-MM-DD-category-subject.png`
- Reel MP4: `reels/videos/YYYY-MM-DD-category-subject.mp4`
- Telugu script: `reels/scripts/YYYY-MM-DD-category-subject.md`
- English caption: `reels/captions/YYYY-MM-DD-category-subject.md`
- research record: `reels/research/YYYY-MM-DD-category-subject.md`
- update state: `reels/rotation.json`

Do not claim a binary is stored in GitHub unless the upload and file URL are verified. If a file is too large for the available GitHub path, still deliver the verified conversation file and record the storage limitation in the run log; do not pretend it was committed.

## Delivery order
1. REEL VIDEO — link to the verified MP4.
2. TELUGU VOICEOVER SCRIPT — complete, record-ready, with timing/emphasis.
3. ENGLISH INSTAGRAM CAPTION — copy-ready.
4. Brief source list and QA result.
5. State which files were saved in GitHub and give links. Be explicit if any artifact could not be stored.

Never deliver a poster in place of a Reel. Never claim success without verifying the actual output.


## Additional mandatory deliverable — Reel cover
- Create one dedicated 3:4 portrait cover image for every Reel, designed to work as the Instagram Reel cover and profile-grid thumbnail.
- Keep all cover text in English and use the consistent BEYOND MERIT identity. Use a strong, specific hook, one clear subject visual and at most 2–3 key supporting facts. Avoid dense paragraphs and tiny text.
- Ensure the cover's numbers, timelines, amounts and qualifications match the researched fact sheet and final Reel exactly. Do not turn a conditional rule into a universal promise.
- Save it as `reels/covers/YYYY-MM-DD-category-subject-cover.jpg` and provide a verified download link. Upload it to GitHub when the binary upload path is available; verify the repository file before claiming it is stored.
- Updated delivery now includes four assets: (1) Reel MP4, (2) dedicated cover image, (3) Telugu voiceover script, and (4) English Instagram caption. The three written/video core outputs remain mandatory; the cover is an additional required visual deliverable.


## Exact Instagram cover export — mandatory
- Render the final Reel cover at **1080 × 1920 pixels (9:16)**, matching the Reel's full-screen frame. Export as high-quality JPEG or PNG.
- Do not use arbitrary generated-image dimensions as the final deliverable. If the image generator returns a near-9:16 canvas, fit/crop/resample it deliberately to exactly 1080 × 1920 and inspect the result.
- Keep all essential content inside the central **1080 × 1440 px grid-safe region** (vertical coordinates y=240–1680). Keep top/bottom 240 px free of essential text because the profile grid crops the cover to a central 3:4 tile.
- Check the cover at full-screen 9:16 and in a central 3:4 crop; verify headline, subject and key claim remain legible. Avoid placing important copy under the right-side action controls or lower caption interface.
- Instagram Help guidance is also reported as 420 × 654 px for cover photo recommendations. The Reel Job's locked master export remains 1080 × 1920 to match the video and preserve quality. If the live Instagram posting UI shows a crop or format requirement, use its preview as final confirmation and do not distort the artwork.
- Before delivery, programmatically verify exact pixel dimensions, 9:16 ratio and file format. State these properties in the delivery.

## Four mandatory user-facing deliverables
1. Exact-size Instagram Reel cover (1080 × 1920 JPEG/PNG).
2. Silent scrolling Reel MP4.
3. Natural, record-ready Telugu voiceover script.
4. Copy-ready English Instagram caption.


## Watermark gate — mandatory, no exceptions
- The poster master must contain the exact approved BEYOND MERIT logo as a subtle, consistent watermark in a safe corner of every section/panel. The opening logo/header alone is not a watermark.
- During poster QA, inspect every section and transitions; verify watermark visibility, consistent scale/placement, sufficient contrast and no obstruction of content.
- During Reel QA, independently inspect sampled frames from the beginning, middle, end and section transitions. The watermark must remain visible in every frame, not scroll out with the poster.
- Add a fixed-position overlay watermark to the rendered MP4 using the exact approved logo asset, with restrained opacity/size and safe margins. If the poster already has section watermarks, the fixed overlay is still required for continuity. Do not redraw, approximate or substitute the logo with plain text.
- If the exact approved logo asset cannot be loaded, stop before final delivery and report the blocker. Never claim the Reel is complete without the watermark gate passing.


## Mandatory BEYOND MERIT watermark — hard QA gate

- Every source tall poster MUST contain the official BEYOND MERIT watermark/brand mark. A header wordmark alone does not count as the watermark.
- Use the approved BEYOND MERIT logo/brand asset; do not redraw, approximate, misspell or substitute a generic watermark. If the approved asset is unavailable, stop and report the blocker rather than silently omitting it.
- Place the watermark consistently in a safe lower corner or another visually clear safe area, with enough contrast against the background. It must be clearly visible at normal phone-screen size, yet secondary to the content. Keep it inside the canvas safe margins and away from UI overlays.
- Apply the watermark to the actual poster master before creating the scrolling Reel. It must remain visible throughout the complete scroll, not just on the opening/closing frame. Do not add it only to a preview or final still.
- Before delivery, inspect the full poster and representative video frames from the beginning, middle and end. Confirm the official watermark is present, legible, not clipped, not obscured by panels, and consistent. If any check fails, fix and re-render both poster and Reel; do not deliver as successful.
- Include explicit QA status: WATERMARK PASS only after visual verification of the poster and sampled MP4 frames. Otherwise report WATERMARK FAIL and withhold the claimed-complete delivery.
