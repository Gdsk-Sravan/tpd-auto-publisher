#!/usr/bin/env python3
"""Publish READY_TO_PUBLISH Instagram image queue items via Meta Graph API.

A queue item may reference either:
  - asset_path: a committed JPEG in this repository (served from raw.githubusercontent.com)
  - asset_url: a publicly reachable HTTPS JPEG URL

Meta must be able to fetch the image URL without cookies, authentication, or redirects
to a private resource. Never mark a queue item PUBLISHED until Meta returns a media ID.
"""
import json
import os
import sys
import time
from pathlib import Path
from urllib.parse import quote, urlsplit, urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

QUEUE_DIR = Path("queue")
DEFAULT_REPO = "Gdsk-Sravan/tpd-auto-publisher"
OWNER, REPO = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPO).split("/", 1)
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")
API_VERSION = os.environ.get("META_API_VERSION", "v27.0")
IG_USER_ID = os.environ["META_IG_USER_ID"]
ACCESS_TOKEN = os.environ["META_ACCESS_TOKEN"]
GRAPH_BASE = os.environ.get("META_GRAPH_BASE_URL", "https://graph.instagram.com").rstrip("/")


def api(method, url, data=None):
    payload = None if data is None else urlencode(data).encode()
    req = Request(url, data=payload, method=method)
    req.add_header("Accept", "application/json")
    if payload is not None:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(req, timeout=60) as response:
            body = response.read().decode()
            result = json.loads(body)
            if not isinstance(result, dict):
                raise RuntimeError(f"Unexpected Meta API response: {body[:1000]}")
            return result
    except HTTPError as exc:
        body = exc.read().decode(errors="replace")
        raise RuntimeError(f"Meta API HTTP {exc.code}: {body[:2000]}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network error contacting Meta API: {exc}") from exc


def raw_url(asset_path):
    safe_path = quote(asset_path, safe="/")
    return (
        f"https://raw.githubusercontent.com/{OWNER}/{REPO}/"
        f"{quote(BRANCH, safe='')}/{safe_path}"
    )


def resolve_image_url(post):
    """Resolve a public HTTPS URL, preferring an explicit URL over a repo asset."""
    external_url = (post.get("asset_url") or "").strip()
    if external_url:
        parsed = urlsplit(external_url)
        if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
            raise RuntimeError("asset_url must be a public HTTPS URL without embedded credentials.")
        if parsed.fragment:
            raise RuntimeError("asset_url must not contain a URL fragment.")
        return external_url

    asset_value = post.get("asset_path")
    if not asset_value:
        raise RuntimeError("Queue item must include either asset_url or asset_path.")
    asset = Path(asset_value)
    if asset.is_absolute() or ".." in asset.parts or not asset.is_file():
        raise RuntimeError(f"Missing or unsafe image asset_path: {asset_value}")
    if asset.suffix.lower() not in (".jpg", ".jpeg"):
        raise RuntimeError("Instagram image publishing requires a JPEG asset.")
    return raw_url(asset.as_posix())


def publish(path):
    post = json.loads(path.read_text(encoding="utf-8"))
    status = post.get("status")
    if status != "READY_TO_PUBLISH":
        print(f"SKIP {path}: status={status!r}")
        return False

    caption = post.get("caption", "").strip()
    if not caption:
        raise RuntimeError("Queue item has no caption.")
    image_url = resolve_image_url(post)

    print(f"Creating Instagram media container for {path.name}")
    container = api("POST", f"{GRAPH_BASE}/{API_VERSION}/{IG_USER_ID}/media", {
        "image_url": image_url,
        "caption": caption,
        "access_token": ACCESS_TOKEN,
    })
    container_id = container.get("id")
    if not container_id:
        raise RuntimeError(f"Meta did not return a media container ID: {container}")

    print(f"Container created: {container_id}; checking processing status")
    state = None
    for attempt in range(30):
        state = api(
            "GET",
            f"{GRAPH_BASE}/{API_VERSION}/{container_id}?fields=status_code"
            f"&access_token={quote(ACCESS_TOKEN)}",
        )
        code = state.get("status_code")
        if code == "FINISHED":
            break
        if code == "ERROR":
            raise RuntimeError(f"Instagram media processing failed: {state}")
        if code not in (None, "IN_PROGRESS"):
            raise RuntimeError(f"Unexpected Instagram container status: {state}")
        print(f"Container processing ({attempt + 1}/30): {code or 'PENDING'}")
        time.sleep(10)
    else:
        raise RuntimeError(f"Instagram media container timed out: {state}")

    result = api("POST", f"{GRAPH_BASE}/{API_VERSION}/{IG_USER_ID}/media_publish", {
        "creation_id": container_id,
        "access_token": ACCESS_TOKEN,
    })
    media_id = result.get("id")
    if not media_id:
        raise RuntimeError(f"Meta did not return a published media ID: {result}")

    post["status"] = "PUBLISHED"
    post["instagram_media_id"] = media_id
    post["published_at_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    post["publishing_method"] = "Meta Instagram Content Publishing API"
    post["published_image_url"] = image_url
    path.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PUBLISHED {path.name}: media_id={media_id}")
    return True


def main():
    paths = [Path(p) for p in sys.argv[1:]] if len(sys.argv) > 1 else sorted(QUEUE_DIR.glob("*.json"))
    done = 0
    for path in paths:
        if not path.exists():
            raise RuntimeError(f"Queue file does not exist: {path}")
        if publish(path):
            done += 1
    if done == 0:
        print("No READY_TO_PUBLISH queue items found.")


if __name__ == "__main__":
    main()
