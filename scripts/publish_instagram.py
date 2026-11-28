#!/usr/bin/env python3
"""Publish one READY_TO_PUBLISH Instagram image queue item via Meta Graph API."""
import json, os, sys, time
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

QUEUE_DIR = Path("queue")
OWNER = os.environ.get("GITHUB_REPOSITORY", "Gdsk-Sravan/tpd-auto-publisher").split("/")[0]
REPO = os.environ.get("GITHUB_REPOSITORY", "Gdsk-Sravan/tpd-auto-publisher").split("/")[1]
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")
API_VERSION = os.environ.get("META_API_VERSION", "v27.0")
IG_USER_ID = os.environ["META_IG_USER_ID"]
ACCESS_TOKEN = os.environ["META_ACCESS_TOKEN"]
GRAPH_BASE = os.environ.get("META_GRAPH_BASE_URL", "https://graph.instagram.com").rstrip("/")

def api(method, url, data=None):
    payload = None if data is None else __import__("urllib.parse", fromlist=["urlencode"]).urlencode(data).encode()
    req = Request(url, data=payload, method=method)
    req.add_header("Accept", "application/json")
    if payload is not None:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError(f"Meta API HTTP {e.code}: {body[:2000]}") from e
    except URLError as e:
        raise RuntimeError(f"Network error contacting Meta API: {e}") from e

def raw_url(asset_path):
    safe_path = quote(asset_path, safe="/")
    return f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{quote(BRANCH, safe='')}/{safe_path}"

def publish(path):
    post = json.loads(path.read_text(encoding="utf-8"))
    status = post.get("status")
    if status != "READY_TO_PUBLISH":
        print(f"SKIP {path}: status={status!r}")
        return False
    asset = Path(post["asset_path"])
    if not asset.is_file():
        raise RuntimeError(f"Missing image asset: {asset}")
    if asset.suffix.lower() not in (".jpg", ".jpeg"):
        raise RuntimeError("Instagram image publishing requires a JPEG asset.")
    caption = post.get("caption", "").strip()
    if not caption:
        raise RuntimeError("Queue item has no caption.")
    image_url = raw_url(post["asset_path"])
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
    for _ in range(30):
        state = api("GET", f"{GRAPH_BASE}/{API_VERSION}/{container_id}?fields=status_code&access_token={quote(ACCESS_TOKEN)}")
        code = state.get("status_code")
        if code == "FINISHED":
            break
        if code == "ERROR":
            raise RuntimeError(f"Instagram media processing failed: {state}")
        time.sleep(10)
    else:
        raise RuntimeError(f"Instagram media container did not finish processing in time: {state}")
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
    path.write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PUBLISHED {path.name}: media_id={media_id}")
    return True

def main():
    paths = [Path(p) for p in sys.argv[1:]] if len(sys.argv) > 1 else sorted(QUEUE_DIR.glob("*.json"))
    done = 0
    for path in paths:
        if path.exists() and publish(path):
            done += 1
    if done == 0:
        print("No READY_TO_PUBLISH queue items found.")
if __name__ == "__main__":
    main()
