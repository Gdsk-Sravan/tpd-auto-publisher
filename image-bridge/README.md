# BEYOND MERIT image bridge

This Cloudflare Worker accepts a single image over HTTPS and commits it to this repository. It is intended to bridge generated artwork into the existing Instagram publisher without a manual upload.

## Endpoint

- `GET /health` — health check.
- `POST /upload` — authenticated binary upload. Send the image bytes as the request body, set `Content-Type` to `image/jpeg`, `image/png`, or `image/webp`, and send `Authorization: Bearer <IMAGE_UPLOAD_SECRET>`.
- Maximum upload size: 5 MB.
- Success returns the repository path, byte count, commit SHA, and raw GitHub URL.

## One-time deployment configuration

Add these four repository Actions secrets in GitHub Settings → Secrets and variables → Actions:

1. `CLOUDFLARE_API_TOKEN` — Cloudflare API token with permission to edit/deploy Workers.
2. `CLOUDFLARE_ACCOUNT_ID` — Cloudflare account ID.
3. `GH_UPLOAD_TOKEN` — fine-grained GitHub token scoped only to this repository, with Contents: Read and write.
4. `IMAGE_UPLOAD_SECRET` — a long random bearer secret used to authenticate image uploads.

Then run the **Deploy BEYOND MERIT image bridge** workflow (or push a change under `image-bridge/`). Deployment creates the Worker named `beyond-merit-image-bridge`. Its default URL is:

`https://beyond-merit-image-bridge.<your-workers-subdomain>.workers.dev`

The exact workers.dev hostname is assigned by Cloudflare and must be confirmed after deployment.

## Security

- Never commit any token or secret.
- Keep the GitHub token restricted to this repository.
- Rotate `IMAGE_UPLOAD_SECRET` if it is exposed.
- The endpoint only accepts image content types and rejects files over 5 MB.
- The endpoint does not expose a public file listing or accept caller-selected repository paths.

## Verification

After deployment, call `GET /health`, then upload a test JPEG with the bearer secret. Verify that the response contains `ok: true`, a commit SHA, and a raw URL. Fetch that raw URL and compare the retrieved bytes or SHA-256 with the original file. Only then connect the returned URL to the Supermetrics publishing flow.
