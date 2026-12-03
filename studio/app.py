"""vidgen-studio — a local front-end for AI video generation.

Build a prompt (genre pack + realism spine) → generate via Higgsfield → every
run is logged, browsable, and re-runnable. No terminal required.

Run:  ./run.sh   (then open http://127.0.0.1:8765)
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

import config
import db
import director as director_svc
import gen_runner
import previz as previz_svc
import prompt_build  # imports config → sets sys.path to the pipeline modules
import scenes as scenes_svc
import storyboard_import
import structure as structure_svc  # pipeline: framework lenses + beat banks
import translate as translate_svc
from config import DEFAULT_PARAMS, MODELS, OUTPUTS_DIR, UPLOADS_DIR, get_logger

log = get_logger("app")

app = FastAPI(title="vidgen-studio")


@app.middleware("http")
async def _no_cache(request, call_next):
    """Local dev tool — never cache, so UI edits show on reload."""
    resp = await call_next(request)
    resp.headers["Cache-Control"] = "no-store"
    return resp
db.init_db()

STATIC_DIR = Path(__file__).resolve().parent / "static"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class AssembleReq(BaseModel):
    fields: dict = {}
    pack: str | None = None
    realism: bool = True
    chips: dict = {}
    lang: str = "en"
    model: str = ""
    shots: list = []
    aspect: str = ""
    duration: str | int = ""
    capture_baseline: bool = True


class GenerateReq(BaseModel):
    fields: dict = {}
    pack: str | None = None
    realism: bool = True
    chips: dict = {}
    lang: str = "en"
    model: str
    params: dict = {}
    seed_image: str | None = None
    title: str | None = None
    override_prompt: str | None = None
    override_negatives: str | None = None
    shots: list = []
    capture_baseline: bool = True


def _structure_payload() -> dict:
    """Framework lenses + beat banks (each with ready-to-load shot lists) for the
    Studio Structure mode — see pipeline/structure.py."""
    banks = []
    for b in structure_svc.list_banks():
        bid = b["id"]
        src = structure_svc.BEAT_BANKS[bid]
        banks.append({
            **b,
            "spectrum": src.get("spectrum", ""),
            "shots": structure_svc.bank_to_shots(bid, compressed=True),
            "shots_full": structure_svc.bank_to_shots(bid, compressed=False),
        })
    return {"frameworks": structure_svc.list_frameworks(), "banks": banks}


@app.get("/api/bootstrap")
def bootstrap() -> dict:
    """Everything the UI needs to render its controls."""
    return {
        "packs": prompt_build.pack_catalog(),
        "chips": prompt_build.chips_mod.chip_groups(),
        "models": MODELS,
        "default_params": DEFAULT_PARAMS,
        "structure": _structure_payload(),
    }


@app.post("/api/assemble")
def assemble(req: AssembleReq) -> dict:
    # Always English — the preview/translation is a separate, cached step.
    return prompt_build.assemble(
        req.fields, req.pack or None, req.realism, chips=req.chips, model=req.model,
        shots=req.shots, aspect=req.aspect, duration=req.duration,
        capture_baseline=req.capture_baseline,
    )


class TranslateReq(BaseModel):
    prompt: str = ""
    negatives: str = ""
    model: str = ""


@app.post("/api/translate")
def translate(req: TranslateReq) -> dict:
    """Translate an assembled English prompt to Chinese — only for Chinese-native
    models (gated), via the local Ollama engine (cached). Echoes English if the
    model isn't Chinese-native or the translator is unavailable."""
    if not translate_svc.is_chinese_native(req.model):
        return {"prompt": req.prompt, "negatives": req.negatives,
                "ok": False, "reason": "not-chinese-native"}
    zp = translate_svc.translate_to_zh(req.prompt)
    if not zp:
        return {"prompt": req.prompt, "negatives": req.negatives,
                "ok": False, "reason": "translator-unavailable"}
    zn = translate_svc.translate_to_zh(req.negatives) or req.negatives
    return {"prompt": zp, "negatives": zn, "ok": True, "reason": None}


class ImportStoryboardReq(BaseModel):
    markdown: str = Field(..., min_length=1, max_length=200_000)


