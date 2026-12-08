# CURRENT BRAND / LOGO OVERRIDE

This experimental workflow also uses Indian Reality Hub. Short mark: IRH. Handle: @indianrealityhub. Use the exact repository logo at `Posts/brand-assets/indian-reality-hub-logo.png`; if the file is not available locally, stop and report the asset blocker; do not use a legacy saved reference or redraw the logo Opinion/endcap label: IRH ANALYSIS. Never use the old Indian Reality Hub logo/reference.

# REEL TRY — CHATGPT EXECUTION PROMPT (V3.1)

Use this prompt whenever the user asks to create, rebuild, review or convert a Indian Reality Hub Reel Try poster/Reel. This is the experimental `reel try/` workflow only. It is NOT the BM-FINAL-2 Afternoon Poster job and NOT the production `reels/` workflow.

## 1. GitHub is the live source of truth — read before every run

Repository: `Gdsk-Sravan/tpd-auto-publisher`
Branch: `main`
Workspace: `reel try/`

Every time the user says to run, trigger, continue or execute the Reel job, first enter `reel try/` and perform this read-and-plan phase. Do not start research, image generation, coding, poster composition or video rendering until it is complete. GitHub on `main` is the live source of truth. Fetch and read the COMPLETE current contents of every mandatory file below, then inspect the workspace directories to identify every additional file relevant to the selected category, subject, existing draft, assets or state. Read those relevant files in full too. Decide relevance from actual contents and the current task, not from filenames alone. Do not rely on memory, previous chat summaries, cached excerpts or an earlier version. Do not skip a relevant file because another file appears to repeat it.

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
13. `reel try/V3.1-LOCKED-POSTER-BENCHMARK.md` — locked visual benchmark; mandatory for every poster run, rebuild, review and Reel conversion.
14. `reel try/V3.1-PRODUCTION-PLAYBOOK.md` — repeatable production method, asset handling, programmatic typesetting, rebuild discipline and current iteration lessons.
15. Any applicable subject blueprint or research file in `reel try/posters/` or `reel try/research/`.
16. Any existing poster master/preview, visual reference, source record, claim ledger, asset inventory or run log that relates to the current subject or iteration. Inspect actual directory contents and read relevant text files; inspect relevant image/video assets rather than guessing from filenames. These materials provide context but cannot override current global standards.

### Task classification and relevance discovery — mandatory on every run
- First classify the request: (A) new poster/test, (B) continue or improve an existing poster, (C) review/QA, or (D) convert an explicitly approved poster into a Reel. If the user says “run Reel job” without specifying a subject, inspect the Reel Try rotation state and applicable subject history before selecting the next subject.
- Read the entire mandatory poster manifest for every run, including when continuing an existing draft. Then inspect `reel try/posters/`, `reel try/research/`, and any other relevant workspace directories on the live branch. Discover files by listing the actual GitHub directory contents; do not assume files exist or do not exist based on memory.
- Determine which additional files are relevant: the current topic's blueprint, claim ledger, source research, previous master/preview, design notes, asset notes, prior QA and any current state. Read all relevant text files completely. Open and inspect relevant image references and generated assets. Record a run checklist of mandatory files, relevant files, and any unavailable items.
- For a new category/subject, inspect the category registry and rotation history, then choose a subject only after understanding applicable category requirements and cooldowns. Never invent a rotation state.
- If the task is to continue a poster, locate and inspect the latest actual master and preview in `reel try/`; continue from the best verified artifact, not an assumed local path or a previous chat description. Preserve known-good work and improve it incrementally unless a structural rebuild is necessary.
- If any mandatory or materially relevant file cannot be read/inspected, stop before production and report the exact path and blocker. Do not silently proceed with partial instructions.
- Only after the read checklist is complete should research/design/rendering begin.

### Additional mandatory read manifest — Reel conversion
When the poster passes all hard gates and automatic Reel conversion is next, also read the complete current:
1. `reel try/scroll-reel-production.md` — complete scrolling timeline, encoding and coverage rules.
2. Re-read `reel try/template-spec.md` immediately before rendering.
3. Re-read `reel try/v3.1-quality-assurance.md` immediately before rendering.

