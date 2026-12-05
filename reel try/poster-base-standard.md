# BEYOND MERIT — Reel Try Poster Base Standard

Status: **User-approved working base (2026-12-05)**
Reference poster: **DICGC Joint Account Name Order — Editorial Aligned V2**
Reference dimensions: **1080 × 6480 px**
Reference local artifact name: `dicgc_editorial_aligned_v2_1080x6480.png`
Preview artifact name: `dicgc_editorial_aligned_v2_preview.jpg`

This is the current approved starting point for future BEYOND MERIT tall posters created through `reel try/`. It is a working base, not an unchangeable template. Improve it carefully while preserving the visual language unless the user explicitly changes direction.

## 1. What the user approved

The user approved the aligned V2 DICGC poster as the base after requesting a less slide-like composition and then a full alignment pass. The key direction is an **editorial, asymmetric, continuous tall infographic**.

It should not look like:
- a sequence of presentation slides;
- a repeated title + photo + title + photo pattern;
- a stack of identical rounded cards;
- a narrow central column with large unused areas;
- text boxes overlapping photographs or running behind them.

It should feel like a single long-form editorial infographic with intentional visual rhythm.

## 2. Visual language

### Canvas
- Starting master: **1080 × 6480 px**, portrait 1:6.
- Build at full width from the beginning; never upscale a narrow AI poster.
- Increase height only if the subject genuinely needs more space. Do not shrink type to force-fit.

### Palette used in the approved base
- Deep navy: approximately `#051C34` / `#0C3452`.
- Warm cream paper: approximately `#F6F2E6`.
- Gold: approximately `#E1A623`.
- Bright yellow: approximately `#FFD643`.
- Main text: approximately `#172733`.
- White: `#FFFFFF`.
- Green and red are reserved for meaningful positive/negative distinctions.

Use a subtle warm paper background for the editorial body, with dark cinematic/navy sections as visual pauses. Do not make the whole poster a dark dashboard. Preserve the navy/gold BEYOND MERIT identity.

### Typography
- Use a clean sans-serif family with distinct regular and bold weights.
- The reference implementation used DejaVu Sans / DejaVu Sans Bold through Pillow. Equivalent high-quality fonts may be used if available.
- Strong, large section numbers; concise uppercase section titles; readable body copy.
- Use text wrapping based on measured font width, not guessed line breaks.
- Keep a consistent typographic scale and baseline rhythm.
- Never let text extend into a photograph's bounding box.

### Composition
Use a varied editorial rhythm rather than identical section cards:
1. Full-width cinematic hero with dark readability gradient, title, hook and category marker.
2. Asymmetric split: large fact/number and copy on the left, meaningful photograph on the right.
3. A second split or visual flow with a distinct layout; use a narrow gold divider only where helpful.
4. A full-width dark feature/reveal band for the central comparison or discovery.
5. Two equal photo-led columns only when a real comparison benefits from them; keep captions and supporting copy aligned.
6. Checklist/editorial close with separate text and image zones, followed by a strong branded conclusion/source footer.

This is a reusable layout vocabulary, **not a fixed six-section storyboard**. Choose the number and arrangement of sections based on the topic. A future topic may require 5, 7 or 8 content beats. The content's story determines the composition.

## 3. Image production procedure

1. Research the subject and lock the factual claims before visual design.
2. Create a visual asset plan listing each planned photo/illustration, its intended section, crop/orientation and what it communicates.
3. Generate or source individual images separately. Do not generate a whole poster with embedded text.
4. Prefer multiple distinct, subject-relevant images. Do not reuse one generic photo across unrelated sections.
5. Use AI-generated scenes as illustrations only. Do not present generated imagery as authentic documents, official screenshots, actual customers, or evidence.
6. Keep all text, numbers, labels, callouts and diagrams as separately typeset/rendered elements so they remain accurate.
7. Use custom-drawn diagrams, simple vector illustrations, arrows, markers and callouts when they explain the subject better than a photograph.
8. Crop images deliberately. Keep faces, products and important objects inside the visible crop; do not stretch images.

## 4. Layout and alignment procedure (mandatory)

