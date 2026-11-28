# THE PATTERN DESK — publishing workspace

This repository is the source of truth for approved post assets and publishing metadata.

## Current status
- Instagram account connected through Windsor.ai: @thepatterndeskofficial
- Available publishing action: create_image_post
- Instagram requires a publicly reachable HTTPS JPEG URL (max 8 MB; aspect ratio 4:5–1.91:1).
- Do not mark a post as published until the publishing service confirms success.

## Layout
- queue/: approved post metadata (caption, asset path, status)
- assets/: final JPEG poster artwork
- docs/: operating notes
- .github/workflows/: validation workflow

## Current limitation
GitHub Actions can validate queued content, but no verified background Instagram credential or ChatGPT-to-repository content handoff is configured. Windsor.ai publishing is available when explicitly invoked from ChatGPT; it is not a background GitHub Actions service.

## Intro post
Metadata is in queue/intro-post.json. The original poster still needs to be committed as assets/pattern_desk_intro.jpg and exposed at a public HTTPS URL before the Instagram action can publish it.
