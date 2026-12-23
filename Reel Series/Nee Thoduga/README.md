# నీ తోడుగా — Divine Stories in Bhuloka

**Project status:** Pilot production preparation  
**Repository:** Gdsk-Sravan/tpd-auto-publisher  
**Branch:** main

## Purpose

నీ తోడుగా is a Telugu cinematic storytelling series connecting traditional devotional accounts with fictional modern human stories. The deity's role and visibility are chosen story by story. A deity may appear in the traditional account only, in the modern world, as an unseen companion, or through another structure. Never insert a divine figure as decoration; every appearance must have a clear narrative purpose and respectful iconography.

The audience should experience:
1. A compelling cinematic story.
2. An emotional connection with the characters and devotional account.
3. A clear understanding of a traditional story associated with the deity.

## Current pilot — Story 01: Vishnu and Gajendra Moksham

- **Traditional account:** Gajendra Moksham, Srimad Bhagavatam, Canto 8. Exact verse references must be checked against the chosen edition before publication.
- **Modern fiction:** Kavya, a tiffin-centre owner, refuses practical help from her neighbour Ramana until she finally asks for it.
- **Selected architecture:** Two distinct visual worlds — Kavya/Ramana in the modern story; Gajendra/crocodile/Vishnu/Garuda in the traditional account.
- **Visual bridge:** Lotus-to-lamp echo. It connects the stories visually but does not equate Kavya's exhaustion with Gajendra's spiritual surrender.
- **Pilot tests:** Two 5-second visual tests reviewed. The seated-Vishnu-in-shop treatment was rejected as unexplained/decorative. The Gajendra/Vishnu/Garuda arrival visual direction was selected. Audio quality remains unverified.
- **Next action:** Generate Clip 1 only, then review the actual video and audio before Clip 2.

Canonical Story 01 files:
- [Pilot decision, source boundary and continuity bible](stories/01_GAJENDRA_MOKSHAM_PILOT.md)
- [Chronological production and test log](stories/01_GAJENDRA_MOKSHAM_PRODUCTION_LOG.md)
- [Nine standalone Google Flow prompts](stories/01_GAJENDRA_MOKSHAM_FLOW_PROMPTS.md)

## Canonical project structure

```
Reel Series/
└── Nee Thoduga/
    ├── README.md
    ├── 00_MASTER_WORKFLOW.md
    ├── 01_STORY_LIBRARY_AND_SOURCE_REGISTER.md
    ├── 02_STORY_RESEARCH_BATCH_01_REVISED.md
    ├── 03_REEL_PRODUCTION_WORKFLOW.md
    ├── NEE_THODUGA_BRAND_KIT_V1.0.md
    └── stories/
        ├── 01_GAJENDRA_MOKSHAM_PILOT.md
        ├── 01_GAJENDRA_MOKSHAM_PRODUCTION_LOG.md
        └── 01_GAJENDRA_MOKSHAM_FLOW_PROMPTS.md
```

## Operating rules

- GitHub is the source of truth. The assistant maintains canonical files and logs tests, decisions, prompt changes and production status; the user should not need to request routine updates.
- One canonical file per purpose. The README links to canonical assets.
- Fetch before editing, use the current blob SHA, then re-fetch and verify every update.
- Preserve evidence and history. Record what changed, why and which assets were affected.
- Distinguish primary scripture, recognised retelling, regional/popular tradition, interpretation and modern fiction.
- Never invent verses, quotations or divine statements. Verify exact source references before public release.
- The modern story is explicitly fictional; never imply it happened in scripture.
- The deity must be meaningful, not decorative. Do not force the same story shape across episodes.
- Google Flow prompts are generated one clip at a time. Each prompt is standalone, with complete character, location, action, continuity and audio instructions.
- For this pilot, Flow generates video and audio together. Review actual generated audio; prompt text alone does not prove pronunciation, lip-sync or mix quality.
- Do not insert a fixed series/channel name into generation prompts.
- A reel is not marked COMPLETED until the user confirms the final export.

## Core references

- [Master Workflow](00_MASTER_WORKFLOW.md)
- [Story Library and Source Register](01_STORY_LIBRARY_AND_SOURCE_REGISTER.md)
- [Research Batch 01](02_STORY_RESEARCH_BATCH_01_REVISED.md)
- [Reel Production Workflow](03_REEL_PRODUCTION_WORKFLOW.md)
- [Brand Kit V1.0](NEE_THODUGA_BRAND_KIT_V1.0.md)

## Status vocabulary

- **DRAFT:** being developed.
- **FOR REVIEW:** user decision needed.
- **APPROVED:** user approved that specific stage.
- **LOCKED:** no changes without explicit request or necessary correction.
- **IN PRODUCTION:** generation/editing is underway.
- **COMPLETED:** user confirms the final deliverable.
