# BEYOND MERIT — Tall Poster to Scrolling Reel Specification

## Source-of-truth separation
- Research: use the current Evening Review job's category/subcategory selection and all applicable research, evidence, calculation, sentiment, compliance, and fact-checking rules.
- Creative production: use this `reels/` specification, not the Evening Review's 4:5 poster layout or locked nine-panel geometry.
- Do not change the Evening Review job when updating this workflow.

## Intended publishing format
- The tall master poster is a source asset for a Reel only. Do not treat it as a separate feed post unless explicitly requested.
- The Reel is made by moving a 9:16 viewport down the exact tall master image.
- Keep the Reel's information, visuals, and sequence identical to the master poster.

## Master canvas and composition
- Use the user's supplied tall poster as the proportion reference: very tall and narrow, with an approximately 1:6 width-to-height direction.
- Initial canvas target: 1080 px wide × 6000–8000 px tall. Content may justify a different height; never stretch or pad merely to hit a number.
- Distinguish target dimensions from actual output dimensions. The first successful pilot poster was 724 × 2172 px (approximately 1:3), not 1:6.
- Keep the poster visually premium, matching regular BEYOND MERIT poster quality within the tall format.
- Establish a consistent grid, safe margins, alignment, spacing, and typographic hierarchy from top to bottom.
- Build a strong opening/header and hero visual, then a logical sequence of content sections, ending with the verdict and branded footer.
- Sections may use distinct panel treatments, but should feel like one continuous infographic. Do not force the old nine-panel layout.
- Use relevant high-quality realistic photos, clear comparison visuals, and meaningful charts/graphs where they materially improve understanding.
- Charts must use verified data, labeled axes/units/periods, and an understandable comparison. Never use decorative or fabricated data visualizations.
- Avoid text-heavy unstructured blocks, cramped labels, awkward line breaks, inconsistent panel heights, placeholder graphics, excessive blank space, or content clipped at the edges.
- Text and charts must remain legible when viewed inside the 1080 × 1920 Reel viewport. Keep essential copy concise and give dense sections enough vertical room.
- Typeset final copy and data crisply; do not rely on image-generation text for critical factual text. Proofread spelling, numbers, labels, and line breaks.

## Branding and protection
- Use the exact supplied BEYOND MERIT logo artwork. Preserve proportions and design; never recreate it as a text-only mark or substitute another logo.
- Apply the established subtle watermark consistently, including repeated watermarking where appropriate to discourage reuse without obscuring content.
- Maintain the established BEYOND MERIT brand styling and footer requirements from the applicable research/job rules.

## Reel motion and export
- Export vertical 1080 × 1920 (9:16) video.
- Scroll smoothly from the top through the complete master poster; no unrelated slide transitions or replacement images.
- Use easing and brief holds where needed; avoid abrupt jumps, excessive speed, or motion that makes text unreadable.
- Adjust pacing to the actual content: allow more time for charts, comparisons, calculations, and the final verdict.
- Narration should follow the visual order and add insight rather than read every line verbatim. Add suitable background audio only after visual approval.
- Validate the rendered video: dimensions, duration, complete coverage of the poster, smooth movement, legibility, no black gaps/cropping, and correct audio levels if audio is present.
- For a poster scaled to 1080 px wide, calculate vertical travel as scaled poster height minus 1920 px. If this is zero or negative, do not force a scroll; fit the full image appropriately.
- Use H.264/libx264, yuv420p, and fast-start MP4 settings for broad mobile compatibility. Keep output size practical for mobile downloads.

## Proven pilot export profile (2026-12-03)
- Input poster dimensions: 724 × 2172 px (approximately 1:3).
- Scaled poster dimensions: 1080 × 3240 px, preserving aspect ratio.
- Reel viewport: 1080 × 1920 px; the vertical scroll traversed the entire scaled poster from top to bottom.
- Duration: 24 seconds total: 1-second opening hold, 22-second scroll, 1-second ending hold.
- Motion: smooth cosine ease-in/ease-out progression.
- Frame rate: 30 fps.
- Encoding: H.264 via libx264, CRF 19, yuv420p, fast-start MP4.
- File size: approximately 3.5 MB.
- Audio: silent; no narration or music in this pilot.
- Generated output filename: `beyond_merit_ikea_mattress_policy_scrolling_reel.mp4`. It was generated as a conversation deliverable; do not assume it is stored in GitHub.
- User feedback: the user described the result as “Wonderful” and approved this as the current visual direction.
- This profile is a proven starting point, not a universal fixed duration or mandatory source ratio. Recalculate scroll distance and pacing for each new poster.

## Required deliverables
- Tall master poster (Reel source only).
- Scrolling Reel generated from that exact poster.
- Caption and alt text.
- Narration/audio when included in the approved production run.

## QA gate
1. Category and subcategory are correct under the Evening Review rotation.
2. Research follows Evening Review requirements; claims and figures are verified and sourced.
3. Poster proportions match the supplied tall reference direction; record actual source dimensions.
4. Alignment, typography, photos, charts, and branding meet regular BEYOND MERIT visual quality.
5. No unsupported claims, invented data, placeholder charts, clipping, overlap, unreadable text, or excessive empty space.
6. Reel is generated from the exact poster and scrolls smoothly at a readable pace.
7. Export dimensions, frame rate, duration, playback, and full source coverage are verified.
8. Confirm output files exist and test their paths before sharing links. If download size causes trouble, create a smaller export and verify it.
9. Deliver the poster, Reel, caption, and alt text for a full content run; do not claim narration exists unless it has actually been added.

## Pilot note
The IKEA India mattress exchange policy was used as an initial visual pilot subject. The successful conversion proves the poster-to-scroll video workflow and its export baseline; it does not by itself certify the policy research or make the pilot ready to publish. Revalidate policy terms and sources against current primary sources before publishing.