### Rotation and state
Inspect the live `reel try/` root and check whether `reel try/rotation-state.json` actually exists on the current branch. Also inspect any separate state/history files referenced by the current prompt or README. If a relevant state file exists, read it completely and follow it. If it is absent or unreadable, report that fact; do not fabricate state, assume a next category, consume a category or silently use another job's rotation. A standalone user-selected test topic may proceed without claiming a rotation turn. Never read or write `beyond-merit/rotation-state.json` for Reel Try.

### Fail-closed reading protocol
- Read each required and materially relevant file in full, not just README, selected excerpts or the first few lines. The locked benchmark is mandatory and must be included in the poster manifest.
- Record a run checklist of each mandatory and relevant path, whether its full current content was successfully retrieved, and which assets were visually inspected. Summarise the completed read checklist to the user before reporting production results.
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
- For routine runs, after the poster passes all hard gates, automatically create the scrolling/layered Reel from the exact final master; do not request separate per-run poster approval. Poster-only/review-only requests override this. Reel must be at least 30 seconds and pass full timeline/coverage QA.

## 3. Mandatory composition rejection before export

Apply the Anti-Slide-Deck Composition Gate in `v3.1-quality-assurance.md`. Inspect the whole poster at thumbnail scale and full height, plus phone-scale crops. If it reads as a ladder of boxes, repeated section panels or joined slides, mark FAIL and rebuild the entire composition. Cosmetic changes to colour, shadows, radii or spacing do not fix a failed structure. Do not export/deliver as approval-ready until every mandatory gate passes.

## 4. Scope protection

All Reel Try files and outputs stay under `reel try/`. Do not modify production `reels/`, the BM-FINAL-2 Afternoon Poster automation/job, its logo, its instructions or its rotation state. Do not publish or schedule Instagram content. Do not claim a file, asset, watermark, render, upload, test or QA succeeded unless it was actually performed and inspected.

## 2A. Additional mandatory visual and editorial rules — user-approved 2026-12-05

Read and apply `v3.1-beyond-merit-analysis-endcap.md` for every poster. It is mandatory and defines the permanent IRH ANALYSIS closing feature.

- Never insert decorative horizontal separator lines across the middle of the poster or between story beats. No repeated gold rules, divider strokes or section separators. Lines are permitted only when they are meaningful parts of a chart, timeline, scale, pointer or real photographed object.
- Never leave a story beat as heading + paragraph only. Every beat needs a purposeful image, evidence image, chart, diagram, map, meaningful iconography or other subject-specific visual. If no visual can explain that beat, merge it into a neighbouring beat or rethink the story; do not add irrelevant filler photography.
- Every poster must end with a visually rich **IRH ANALYSIS** feature. It must contain fresh, subject-specific interpretation and a memorable IRH verdict, not a generic recap. The endcap must include a purposeful visual and must not look like a boxed summary slide.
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
- The final IRH ANALYSIS and IRH verdict must receive a readable closing hold.
- If any key copy is difficult to read without zooming, fail and rebuild before asking for poster approval.


## 2C. Locked approved visual benchmark — user-approved 2026-12-05

**Mandatory:** Read and follow `V3.1-LOCKED-POSTER-BENCHMARK.md` before every Reel Try poster run, rebuild, review or Reel conversion. It is the locked visual baseline approved by the user after the UPI Failed Payment Rights poster review.

- Treat the approved benchmark as locked. Do not change its visual rules unless the user explicitly says to unlock or change the design system.
- New topics must adapt the subject matter, photography and useful evidence visuals while retaining the benchmark's cinematic photo-led composition, alignment discipline, coherent typography and organic continuity.
- Keep the final two beats and IRH ANALYSIS visually consistent with the middle of the poster. No compressed, cramped or suddenly different closing design.
- The poster master must pass the exact typography and phone-viewport gates in the locked benchmark before it can be approved or converted to Reel.
- A request to create another poster or convert an approved poster does not authorise changes to the locked design system.


## 2D. Approved research and editorial-strengthening rules

For every new poster, continuation or review, apply the additional requirements in:
- `v3.1-research-evidence.md` — five credible independent sources where available, primary evidence, source/effective/check dates, as-of dates for changing figures, double verification of material calculations and claim classification.
- `v3.1-content-intelligence.md` — hidden-discovery validation, category-specific research fit, one audience question, practical takeaway and one primary location for each important fact.
- `v3.1-quality-assurance.md` — expanded factual, visual-purpose and duplicate-content gates.

