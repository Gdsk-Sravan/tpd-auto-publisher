# Instagram publishing setup — Instagram Login (no Facebook Page required)

Use Meta's **Instagram API with Instagram Login**. This is the correct route for THE PATTERN DESK because the Instagram account is not linked to a Facebook Page.

Official Meta reference: https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/

## 1. Account eligibility
- `@thepatterndeskofficial` must be an Instagram Professional account (Business or Creator), not Personal.
- A linked Facebook Page is **not required** for Instagram Login.
- Sign in with Instagram directly during the Meta authorization flow.

## 2. Create and configure a Meta app
1. Open https://developers.facebook.com/apps/ and sign in with the Meta account that controls the Instagram professional account.
2. Create a Meta app and add the Instagram product/API setup using **Instagram Login** (not Facebook Login).
3. Configure Instagram Business Login / OAuth redirect settings as requested by Meta.
4. Request these permissions for publishing:
   - `instagram_business_basic`
   - `instagram_business_content_publishing`
5. Add the Instagram account as an app tester if the app is in Development mode, then accept the tester invitation from that Instagram account.
6. Complete any App Review / Advanced Access requirements Meta presents before using the app beyond permitted development/test accounts.

## 3. Obtain the Instagram credentials
Complete the Instagram Login authorization for `@thepatterndeskofficial`. Obtain:
- Instagram Professional Account ID (IG user ID)
- Instagram User Access Token with `instagram_business_basic` and `instagram_business_content_publishing`

Use the Instagram Login credentials and token only. Do not use a Facebook Page token or mix Facebook Login permissions with this flow. Never paste tokens into ChatGPT.

## 4. Add GitHub Actions secrets
Open https://github.com/Gdsk-Sravan/tpd-auto-publisher/settings/secrets/actions and create:

- `META_IG_USER_ID`: Instagram Professional Account ID
- `META_ACCESS_TOKEN`: Instagram User Access Token

The workflow uses `https://graph.instagram.com` and Meta Graph API version `v27.0`. Keep `META_GRAPH_BASE_URL` set to `https://graph.instagram.com`.

## 5. Queue format and controlled test
Create `queue/<unique-id>.json` with:
- `id`: unique identifier
- `status`: exactly `READY_TO_PUBLISH`
- `asset_path`: committed JPEG path under `assets/`
- `caption`: final caption

The JPEG must be publicly fetchable over HTTPS, under 8 MB, and within Instagram's supported aspect ratio. Commit the queue JSON to `main`; GitHub Actions will attempt publication. The script creates a media container, waits for `FINISHED`, calls `media_publish`, and only then records `PUBLISHED` plus the returned media ID.

## 6. Safety and remaining integration
- Never store tokens in source code, queue files, issues or chat.
- The publisher handles single JPEG image feed posts only. Reel/video support is a separate implementation and must be tested independently.
- A working GitHub publisher does not itself make ChatGPT scheduled runs create queue entries. The ChatGPT-to-GitHub handoff remains a separate step to build and prove.
- If the Meta app is in Development mode, only app-role/tester accounts with accepted invitations can use it. Follow the access level and review requirements shown in Meta's dashboard.
