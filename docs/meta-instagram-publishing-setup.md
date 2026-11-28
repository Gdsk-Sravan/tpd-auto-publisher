# Instagram publishing setup

This repository can publish queued JPEG image posts through Meta's Instagram Content Publishing API.

## Required repository secrets

Add these under **GitHub → tpd-auto-publisher → Settings → Secrets and variables → Actions → New repository secret**:

- `META_IG_USER_ID`: the Instagram professional account ID from the Meta app's authorized account.
- `META_ACCESS_TOKEN`: a valid Meta access token with the correct Instagram content-publishing permission for the login flow used.
  
Never put tokens in queue JSON, source code, issues, or chat messages.

## Queue format

Create `queue/<unique-id>.json` with:
- `id`: unique post identifier
- `status`: exactly `READY_TO_PUBLISH`
- `asset_path`: path to a public JPEG committed in `assets/`
- `caption`: final Instagram caption
- `alt_text`: optional descriptive text (currently not passed by this initial publisher implementation)

When a queue JSON is committed with `[queue]` in its commit message, the workflow attempts publication. It waits for Meta's media container to reach FINISHED, publishes it, then records `PUBLISHED`, the returned media ID and UTC timestamp in the JSON.

## Meta login route

The initial workflow is configured for the Facebook Login for Business route (`graph.facebook.com`) and therefore expects the matching Instagram professional account ID and a Page access token with publishing permission. Do not mix tokens or IDs from Instagram Login with this route. If the Meta app is configured for Instagram Login instead, update the host and permissions deliberately before use.

The account must be an Instagram professional account. Meta must be able to fetch the JPEG from the public raw GitHub URL. Meta's API version is set to `v27.0` and should be checked against the current Meta changelog when maintaining this workflow.

## Important safeguards and limitations

- Only queue items explicitly marked `READY_TO_PUBLISH` are eligible.
- A confirmed Meta media ID is required before status is changed to `PUBLISHED`.
- This initial implementation handles single JPEG image feed posts only, not Reels or carousels.
- A GitHub Actions run is triggered by a queue commit; it does not itself cause ChatGPT's scheduled task to create that queue commit. The ChatGPT-to-GitHub handoff is a separate integration step and must be proven before claiming fully autonomous scheduled publishing.
- If a publish request times out after Meta accepted it, check the Instagram account before retrying to avoid a duplicate.