Before design, record the audience question, category fit, candidate hidden discovery, reader consequence and evidence plan. Do not proceed with a weak or merely ordinary fact presented as a discovery.

During research, aim for five credible independent sources including primary evidence. The central discovery requires primary/official support and independent corroboration. If five credible sources genuinely do not exist, document that limitation rather than padding the source list. Record publisher, source title, URL, publication/update/effective date and date checked. Date changing figures with an appropriate “as of” reference.

Independently verify material calculations twice and preserve both workings. Label claims as verified fact, IRH analysis, estimate or illustrative example. Give each important fact one primary location; remove unnecessary duplication across poster, charts, caption and endcap.

Before delivery, run and report every added QA gate. These additions do not authorise changes to the locked visual benchmark, poster dimensions, composition, layout, typography, scrolling Reel process, file formats or delivery requirements.


## 2E. Picture-led retention and automatic Reel handoff — user-approved 2026-12-06

Apply the new picture-led rules in `photo-first-visual-standard.md`, `v3.1-asset-and-photography.md`, `v3.1-quality-assurance.md` and `template-spec.md`:
- Every beat and every 1080 × 1920 viewport needs a meaningful visual anchor. Text-only beats and long text-dominant stretches fail.
- Prefer relevant, distinct photography; use accurate illustrative scenes, visual metaphors or diagrams when exact photography is unavailable.
- Animate the visual idea itself in the Reel: clock hands, date markers, money flows, document reveals, photo parallax, camera push-ins and meaningful transitions.
- Do not use charts as a default or as a substitute for useful pictures. Use only when they genuinely clarify the subject.
- Never generate fake readable documents, policy text, apps, logos or factual labels inside imagery. Typeset facts separately.
- Keep the locked V3.1 visual benchmark, category colours, canvas, typography, continuous composition and all hard QA gates unchanged.

### Automatic poster-to-Reel handoff
For ordinary Reel Try runs, once the poster master is complete, correctly sized and passes all factual, brand, typography, composition, picture-led coverage and technical gates, automatically continue to create and QA the scrolling MP4. Do not ask for separate per-run poster approval. Stop only for a real hard-gate failure and report it precisely. Explicit poster-only/review-only instructions override automatic handoff. Never publish or schedule.

## 2F. User-approved hybrid visual production and automatic full-package delivery — 2026-12-06

**Approved preferences:** hybrid visuals (realistic photography + 3D/illustrations + purposeful diagrams); layered Reel animation; Telugu script only (no generated voice track).

Before any image generation, complete and record a beat-by-beat visual storyboard and asset inventory. Every beat and every 1080×1920 viewport must have a meaningful visual focal point. Generate/source individual assets, not a combined collage. Use photographs for context, 3D/illustrations for abstract mechanisms, and charts only when they genuinely clarify verified information. Each asset must have a purpose, crop, text-safe area, evidence boundary, source/licence or generated ID, and planned motion. Preserve the existing continuous V3.1 poster layout, canvas dimensions, type, category colour, brand and locked benchmark.

For normal runs, after the poster passes all factual, source, brand, canvas, typography, composition, picture-led coverage and asset gates, automatically render the Reel without asking for per-run poster approval. Keep the exact poster as the continuous scroll base; add independent asset/object motion layers where safe. If layer extraction risks damage or misleading content, keep that part static or use safe camera motion. The Reel remains silent. Deliver a timestamped Telugu-script voiceover, English meaning per beat, English caption and alt text.

**Complete output checklist:** final poster PNG; matching preview JPG; separate 1080×1920 Reel cover PNG; finished silent scrolling/layered MP4; timestamped Telugu script; English meaning; English caption; alt text; source register/claim ledger; visual asset inventory; final QA report. Never claim an output exists unless its exact file was generated, opened/inspected and verified.

**Approval conflict resolution:** This section supersedes earlier lines in this prompt, template, README or older run notes that require explicit poster approval before routine Reel conversion. Automatic handoff applies only after all hard gates pass. Explicit user poster-only/review-only/stop-before-Reel requests override it. No publishing or scheduling.
