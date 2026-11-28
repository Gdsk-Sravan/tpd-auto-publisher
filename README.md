# THE PATTERN DESK — publishing workspace

This repository stores approved Instagram artwork, captions and publishing queue metadata for @thepatterndeskofficial.

## Current publishing setup
- The intro image post was successfully published manually through Windsor.ai (Instagram media ID: 17931658962426542).
- A Meta Instagram Content Publishing API workflow has now been added for future queued JPEG image posts.
- GitHub Actions validates queue files and can publish queue items marked exactly `READY_TO_PUBLISH`.
- The publisher records `PUBLISHED` only after Meta returns an Instagram media ID.

## Repository layout
- `queue/`: post metadata and publishing status
- `assets/`: public JPEG poster assets
- `scripts/publish_instagram.py`: Meta API image publisher
- `.github/workflows/`: validation, conversion and publishing workflows
- `docs/meta-instagram-publishing-setup.md`: required Meta credentials and setup
- `docs/publishing-status.md`: status definitions

## Remaining setup before automatic publishing works
1. Create/configure a Meta developer app for the Instagram professional account and grant the appropriate content-publishing permission.
2. Add the Instagram account ID and access token as GitHub Actions repository secrets. Never put credentials in source files or chat.
3. Run a controlled test with a new queue item marked `READY_TO_PUBLISH`.
4. Prove the ChatGPT scheduled content workflow can create/commit queue JSON in this repository. A GitHub Actions publisher does not automatically receive content created in a separate ChatGPT scheduled run unless that handoff is configured and tested.

## Queue contract
A queue JSON must include a unique `id`, `status: "READY_TO_PUBLISH"`, `asset_path` pointing to a committed public JPEG under `assets/`, and a non-empty `caption`. The publishing workflow starts when queue metadata changes on `main`.
