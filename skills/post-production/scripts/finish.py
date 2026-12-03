#!/usr/bin/env python3
"""finish.py — join, caption, level and reframe generated clips with FFmpeg.

Needs only Python 3.9+ and ffmpeg/ffprobe on PATH.

  finish.py join out.mp4 a.mp4 b.mp4 c.mp4 [--fade 0.4] [--size 1080x1920] [--fps 30]
  finish.py captions in.mp4 subs.srt out.mp4 [--font-size 14] [--soft]
  finish.py loudness in.mp4 out.mp4 [--lufs -14]
  finish.py reframe in.mp4 out.mp4 --aspect 9:16
  finish.py sheet in.mp4 sheet.png [--every 1]
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_FPS = 30
DEFAULT_LUFS = -14.0          # common target for social platforms
TRUE_PEAK_DB = -1.5
LOUDNESS_RANGE = 11
AUDIO_RATE = 48000
SHEET_COLUMNS = 6
SHEET_THUMB_WIDTH = 320
VIDEO_ARGS = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p"]
AUDIO_ARGS = ["-c:a", "aac", "-b:a", "192k", "-ar", str(AUDIO_RATE)]


class FinishError(Exception):
    """A problem the user can act on (missing file, bad argument, ffmpeg failure)."""


def require_tools() -> None:
    missing = [t for t in ("ffmpeg", "ffprobe") if shutil.which(t) is None]
    if missing:
        raise FinishError(f"not found on PATH: {', '.join(missing)}. Install FFmpeg first.")


def require_file(path: str) -> Path:
    p = Path(path)
    if not p.is_file():
        raise FinishError(f"file not found: {path}")
    return p


def run(args: list[str]) -> None:
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-6:])
        raise FinishError(f"ffmpeg failed:\n{tail}")


def probe(path: Path) -> dict:
    """Width, height, duration and whether the file has an audio stream."""
    proc = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise FinishError(f"could not read {path}: {proc.stderr.strip()}")
    info = json.loads(proc.stdout)
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if video is None:
        raise FinishError(f"no video stream in {path}")
    return {
        "width": int(video["width"]),
        "height": int(video["height"]),
        "duration": float(info["format"]["duration"]),
        "has_audio": any(s["codec_type"] == "audio" for s in info["streams"]),
    }


def parse_size(text: str) -> tuple[int, int]:
    try:
        w, h = (int(x) for x in text.lower().split("x"))
    except ValueError as exc:
        raise FinishError(f"size must look like 1080x1920, got {text!r}") from exc
    if w <= 0 or h <= 0 or w % 2 or h % 2:
        raise FinishError("width and height must be positive even numbers")
    return w, h


def parse_aspect(text: str) -> float:
    try:
        w, h = (float(x) for x in text.split(":"))
        if w <= 0 or h <= 0:
            raise ValueError
    except ValueError as exc:
        raise FinishError(f"aspect must look like 9:16, got {text!r}") from exc
    return w / h


def join(out: str, clips: list[str], fade: float, size: str | None, fps: int) -> None:
    """Bring every clip to one size, frame rate and audio layout, then join them."""
    if len(clips) < 2:
        raise FinishError("join needs at least two clips")
    paths = [require_file(c) for c in clips]
    infos = [probe(p) for p in paths]
    width, height = parse_size(size) if size else (infos[0]["width"], infos[0]["height"])
    if fade < 0 or any(fade * 2 >= i["duration"] for i in infos):
        raise FinishError("--fade must be 0 or shorter than half of the shortest clip")

    inputs: list[str] = []
    for p in paths:
        inputs += ["-i", str(p)]
    silence_index = len(paths)
    inputs += ["-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo"]

    parts: list[str] = []
    for i, info in enumerate(infos):
        parts.append(
            f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},format=yuv420p[v{i}]"
        )
        if info["has_audio"]:
            parts.append(f"[{i}:a]aresample={AUDIO_RATE},aformat=channel_layouts=stereo[a{i}]")
        else:  # a silent clip still needs an audio track or the join drops sound
            parts.append(f"[{silence_index}:a]atrim=duration={info['duration']:.3f},asetpts=PTS-STARTPTS[a{i}]")

    if fade == 0:
        pairs = "".join(f"[v{i}][a{i}]" for i in range(len(paths)))
        parts.append(f"{pairs}concat=n={len(paths)}:v=1:a=1[v][a]")
    else:
        v_prev, a_prev, elapsed = "v0", "a0", infos[0]["duration"]
        for i in range(1, len(paths)):
            last = i == len(paths) - 1
            v_out, a_out = ("v" if last else f"vx{i}"), ("a" if last else f"ax{i}")
            parts.append(f"[{v_prev}][v{i}]xfade=transition=fade:duration={fade}:offset={elapsed - fade:.3f}[{v_out}]")
            parts.append(f"[{a_prev}][a{i}]acrossfade=d={fade}[{a_out}]")
            v_prev, a_prev = v_out, a_out
            elapsed += infos[i]["duration"] - fade

    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(parts),
         "-map", "[v]", "-map", "[a]", *VIDEO_ARGS, *AUDIO_ARGS, "-movflags", "+faststart", out])


def has_filter(name: str) -> bool:
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
    return any(line.split()[1:2] == [name] for line in proc.stdout.splitlines())


def captions(src: str, srt: str, out: str, font_size: int, soft: bool) -> None:
    """Add an .srt file: burned into the picture, or (--soft) as a track the viewer can turn off."""
    require_file(src)
    srt_path = require_file(srt)
    if soft:
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", str(srt_path),
             "-map", "0", "-map", "1", "-c", "copy", "-c:s", "mov_text", out])
        return
    if not has_filter("subtitles"):
        raise FinishError(
            "this FFmpeg build cannot burn captions (it was built without libass). "
            "Install a full build, or pass --soft to add the captions as a switchable track."
        )
    escaped = str(srt_path).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
    style = f"FontSize={font_size},Outline=2,Shadow=0,MarginV=40"
    run(["ffmpeg", "-y", "-v", "error", "-i", src,
         "-vf", f"subtitles=filename='{escaped}':force_style='{style}'", *VIDEO_ARGS, "-c:a", "copy", out])


def loudness(src: str, out: str, lufs: float) -> None:
    """Bring speech and music to one level. Leaves the picture untouched."""
    if not probe(require_file(src))["has_audio"]:
        raise FinishError(f"{src} has no audio to level")
    run(["ffmpeg", "-y", "-v", "error", "-i", src,
         "-af", f"loudnorm=I={lufs}:TP={TRUE_PEAK_DB}:LRA={LOUDNESS_RANGE}", "-c:v", "copy", *AUDIO_ARGS, out])


def reframe(src: str, out: str, aspect: str) -> None:
    """Center-crop to a new aspect ratio (for example 16:9 to 9:16)."""
    info = probe(require_file(src))
    target = parse_aspect(aspect)
    if info["width"] / info["height"] > target:
        crop = f"crop=trunc(ih*{target:.6f}/2)*2:ih"
    else:
        crop = f"crop=iw:trunc(iw/{target:.6f}/2)*2"
    audio = ["-c:a", "copy"] if info["has_audio"] else []
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", crop, *VIDEO_ARGS, *audio, out])


def sheet(src: str, out: str, every: float) -> None:
    """One image holding a frame every N seconds, for a quick review."""
    info = probe(require_file(src))
    if every <= 0:
        raise FinishError("--every must be greater than 0")
    frames = max(1, int(info["duration"] / every))
    rows = -(-frames // SHEET_COLUMNS)
    run(["ffmpeg", "-y", "-v", "error", "-i", src,
         "-vf", f"fps=1/{every},scale={SHEET_THUMB_WIDTH}:-1,tile={SHEET_COLUMNS}x{rows}", "-frames:v", "1", out])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Join, caption, level and reframe generated clips.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("join", help="join clips into one file")
    p.add_argument("out"); p.add_argument("clips", nargs="+")
    p.add_argument("--fade", type=float, default=0.0, help="crossfade seconds (0 = hard cuts)")
    p.add_argument("--size", help="output size such as 1080x1920 (default: first clip)")
    p.add_argument("--fps", type=int, default=DEFAULT_FPS)
    p = sub.add_parser("captions", help="burn subtitles into the picture")
    p.add_argument("src"); p.add_argument("srt"); p.add_argument("out")
    p.add_argument("--font-size", type=int, default=14)
    p.add_argument("--soft", action="store_true", help="add as a switchable track, not burned in")
    p = sub.add_parser("loudness", help="level the audio")
    p.add_argument("src"); p.add_argument("out")
    p.add_argument("--lufs", type=float, default=DEFAULT_LUFS)
    p = sub.add_parser("reframe", help="center-crop to a new aspect ratio")
    p.add_argument("src"); p.add_argument("out"); p.add_argument("--aspect", required=True)
    p = sub.add_parser("sheet", help="make a contact sheet")
    p.add_argument("src"); p.add_argument("out"); p.add_argument("--every", type=float, default=1.0)
    return parser


def main(argv: list[str]) -> int:
    args = build_parser().parse_args(argv)
    try:
        require_tools()
        if args.cmd == "join":
            join(args.out, args.clips, args.fade, args.size, args.fps)
        elif args.cmd == "captions":
            captions(args.src, args.srt, args.out, args.font_size, args.soft)
        elif args.cmd == "loudness":
            loudness(args.src, args.out, args.lufs)
        elif args.cmd == "reframe":
            reframe(args.src, args.out, args.aspect)
        elif args.cmd == "sheet":
            sheet(args.src, args.out, args.every)
    except FinishError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
