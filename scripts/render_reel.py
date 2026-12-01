#!/usr/bin/env python3
"""Render a 49-second BEYOND MERIT vertical reel from approved scene assets.

This renderer intentionally does not generate or fabricate source visuals.
Provide 15 distinct scene images, an approved logo, and the approved final
reveal artwork. It creates subtle image motion with FFmpeg and preserves the
fixed four-band 1080x1920 layout.
"""
from __future__ import annotations
import argparse, json, os, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HEADER_H, PHOTO_H, TAKEAWAY_H, STAGE_H = 154, 806, 154, 806
assert HEADER_H + PHOTO_H + TAKEAWAY_H + STAGE_H == H

def run(cmd):
    subprocess.run(cmd, check=True)

def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for p in candidates:
        if Path(p).exists(): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def fit_cover(src: Path, dst: Path, size):
    im=Image.open(src).convert("RGB")
    tw,th=size; scale=max(tw/im.width,th/im.height)
    nw,nh=round(im.width*scale),round(im.height*scale)
    im=im.resize((nw,nh),Image.Resampling.LANCZOS)
    x=(nw-tw)//2; y=(nh-th)//2
    im.crop((x,y,x+tw,y+th)).save(dst,quality=94)

def text_center(draw, text, y, fnt, fill, max_width=980):
    # Wrap at word boundaries to keep all copy inside the safe width.
    words=str(text).split(); lines=[]; line=""
    for word in words:
        trial=(line+" "+word).strip()
        if draw.textbbox((0,0),trial,font=fnt)[2] <= max_width: line=trial
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    line_h=fnt.size+8
    total=len(lines)*line_h
    yy=y-total//2
    for ln in lines:
        box=draw.textbbox((0,0),ln,font=fnt,stroke_width=0)
        draw.text(((W-(box[2]-box[0]))/2,yy),ln,font=fnt,fill=fill)
        yy+=line_h