@app.post("/api/import-storyboard")
def import_storyboard(req: ImportStoryboardReq) -> dict:
    """De-island bridge: parse a storyboard-<slug>.md shot list into native montage
    shots ({move,energy,beat}) + aspect/duration, so the skill chain feeds the app."""
    return storyboard_import.parse(req.markdown)


def _safe_project_path(p: str) -> Path:
    """Resolve a path and confirm it sits under PROJECTS_ROOT (path-traversal guard)."""
    root = config.PROJECTS_ROOT.expanduser().resolve()
    rp = Path(p).expanduser().resolve()
    if rp != root and root not in rp.parents:
        raise HTTPException(403, "path outside the projects root")
    return rp


def _safe_image_path(p: str) -> str:
    """Only let an image path through to claude if it's under UPLOADS_DIR or
    PROJECTS_ROOT — never hand the model an arbitrary file."""
    rp = Path(p).expanduser().resolve()
    for root in (UPLOADS_DIR.expanduser().resolve(), config.PROJECTS_ROOT.expanduser().resolve()):
        if rp == root or root in rp.parents:
            return str(rp)
    raise HTTPException(403, "image path not allowed")


@app.get("/api/projects")
def list_projects() -> list:
    """vidgen project folders (those holding a prompts-*.md) under PROJECTS_ROOT."""
    root = config.PROJECTS_ROOT.expanduser()
    if not root.exists():
        return []
    out = []
    for d in sorted(root.iterdir()):
        if d.is_dir() and any(d.glob("prompts-*.md")):
            out.append({"slug": d.name, "dir": str(d)})
    return out


@app.get("/api/scenes")
def get_scenes(dir: str) -> dict:
    """Parse a project into the per-shot deck (prompt + auto-mapped reference images)."""
    return scenes_svc.parse_project(str(_safe_project_path(dir)))


class SceneBuildReq(BaseModel):
    dir: str


@app.post("/api/scenes/build")
def build_scenes(req: SceneBuildReq) -> dict:
    """Materialize scenes/NN-slug/ folders (prompt.txt + ref images) for drag-from-Finder."""
    return scenes_svc.build_scene_folders(str(_safe_project_path(req.dir)))


@app.get("/api/scenes/thumb")
def scene_thumb(path: str) -> FileResponse:
    """Serve a reference image for a deck thumbnail (only from under PROJECTS_ROOT)."""
    rp = _safe_project_path(path)
    if not rp.is_file():
        raise HTTPException(404, "not found")
    return FileResponse(rp)


class SavePromptReq(BaseModel):
    dir: str
    n: int
    prompt: str = Field("", max_length=8000)


@app.post("/api/scenes/save-prompt")
def save_scene_prompt(req: SavePromptReq) -> dict:
    """Persist an edited/rewritten prompt for a shot (sidecar override; source .md untouched)."""
    return scenes_svc.save_prompt(str(_safe_project_path(req.dir)), req.n, req.prompt)


class AddRefReq(BaseModel):
    dir: str
    n: int
    src: str


@app.post("/api/scenes/add-ref")
def add_scene_ref(req: AddRefReq) -> dict:
    """Persist a dropped image as a reference for a shot (copies into the project +
    records it) so it shows in the deck + is Reveal-able as an i2v seed."""
    src = _safe_image_path(req.src)
    return scenes_svc.add_attachment(str(_safe_project_path(req.dir)), req.n, src)


class PrevizReq(BaseModel):
    dir: str
    n: int


@app.post("/api/scenes/previz")
def scene_previz(req: PrevizReq) -> dict:
    """Generate a FREE first-frame still for a shot (grok) — board review + i2v init frame."""
    pdir = str(_safe_project_path(req.dir))
    ctx = scenes_svc.scene_context(pdir, req.n)
    if not ctx:
        raise HTTPException(404, "shot not found")
    return previz_svc.generate(pdir, req.n, ctx["prompt"])


class RewriteReq(BaseModel):
    dir: str
    n: int
    instruction: str = Field(..., min_length=1, max_length=2000)
    image: str | None = None


