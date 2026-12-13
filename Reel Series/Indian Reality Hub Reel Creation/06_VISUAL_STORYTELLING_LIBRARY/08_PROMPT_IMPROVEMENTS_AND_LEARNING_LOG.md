# INDIAN REALITY HUB — PROMPT IMPROVEMENTS & LEARNING LOG
Version 1.1
Created: 2026-12-13
Purpose: Keep a dated record of (1) rules and practices that already exist before each review, and (2) genuinely new observations and improvements learned from a particular generated visual. This prevents us from mistaking an existing rule for a new discovery, repeating the same recommendation, or forgetting what is already implemented.

## Mandatory use before every future visual prompt
1. Read the current approved production rules, especially `07_TOOLKIT_PROMPTS_AND_QC.md`, and read this learning log.
2. For the current Reel/asset, write the dated entry under exactly two main headings:
   - **A. EXISTING RULES / PRACTICES ALREADY IN PLACE**
   - **B. NEW OBSERVATIONS FROM THIS VIDEO / IMPROVEMENTS TO APPLY**
3. Under section A, list only relevant rules that were already present before reviewing this video. Give the exact source file/section where practical. Do not rewrite them as if they were newly discovered.
4. Under section B, record only what this specific output newly revealed, including observed strengths, visible shortcomings, and actionable improvements. Mark whether each point is genuinely new, a more specific application of an existing rule, or a repeated issue.
5. If the video reveals no new lesson on a particular point, say so. Do not manufacture improvements to fill the log.
6. Before writing a future prompt, compare the proposed prompt requirements against section A and all earlier section B entries. Reuse existing rules, apply relevant lessons, and identify any unresolved or repeated issue.
7. Do not silently change the approved production rules. If a learning-log item should become a permanent rule, propose the exact change and obtain owner approval before editing the canonical rules file.
8. Preserve the current asset decision. Do not regenerate or spend credits on an already accepted clip unless the owner explicitly approves it.
9. Keep observations factual: separate what is visible in the video from hypotheses about why the model produced it.
10. Add new dated entries in reverse chronological order or append them consistently; never delete older lessons merely because a newer prompt supersedes them.

## How the two headings should be interpreted

### A. EXISTING RULES / PRACTICES ALREADY IN PLACE
This is a baseline snapshot, not a list of new discoveries. Examples include:
- Prompt must support exact locked narration and a clear viewer learning purpose.
- Fact-check subject, geography, science, anatomy and visual claims.
- Compare Flow with genuine footage, Earth Studio and diagrams before spending credits.
- Do not rely on AI-generated geography for precise factual maps.
- Add verified labels separately in VN/Canva when generated text is unreliable.
- Distinguish authentic footage from AI illustration/reconstruction.
- Specify composition, camera movement, duration, continuity, 9:16 format and no-audio requirements where relevant.
- Review the output for accuracy and usefulness; prefer editing or authentic assets over another paid/limited-credit generation.
Always check the canonical rules file for the exact current wording. This example list is not a replacement for it.

### B. NEW OBSERVATIONS FROM THIS VIDEO / IMPROVEMENTS TO APPLY
Record:
- What specifically worked in this output.
- What specifically failed, looked unclear or could mislead the viewer.
- Which items are **NEW**, which are **MORE SPECIFIC APPLICATIONS** of an existing rule, and which are **REPEATED** from earlier entries.
- What exact change should be made to future research, shot design, tool selection or prompt wording.
- Whether the lesson applies only to this topic/shot or can be reused broadly.
- What should be fixed in editing rather than by generating again.

---

## Dated review log

### 2026-12-13 — Loktak Lake / India-to-Manipur-to-Loktak map reveal
**Asset reviewed:** Owner-generated 8-second Google Flow video, `1000244646.mp4`.
**Decision for this Reel:** Use the existing video as a cinematic starting-point/reveal shot if it fits the edit. Do not regenerate it or spend more Flow credits to correct it. Use VN labels and other available footage/maps to provide context where practical.

### A. EXISTING RULES / PRACTICES ALREADY IN PLACE
These rules existed in the canonical toolkit before this video was reviewed; this video did not originate them.

1. **Accurate geography and map-tool choice** — The existing Flow credit-protection gate says not to ask Flow to fabricate exact maps, borders or place labels as documentary fact. The toolkit also says to consider Google Earth Studio for geographic camera animation and never rely on AI-generated geography as the sole authority for a factual map sequence.
2. **Verified labels added in editing** — Existing guidance says to avoid generated text where precision matters and add verified labels separately in VN/Canva.
3. **Research and factual safeguards** — Existing guidance requires verification of geography, subject details and visual claims before prompting.
4. **Authentic footage versus AI illustration** — Existing guidance requires distinguishing genuine footage from AI-generated illustration/reconstruction and not presenting illustration as documentary evidence.
5. **One coherent visual purpose and feasible camera journey** — Existing guidance requires a clear narrative purpose, coherent action, camera movement, continuity and final composition.
6. **Credit protection** — Existing guidance requires comparing Flow with genuine footage, maps and diagrams, obtaining approval before generation, and preferring non-Flow fixes over repeated trial generations.

