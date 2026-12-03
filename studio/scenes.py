"""Scene Runner backing — turn a vidgen project folder into a per-shot deck and
on-disk per-scene folders, so generation is "copy prompt + drag the ref that's
already sitting next to it", never hunting for files.

A project dir (e.g. ~/vidgen-projects/my-short) holds:
  prompts-<slug>.md   — the locked per-shot prompts + their seed (`@imageN = X.png`)
  refs/               — the reference images
This parses prompts-<slug>.md into scenes [{n,title,prompt,refs}] (refs auto-mapped
from each shot's seed line) and can materialize scenes/NN-slug/ folders that each
contain ONLY that shot's prompt.txt + reference image(s).
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

_OVERRIDES = "prompt-overrides.json"  # per-shot edited/rewritten prompts (sidecar, keyed by shot n)
_ATTACH = "ref-attachments.json"      # per-shot USER-added reference images (sidecar, keyed by shot n)

_REF_RE = re.compile(r"=\s*([A-Za-z0-9_./-]+\.(?:png|jpg|jpeg|webp))", re.I)
_PROMPT_RE = re.compile(r"(Single continuous.*?Total:\s*\d+s\s*/\s*1 shot\s*/\s*[\d:]+\.)", re.S)
_HEAD_RE = re.compile(r"##\s*Shot\s*(\d+)\s*[—\-]\s*(.+)")


def _slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "shot"


def parse_project(project_dir: str) -> dict:
    """project dir → {slug, dir, title, scenes:[{n,title,prompt,refs:[{name,path,exists}]}]}."""
    pdir = Path(project_dir).expanduser()
    pf = next(iter(sorted(pdir.glob("prompts-*.md"))), None)
    if not pf:
        return {"slug": "", "dir": str(pdir), "title": "", "scenes": [], "error": "no prompts-*.md in project"}
    slug = pf.stem[len("prompts-"):]
    text = pf.read_text()
    refs_dir = pdir / "refs"
    previz_dir = pdir / "previz"
    overrides = _load_sidecar(pdir, _OVERRIDES)  # edited/rewritten prompts win over the .md
    attach = _load_sidecar(pdir, _ATTACH)  # user-added reference images per shot

    scenes = []
    for block in re.split(r"\n(?=##\s*Shot\s*\d+)", text):
        hm = _HEAD_RE.match(block.lstrip())
        if not hm:
            continue
        n = int(hm.group(1))
        head = hm.group(2)
        # title = text before the first '·' on the header line; refs = all `= file` on it
        title = head.split("·", 1)[0].strip()
        refs = []
        for name in _REF_RE.findall(head):
            base = Path(name).name
            rp = refs_dir / base
            refs.append({"name": base, "path": str(rp), "exists": rp.exists()})
        for ap in attach.get(str(n), []):  # user-added references (drop + "save as ref")
            arp = Path(ap)
            refs.append({"name": arp.name, "path": str(arp), "exists": arp.exists(), "added": True})
        pm = _PROMPT_RE.search(block)
        base_prompt = re.sub(r"\s+", " ", pm.group(1)).strip() if pm else ""
        edited = str(n) in overrides
        prompt = overrides[str(n)] if edited else base_prompt
        pv = previz_dir / f"shot-{n:02d}.png"
        scenes.append({"n": n, "title": title, "prompt": prompt, "edited": edited,
                       "refs": refs, "previz": {"path": str(pv), "exists": pv.exists()}})

    scenes.sort(key=lambda s: s["n"])
    return {"slug": slug, "dir": str(pdir), "title": slug.replace("-", " ").title(), "scenes": scenes}


def _load_sidecar(pdir: Path, name: str) -> dict:
    f = pdir / name
    if f.exists():
        try:
            return json.loads(f.read_text()) or {}
        except (ValueError, OSError):
            return {}
    return {}


def save_prompt(project_dir: str, n: int, prompt: str) -> dict:
    """Persist an edited/rewritten prompt for shot n as a sidecar override (keeps the
    source prompts-*.md pristine; any text is valid, no format requirement)."""
    pdir = Path(project_dir).expanduser()
    if not any(pdir.glob("prompts-*.md")):
        return {"ok": False, "error": "not a vidgen project (no prompts-*.md)"}
    overrides = _load_sidecar(pdir, _OVERRIDES)
    overrides[str(int(n))] = re.sub(r"\s+", " ", (prompt or "")).strip()
    (pdir / _OVERRIDES).write_text(json.dumps(overrides, indent=2, ensure_ascii=False))
    return {"ok": True, "n": int(n), "edited": True}


def add_attachment(project_dir: str, n: int, src_path: str) -> dict:
    """Save a user-dropped image as a persistent reference for shot n: copy it into
    <project>/dropped/ and record it in the sidecar so it rides every reload (shows in
    the deck + Reveal-able as an i2v seed)."""
    pdir = Path(project_dir).expanduser()
    if not any(pdir.glob("prompts-*.md")):
        return {"ok": False, "error": "not a vidgen project (no prompts-*.md)"}
    src = Path(src_path).expanduser()
    if not src.exists():
        return {"ok": False, "error": "source image not found"}
    dropped = pdir / "dropped"
    dropped.mkdir(parents=True, exist_ok=True)
    dest = dropped / src.name
    if dest.exists() and dest.resolve() != src.resolve():  # avoid clobbering a different file
        i = 2
        while (dropped / f"{dest.stem}-{i}{dest.suffix}").exists():
            i += 1
        dest = dropped / f"{dest.stem}-{i}{dest.suffix}"
    if src.resolve() != dest.resolve():
        shutil.copy2(src, dest)
    attach = _load_sidecar(pdir, _ATTACH)
    lst = attach.setdefault(str(int(n)), [])
    if str(dest) not in lst:
        lst.append(str(dest))
    (pdir / _ATTACH).write_text(json.dumps(attach, indent=2, ensure_ascii=False))
    return {"ok": True, "ref": {"name": dest.name, "path": str(dest), "exists": True, "added": True}}


def scene_context(project_dir: str, n: int) -> dict | None:
    """The context the Director needs to rewrite shot n ON-MODEL: the project bible
    (identity anchors + look lock) + which shot this is + the current prompt."""
    proj = parse_project(project_dir)
    scene = next((s for s in proj.get("scenes", []) if s["n"] == int(n)), None)
    if not scene:
        return None
    bible = ""
    bf = Path(project_dir).expanduser() / "BIBLE.md"
    if bf.exists():
        bible = bf.read_text()[:4000]
    context = (f"PROJECT BIBLE — keep the identity ANCHORS and the look lock verbatim:\n{bible}\n\n"
               f"This is Shot {scene['n']}: {scene['title']}.")
    return {"prompt": scene["prompt"], "context": context, "title": scene["title"]}


def build_scene_folders(project_dir: str) -> dict:
    """Materialize scenes/NN-slug/ each with prompt.txt + the shot's reference images."""
    proj = parse_project(project_dir)
    if proj.get("error"):
        return proj
    base = Path(proj["dir"]) / "scenes"
    base.mkdir(parents=True, exist_ok=True)
    made = []
    for s in proj["scenes"]:
        d = base / f"{s['n']:02d}-{_slugify(s['title'])}"
        d.mkdir(parents=True, exist_ok=True)
        (d / "prompt.txt").write_text((s["prompt"] or "") + "\n")
        copied = []
        for r in s["refs"]:
            src = Path(r["path"])
            if src.exists():
                shutil.copy2(src, d / src.name)
                copied.append(src.name)
        made.append({"dir": str(d), "refs": copied})
    return {"built": len(made), "base": str(base), "scenes": made}
