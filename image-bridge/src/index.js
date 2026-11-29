export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "GET" && url.pathname === "/health") {
      return json({ ok: true, service: "beyond-merit-image-bridge" });
    }
    if (request.method !== "POST" || url.pathname !== "/upload") {
      return json({ error: "Not found" }, 404);
    }

    const auth = request.headers.get("Authorization") || "";
    if (!env.IMAGE_UPLOAD_SECRET || auth !== `Bearer ${env.IMAGE_UPLOAD_SECRET}`) {
      return json({ error: "Unauthorized" }, 401);
    }

    // Instagram feed image posts require JPEG. Reject other formats instead
    // of committing assets that the publisher cannot use.
    const type = (request.headers.get("Content-Type") || "").split(";")[0].trim().toLowerCase();
    if (type !== "image/jpeg") {
      return json({ error: "Only image/jpeg is accepted for Instagram feed publishing" }, 415);
    }

    const declared = Number(request.headers.get("Content-Length") || 0);
    if (declared > 5 * 1024 * 1024) {
      return json({ error: "Image exceeds 5 MB limit" }, 413);
    }

    const bytes = await request.arrayBuffer();
    if (!bytes.byteLength || bytes.byteLength > 5 * 1024 * 1024) {
      return json({ error: "Empty image or image exceeds 5 MB limit" }, 413);
    }

    // Verify JPEG SOI/EOI markers before storing the upload.
    const data = new Uint8Array(bytes);
    if (data.length < 4 || data[0] !== 0xff || data[1] !== 0xd8 ||
        data[data.length - 2] !== 0xff || data[data.length - 1] !== 0xd9) {
      return json({ error: "The uploaded bytes are not a valid JPEG file" }, 415);
    }

    const now = new Date();
    const datePath = now.toISOString().slice(0, 10).replaceAll("-", "/");
    const name = `beyond-merit-${crypto.randomUUID()}.jpg`;
    const path = `assets/${datePath}/${name}`;
    const content = toBase64(bytes);
    const api = `https://api.github.com/repos/${env.GITHUB_OWNER}/${env.GITHUB_REPO}/contents/${path}`;
    const gh = await fetch(api, {
      method: "PUT",
      headers: {
        "Authorization": `Bearer ${env.GITHUB_TOKEN}`,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
        "User-Agent": "beyond-merit-image-bridge"
      },
      body: JSON.stringify({
        message: `Publish BEYOND MERIT artwork: ${name}`,
        content,
        branch: env.GITHUB_BRANCH || "main"
      })
    });

    const result = await gh.json();
    if (!gh.ok) {
      return json({
        error: "GitHub upload failed",
        status: gh.status,
        detail: result.message || "Unknown GitHub error"
      }, 502);
    }

    const rawUrl = `https://raw.githubusercontent.com/${env.GITHUB_OWNER}/${env.GITHUB_REPO}/${env.GITHUB_BRANCH || "main"}/${path}`;
    return json({
      ok: true,
      path,
      size_bytes: bytes.byteLength,
      commit_sha: result.commit?.sha || null,
      content_sha: result.content?.sha || null,
      raw_url: rawUrl,
      html_url: result.content?.html_url || null
    }, 201);
  }
};

function toBase64(buffer) {
  const bytes = new Uint8Array(buffer);
  let binary = "";
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunk));
  }
  return btoa(binary);
}

function json(value, status = 200) {
  return new Response(JSON.stringify(value), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store"
    }
  });
}