@app.post("/api/scenes/rewrite")
def rewrite_scene_prompt(req: RewriteReq) -> dict:
    """Director-rewrite ONE shot's prompt with the scene's full context (bible anchors +
    look + which shot) so it stays on-model. If an image is attached, the Director SEES it
    and matches its look. Returns {ok, prompt} — caller reviews + saves."""
    ctx = scenes_svc.scene_context(str(_safe_project_path(req.dir)), req.n)
    if not ctx:
        raise HTTPException(404, "shot not found")
    img = _safe_image_path(req.image) if req.image else None
    return director_svc.rewrite_prompt(ctx["prompt"], ctx["context"], req.instruction, image_path=img)


class RevealReq(BaseModel):
    path: str


@app.post("/api/reveal")
def reveal(req: RevealReq) -> dict:
    """Reveal a reference file in Finder (macOS `open -R`) so it's a one-move drag into
    higgsfield — the whole point: surface the right file, never hunt for it."""
    rp = _safe_project_path(req.path)
    if not rp.exists():
        raise HTTPException(404, "not found")
    try:
        subprocess.run(["open", "-R", str(rp)], timeout=5, check=False)
    except Exception as exc:  # noqa: BLE001
        log.warning("reveal failed for %s: %s", rp, exc)
        raise HTTPException(500, f"reveal failed: {exc}")
    return {"ok": True, "revealed": str(rp)}


@app.get("/api/health")
def health() -> dict:
    """Operational readiness: which external dependencies are actually present, so a
    fresh-machine deploy can see at a glance what's wired (vs. a silent failure)."""
    return {
        "ok": True,
        "claude_cli": os.path.exists(config.CLAUDE_CLI),
        "grok_cli": os.path.exists(config.GROK_CLI),
        "ollama": bool(shutil.which("ollama")),
        "pipeline_dir": str(config.PIPELINE_DIR),
        "models": [m["id"] for m in MODELS],
    }


class ChatReq(BaseModel):
    message: str = Field(..., min_length=1, max_length=8000)
    chat_id: int | None = None
    state: dict = {}
    images: list[str] = []


# Bound the Opus context: send the rolling summary + every message AFTER the
# summarized point (verbatim). Nothing is ever both unsummarized AND out of the
# sent tail, so there is no continuity gap. When that verbatim tail grows past
# _CHAT_TAIL_MAX, fold its head into the summary and keep the last _CHAT_WINDOW.
_CHAT_WINDOW = 10        # verbatim tail kept after a fold
_CHAT_TAIL_MAX = 24      # re-summarize once the unsummarized tail exceeds this


@app.post("/api/chats")
def create_chat() -> dict:
    return {"id": db.create_chat(_now()), "title": "New conversation"}


@app.get("/api/chats")
def list_chats() -> list:
    return db.list_chats()


@app.get("/api/chats/{chat_id}")
def get_chat(chat_id: int) -> dict:
    chat = db.get_chat(chat_id)
    if not chat:
        raise HTTPException(404, "conversation not found")
    return chat


class RenameReq(BaseModel):
    title: str


@app.post("/api/chats/{chat_id}/rename")
def rename_chat(chat_id: int, req: RenameReq) -> dict:
    if not db.get_chat(chat_id):
        raise HTTPException(404, "conversation not found")
    title = (req.title or "").strip()[:80] or "Untitled"
    db.rename_chat(chat_id, title, _now())
    return {"ok": True, "title": title}


@app.post("/api/chats/{chat_id}/compress")
def compress_chat(chat_id: int) -> dict:
    """Manual 'squeeze': fold everything except the last _CHAT_WINDOW into the
    rolling summary now, so the next Opus turns ride on a compact context. Full
    history is kept for display."""
    chat = db.get_chat(chat_id)
    if not chat:
        raise HTTPException(404, "conversation not found")
    messages = chat.get("messages", [])
    if len(messages) < 2:
        return {"ok": False, "reason": "nothing-to-compress", "messages": len(messages)}
    through = max(len(messages) - _CHAT_WINDOW, 0) or len(messages)
    summary = director_svc.summarize(messages[:through], prior_summary=chat.get("summary") or "")
    if not summary:
        return {"ok": False, "reason": "summarize-failed", "messages": len(messages)}
    db.update_chat_summary(chat_id, summary, through, _now())
    return {"ok": True, "summary": summary, "messages": len(messages)}


