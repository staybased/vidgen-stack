#!/usr/bin/env python3
"""Higgsfield CLI wrapper.

Thin, dependency-free wrapper around the `higgsfield` CLI. Encodes the two
hard-won gotchas from prior sessions:

  1. Model is a POSITIONAL arg (`create <model>`), never `--model`.
  2. Seedance 2.0's queue jams: a `--wait` that times out LOSES the job id.
     So we always `create --json` first to capture the id, THEN poll. The id
     is persisted to disk so a jammed job is never orphaned.

Standalone use:
    python3 higgsfield_gen.py seedance_2_0 \
        --image refs/portrait.png \
        --prompt "..." \
        --out renders/intro.raw.mp4 \
        --set aspect_ratio=9:16 --set duration=5 --set resolution=720p \
        --set genre=drama --set mode=std

Importable: create_job(), wait_job(), generate() (create+wait+download).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

CLI = os.path.expanduser("~/.local/bin/higgsfield")

# Terminal job states the CLI reports (tolerant to schema drift).
_DONE = {"completed", "done", "succeeded", "success", "finished", "ready"}
_FAIL = {"failed", "error", "canceled", "cancelled", "rejected"}


def _run(args: list[str]) -> tuple[int, str, str]:
    """Run the higgsfield CLI; return (rc, stdout, stderr)."""
    proc = subprocess.run(
        [CLI, *args], capture_output=True, text=True, timeout=120
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def _find_first(obj, predicate):
    """Depth-first search of a parsed-JSON structure for the first value
    matching `predicate(value) -> bool`. Schema-tolerant by design."""
    if predicate(obj):
        return obj
    if isinstance(obj, dict):
        for v in obj.values():
            hit = _find_first(v, predicate)
            if hit is not None:
                return hit
    elif isinstance(obj, list):
        for v in obj:
            hit = _find_first(v, predicate)
            if hit is not None:
                return hit
    return None


_VIDEO_EXTS = (".mp4", ".webm")
_IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")


def _find_media(obj, exts) -> str | None:
    return _find_first(
        obj,
        lambda v: isinstance(v, str)
        and v.startswith("http")
        and any(e in v for e in exts),
    )


def _find_status(obj) -> str | None:
    # Look for a dict carrying a 'status'/'state' string.
    found = _find_first(
        obj,
        lambda v: isinstance(v, dict)
        and isinstance(v.get("status") or v.get("state"), str),
    )
    if isinstance(found, dict):
        return (found.get("status") or found.get("state")).lower()
    return None


def create_job(
    model: str, prompt: str, image: str | None, params: dict[str, str]
) -> str:
    """Create a generation job; return its id. Charges (or burns unlimited
    quota) once. Never blocks."""
    args = ["generate", "create", model, "--prompt", prompt]
    if image:
        args += ["--image", image]
    for k, v in params.items():
        args += [f"--{k}", str(v)]
    args += ["--json"]

    rc, out, err = _run(args)
    if rc != 0:
        raise RuntimeError(f"create failed (rc={rc}): {err or out}")
    try:
        data = json.loads(out)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"create returned non-JSON: {out!r}") from exc

    # create --json returns ["<uuid>"] or {"ids":[...]} or {"id":...}
    job_id = _find_first(
        data,
        lambda v: isinstance(v, str) and len(v) >= 8 and "-" in v,
    )
    if not job_id:
        raise RuntimeError(f"could not find job id in: {data!r}")
    return job_id


def wait_job(job_id: str, timeout_s: int = 1080, interval_s: int = 15,
             media: str = "video") -> str:
    """Poll `generate get <id>` until done; return the result media URL (video by
    default, image when media='image'). Survives Seedance queue jams."""
    exts = _IMAGE_EXTS if media == "image" else _VIDEO_EXTS
    deadline = time.time() + timeout_s
    last = ""
    while time.time() < deadline:
        rc, out, err = _run(["generate", "get", job_id, "--json"])
        if rc == 0 and out:
            try:
                data = json.loads(out)
            except json.JSONDecodeError:
                data = None
            if data is not None:
                url = _find_media(data, exts)
                if url:
                    return url
                status = _find_status(data) or "?"
                if status in _FAIL:
                    raise RuntimeError(f"job {job_id} {status}: {out[:400]}")
                if status != last:
                    print(f"  [{int(time.time())%100000:05d}] status={status}", flush=True)
                    last = status
        time.sleep(interval_s)
    raise TimeoutError(f"job {job_id} not done after {timeout_s}s (likely jammed)")


def download(url: str, dest: str) -> str:
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
        f.write(r.read())
    size = os.path.getsize(dest)
    print(f"  downloaded {size/1024:.0f}KB -> {dest}", flush=True)
    return dest


def generate(
    model: str,
    prompt: str,
    out: str,
    image: str | None = None,
    params: dict[str, str] | None = None,
    timeout_s: int = 1080,
    id_file: str | None = None,
    media: str = "video",
) -> str:
    """Full create -> persist-id -> wait -> download. Returns the local path.
    Set media='image' for image-generation models (nano_banana_2, seedream, …)."""
    params = params or {}
    print(f"[gen] {model}  out={out}", flush=True)
    print(f"[gen] prompt: {prompt[:120]}...", flush=True)
    job_id = create_job(model, prompt, image, params)
    print(f"[gen] job_id={job_id}", flush=True)
    if id_file:
        Path(id_file).parent.mkdir(parents=True, exist_ok=True)
        Path(id_file).write_text(job_id + "\n")
    url = wait_job(job_id, timeout_s=timeout_s, media=media)
    print(f"[gen] result url: {url}", flush=True)
    return download(url, out)


def _parse_sets(pairs: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for p in pairs or []:
        if "=" not in p:
            raise SystemExit(f"--set must be key=value, got {p!r}")
        k, v = p.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Higgsfield generation wrapper")
    ap.add_argument("model", help="positional model, e.g. seedance_2_0")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--image", default=None, help="seed image for i2v")
    ap.add_argument("--out", required=True, help="output mp4 path")
    ap.add_argument("--set", action="append", default=[], metavar="k=v",
                    help="model param, repeatable (aspect_ratio=9:16, etc.)")
    ap.add_argument("--timeout", type=int, default=1080, help="wait seconds")
    ap.add_argument("--id-file", default=None, help="persist job id here")
    a = ap.parse_args()
    try:
        generate(
            a.model, a.prompt, a.out, image=a.image,
            params=_parse_sets(a.set), timeout_s=a.timeout, id_file=a.id_file,
        )
    except Exception as exc:  # noqa: BLE001 - surface any failure clearly
        print(f"[gen] ERROR: {exc}", file=sys.stderr, flush=True)
        return 1
    print("[gen] OK", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
