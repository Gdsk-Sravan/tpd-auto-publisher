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


## 11. Reference geometry from the approved DICGC Aligned V2

These are reference measurements from the approved 1080 × 6480 poster, not mandatory coordinates for every future subject. Reuse the proportions and grid logic, then adapt to content.

### Main vertical rhythm
| Region | Approximate Y range | Treatment |
|---|---:|---|
| Hero | 0–1024 | Full-width cinematic image, dark left readability gradient, logo/title/hook |
| Baseline fact | 1100–1800 | Left-side large statistic and explanation; right-side large photo |
| Same-order explanation | 1900–2560 | Left text/large A+B notation; right photo; gold vertical divider |
| Main detail/reveal | 2600–3680 | Full-width deep-navy feature band; paired A+B/B+A comparison; yellow takeaway strip |
| Practical comparison | 3740–4630 | Intro copy, two equal photo windows, aligned dark captions, two explanatory columns |
| Checklist | 4680–5600 | Warm neutral background; left checklist; right photo and dark pull-quote panel |
| Closing reveal | 5680–6480 | Full-width navy close; large left typography; right hero/detail photo; takeaway strip and sources |

### Reference horizontal grid
- Canvas width: 1080 px.
- Outer safe margins: approximately 50–70 px.
- Standard section title starts: approximately x=145 px after a large section number at x=55 px.
- Split layout: left text zone approximately x=145–475; right photo zone approximately x=520–1040; keep a clear gutter (typically 35–60 px).
- Photo pair: left image approximately x=52–520; right image approximately x=560–1028; equal widths and a 40 px gutter.
- Checklist split: left copy approximately x=145–570; right visual approximately x=665–1035.
- Do not force these exact x coordinates when the copy or subject requires a different balance. Preserve a clear text boundary, a visible gutter and aligned edges.

### Reference type scale
- Hero title: approximately 59–72 px bold.
- Section title: approximately 29–32 px bold.
- Main numeric fact: approximately 140 px or larger where appropriate.
- Body copy: approximately 18–23 px, depending on line length and importance.
- Labels/captions: approximately 15–18 px; do not go smaller unless a source footer genuinely requires it.
- Use actual font metrics for wrapping and vertical height calculation.

### Reference colour values
| Use | Hex |
|---|---|
| Main navy | `#051C34` |
| Secondary navy | `#0C3452` |
| Warm cream | `#F6F2E6` |
| Gold | `#E1A623` |
| Yellow | `#FFD643` |
| Main ink | `#172733` |
| Muted text | `#596770` |
| Green status | `#27844E` |
| Red status | `#B13D41` |
| White | `#FFFFFF` |

### Rendering approach used
- Compose with Python Pillow at the final master dimensions.
- Load individual photographic assets and crop with a cover-fit function that preserves aspect ratio.
- Apply rounded image masks only where they support the composition; use full-bleed imagery in the hero and full-width feature bands where suitable.
- Draw backgrounds, dividers, highlights, comparison shapes, markers and icons as separate vector-like shapes.
- Render all factual text separately with a chosen font and measured wrapping.
- Use separate layers for dark readability gradients over photographs.
- Export a lossless full-resolution PNG master and a downscaled JPG preview.
- Inspect the preview at full poster length and inspect each section crop at 100% resolution.

### Known limitation of the approved DICGC V2 artifact
The reference implementation used a temporary logo crop from the IKEA reference image. It is approved as a layout base, but it is **not** a final brand-asset implementation. Future posters must use the exact official BM logo and watermark assets, and must not copy that temporary crop.


## 12. Photo-First Editorial Visual Standard 2.0 — current user direction (2026-12-05)

The user reviewed the Bank Nomination poster and said the visuals do not make viewers want to stay: there are too few photographs, diagrams/charts and exciting visual moments, and too much text. The user approved continuing with the proposed **Photo-First Editorial 2.0** direction.

Read `photo-first-visual-standard.md` for the complete mandatory standard. This section supersedes any earlier guidance in this file that would result in low photo density, long text blocks, repeated card panels or a slide-like layout.

### What remains from DICGC Aligned V2
- Keep its 1080px-wide tall master approach where suitable.
- Keep strict alignment, margins, measured wrapping, image/text boundaries and overlap QA.
- Keep the warm editorial cream, navy, gold and white identity as the base palette.
- Keep its varied asymmetric composition as a useful layout reference.

### What must improve
- Use 6–8 distinct, meaningful photographic scenes where the subject supports them; not one hero photo reused with icons.
- Use 2–4 charts/diagrams/comparisons only when they explain genuine data, rules, processes or differences.
- Let visuals carry the story. Keep copy short and readable, with all material caveats preserved.
- Make each beat introduce a new image, evidence detail, comparison, process or discovery.
- Use more cinematic photography, real subject/product images, annotated close-ups, custom diagrams, timelines and visual comparisons.
- Reduce repeated cards and identical section headers. Do not make the poster feel like a slide deck.
- AI-generated scenes are illustrative only. Never present them as real customers, official documents, screenshots, products or evidence.
- Exact official BM logo and watermark remain mandatory; the temporary crop used in earlier trial drafts is not acceptable for production.

The DICGC poster is now the **alignment/geometry reference**, not the limit or ceiling for visual richness. Future compositions must adapt to the subject and follow the new photo-first visual QA gate.