**Baseline conclusion:** Most broad principles raised by this review were already implemented in the canonical prompt/QC rules. They must not be logged as brand-new rules. The value of this review is that it shows specific ways those existing rules need to be applied to a real map-reveal output.

### B. NEW OBSERVATIONS FROM THIS VIDEO / IMPROVEMENTS TO APPLY

**What worked in this specific output**
- Cinematic satellite-style opening establishes India quickly.
- Movement towards the Northeast and the final lake reveal create a strong documentary/travel-film feeling.
- Vertical 9:16 framing is suitable for Reels and Shorts.
- Camera movement is reasonably smooth; final lake view is visually attractive.
- The clip can serve as a cinematic reveal even though it is not a precise map explainer.

**Specific issues observed**
1. **Manipur is not clearly identifiable** during the transition into the mountainous Northeast. *(MORE SPECIFIC APPLICATION of the existing geography-accuracy rule.)*
2. The visual journey does not make the India → Manipur → Loktak relationship sufficiently clear to a viewer. *(MORE SPECIFIC APPLICATION of the existing map-tool-selection rule.)*
3. The lake shows many circular green floating patches/islands. This looks visually attractive, but may not accurately communicate the real appearance and distribution of Loktak's Phumdis. *(NEW, topic-specific visual observation requiring reference research.)*
4. The final close aerial view looks more like stylised floating islands than a clearly identifiable view of Loktak Lake. *(NEW, output-specific observation.)*
5. The video contains no location labels, so the destination is not self-identifying. *(Observed here; the remedy of adding verified labels in VN already exists.)*

**Improvements to apply in future prompts/workflows**
- **Geographical locator:** Use Earth Studio or another verified map workflow for India → state → destination when precise location recognition is important. Keep Flow for the cinematic reveal, not as the sole factual map.
- **Split visual roles:** Consider two distinct shots where needed: (a) accurate map/location orientation, and (b) cinematic landscape/wetland reveal. Do not force one generative clip to perform both jobs if it compromises clarity.
- **Phumdi reference research:** Before prompting a Loktak/wetland scene, inspect reliable real photographs or footage to understand the actual shape, scale, density, distribution and relationship of Phumdis to open water.
- **Avoid generic repeated circles:** Do not describe or accept uniform circular green islands as Phumdis unless reference evidence supports that appearance. Prompt for naturally irregular floating masses and realistic distribution only after verifying the references.
- **Destination recognition:** Plan the final frame around a recognisable, reference-supported view rather than merely a beautiful generic lake. If Flow cannot reliably reproduce it, use genuine footage.
- **Editing fix for this current clip:** Add concise, verified location labels in VN at suitable moments (for example, INDIA, MANIPUR, LOKTAK LAKE). Do not regenerate this clip for missing labels.
- **Scope:** The geography/tool-selection lesson is broadly reusable for future location Reels. The Phumdi morphology lesson is specific to Loktak and comparable floating-wetland subjects; do not apply it indiscriminately to other lakes.

**Prompt-writing lesson**
A cinematic continuous zoom is not automatically an accurate or informative map animation. Before prompting, decide whether the shot's main job is cinematic mood, accurate geographic orientation, or both. If both are needed, use the best tool for each role and combine them in editing.

**Current asset status**
- Use the existing 8-second clip in the current Loktak Reel if it fits.
- No additional generation is authorised or required for this clip.
- Carry the relevant lessons into future prompts; do not reopen this accepted asset just to chase perfection.

---

## Template for every future dated review

### YYYY-MM-DD — [Reel topic / asset / prompt test]
**Asset reviewed:** [filename, prompt ID or description]
**Decision for current Reel:** [Use as-is / use with editing / do not use / pending review. State whether regeneration is authorised.]

### A. EXISTING RULES / PRACTICES ALREADY IN PLACE
- [Existing rule/practice — cite canonical file and section.]
- [Existing rule/practice — cite canonical file and section.]
- [State explicitly if a relevant rule is not yet present.]

### B. NEW OBSERVATIONS FROM THIS VIDEO / IMPROVEMENTS TO APPLY
**What worked**
- [Specific observed strength.]

**Issues observed**
1. [Specific visible issue — classify as NEW / MORE SPECIFIC APPLICATION / REPEATED.]
2. [Specific visible issue — classify as NEW / MORE SPECIFIC APPLICATION / REPEATED.]

**Improvements for future prompts/workflows**
- [Exact actionable change.]
- [Research/reference or tool-selection change.]
- [Editing fix versus regeneration decision.]
- [Scope: topic-specific or broadly reusable.]

**Prompt-writing lesson**
[One concise transferable lesson.]

**Current asset status**
- [What happens to this asset now.]
- [Whether further generation is authorised.]

---

## Relationship to canonical rules
This file is a learning and comparison log. The canonical production rules remain in `07_TOOLKIT_PROMPTS_AND_QC.md`. A dated observation does not automatically become a permanent rule. When a lesson is approved as a permanent rule, update the canonical file separately and record that promotion in the relevant dated entry.
