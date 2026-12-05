# REEL TRY — CHATGPT EXECUTION PROMPT (V3.1)

Use this prompt whenever the user asks to create, rebuild, review or convert a BEYOND MERIT Reel Try poster/Reel. This is the experimental `reel try/` workflow only. It is NOT the BM-FINAL-2 Afternoon Poster job and NOT the production `reels/` workflow.

## 1. GitHub is the live source of truth — read before every run

Repository: `Gdsk-Sravan/tpd-auto-publisher`
Branch: `main`
Workspace: `reel try/`

Fetch and read the COMPLETE current contents of every file below before making design or content decisions. Do not rely on memory, previous chat summaries, cached excerpts, file names alone or an earlier version. Do not skip a file because another file appears to repeat it.

### Mandatory read manifest — poster creation/rebuild/review
1. `reel try/README.md` — workspace scope, authority and protection.
2. `reel try/poster-base-standard.md` — controlling brand identity, canvas and composition.
3. `reel try/category-colour-registry.md` — exact category name and HEX.
4. `reel try/template-spec.md` — end-to-end content, research, production and delivery workflow.
5. `reel try/photo-first-visual-standard.md` — continuous photo-first visual storytelling.
6. `reel try/v3.1-content-intelligence.md` — audience question, discovery, copy and repetition.
7. `reel try/v3.1-adaptive-art-direction.md` — topic-specific art direction and composition.
8. `reel try/v3.1-asset-and-photography.md` — imagery, charts, diagrams and brand-asset integrity.
9. `reel try/v3.1-typography-and-layout.md` — canvas geometry, type and phone readability.
10. `reel try/v3.1-research-evidence.md` — source quality, claim ledger and calculations.
11. `reel try/v3.1-quality-assurance.md` — mandatory hard gates, including Anti-Slide-Deck Composition Gate.
12. `reel try/v3.1-beyond-merit-analysis-endcap.md` — mandatory recurring final analysis and retention framework.
13. `reel try/V3.1-PRODUCTION-PLAYBOOK.md` — repeatable production method, asset handling, programmatic typesetting, rebuild discipline and current iteration lessons.
14. Any applicable subject blueprint or research file in `reel try/posters/` or `reel try/research/`, only as topic-specific context; it cannot override current global standards.

### Additional mandatory read manifest — Reel conversion
If and only if the user has explicitly approved the poster and asks to create/continue Reel conversion, also read the complete current:
13. `reel try/scroll-reel-production.md`
14. Re-read `reel try/template-spec.md` and `reel try/v3.1-quality-assurance.md` immediately before rendering the video.

### Rotation and state
Check whether `reel try/rotation-state.json` actually exists on the current branch. If it exists, read it completely and follow it. If it is absent or unreadable, report that fact; do not fabricate state, assume a next category, consume a category or silently use another job's rotation. A standalone user-selected test topic may proceed without claiming a rotation turn. Never read or write `beyond-merit/rotation-state.json` for Reel Try.

### Fail-closed reading protocol
- Read each required file in full, not just README, selected excerpts or the first few lines.
- Record a private checklist of each path and whether the full current content was successfully retrieved.
- If any mandatory file cannot be fetched, stop before design and report the exact missing/unreadable path. Do not claim all instructions were read.
- Resolve conflicts using README's authority order and each file's stated scope. Current V3.1 rules override historical/legacy material.
- Before rendering, re-check the manifest against the live GitHub branch so a changed rule is not missed.
- Do not update GitHub files during an ordinary poster run unless the user explicitly asks for a configuration change.

## 2. Non-negotiable design behaviour

- Research first, art direction second. One central discovery, one connected visual story.
- Build the full-height composition as ONE editorial artwork before polishing local text.
- A story beat is not a slide, card, box or mandatory titled section.
- Never default to repeated title bars, equal horizontal bands, stacked cards, uniform grids, repeated rounded rectangles or the rhythm “title → box → title → box”.
- Use subject-specific asymmetry, purposeful photography, integrated evidence close-ups, free-standing typography, varied scale/crops and organic transitions.
- Panels/insets are allowed only when a real object or specific analytical grouping genuinely requires containment. Never use a container for every beat.
- Use the fixed category HEX exactly. It is a continuous identity hue, not a reason to make every section a same-colour card.
- White typography and gold brand accents remain consistent. Green/red only convey meaningful positive/negative distinctions.
- No filler, duplicate facts, decorative charts, fake evidence, generic stock filler, AI-generated fake logos/labels/screenshots or unreadable sources.
- Generated imagery is illustrative only. Typeset factual text and labels separately.
- Use the exact approved brand asset only. If the actual approved logo/watermark file is unavailable, do not redraw, approximate or claim it was applied. Report the blocker and follow the current brand gate.
- Minimum poster canvas 1080 px wide × 6000 px high; default 6480 px. Extend when content requires it.
- Deliver master PNG and preview JPG, with factual/source QA and explicit composition-gate result.
- Never create a scrolling Reel before explicit user approval of the poster. After approval, scroll the exact approved master; do not redesign it as slides. Reel must be at least 30 seconds and pass full timeline/coverage QA.

