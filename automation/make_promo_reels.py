#!/usr/bin/env python3
"""
Loop & Frame — Automated 9:16 Vertical Promo Reel Generator (TikTok / Reels / Shorts)

Usage:
  1) Demo mode (renders a ready-to-post 9:16 promo video immediately using generated assets):
       python3 make_promo_reels.py --demo

  2) Kit mode (drops your real kit MP4/PNG files into automation/input_kits/<kit_name>/):
       python3 make_promo_reels.py --kits-dir ./input_kits
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
ASSETS_DIR = PROJECT_ROOT / "marketing" / "assets"
OUTPUT_DIR = BASE_DIR / "output_reels"
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def run_ffmpeg(cmd: list[str]) -> None:
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{result.stderr[-1200:]}")


def make_image_clip(img_path: Path, out_mp4: Path, duration: float, top_text: str, bottom_text: str) -> None:
    """Create a 1080x1920 animated Ken Burns vertical clip from a still image with clean promo bars."""
    frames = int(duration * 30)
    safe_top = top_text.replace(":", "\\:").replace("'", "")
    safe_bottom = bottom_text.replace(":", "\\:").replace("'", "")

    # Fit image nicely on a deep navy 1080x1920 canvas with subtle slow zoom + clean top/bottom labels
    vf = (
        f"scale=1080:1920:force_original_aspect_ratio=increase,"
        f"crop=1080:1920,"
        f"zoompan=z='min(zoom+0.0008,1.08)':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,"
        f"drawbox=x=0:y=0:w=1080:h=210:color=0x0F172A@0.82:t=fill,"
        f"drawbox=x=0:y=1670:w=1080:h=250:color=0x0F172A@0.86:t=fill,"
        f"drawtext=fontfile={FONT_PATH}:text='{safe_top}':fontcolor=white:fontsize=54:x=(w-text_w)/2:y=82,"
        f"drawtext=fontfile={FONT_PATH}:text='{safe_bottom}':fontcolor=0xF59E0B:fontsize=44:x=(w-text_w)/2:y=1765"
    )
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", str(img_path),
        "-t", str(duration),
        "-vf", vf,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    run_ffmpeg(cmd)


def make_video_clip(video_path: Path, out_mp4: Path, duration: float, top_text: str, bottom_text: str) -> None:
    """Wrap an existing animated screen MP4/WebM into a branded 1080x1920 promo clip."""
    safe_top = top_text.replace(":", "\\:").replace("'", "")
    safe_bottom = bottom_text.replace(":", "\\:").replace("'", "")
    vf = (
        f"scale=1080:1920:force_original_aspect_ratio=increase,"
        f"crop=1080:1920,"
        f"drawbox=x=0:y=0:w=1080:h=200:color=0x0F172A@0.78:t=fill,"
        f"drawbox=x=0:y=1690:w=1080:h=230:color=0x0F172A@0.84:t=fill,"
        f"drawtext=fontfile={FONT_PATH}:text='{safe_top}':fontcolor=white:fontsize=52:x=(w-text_w)/2:y=76,"
        f"drawtext=fontfile={FONT_PATH}:text='{safe_bottom}':fontcolor=0xF59E0B:fontsize=42:x=(w-text_w)/2:y=1775"
    )
    cmd = [
        "ffmpeg", "-y",
        "-stream_loop", "-1",
        "-i", str(video_path),
        "-t", str(duration),
        "-vf", vf,
        "-an",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    run_ffmpeg(cmd)


def concat_clips(clips: list[Path], out_mp4: Path) -> None:
    list_file = out_mp4.with_suffix(".txt")
    list_file.write_text("\n".join(f"file '{c.resolve()}'" for c in clips), encoding="utf-8")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", str(list_file),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    try:
        run_ffmpeg(cmd)
    finally:
        list_file.unlink(missing_ok=True)


def render_demo_reel() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_dir = OUTPUT_DIR / "_tmp_demo"
    tmp_dir.mkdir(exist_ok=True)

    segments = [
        (ASSETS_DIR / "mascot-vertical.jpg", 3.2, "UPGRADE YOUR VERTICAL LIVE", "TikTok LIVE Studio + OBS • 9:16"),
        (ASSETS_DIR / "before-after.jpg", 3.2, "2-MINUTE STREAM GLOW-UP", "Animated Screens + 3 Sound Alerts"),
        (ASSETS_DIR / "free-kit-pin.jpg", 3.6, "TRY THE FREE KIT TODAY", "English & Hebrew • payhip.com/LoopFrame"),
    ]

    clips = []
    for idx, (img, dur, top, bot) in enumerate(segments, start=1):
        clip = tmp_dir / f"seg_{idx}.mp4"
        make_image_clip(img, clip, dur, top, bot)
        clips.append(clip)

    final_mp4 = OUTPUT_DIR / "loop_frame_promo_reel_9x16.mp4"
    concat_clips(clips, final_mp4)
    shutil.rmtree(tmp_dir, ignore_errors=True)
    return final_mp4


def render_user_kits(kits_dir: Path) -> list[Path]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rendered: list[Path] = []
    if not kits_dir.exists():
        return rendered

    for kit_folder in sorted(p for p in kits_dir.iterdir() if p.is_dir()):
        kit_title = kit_folder.name.replace("-", " ").replace("_", " ").upper()
        media_files = sorted(
            f for f in kit_folder.iterdir()
            if f.suffix.lower() in {".mp4", ".webm", ".mov", ".png", ".jpg", ".jpeg"}
        )
        if not media_files:
            continue

        tmp_dir = OUTPUT_DIR / f"_tmp_{kit_folder.name}"
        tmp_dir.mkdir(exist_ok=True)
        clips: list[Path] = []

        for idx, mf in enumerate(media_files[:3], start=1):
            clip = tmp_dir / f"seg_{idx}.mp4"
            if mf.suffix.lower() in {".mp4", ".webm", ".mov"}:
                make_video_clip(mf, clip, 3.5, f"{kit_title} — LIVE KIT", "1080x1920 • English & Hebrew")
            else:
                make_image_clip(mf, clip, 3.0, f"{kit_title} — LIVE KIT", "1080x1920 • English & Hebrew")
            clips.append(clip)

        # Append Free Kit CTA end-card
        cta_clip = tmp_dir / "seg_cta.mp4"
        make_image_clip(
            ASSETS_DIR / "free-kit-pin.jpg",
            cta_clip,
            3.0,
            "GET THE FREE STARTER KIT",
            "payhip.com/LoopFrame",
        )
        clips.append(cta_clip)

        out_path = OUTPUT_DIR / f"{kit_folder.name}_reel_9x16.mp4"
        concat_clips(clips, out_path)
        shutil.rmtree(tmp_dir, ignore_errors=True)
        rendered.append(out_path)

    return rendered


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 9:16 promo reels for Loop & Frame.")
    parser.add_argument("--demo", action="store_true", help="Render demo 9:16 reel from generated visuals.")
    parser.add_argument("--kits-dir", type=Path, default=BASE_DIR / "input_kits", help="Folder of kit subfolders.")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("Error: ffmpeg is not installed.", file=sys.stderr)
        return 1

    if args.demo:
        out = render_demo_reel()
        print(f"Rendered demo reel: {out}")
        return 0

    rendered = render_user_kits(args.kits_dir)
    if not rendered:
        print(f"No kit folders with media found in {args.kits_dir}. Run with --demo to test immediately.")
        return 0

    for item in rendered:
        print(f"Rendered kit reel: {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
