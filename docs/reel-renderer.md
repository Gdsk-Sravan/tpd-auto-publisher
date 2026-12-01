# Free BEYOND MERIT Reel renderer

This repository now includes a free FFmpeg-based renderer. It does not call paid
AI video APIs, generate facts, publish to Instagram, or invent source visuals.

## Inputs required for each Reel

Create a folder (for example, \`reel/\`) containing:

- \`manifest.json\`
- the exact approved BEYOND MERIT logo image
- the exact approved final-reveal artwork
- 15 distinct, verified scene images (one per scene)
- optional \`animation_image\` for a separate visual in the lower motion panel

Manifest shape:

\`\`\`json
{
  "logo": "assets/beyond_merit_logo.png",
  "final_reveal": "reel/final-reveal-approved.png",
  "scenes": [
    {
      "heading": "SCENE HEADING",
      "takeaway": "One concise evidence-backed takeaway",
      "image": "reel/assets/scene-01.jpg",
      "animation_image": "reel/assets/scene-01-motion.jpg"
    }
  ]
}
\`\`\`

The \`scenes\` array must contain exactly 15 objects. Every image path is relative
to the manifest. All 15 primary scene images must be distinct. The exact logo and
approved final-reveal artwork are required. The final reveal is not redesigned.

## Render

Run locally with Python, Pillow and FFmpeg installed:

\`\`\`bash
python scripts/render_reel.py --manifest reel/manifest.json --output dist/beyond-merit-reel.mp4
\`\`\`

Or use GitHub Actions → **Render BEYOND MERIT Reel** → Run workflow. Download
the \`beyond-merit-reel\` artifact from the completed run.

The renderer builds 15 three-second scenes plus a four-second final reveal,
then checks MP4 dimensions and duration. It does not add narration or music;
the creator records narration separately. It never publishes automatically.

## Honest limitations

The motion is FFmpeg-based cinematic pan/zoom, not generated 3D footage.
To keep the brand's exact design, provide the approved final-reveal artwork.
Do not substitute generic stock images for missing product-specific evidence.