def make_overlay(scene, logo_path, idx, out):
    # Transparent overlay holds only brand header + takeaway strip.
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    navy=(8,18,39,255); gold=(220,181,92,255); white=(248,248,246,255)
    d.rectangle((0,0,W,HEADER_H),fill=navy)
    d.rectangle((0,HEADER_H-4,W,HEADER_H),fill=gold)
    d.rectangle((0,HEADER_H+PHOTO_H,W,HEADER_H+PHOTO_H+TAKEAWAY_H),fill=navy)
    d.rectangle((0,HEADER_H+PHOTO_H,W,HEADER_H+PHOTO_H+3),fill=gold)
    heading=scene.get("heading","BEYOND MERIT")
    text_center(d,heading.upper(),HEADER_H//2,font(42,True),white)
    take=scene.get("takeaway","")
    # Reserve right side for exact approved logo.
    text=str(take)
    f=font(30,True)
    words=text.split(); lines=[]; line=""
    maxw=760
    for word in words:
        t=(line+" "+word).strip()
        if d.textbbox((0,0),t,font=f)[2] <= maxw: line=t
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    y=HEADER_H+PHOTO_H+TAKEAWAY_H//2-(len(lines)*38)//2
    for ln in lines:
        d.text((36,y),ln,font=f,fill=white); y+=38
    logo=Image.open(logo_path).convert("RGBA")
    logo.thumbnail((132,132),Image.Resampling.LANCZOS)
    # Keep logo proportions and place within takeaway band.
    im.alpha_composite(logo,(W-logo.width-18,HEADER_H+PHOTO_H+(TAKEAWAY_H-logo.height)//2))
    im.save(out)

def animated_panel(src, out, seconds, seed):
    # Subtle slow zoom and lateral drift; panel dimensions remain fixed.
    frames=seconds*FPS
    zoom="min(zoom+0.00045,1.035)"
    x=f"(iw-iw/zoom)*({0.35 if seed%2 else 0.65})"
    y="(ih-ih/zoom)*0.5"
    vf=f"scale=1200:900:force_original_aspect_ratio=increase,crop=1200:900,zoompan=z='{zoom}':x='{x}':y='{y}':d={frames}:s=1080x806:fps={FPS},setsar=1"
    run(["ffmpeg","-y","-loop","1","-i",str(src),"-vf",vf,"-t",str(seconds),"-r",str(FPS),"-pix_fmt","yuv420p","-an",str(out)])

def render(manifest_path: Path, output: Path):
    data=json.loads(manifest_path.read_text())
    root=manifest_path.parent
    logo=(root/data["logo"]).resolve()
    final=(root/data["final_reveal"]).resolve()
    scenes=data.get("scenes",[])
    if len(scenes)!=15: raise SystemExit(f"Expected exactly 15 scenes; found {len(scenes)}")
    if not logo.is_file() or not final.is_file(): raise SystemExit("Missing approved logo or final_reveal artwork")
    seen=set()
    for i,s in enumerate(scenes,1):
        p=(root/s["image"]).resolve()
        if not p.is_file(): raise SystemExit(f"Scene {i}: missing image {p}")
        if str(p) in seen: raise SystemExit(f"Scene {i}: repeated image; each scene must be distinct")
        seen.add(str(p))
        if not s.get("heading") or not s.get("takeaway"): raise SystemExit(f"Scene {i}: heading and takeaway are required")
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); clips=[]
        for i,s in enumerate(scenes,1):
            photo=td/f"photo{i:02}.jpg"; stage=td/f"stage{i:02}.jpg"
            fit_cover((root/s["image"]).resolve(),photo,(W,PHOTO_H))
            # Use a distinct optional animation visual; absent one, use the same
            # scene source with a different crop/motion rather than fake footage.
            stage_src=(root/s.get("animation_image",s["image"])).resolve()
            fit_cover(stage_src,stage,(W,STAGE_H))
            overlay=td/f"overlay{i:02}.png"; make_overlay(s,logo,i,overlay)
            pvid=td/f"p{i:02}.mp4"; svid=td/f"s{i:02}.mp4"
            animated_panel(photo,pvid,3,i); animated_panel(stage,svid,3,i+1)
            clip=td/f"scene{i:02}.mp4"
            # Place two animated panels between transparent brand strips.
            fc=("[3:v]format=rgba[base];"
                "[1:v]scale=1080:806,format=rgba[photo];"
                "[2:v]scale=1080:806,format=rgba[stage];"
                "[base][photo]overlay=0:154[tmp];"
                "[tmp][stage]overlay=0:1114[tmp2];"
                "[tmp2][0:v]overlay=0:0,format=yuv420p[out]")
            run(["ffmpeg","-y","-loop","1","-framerate",str(FPS),"-i",str(overlay),"-i",str(pvid),"-i",str(svid),
                 "-f","lavfi","-i",f"color=c=black:s=1080x1920:r={FPS}:d=3",
                 "-filter_complex",fc,"-map","[out]","-t","3","-r",str(FPS),
                 "-c:v","libx264","-preset","veryfast","-crf","19",str(clip)])
            clips.append(clip)
        # Final reveal must be supplied as the approved artwork, not redesigned.
        reveal=td/"reveal.png"
        im=Image.open(final).convert("RGB").resize((W,H),Image.Resampling.LANCZOS)
        im.save(reveal)
        reveal_mp4=td/"reveal.mp4"
        run(["ffmpeg","-y","-loop","1","-i",str(reveal),"-vf",
             f"scale=1080:1920,zoompan=z='min(zoom+0.0002,1.02)':d=120:s=1080x1920:fps={FPS},setsar=1",
             "-t","4","-r",str(FPS),"-pix_fmt","yuv420p","-an",str(reveal_mp4)])
        clips.append(reveal_mp4)
        concat=td/"concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips))
        output.parent.mkdir(parents=True,exist_ok=True)
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-c","copy","-movflags","+faststart",str(output)])
    # Verify duration, dimensions and codec before declaring success.
    probe=subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","stream=width,height,codec_name:format=duration","-of","json",str(output)],text=True)
    info=json.loads(probe); stream=info["streams"][0]; duration=float(info["format"]["duration"])
    if (stream["width"],stream["height"])!=(1080,1920): raise SystemExit("Output resolution check failed")
    if abs(duration-49)>0.35: raise SystemExit(f"Output duration check failed: {duration:.2f}s")
    print(json.dumps({"output":str(output),"duration_seconds":duration,"resolution":"1080x1920","codec":stream["codec_name"],"scenes":15,"status":"verified"},indent=2))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--manifest",required=True)
    ap.add_argument("--output",default="dist/beyond-merit-reel.mp4")
    args=ap.parse_args()
    render(Path(args.manifest),Path(args.output))
