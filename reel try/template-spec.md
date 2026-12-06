# BEYOND MERIT V3.1 — HIDDEN DISCOVERIES POSTER & SCROLLING REEL SPEC

**Status: Current end-to-end production specification for Reel Try.**  
**Format:** Hidden Discoveries — adaptive editorial storytelling.  
**Updated:** 2026-12-05 (anti-slide-deck gate strengthened).

This specification is subordinate to the workspace authority order in README and the identity rules in `poster-base-standard.md`. Legacy IKEA/DICGC benchmark instructions retained in prior versions are historical only.

## 1. Creative promise

Each Reel reveals one genuinely useful, lesser-known discovery about a specific subject. It should create curiosity, build understanding through verified evidence and deliver the central discovery or practical consequence near the end. It is not a conventional product catalogue or a list of unrelated facts.

## 2. Output specifications

### Master poster
- Width: 1080 px.
- Minimum height: 6000 px.
- Default height: 6480 px.
- Expand beyond the default when content, evidence, visual explanation or legibility requires it.
- One continuous vertical editorial composition.
- Category-specific background HEX from `category-colour-registry.md`.
- White typography and gold brand accents; meaningful green/red only.
- Full-resolution PNG master and preview JPG.

### Scrolling Reel
- 1080 × 1920 px, 9:16.
- Silent MP4, 30 fps, H.264, yuv420p, fast-start where supported.
- **Runtime must be at least 30 seconds.**
- Use the exact user-approved poster master as the scrolling source. Do not rebuild it as unrelated slides or alter its factual content during conversion.
- Calculate the scroll keyframes from the full poster height and visible viewport. The complete poster must be covered and the final takeaway must receive a readable closing hold.
- The Reel must not finish scrolling early and leave the remaining runtime as empty background or a frozen irrelevant frame.

## 3. Story structure

Use approximately eight story beats as a planning target, not a mandatory fixed count. A typical sequence may include:
1. Hook and subject context.
2. Audience assumption or common belief.
3. The overlooked detail.
4. Primary evidence.
5. How the mechanism works.
6. Practical comparison or consequence.
7. Who is affected / what to check.
8. Central discovery and memorable close.

Change, combine, reorder or omit beats when the subject demands it. No beat may exist only to fill time or height. A beat is an editorial moment, not a separate slide, card or boxed module.

## 4. Category and discovery selection

- Use the established 22 main BEYOND MERIT categories and their subcategories.
- Use the separate Reel Try rotation state; do not read or modify another job's rotation.
- Research category subtopics and current audience questions.
- Social posts and trends are discovery leads, not evidence.
- Select a named subject and one central discovery.
- If the current category produces no sufficiently strong candidate after meaningful research, record the reason and follow the documented fallback process. Do not silently rewrite rotation history.
- Apply the fixed colour associated with the selected main category.

## 5. Research and evidence workflow

1. Collect candidate discoveries and audience questions.
2. Prefer primary evidence: official terms, regulator material, product documentation, filings, datasets, technical documentation, research papers and direct records.
3. Cross-check material claims independently.
4. Maintain a claim ledger with exact claim, source URL, publisher, publication/update date, access/check date, evidence type, caveats and poster location.
5. Separate fact, interpretation, illustrative example and uncertainty.
6. Do not use AI-generated images as factual evidence.
7. Omit or qualify claims that cannot be verified.
8. Verify the discovery is genuinely lesser-known, useful, relevant and visually explainable.

## 6. Content preparation

Before design, document:
- Audience question.
- Central discovery in one sentence.
- Why it matters to the intended reader.
- The strongest supporting evidence.
- Practical consequence or action.
- Important limitations and exceptions.
- What belongs on the poster versus in the caption.
- The final takeaway.

Remove repeated information. Each important fact should have one primary location; repeat only when needed to explain a distinct consequence or qualification.

## 7. Adaptive art direction and asset plan

Read `v3.1-adaptive-art-direction.md` and `v3.1-asset-and-photography.md`. Choose visual language only after research. Plan each photo, diagram, chart and icon by purpose. Use topic-specific asymmetric composition and organic transitions while preserving the continuous V3 editorial identity. Do not turn the story beats or composition-library devices into repeated rectangular modules.

## 8. Poster production

