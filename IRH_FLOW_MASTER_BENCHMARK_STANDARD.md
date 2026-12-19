# Indian Reality Hub — Master Flow Prompt Benchmark Standard

**Status:** Owner-approved working standard  
**Established:** 19 December 2026  
**Primary benchmark:** Prompt 4 — Traditional Jagannath Temple Kitchen / Multi-Shot Flow Prompt  
**Earlier reference retained:** Puri Jagannath Temple Flag Prompt (19 December 2026)

This document defines the mandatory structure for every future Indian Reality Hub (IRH) Google Flow video-generation prompt. The standard is based on the owner-approved Prompt 4 handover and the practical multi-shot tests conducted for the Puri Jagannath Temple Reel.

## 1. Master principle

Do not merely ask Flow to create multiple beats. Direct it shot by shot, like a cinematographer. Each shot must have a clear narrative purpose, exact timing, distinct composition, camera position, subject action and transition instruction.

A multi-shot prompt is successful only when the generated output contains meaningful, visibly distinct shots that together communicate the intended narration. Three timestamps alone do not guarantee three effective beats.

## 2. Mandatory prompt structure

Every prompt handover must include:

1. **Overall visual objective** — what the complete clip must communicate.
2. **Exact narration coverage** — quote the precise locked script lines covered. Do not omit, rewrite or silently shorten narration.
3. **Format and duration** — native 9:16 vertical composition, target 1080×1920 or highest available true 9:16, and raw Flow duration (maximum 10 seconds per clip based on the owner's confirmed UI).
4. **Shot-by-shot timeline** — each shot has explicit start/end timestamps, visual purpose, framing, camera position/angle, subject/environment action and intended composition.
5. **Transition instructions** — explicitly specify hard cut, continuous movement, match cut or other intended transition. For hard cuts, state where the cut occurs and prohibit a continuous zoom/pullback from substituting for it.
6. **Meaningful movement** — every shot should contain relevant subject or environmental movement. Camera movement alone is not sufficient when the narration requires visible action.
7. **Reference-image mapping** — display relevant references in ChatGPT, state the exact number to attach, and map each image to the shot(s) it supports. Use only prompt-specific, inspected and relevant references. Never invent provenance or imply illustrative imagery is genuine footage.
8. **Continuity and authenticity rules** — specify what must remain consistent and what may change. Preserve authentic Indian context, architecture, people, clothing, objects and subject-specific details where relevant.
9. **Visual style and camera instructions** — documentary/cinematic treatment, lighting, texture, stability and any camera limitations.
10. **Audio instructions** — explicitly state ambience/dialogue/music requirements. Do not include voiceover or narration in Flow prompts; voiceover is added separately in VN.
11. **Strict exclusions** — list likely failure modes and unwanted objects, actions, distortions, text or unrelated scenes.
12. **Output and approval handover** — expected result, 2–4 key risks, quality review, zero-cost fallback, generation-cost check and explicit owner approval gate.

## 3. Shot design rules

- Every shot must add a distinct piece of visual information to the story.
- State the framing and camera position at the beginning of each shot; do not rely on vague phrases such as "show another angle".
- If distinct shots are required, explicitly instruct Flow to finish one composition and cut to a new camera position.
- For hard-cut sequences, specify the exact cut points and state that no continuous zoom-out or pullback may replace the cuts.
- Do not force a fixed number of shots or beats when the narration does not support it. Use as many coherent shots as needed within the clip duration.
- Connected visual beats may use different angles, but must remain coherent and avoid unrelated actions packed into one clip.
- Do not ask a physically fixed object to rotate or change shape merely to simulate a different viewing direction.
- Use reference images to anchor visual identity and authenticity; ensure written instructions do not contradict the references.
- If the required scene or action is beyond the model's reliable capability, use verified footage, stills or VN editing instead of pretending the model can guarantee it.

## 4. Timing and narration

- Quote exact script coverage for each prompt.
- Keep visual beats in the same narrative order as the locked Telugu narration.
- Allocate time according to natural speech, pauses and emphasis; do not divide time equally by default.
- Never delete or rush narration merely to fit a fixed clip duration.
- State separately: raw Flow generation duration, expected final-edit duration, and provisional final Reel timecode.
- Mark timing provisional until checked against the actual recorded narration and generated clip.
- Flow generates visuals only. The user adds narration separately in VN.

## 5. Required quality checks

Before presenting a prompt as generation-ready:

- Check exact narration coverage phrase by phrase.
- Check that each shot has a distinct purpose, framing, camera position and meaningful action.
- Check transitions are explicitly defined and do not contradict shot instructions.
- Check reference relevance and mapping.
- Check 9:16 composition and mobile-safe framing.
- Check Indian setting and cultural/architectural accuracy.
- Check continuity and likely AI failure modes.
- Check audio requirements and ensure no voiceover is requested.
- Check the raw clip duration does not exceed the owner's confirmed Flow UI limit of 10 seconds.
- Complete the canonical 18-point prompt checklist.
- Have all eight simulated audience personas independently assess all 18 criteria, with individual scores, criterion averages, overall average, suggestions and dissent. These personas are simulated editorial perspectives, not real audience research.
- Label a prompt as a draft if the full review or capability validation is incomplete.

## 6. Generation safeguards

- Before credit-consuming generation, ask the owner to verify the current credit cost and settings in the Flow UI; the assistant cannot see account-specific costs.
- Default to one output unless the owner explicitly requests otherwise.
- Do not assume retries are free and do not retry automatically.
- Owner approval of the prompt and authorization to spend generation credits are separate gates.
- Inspect the actual generated output before proceeding to the next prompt.
- Do not claim that the model has achieved fidelity until the generated clip has been inspected.
- Visible Flow watermark is acceptable; do not remove or hide it.

## 7. Benchmark lineage

### Primary multi-shot benchmark — Prompt 4: Traditional Jagannath Temple Kitchen

The owner approved the Prompt 4 structure as the master multi-shot prompt reference on 19 December 2026. It established the following pattern:

- Overall visual objective.
- Three distinct timed shots.
- Shot 1: wide kitchen establishing view with meaningful kitchen activity.
- Shot 2: medium side-angle view of wood-fired cooking.
- Shot 3: close, slightly low-angle reveal of vertically stacked earthen pots over a single wood-fired stove.
- Two explicit hard cuts at the specified timestamps.
- Different camera position, framing and composition for every shot.
- Prompt-specific reference-image mapping.
- Authentic traditional kitchen details and avoidance of modern equipment.
- No voiceover, dialogue or music; only appropriate natural kitchen ambience.
- Strict exclusions and illustrative-reconstruction disclosure.

The exact shot count and timings are an example, not a universal template. Future prompts must adapt shot design to their own narration and subject.

### Earlier benchmark — Puri Temple Flag Prompt

Retain the previously owner-locked Puri temple flag prompt as an earlier benchmark for clarity, exact narration coverage and visual specificity. The Prompt 4 benchmark supersedes it as the primary reference for multi-shot structure; it does not invalidate the earlier prompt.

## 8. Owner approval

Do not label a prompt permanently approved or locked without explicit owner approval. Do not promote an experimental prompt to the master benchmark merely because its written instructions look strong; inspect the generated output and assess compliance first.

**This standard applies to every future IRH Flow prompt unless the owner explicitly changes it.**