@app.delete("/api/chats/{chat_id}")
def delete_chat(chat_id: int) -> dict:
    db.delete_chat(chat_id)
    return {"ok": True}


@app.post("/api/chat")
def chat(req: ChatReq) -> dict:
    """In-app Seedance director (co-pilot), persisted ChatGPT-style.

    Sends Opus the rolling summary + every message after the summarized point;
    appends the turn ATOMICALLY (no lost-update under concurrency); and folds the
    head into the summary incrementally once the verbatim tail gets long."""
    if req.chat_id is not None:
        chat = db.get_chat(req.chat_id)
        if not chat:  # stale/deleted id → 404, don't silently mint a new chat
            raise HTTPException(404, "conversation not found")
    else:
        chat = {"id": db.create_chat(_now()), "summary": "", "messages": [],
                "summarized_through": 0}

    msg = req.message.strip()
    cut = chat.get("summarized_through", 0) or 0
    history = chat.get("messages", [])[cut:]  # everything not yet in the summary
    imgs = [_safe_image_path(p) for p in (req.images or []) if p]
    out = director_svc.chat(msg, req.state, history=history,
                            summary=chat.get("summary") or "", images=imgs)

    appended = db.append_turns(
        chat["id"],
        [{"role": "user", "content": msg},
         {"role": "assistant", "content": out.get("reply", "")}],
        _now(),
    )
    if not appended:
        raise HTTPException(404, "conversation not found")

    # Incremental fold: only when the unsummarized tail outgrows the cap, and only
    # over the newly-evicted slice (prior summary compounded in) — bounded cost.
    count = appended["count"]
    if count - cut > _CHAT_TAIL_MAX:
        new_through = count - _CHAT_WINDOW
        head = appended["messages"][cut:new_through]
        new_summary = director_svc.summarize(head, prior_summary=chat.get("summary") or "")
        if new_summary:
            db.update_chat_summary(chat["id"], new_summary, new_through, _now())

    return {"chat_id": chat["id"], "title": appended["title"],
            "reply": out.get("reply", ""), "action": out.get("action", {})}


@app.post("/api/generate")
def generate(req: GenerateReq) -> dict:
    built = prompt_build.assemble(
        req.fields, req.pack or None, req.realism, chips=req.chips, model=req.model,
        shots=req.shots, aspect=req.params.get("aspect_ratio", ""),
        duration=str(req.params.get("duration", "")),
        capture_baseline=req.capture_baseline,
    )
    # Hand-edited prompt wins verbatim (the composer's whole point); else use the
    # assembled one. Genre/negatives still come from the assembly when not edited.
    if req.override_prompt and req.override_prompt.strip():
        base_prompt = req.override_prompt.strip()
        base_neg = (req.override_negatives or "").strip() or built["negatives"]
    else:
        base_prompt = built["prompt"]
        base_neg = built["negatives"]
    if not base_prompt:
        raise HTTPException(400, "prompt is empty — fill in at least a subject/action")
    # English is canonical; translate to Chinese only for Chinese-native models.
    prompt, negatives, eff_lang = base_prompt, base_neg, "en"
    if req.lang == "zh" and translate_svc.is_chinese_native(req.model):
        zp = translate_svc.translate_to_zh(prompt)
        if zp:
            prompt = zp
            negatives = translate_svc.translate_to_zh(negatives) or negatives
            eff_lang = "zh"
    params = {**DEFAULT_PARAMS, **(req.params or {})}
    # Seedance honours a genre param; fold the pack's genre in when present.
    if req.model.startswith("seedance") and built["seedance_genre"]:
        params.setdefault("genre", built["seedance_genre"])
    # Seedance 2.0 is unlimited right now → always run it ENHANCED (std mode +
    # high bitrate), overriding the cheap-iteration defaults. generate_audio is
    # already true by default on the model, so we don't pass it as a flag.
    if req.model.startswith("seedance"):
        params["mode"] = "std"
        params["bitrate_mode"] = "high"
    rec = {
        "created_at": _now(),
        "title": req.title or (req.fields.get("subject") or "untitled")[:80],
        "model": req.model,
        "pack": req.pack or None,
        "realism": req.realism,
        "chips": req.chips,
        "shots": req.shots,
        "lang": eff_lang,
        "fields": req.fields,
        "prompt": prompt,
        "negatives": negatives,
        "params": params,
        "seed_image": req.seed_image,
        "status": "queued",
    }
    gen_id = db.insert_generation(rec)
    gen_runner.start(gen_id)
    return {"id": gen_id, **rec}