Use explicit layout regions and measured coordinates. For every section:
- Define its outer vertical range.
- Define a left content column and right image column where using a split layout.
- Define a clear gutter between columns.
- Define photo bounding boxes before placing text.
- Ensure all text bounding boxes fit entirely inside their assigned text region.
- Ensure text and image boxes do not intersect.
- Align section numbers, headings and paragraph starts to a consistent left edge.
- Align photo edges and widths when two photos form a comparison.
- Align captions to the photo they describe.
- Keep consistent outer margins and deliberate spacing between sections.
- Use measured line wrapping and inspect the final rendered bounding boxes.
- Keep text away from the bottom/top edges of its section and away from image overlays.
- If text does not fit, rewrite or allocate more vertical space; do not reduce it to illegible size.

### Mandatory overlap checks
Before export, programmatically test:
- every text region remains within the canvas;
- text blocks do not overlap photo rectangles;
- adjacent text and photo columns preserve the intended gutter;
- captions remain within their own photo/caption region;
- section content does not collide with the next section;
- no image crop hides essential visual information.

Then inspect the full poster at full resolution and inspect each section crop separately. Automated geometry checks do not replace visual inspection.

## 5. Brand assets

- Use the **exact authoritative BEYOND MERIT logo PNG/SVG** from the saved reference asset or repository asset.
- Use the exact approved watermark asset/treatment, if available.
- Do not crop a logo out of an old poster, redraw it, approximate it with text, or substitute a generated logo.
- The DICGC aligned V2 working image used a crop from the IKEA reference as a temporary logo source. This is a known limitation of that specific draft. For future posters, retrieve and overlay the exact official logo and watermark assets.
- Keep brand marks visible but never over important text or evidence.

## 6. Research and factual content

- Use one central discovery or decision insight.
- Prioritise primary sources: official policies, regulators, product documentation, filings, manuals, research and direct source material.
- Cross-check material claims and record source URL, publisher, date, exact claim supported and caveats.
- Separate verified facts from interpretation and anecdotes.
- Use concise on-poster copy; do not place long paragraphs in narrow columns.
- Never invent numbers, rankings, ratings, fees, policy terms, screenshots or visual evidence.
- Include a readable source footer and retain a separate research ledger.

## 7. Production sequence for every new topic

1. Read this file and the current `README.md`, `template-spec.md`, and relevant research/blueprint records in `reel try/`.
2. Confirm the requested topic and identify one clear central story/discovery.
3. Research and verify the claims; prepare a claim ledger.
4. Write a section-by-section visual storyboard.
5. Prepare an individual image/illustration asset plan.
6. Generate/source and inspect the individual visual assets.
7. Compose one continuous master poster at 1080 px wide using this editorial base.
8. Apply strict layout geometry, measured text wrapping and non-overlap checks.
9. Inspect the full-height preview and every section at full resolution; fix all clipping, overlap, alignment, spacing and crop issues.
10. Verify spelling, numerals, units, source notes, logo and watermark.
11. Deliver the full-resolution poster and a compact preview to the user.
12. **Do not create a scrolling Reel until the user explicitly approves the poster.** After approval, use that exact approved master as the source for the Reel.

## 8. Pre-delivery quality checklist

- [ ] Master is 1080 px wide and has sufficient height for readable content.
- [ ] Composition reads as one continuous editorial infographic, not slides.
- [ ] Layout varies by section; no repetitive card stack.
- [ ] Background and visual rhythm follow the approved warm editorial/navy/gold direction.
- [ ] Every text block fits its assigned region.
- [ ] No text is behind, under or colliding with an image.
- [ ] Text/photo gutters and outer margins are consistent.
- [ ] Photo crops are intentional and relevant.
- [ ] Captions align with their photographs.
- [ ] No text, image, section or footer is clipped.
- [ ] Factual copy and numbers are checked against the research ledger.
- [ ] Exact official BM logo and watermark assets are used.
- [ ] Source footer is present and legible.
- [ ] Full poster and section-by-section inspection completed.
- [ ] Poster and preview are delivered.
- [ ] No Reel generated before explicit poster approval.

## 9. What is allowed to evolve

Improve the approved base when it materially improves clarity or visual quality:
- section order and section count;
- photo choice and crop;
- asymmetrical column proportions;
- background texture and dark/light transitions;
- custom illustrations, diagrams and callouts;
- typography scale and spacing;
- section-specific layout.

Do not change the core direction back to a generic slide deck, repeated boxes, or AI-generated poster text. Do not claim a quality level that the rendered output does not demonstrate.

## 10. Separation from production

All experiments and future topic poster work for this approach stay inside `reel try/`. Do not modify the locked production `reels/` folder or existing scheduled jobs unless the user explicitly asks.
