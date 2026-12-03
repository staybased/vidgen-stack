"""Previz stills — a FREE first-frame still per shot via the grok CLI native image
tool. Two jobs: (1) review the whole board on-model before spending video time, and
(2) produce a shot-specific i2v init frame to drag into higgsfield (beats the generic
character portrait because it's THAT shot's composition). No Higgsfield credits.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import config

_OPENER_RE = re.compile(r"^Single continuous shot,[^.]*\.\s*", re.I)
_FOOTER_RE = re.compile(r"\s*Total:\s*\d+s\s*/\s*1 shot\s*/\s*[\d:]+\.\s*$")
_AUDIO_RE = re.compile(r"\s*Audio:[^.]*\.")
_REF_TOK_RE = re.compile(r";?\s*@image\d+[^.;]*", re.I)            # i2v tokens — no @image in a still
_NEG_RE = re.compile(r"\s*No 3D render.*$", re.I | re.S)           # trailing plain-English negatives
_MOVE_RE = re.compile(                                            # soften the ONE-move directive (still = no motion)
    r"\s*[—-]?\s*\bONE\b [^.]*?\b(push-in|pull-back|pull back|tracking|pan|tilt|zoom|orbit|crane|dolly|whip|handheld|boom)[^.]*")
_DIALOG_RE = re.compile(r'\s*[A-Z][a-z]+\s*\([^)]*\):\s*"[^"]*"[^.]*\.')  # spoken-line directions


def previz_still_prompt(video_prompt: str) -> str:
    """Adapt a Seedance VIDEO prompt into a TIGHT single-frame still description: strip
    the continuous-shot opener, the Total: footer, audio, @image i2v tokens, the
    negatives list, camera-MOVE directives and spoken-line directions (a still has no
    motion, sound, or refs) — keep the subject anchor, world, framing, and look so it
    stays on-model. A tight prompt is also why grok renders it fast instead of hanging."""
    p = (video_prompt or "").strip()
    for rx in (_OPENER_RE, _FOOTER_RE, _AUDIO_RE, _REF_TOK_RE, _NEG_RE, _MOVE_RE, _DIALOG_RE):
        p = rx.sub("", p)
    p = re.sub(r"\s{2,}", " ", p).replace(" .", ".").strip(" .,;") + "."
    return ("Photoreal cinematic still, first frame, 9:16 vertical, sharp focus, "
            "no motion blur, no on-screen text. " + p)


def generate(project_dir: str, n: int, video_prompt: str) -> dict:
    """grok-generate a first-frame still for shot n → <project>/previz/shot-NN.png."""
    grok = config.GROK_CLI
    if not Path(grok).expanduser().exists():
        return {"ok": False, "error": "grok CLI not on this box"}
    pdir = Path(project_dir).expanduser()
    out_dir = pdir / "previz"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"shot-{int(n):02d}.png"
    prompt = previz_still_prompt(video_prompt) + f" Save as {out}."
    try:
        subprocess.run([grok, "--always-approve", "-p", prompt],
                       capture_output=True, text=True, timeout=300)
    except Exception as exc:  # noqa: BLE001
        config.get_logger("previz").warning("previz grok failed (shot %s): %s", n, exc)
        return {"ok": False, "error": str(exc)}
    if out.exists():
        return {"ok": True, "path": str(out)}
    return {"ok": False, "error": "grok did not produce an image"}
