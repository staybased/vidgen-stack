"""Parse a `storyboard-<slug>.md` (the storyboard skill's deliverable) into
vidgen-studio's native montage shot records — the de-islanding bridge so the skill
chain feeds the app instead of a human clipboard.

The storyboard shot-list is a markdown table whose columns map 1:1 onto the prompt
formula (see skills/storyboard/template.md):

    | # | Beat | Size | Angle | Move | Subject + action | Setting | Light/color |
      Dur | Audio / VO | Transition | Consistency |

We map each row → {move, energy, beat} (the same shape `structure.bank_to_shots`
emits, so it rides the existing shots→assemble→montage path with no schema change):
  - Move      → nearest chips.py CAMERA_MOVE id (via the alias map / prose scan)
  - beat      → Subject+action · Setting · Light · Audio, joined
  - Dur       → summed into a sequence total
  - aspect    → from the `aspect:` metadata line
"""

from __future__ import annotations

import re

import config  # noqa: F401 — sets sys.path to the pipeline
import chips as chips_mod

# Header keyword → canonical column key. First keyword that appears in a header
# cell wins, so "Shot size"/"Size" both map to 'size', "Camera move"/"Move" to 'move'.
_COL_KEYWORDS = (
    ("size", "size"), ("angle", "angle"), ("move", "move"),
    ("subject", "subject"), ("anchor", "subject"), ("action", "subject"),
    ("setting", "setting"), ("light", "light"), ("color", "light"), ("colour", "light"),
    ("dur", "dur"), ("audio", "audio"), ("vo", "audio"),
    ("transition", "transition"), ("consistency", "consistency"), ("beat", "beat"),
)
_PLACEHOLDER = re.compile(r"^[<>….\s-]*$")  # empty / <anchor> / … / --- rows


def _cells(line: str) -> list[str]:
    """Split a markdown table row '| a | b |' into trimmed cells."""
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _classify_header(cells: list[str]) -> dict[int, str] | None:
    """Map column index → canonical key, or None if this isn't the shot-list header."""
    mapping: dict[int, str] = {}
    for i, c in enumerate(cells):
        low = c.lower()
        for kw, key in _COL_KEYWORDS:
            if kw in low:
                mapping.setdefault(i, key)
                break
    # a real shot-list header has at least the subject + move columns
    return mapping if {"subject", "move"} <= set(mapping.values()) else None


_MOVE_KEYS = None


def _move_id(text: str) -> str:
    """Resolve a free-text Move cell to a canonical chips CAMERA_MOVE id. Tries a
    direct alias hit, then scans the prose for the first known move keyword."""
    global _MOVE_KEYS
    t = (text or "").strip().lower()
    if not t:
        return ""
    direct = chips_mod._norm(t, "camera_move")
    if chips_mod._TOKENS["camera_move"].get(direct):
        return direct
    if _MOVE_KEYS is None:  # canonical ids + alias keys, longest-first
        keys = (list(chips_mod._TOKENS["camera_move"].keys())
                + list(chips_mod.CHIP_ALIASES["camera_move"].keys()))
        _MOVE_KEYS = sorted(set(keys), key=len, reverse=True)
    for k in _MOVE_KEYS:
        if re.search(r"\b" + re.escape(k.replace("_", " ")) + r"\b", t):
            return chips_mod._norm(k, "camera_move")
    return ""  # unknown → caller surfaces it; the beat still carries the description


def _secs(text: str) -> float:
    m = re.search(r"(\d+(?:\.\d+)?)", text or "")
    return float(m.group(1)) if m else 0.0


def _meta(md: str, field: str) -> str:
    m = re.search(rf"{field}:\s*([^·|\n]+)", md, re.IGNORECASE)
    return m.group(1).strip() if m else ""


def parse(markdown: str) -> dict:
    """Storyboard markdown → {subject, shots[], aspect, duration, title, warnings}."""
    md = markdown or ""
    aspect_raw = _meta(md, "aspect")
    aspect = aspect_raw if re.match(r"^\d+:\d+$", aspect_raw) else ""
    title = _meta(md, "project") or _meta(md, "title")

    rows = [ln for ln in md.splitlines() if ln.lstrip().startswith("|")]
    header_map: dict[int, str] | None = None
    shots: list[dict] = []
    total = 0.0
    warnings: list[str] = []

    for ln in rows:
        cells = _cells(ln)
        if header_map is None:
            header_map = _classify_header(cells)
            continue
        if all(set(c) <= set("-: ") for c in cells):  # |---|---| separator
            continue
        col = {header_map[i]: cells[i] for i in header_map if i < len(cells)}
        subject = col.get("subject", "")
        if _PLACEHOLDER.match(subject):  # skip blank / placeholder template rows
            continue
        move = _move_id(col.get("move", ""))
        if col.get("move", "").strip() and not move:
            warnings.append(f"unmapped move: {col['move'].strip()}")
        total += _secs(col.get("dur", ""))
        audio = col.get("audio", "").strip().strip('"')
        beat_parts = [subject, col.get("setting", ""), col.get("light", "")]
        if audio:
            beat_parts.append(f"audio: {audio}")
        beat = ", ".join(p.strip() for p in beat_parts if p and p.strip())
        shots.append({"move": move, "energy": "", "beat": beat})

    if header_map is None:
        warnings.append("no shot-list table found (expected a | … | Move | Subject … | row)")
    duration = str(int(round(total))) if total else ""
    return {"subject": "", "shots": shots, "aspect": aspect,
            "duration": duration, "title": title, "warnings": warnings}