1. Set the exact category background colour from the registry.
2. Set canvas to 1080 × 6480 px by default; never below 6000 px.
3. Extend height if the research and visual story require it.
4. Define measured margins, text/photo-safe regions and composition anchors.
5. Create a rough full-height composition of the entire poster before polishing local elements.
6. Inspect the rough composition for repeated panels, title bars, card stacks, equal horizontal bands and “title → box” rhythm. Recompose if present; changing colours, radii or shadows is not a fix.
7. Generate/source individual visuals.
8. Typeset factual copy, charts and labels separately.
9. Compose the complete poster as one continuous artwork.
10. Run geometry, factual, contrast, branding, phone-readability and Anti-Slide-Deck Composition Gate checks.
11. Export master PNG and preview JPG only after every mandatory gate passes.
12. If all poster hard gates pass, automatically proceed to Reel conversion; do not ask for separate per-run approval.

## 9. Reel conversion and timeline QA

After the poster passes all hard QA gates:
1. Use the exact approved poster master.
2. Set the visible 9:16 viewport to 1080 × 1920.
3. Calculate vertical travel as poster height minus viewport height.
4. Set scroll keyframes to cover the entire poster smoothly, without skipping the top or bottom.
5. Set total runtime to at least 30 seconds. A planning baseline is approximately 28 seconds of scrolling plus a 2-second closing hold; extend the timeline if the content requires slower reading or the scroll-speed cap.
6. Use a conservative scroll pace; do not exceed 180 poster pixels per second without a demonstrated readability reason and user acceptance.
7. Ensure the final takeaway is fully visible during the closing hold.
8. Check that the poster does not reach the end before the planned final hold.
9. Inspect the complete video from first frame to last frame, including text readability, smoothness, crop, safe areas and coverage.
10. Export the final silent MP4 and verify its actual duration and dimensions.

If the master is too short or sparse to support a meaningful 30-second scroll, improve the story with verified material and purposeful visuals. Never add filler or stretch blank space. If a longer poster needs more time, extend runtime rather than scrolling too quickly.

## 10. Quality assurance

Apply `v3.1-quality-assurance.md`. Mandatory failures include:
- unsupported or materially inaccurate claims;
- wrong category colour;
- poster height below 6000 px;
- missing/incorrect brand asset;
- text/photo overlap or clipped content;
- unreadable phone-scale copy;
- duplicate or filler content;
- slide-deck-like composition or failure of the Anti-Slide-Deck Composition Gate;
- Reel shorter than 30 seconds;
- incomplete scroll coverage or missing closing hold;
- Reel generated from a poster that has not passed all hard QA gates.

## 11. Deliverables

Poster production stage:
- Full-resolution poster PNG.
- Preview JPG.
- Short QA summary and research record, including a recorded PASS/FAIL for the Anti-Slide-Deck Composition Gate.

After approval and Reel conversion:
- Scrolling Reel MP4.
- Copy-ready Instagram caption.
- One-sentence alt text.
- Research/source record.
- Final dimensions, runtime and scroll-coverage QA.

## 12. Protection

All work stays in `reel try/`. Do not change production `reels/`, its assets, its scheduled jobs, the BM-FINAL-2 Afternoon Poster job or its rotation state. Configuration edits are not production runs and do not consume a category.

## 13. V3 continuity and permanent BEYOND MERIT ANALYSIS endcap

Apply `v3.1-beyond-merit-analysis-endcap.md` to every poster.

- Do not insert decorative horizontal lines across the middle of the poster or between story beats. No repeated gold rules or divider strokes. Use lines only when they carry data or are part of a real object.
- No story beat may be heading + paragraph alone. Each beat needs a purposeful, topic-specific image or visual explanation. Merge or redesign beats that cannot support a relevant visual; never add generic filler images.
- Finish every poster with a visually rich **BEYOND MERIT ANALYSIS** moment. It must add fresh interpretation, practical implications and a memorable BM verdict, not simply repeat the poster. Use the reusable framework file.
- Seed a real question in the opening/middle and resolve it in the final analysis to reward readers who scroll to the end. Never manufacture suspense or hide safety-critical information.
- Preserve the V3 benchmark's cinematic photography, varied image placement, large meaningful numbers and useful charts/diagrams while keeping one continuous composition.


## 14. Reel-first typography and reading pace — mandatory

The poster master must be legible when viewed through the 1080 × 1920 Reel viewport and on an ordinary phone screen. Apply the minimum sizes in `v3.1-typography-and-layout.md`: body 40 px minimum (42–48 px target), story headlines 54–72 px, chart/callout labels 34 px minimum, and source/essential caveats 28 px minimum. Main hook and key numbers should generally be 84–120 px.

