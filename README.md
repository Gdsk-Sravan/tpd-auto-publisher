# BEYOND MERIT — publishing workspace

Publishing workspace for **BEYOND MERIT** — *LOOK DEEPER. CHOOSE SMARTER.*

This repository stores approved Instagram artwork, captions and publishing queue metadata. Do not add credentials, private files, or unapproved creative assets.

## Instagram publishing

- GitHub Actions validates queue metadata and can publish image posts marked exactly `READY_TO_PUBLISH`.
- The publisher records `PUBLISHED` only after Meta returns an Instagram media ID.
- Each queue item must use exactly one image source:
  - `asset_path`: a committed JPEG in this repository, publicly served from `raw.githubusercontent.com`; or
  - `asset_url`: a publicly reachable HTTPS JPEG URL that Meta can fetch without authentication.
- The caption and image source are taken from the same queue item.
- Publishing is sequential and waits for Meta's media container to reach `FINISHED` before publishing.

## Repository layout

- `queue/`: post metadata and publishing status
- `assets/`: committed JPEG poster assets
- `scripts/publish_instagram.py`: Meta API image publisher
- `.github/workflows/`: validation, conversion and publishing workflows
- `docs/`: publishing setup and status documentation

## Required setup

1. Configure a Meta developer app and the Instagram professional account with the required content-publishing permission.
2. Add `META_IG_USER_ID` and `META_ACCESS_TOKEN` as GitHub Actions repository secrets. Never put credentials in source files, queue JSON, or chat.
3. Add an approved queue JSON with a unique `id`, `status: "READY_TO_PUBLISH"`, a non-empty `caption`, and exactly one of `asset_path` or `asset_url`.
4. For `asset_url`, ensure the image is publicly fetchable by Meta and is a JPEG. For `asset_path`, commit the JPEG under the repository.
5. Run a controlled test and verify the returned Instagram media ID and the published post in the target account.

## Important hand-off limitation

The GitHub publisher can publish an image only after its bytes have been committed under `assets/` or the queue contains a working public HTTPS image URL. A poster generated in a separate ChatGPT scheduled run is not automatically transferred into this repository by this workflow. That file hand-off must be configured and tested separately; do not mark a post as published when the transfer or Meta publication fails.


## Free Reel rendering

A separate manual GitHub Actions workflow, **Render BEYOND MERIT Reel**, is available under Actions. It uses FFmpeg and Pillow only; no paid video API is required. See [docs/reel-renderer.md](docs/reel-renderer.md) for the manifest format and required assets. The workflow produces a 1080×1920, 49-second MP4 artifact after checking the output. It does not publish to Instagram.

The renderer requires 15 distinct verified scene images, the exact approved BEYOND MERIT logo, and the approved final-reveal artwork. It will fail rather than invent missing visuals. Its current motion is cinematic pan/zoom, not generated 3D animation.
