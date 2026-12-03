"""Offline-first EN→ZH translation for Chinese-native video models.

Primary: a LOCAL Ollama instruct model (qwen2.5-coder) — fully offline, no API
calls, clean single-line output, results cached in SQLite. Fallback: the grok
CLI. Last resort: return None (caller keeps English).

Translating the WHOLE assembled prompt (including the user's free text) beats the
old fixed-spine swap; proper nouns and technical values stay Latin via the
instruction. Why local: ~10s cold / instant cached, free, deterministic, no
dependency on grok auth or the network.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess

import config  # noqa: F401 — sets sys.path to reach the pipeline modules
import packs

import db

CLAUDE = config.CLAUDE_CLI  # primary — best quality, no key
OLLAMA_MODEL = os.environ.get("VIDGEN_OLLAMA_MODEL", "qwen2.5-coder:14b")  # offline fallback
GROK = config.GROK_CLI

log = config.get_logger("translate")

_SYS = (
    "Translate this AI video-generation prompt from English to natural, fluent "
    "Chinese for the Kling/Seedance video models. Keep proper nouns (names, "
    "places) and technical values (e.g. 50mm, T2.8, 16:9, 5600K) in Latin "
    "script. Use correct cinematography terms (depth of field=景深, golden "
    "hour=黄金时刻, push-in=推镜, anamorphic=变形宽银幕, bokeh=散景). Output ONLY "
    "the Chinese translation on a single line — no preamble, no quotes, no notes."
)


def is_chinese_native(model: str) -> bool:
    return packs.is_chinese_native(model)


def _clean(out: str | None) -> str | None:
    """Pull the translation out of model stdout: the last CJK-bearing line."""
    if not out:
        return None
    lines = [ln.strip().strip('"“”').strip() for ln in out.splitlines() if ln.strip()]
    cjk = [ln for ln in lines if any("一" <= c <= "鿿" for c in ln)]
    pick = cjk[-1] if cjk else (lines[-1] if lines else "")
    return pick or None


def _claude(text: str) -> str | None:
    """Claude's best model via the local Claude Code CLI (uses the existing login
    — no API key). Highest quality; ~8s cold, instant once cached."""
    if not os.path.exists(CLAUDE):
        return None
    try:
        proc = subprocess.run(
            [CLAUDE, "-p", f"{_SYS}\n\nPROMPT: {text}"],
            capture_output=True, text=True, timeout=90,
        )
    except Exception as exc:  # noqa: BLE001 — fall through to local
        log.warning("claude translate failed: %s", exc)
        return None
    if proc.returncode != 0:
        log.warning("claude translate exited %s: %s", proc.returncode,
                    (proc.stderr or "").strip()[:300])
        return None
    return _clean(proc.stdout)


def _ollama(text: str) -> str | None:
    if not shutil.which("ollama"):
        return None
    try:
        proc = subprocess.run(
            ["ollama", "run", OLLAMA_MODEL, f"{_SYS}\n\nPROMPT: {text}"],
            capture_output=True, text=True, timeout=150,
        )
    except Exception as exc:  # noqa: BLE001 — any failure → try the next backend
        log.warning("ollama translate failed: %s", exc)
        return None
    if proc.returncode != 0:
        log.warning("ollama translate exited %s: %s", proc.returncode,
                    (proc.stderr or "").strip()[:300])
        return None
    return _clean(proc.stdout)


def _grok(text: str) -> str | None:
    if not os.path.exists(GROK):
        return None
    try:
        proc = subprocess.run(
            [GROK, "--always-approve", "-p", f"{_SYS}\n\nPROMPT: {text}"],
            capture_output=True, text=True, timeout=150,
        )
    except Exception as exc:  # noqa: BLE001
        log.warning("grok translate failed: %s", exc)
        return None
    if proc.returncode != 0:
        log.warning("grok translate exited %s: %s", proc.returncode,
                    (proc.stderr or "").strip()[:300])
        return None
    return _clean(proc.stdout)


def translate_to_zh(text: str) -> str | None:
    """Cached EN→ZH. Claude CLI (best, no key) → Ollama qwen (offline) → grok."""
    text = (text or "").strip()
    if not text:
        return text
    h = hashlib.md5(("zh::claude::" + text).encode("utf-8")).hexdigest()
    cached = db.get_translation(h)
    if cached is not None:
        return cached
    dst = _claude(text) or _ollama(text) or _grok(text)
    if dst:
        db.put_translation(h, text, dst)
    return dst


if __name__ == "__main__":
    import sys

    db.init_db()
    src = sys.argv[1] if len(sys.argv) > 1 else "Slow push-in, 50mm, golden hour."
    print(translate_to_zh(src))