Do not compress copy or shrink type to preserve a fixed poster height. Expand the poster or simplify the writing while preserving the evidence and qualifications. A 30-second minimum Reel runtime is not a target to rush through dense content. Set scroll speed and timing so a viewer can read each viewport comfortably; add pauses/holds at dense charts, critical comparisons and the final BEYOND MERIT ANALYSIS. Extend the runtime whenever needed. Inspect each 1080 × 1920 viewport crop at phone scale before delivery.


## Approved research and editorial gates — additive, no design or delivery changes

Apply the approved additions in `v3.1-research-evidence.md` and `v3.1-content-intelligence.md` during the existing workflow:
1. Validate the audience question and category fit before committing to a subject.
2. Reject weak or merely ordinary “hidden facts”; require a meaningful, defensible reader consequence.
3. Aim for at least five credible independent sources, including primary evidence. If that evidence base does not exist, document the limitation rather than padding it.
4. Verify the central discovery with primary/official evidence and independent corroboration.
5. Record publication, effective/update and checked dates; date changing figures with an appropriate “as of” reference.
6. Independently recompute material calculations twice and retain both workings.
7. Label facts, BEYOND MERIT analysis, estimates and illustrative examples distinctly.
8. Give every important fact one primary location and remove unnecessary repetition.
9. Ensure the story answers one specific audience question and ends with a concrete practical verification/action.
10. Carry the expanded checks into the existing QA process.

These gates do not change the existing poster dimensions, story-beat flexibility, composition, layout, typography, visual benchmark, poster approval stage, Reel conversion, output formats or delivery sequence.


## 2026-12-06 — Picture-led poster and Reel standard

The user wants the poster and scrolling Reel to retain viewers through relevant pictures and visual storytelling rather than text-heavy screens.

- Apply the picture-led retention standard in `photo-first-visual-standard.md` and asset rules in `v3.1-asset-and-photography.md`.
- Give every beat a meaningful visual anchor. Do not leave text-only areas as a fallback.
- Use distinct relevant photographs, illustrative scenes, visual metaphors and meaningful diagrams; never repeat one generic image as filler.
- Plan visual motion at the asset/beat level: clock hands, timeline markers, money flows, document reveals, photo parallax and camera movement.
- Charts are optional and only used when they improve understanding.
- Inspect each 1080 × 1920 viewport for a visual focal point; extended text-dominant stretches fail.
- Preserve the locked brand identity, canvas, typography, category colours, continuous composition and all factual/brand gates.

## 2026-12-06 — Approved hybrid visual and complete end-to-end workflow

This section supersedes any conflicting per-run poster-approval instructions or flat-scroll-only descriptions above. It does not alter poster dimensions, the continuous composition, typography, colour registry, locked benchmark, research standards or brand assets.

### Visual production
1. Lock research, central discovery, claim ledger and audience question.
2. Create a beat-by-beat hybrid visual storyboard and asset inventory before image generation.
3. Use realistic photography for human/product/place context; 3D/illustrations for abstract mechanisms; charts/timelines only when they genuinely explain verified information.
4. Generate/source individual assets, not a preassembled collage. Maintain style consistency and record each asset's editorial purpose, evidence boundary, crop and planned motion.
5. Ensure every beat and every 1080×1920 viewport has a meaningful visual focal point. Text-only beats and extended text-dominant stretches fail.
6. Integrate assets into the existing continuous V3.1 poster composition without changing canvas, typography, colour, layout or benchmark.

### Automatic Reel production
After the poster is generated and passes every factual, source, logo/brand, canvas, typography, Anti-Slide-Deck, visual-density and asset QA gate, automatically proceed to create the Reel; no separate per-run poster approval is required. Keep the exact poster as the continuous scroll base and add separate asset/object motion layers wherever safe. Use the layered motion rules in scroll-reel-production.md. The Reel remains silent; deliver Telugu script only.

### Complete deliverables
- Poster master PNG and matching preview JPG.
- Separate 1080×1920 cover PNG.
- Finished silent scrolling/layered Reel MP4.
- Timestamped Telugu-script voiceover and English meaning for each beat.
- English Instagram caption and one-sentence alt text.
- Research source register, claim ledger, visual asset inventory and QA/build log.
- Clearly report any deliverable that could not be produced. Never claim unverified exports or uploads.

Explicit poster-only/review-only requests override automatic Reel handoff. Never publish or schedule.
