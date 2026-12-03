"""Background generation worker.

Runs the existing pipeline `higgsfield_gen` create -> poll -> download loop in a
daemon thread so the HTTP request returns immediately. Status transitions are
written back to SQLite, which the UI polls.
"""

from __future__ import annotations

import threading

from config import IMAGE_MODELS, OUTPUTS_DIR, get_logger  # also configures sys.path

import higgsfield_gen  # from the pipeline dir (see config.py)

import db

log = get_logger("gen_runner")


def _run(gen_id: int) -> None:
    rec = db.get_generation(gen_id)
    if not rec:
        return
    db.update_generation(gen_id, status="running", error=None)
    model = rec["model"]
    media = "image" if model in IMAGE_MODELS else "video"
    ext = ".png" if media == "image" else ".mp4"
    out = OUTPUTS_DIR / f"gen-{gen_id}{ext}"
    try:
        # Pass negatives appended to the prompt — most CLI models lack a
        # separate negative field (see SKILL.md).
        prompt = rec["prompt"]
        if rec.get("negatives"):
            prompt = f"{prompt} Avoid: {rec['negatives']}"
        params = {k: str(v) for k, v in (rec.get("params") or {}).items() if v}
        job_id = higgsfield_gen.create_job(
            model, prompt, rec.get("seed_image"), params
        )
        db.update_generation(gen_id, job_id=job_id)
        url = higgsfield_gen.wait_job(job_id, media=media)
        higgsfield_gen.download(url, str(out))
        db.update_generation(
            gen_id, status="done", output_path=out.name, output_url=url
        )
    except Exception as exc:  # noqa: BLE001 — surface any failure to the UI
        log.exception("generation %s failed (model=%s): %s", gen_id, model, exc)
        db.update_generation(gen_id, status="failed", error=str(exc))


def start(gen_id: int) -> None:
    threading.Thread(target=_run, args=(gen_id,), daemon=True).start()