@app.get("/api/generations")
def generations(q: str | None = None) -> dict:
    return {"items": db.list_generations(q=q)}


@app.get("/api/generations/{gen_id}")
def generation(gen_id: int) -> dict:
    rec = db.get_generation(gen_id)
    if not rec:
        raise HTTPException(404, "not found")
    return rec


@app.delete("/api/generations/{gen_id}")
def delete_generation(gen_id: int) -> dict:
    rec = db.get_generation(gen_id)
    if not rec:
        raise HTTPException(404, "not found")
    if rec.get("output_path"):
        try:
            (OUTPUTS_DIR / rec["output_path"]).unlink(missing_ok=True)
        except OSError:
            pass
    db.delete_generation(gen_id)
    return {"ok": True, "id": gen_id}


@app.post("/api/generations/{gen_id}/rerun")
def rerun(gen_id: int) -> dict:
    src = db.get_generation(gen_id)
    if not src:
        raise HTTPException(404, "not found")
    return generate(
        GenerateReq(
            fields=src["fields"],
            pack=src["pack"],
            realism=src["realism"],
            chips=src.get("chips") or {},
            lang=src.get("lang", "en"),
            model=src["model"],
            params=src["params"],
            seed_image=src["seed_image"],
            title=src["title"],
            shots=src.get("shots") or [],
        )
    )


MAX_UPLOAD_BYTES = 12 * 1024 * 1024  # 12 MB — generous for an i2v seed image
_UPLOAD_CHUNK = 1024 * 1024


def _is_allowed_image(head: bytes) -> bool:
    """Magic-byte sniff — `accept="image/*"` is only a client hint, so validate the
    actual bytes. Allows JPEG / PNG / GIF / WebP / BMP / AVIF / HEIC."""
    return (
        head.startswith(b"\xff\xd8\xff")                          # jpeg
        or head.startswith(b"\x89PNG\r\n\x1a\n")                  # png
        or head[:6] in (b"GIF87a", b"GIF89a")                    # gif
        or (head[:4] == b"RIFF" and head[8:12] == b"WEBP")       # webp
        or head[:2] == b"BM"                                      # bmp
        or (head[4:8] == b"ftyp" and head[8:12] in               # avif / heic
            (b"avif", b"avis", b"heic", b"heif", b"mif1"))
    )


@app.post("/api/upload")
async def upload(file: UploadFile) -> dict:
    """Bounded, validated seed-image upload: streams to disk in chunks (never reads
    the whole file into memory), enforces a hard size cap, and rejects anything that
    isn't a real image by magic bytes. Cleans up the partial write on any rejection."""
    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(415, "only image files are accepted")
    safe = Path(file.filename or "seed").name
    dest = UPLOADS_DIR / f"{int(datetime.now(timezone.utc).timestamp())}-{safe}"
    total, head = 0, b""
    try:
        with dest.open("wb") as out:
            while chunk := await file.read(_UPLOAD_CHUNK):
                if not head:                       # validate the first bytes once
                    head = chunk[:12]
                    if not _is_allowed_image(head):
                        raise HTTPException(415, "file is not a recognized image")
                total += len(chunk)
                if total > MAX_UPLOAD_BYTES:
                    raise HTTPException(
                        413, f"image exceeds the {MAX_UPLOAD_BYTES // (1024 * 1024)} MB limit")
                out.write(chunk)
        if total == 0:
            raise HTTPException(400, "empty file")
    except HTTPException:
        dest.unlink(missing_ok=True)               # don't leave partial/rejected bytes
        raise
    return {"path": str(dest)}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/outputs", StaticFiles(directory=OUTPUTS_DIR), name="outputs")
app.mount("/", StaticFiles(directory=STATIC_DIR), name="static")