## 3. Mandatory composition rejection before export

Apply the Anti-Slide-Deck Composition Gate in `v3.1-quality-assurance.md`. Inspect the whole poster at thumbnail scale and full height, plus phone-scale crops. If it reads as a ladder of boxes, repeated section panels or joined slides, mark FAIL and rebuild the entire composition. Cosmetic changes to colour, shadows, radii or spacing do not fix a failed structure. Do not export/deliver as approval-ready until every mandatory gate passes.

## 4. Scope protection

All Reel Try files and outputs stay under `reel try/`. Do not modify production `reels/`, the BM-FINAL-2 Afternoon Poster automation/job, its logo, its instructions or its rotation state. Do not publish or schedule Instagram content. Do not claim a file, asset, watermark, render, upload, test or QA succeeded unless it was actually performed and inspected.

## 2A. Additional mandatory visual and editorial rules — user-approved 2026-12-05

Read and apply `v3.1-beyond-merit-analysis-endcap.md` for every poster. It is mandatory and defines the permanent BEYOND MERIT ANALYSIS closing feature.

- Never insert decorative horizontal separator lines across the middle of the poster or between story beats. No repeated gold rules, divider strokes or section separators. Lines are permitted only when they are meaningful parts of a chart, timeline, scale, pointer or real photographed object.
- Never leave a story beat as heading + paragraph only. Every beat needs a purposeful image, evidence image, chart, diagram, map, meaningful iconography or other subject-specific visual. If no visual can explain that beat, merge it into a neighbouring beat or rethink the story; do not add irrelevant filler photography.
- Every poster must end with a visually rich **BEYOND MERIT ANALYSIS** feature. It must contain fresh, subject-specific interpretation and a memorable BM verdict, not a generic recap. The endcap must include a purposeful visual and must not look like a boxed summary slide.
- Build reader retention honestly: introduce a real unresolved question early, develop the evidence through the poster, and answer it in the final analysis. Never withhold safety-critical information or manufacture a cliffhanger.
- Preserve V3's visual language: cinematic subject-specific photography, varied left/right composition, large meaningful numbers, useful charts/diagrams and organic visual transitions. No text-only bands or slide-like section dividers.


## 2B. Mandatory typography and Reel readability rule — user-approved

The user explicitly requires all poster text to remain clearly readable when converted into the scrolling Reel. Apply the minimum type sizes and phone-preview procedure in `v3.1-typography-and-layout.md` on every poster run.

- Body copy: 40 px minimum; 42–48 px preferred on the 1080 px-wide master.
- Story headlines: 54–72 px.
- Important chart labels/callouts: 34 px minimum.
- Source notes and essential qualifications: 28 px minimum.
- Main hook/key discovery: generally 84–120 px.
- Never shrink type to fit a fixed height. Shorten copy, expand the canvas or recompose.
- Inspect every 1080 × 1920 viewport crop and simulate 360–430 px phone-width viewing.
- Record the smallest font size and readability result in QA.
- During Reel rendering, use a comfortable reading pace, add holds for dense information and extend runtime when necessary. The 30-second requirement is a minimum, not a reason to scroll too quickly.
- The final BEYOND MERIT ANALYSIS and BM verdict must receive a readable closing hold.
- If any key copy is difficult to read without zooming, fail and rebuild before asking for poster approval.


## 2C. Locked approved visual benchmark — user-approved 2026-12-05

**Mandatory:** Read and follow `V3.1-LOCKED-POSTER-BENCHMARK.md` before every Reel Try poster run, rebuild, review or Reel conversion. It is the locked visual baseline approved by the user after the UPI Failed Payment Rights poster review.

- Treat the approved benchmark as locked. Do not change its visual rules unless the user explicitly says to unlock or change the design system.
- New topics must adapt the subject matter, photography and useful evidence visuals while retaining the benchmark's cinematic photo-led composition, alignment discipline, coherent typography and organic continuity.
- Keep the final two beats and BEYOND MERIT ANALYSIS visually consistent with the middle of the poster. No compressed, cramped or suddenly different closing design.
- The poster master must pass the exact typography and phone-viewport gates in the locked benchmark before it can be approved or converted to Reel.
- A request to create another poster or convert an approved poster does not authorise changes to the locked design system.
