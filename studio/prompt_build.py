"""Assemble a prompt from builder fields + a genre pack + the realism spine.

Mirrors the video-prompting SKILL.md formula:
  [FORMAT] · [SUBJECT+anchor] · [ACTION] · [CAMERA] · [SETTING] · [LIGHTING]
  · [STYLE = pack suffix + realism spine] · [DIALOGUE] · [NEGATIVES]

The pack vocabulary comes from the shared pipeline `packs.py` (single source of
truth); when no pack is chosen we still fold in the universal realism spine.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

import config  # noqa: F401 — configures sys.path to reach the pipeline modules
import packs  # imported from the pipeline dir (see config.py)
import chips as chips_mod

# Vocabulary guardrail: strip bare AI-slop tokens from user free-text — they add
# nothing, dilute the budget, and break the "always film language" register.
_SLOP_RE = re.compile(
    r"\b(?:cinematic|4k|8k|uhd|masterpiece|best quality|highly detailed|"
    r"ultra[\s-]?detailed|award[\s-]?winning|trending on artstation|"
    r"hyper[\s-]?realistic|very detailed)\b",
    re.IGNORECASE,
)


def _strip_slop(text: str) -> str:
    out = _SLOP_RE.sub("", text or "")
    out = re.sub(r"\s*,\s*,+", ", ", out)        # collapse emptied commas
    return re.sub(r"\s{2,}", " ", out).strip(" ,.")


# A shot beat is a clause fragment, not free-form prose: neutralize the montage's
# own control vocabulary so a stray "Shot 3:" / "Total: …" in a beat can't forge a
# fake shot header or a second footer, and internal periods can't fragment the line.
_BEAT_FORGE_RE = re.compile(r"\b(?:shot|cam)\s*\d+\s*:|total\s*:.*$", re.IGNORECASE)


def _clean_beat(text: str) -> str:
    out = _strip_slop(text or "")
    out = _BEAT_FORGE_RE.sub("", out)
    out = out.replace(".", ",")
    out = re.sub(r"\s*,\s*,+", ", ", out)
    return re.sub(r"\s{2,}", " ", out).strip(" ,.")

# Surface the pack catalog to the API.
def pack_catalog() -> list[dict]:
    items = [
        {"id": "", "label": "— none (realism only) —",
         "seedance_genre": "", "category": "none"}
    ]
    items.extend(packs.pack_info())
    return items


_FIELD_ORDER = ["format", "subject", "action", "camera", "setting", "lighting"]


def _prefixed(label: str, text: str) -> str:
    """Render a free-text override as film direction ('Camera: ...') unless it
    already leads with that label — so casual input reads cinematically."""
    if not text:
        return ""
    return text if text.lower().startswith(label.lower()) else f"{label}: {text}"


_ANATOMY_RE = re.compile(
    r"\b(chest|head|waist|shoulders?|torso|knees?|feet|face|hips?|hands?|"
    r"skin|complexion|skin\s+tones?)\b",
    re.IGNORECASE)


def _strip_anatomy(shot_tok: str) -> str:
    """Drop human-anatomy framing sub-clauses from a shot-size token for non-human
    subjects (e.g. 'medium close-up, chest and head' → 'medium close-up')."""
    if not shot_tok:
        return shot_tok
    kept = [c for c in shot_tok.split(",") if not _ANATOMY_RE.search(c)]
    return ", ".join(c.strip() for c in kept).strip(", ") or shot_tok.split(",")[0].strip()


def _move_phrase(move_tok: str, energy_tok: str) -> str:
    """Combine a camera move with its movement-energy qualifier."""
    if move_tok and energy_tok:
        return f"{move_tok}, {energy_tok}"
    return move_tok or energy_tok


def _dedupe(text: str) -> str:
    """Drop exact-duplicate clauses (case-insensitive) so pack + chips + realism
    can't repeat a phrase verbatim (grain ×3, a move twice). NEVER touches `Shot N:`
    lines — distinct shots legitimately reuse move tokens (two static shots both say
    'camera completely still'), so shot content is preserved whole."""
    toks = re.split(r"(\s*[.,]\s+)", text)  # [clause, delim, clause, delim, …]
    seen: set[str] = set()
    out: list[str] = []
    in_shot = False
    for i in range(0, len(toks), 2):
        clause = toks[i]
        delim = toks[i + 1] if i + 1 < len(toks) else ""
        if re.match(r"\s*Shot \d+:", clause):
            in_shot = True
        norm = clause.strip().strip(".,").lower()
        if not in_shot and norm and norm in seen:
            continue  # skip the repeat AND its trailing delimiter
        if not in_shot and norm:
            seen.add(norm)
        out.append(clause)
        out.append(delim)
        if delim.strip().startswith("."):  # a period ends the shot sentence
            in_shot = False
    while out and out[-1].strip(" ") in ("", ",", "."):  # no dangling delimiter
        out.pop()
    return "".join(out)


_DURATIONS = (5, 8, 10, 15, 20, 30)


def _norm_duration(duration) -> str:
    """Coerce a duration to a supported seconds string: 5 / '5' / '5s' / '5 sec' →
    '5'; out-of-set values (7, 12, 99 from API/fork) snap to the nearest supported
    value; non-second junk ('5fps', '1m', 'seconds') → '' (footer drops it)."""
    m = re.match(r"\s*(\d+(?:\.\d+)?)\s*(?:s|sec|secs|second|seconds)?\s*$",
                 str(duration or ""), flags=re.IGNORECASE)
    if not m:
        return ""
    n = float(m.group(1))
    if n <= 0:
        return ""
    return str(min(_DURATIONS, key=lambda a: abs(a - n)))


@dataclass(frozen=True)
class _Ctx:
    """Resolved, immutable assembly context — every value the renderers consume.

    Built once by _resolve_context(); _render_montage/_render_single read from it.
    Keeps assemble() a thin dispatcher and removes the two diverging copy-pasted
    branches the QA fix-batches kept re-breaking.
    """
    # original call args (a truncate-recurse re-enters assemble with realism off)
    fields: dict
    pack: str | None
    realism: bool
    chips: dict
    lang: str
    model: str
    shots: list
    aspect: str
    duration: str
    capture_baseline: bool
    # resolved free-text fields
    fmt: str
    subject: str
    action: str
    camera: str
    setting: str
    lighting: str
    audio: str
    dialogue: str
    dur: str
    # subject class + capture gating
    cls: str
    cap_on: bool
    # structural capture tokens
    shot_tok: str
    lens_tok: str
    stock_tok: str
    move_tok: str
    motion_tok: str
    energy_tok: str
    cap_chips: str
    user_capture: bool
    # style block + negatives + routing genre + dropped-id surfacing
    style: str
    negatives: str
    genre: str
    ignored: list


def _result(prompt: str, negatives: str, genre: str, ignored: list) -> dict:
    return {"prompt": prompt, "negatives": negatives, "seedance_genre": genre,
            "ignored": list(dict.fromkeys(ignored))}


def _resolve_context(
    fields: dict, pack: str | None, realism: bool, chips: dict, lang: str,
    model: str, shots: list, aspect: str, duration: str, capture_baseline: bool,
) -> _Ctx:
    """Resolve fields + subject class + capture chips + style/negatives/genre once."""
    g = lambda k: _strip_slop((fields.get(k) or "").strip().rstrip("."))  # noqa: E731
    fmt, subject, action = g("format"), g("subject"), g("action")
    camera, setting, lighting = g("camera"), g("setting"), g("lighting")
    audio = g("audio")
    dialogue = (fields.get("dialogue") or "").strip()
    dur = _norm_duration(duration)
    ignored = chips_mod.unresolved(chips)  # surface dropped chip ids, don't swallow

    # Subject class drives a SUBJECT-AWARE realism spine (don't put skin pores on a
    # dog/jar/interior — the #1 100-user QA finding). 'auto' detects from the text.
    st_field = (fields.get("subject_type") or "auto").strip().lower()
    st_explicit = st_field in packs.REALISM_DETAIL
    cls = st_field if st_explicit else packs.detect_subject_class(subject)
    # A commercial/product pack implies a product subject — for AUTO-detect, gate the
    # realism to product so a puppy+product_hero can't co-emit "fur"+"no human skin".
    # But NEVER silently override an EXPLICIT subject_type — surface the conflict instead.
    if (pack and cls != "product"
            and packs.CATEGORY.get(packs.resolve(pack)) == "commercial"):
        if st_explicit:
            ignored.append(f"pack-subject-conflict:{cls}+commercial-pack")
        else:
            cls = "product"
    # graphic/2D wants neither the photoreal spine nor the 35mm film opener.
    cap_on = capture_baseline and cls != "graphic"

    # Structural capture chips feed the opener/camera (not the trailing tokens).
    st = lambda k: chips_mod.structural_token(k, chips)  # noqa: E731
    shot_tok, lens_tok = st("shot_size"), st("lens")
    stock_tok, move_tok, motion_tok = st("film_stock"), st("camera_move"), st("motion_look")
    energy_tok = st("movement_energy")
    if cls in ("product", "landscape", "graphic"):  # drop human-anatomy + skin framing
        shot_tok = _strip_anatomy(shot_tok)
        stock_tok = _strip_anatomy(stock_tok)

    cap_chips = ", ".join(t for t in (stock_tok, lens_tok) if t)
    user_capture = packs.has_capture(camera) or packs.has_capture(fmt) or bool(cap_chips)

    if pack:
        style = packs.pack_suffix(pack, realism,
                                  inject_capture=(not user_capture and cap_on),
                                  subject_class=cls).rstrip(".")
        negatives = packs.pack_negatives(pack, realism, subject_class=cls)
        genre = packs.seedance_genre(pack)
    else:
        style = packs.realism_spine(cls) if realism else ""
        negatives = (packs.realism_negatives(cls) + ".") if realism else ""
        # no pack → derive a routing genre from the subject so the queue isn't blind
        genre = {"animal": "nature", "landscape": "scenic", "product": "commercial",
                 "graphic": "graphic"}.get(cls, "")

    return _Ctx(
        fields=fields, pack=pack, realism=realism, chips=chips, lang=lang, model=model,
        shots=shots, aspect=aspect, duration=duration, capture_baseline=capture_baseline,
        fmt=fmt, subject=subject, action=action, camera=camera, setting=setting,
        lighting=lighting, audio=audio, dialogue=dialogue, dur=dur,
        cls=cls, cap_on=cap_on, shot_tok=shot_tok, lens_tok=lens_tok, stock_tok=stock_tok,
        move_tok=move_tok, motion_tok=motion_tok, energy_tok=energy_tok,
        cap_chips=cap_chips, user_capture=user_capture,
        style=style, negatives=negatives, genre=genre, ignored=ignored,
    )


def _audio_dialogue(parts: list, ctx: _Ctx) -> None:
    if ctx.audio:
        parts.append(f"Diegetic audio: {ctx.audio}")
    if ctx.dialogue:
        line = ctx.dialogue.strip(chr(34))
        if ctx.cls in ("product", "graphic"):      # no lips on a jar/logo
            parts.append(f'On-screen text: "{line}"')
        elif ctx.cls == "landscape":
            parts.append(f'Voiceover: "{line}"')
        else:
            parts.append(f'Sync dialogue, lips matched: "{line}"')


def _maybe_truncate(prompt: str, ctx: _Ctx) -> dict | None:
    """Kling/Hailuo truncate ~50 words — if over budget, re-build once with the
    verbose realism spine off (realism=False stops any further recursion)."""
    if (ctx.realism and ctx.model and len(prompt.split()) > 55
            and any(m in ctx.model.lower() for m in ("kling", "hailuo"))):
        return assemble(ctx.fields, ctx.pack, realism=False, chips=ctx.chips,
                        lang=ctx.lang, shots=ctx.shots, aspect=ctx.aspect,
                        duration=ctx.duration, capture_baseline=ctx.capture_baseline)
    return None


def _render_montage(ctx: _Ctx) -> dict | None:
    """Seedance multi-shot montage. Renders shot bodies FIRST, derives the count
    from what actually rendered (garbage rows dropped), then numbers contiguously.
    Returns None if no shot rendered (caller falls through to single-shot)."""
    extra_ignored: list = []
    rendered: list = []
    for s in ctx.shots:
        mv, en = s.get("move") or "", s.get("energy") or ""
        mtok, etok = chips_mod.token("camera_move", mv), chips_mod.token("movement_energy", en)
        if mv and not mtok:
            extra_ignored.append(f"shot.move:{mv}")
        if en and not etok:
            extra_ignored.append(f"shot.energy:{en}")
        beat = _clean_beat(s.get("beat") or "")
        body = ", ".join(x for x in (_move_phrase(mtok, etok), beat) if x)
        if body:
            rendered.append(body)
    if not rendered:
        return None

    n = len(rendered)
    lead = (f"Montage, {n}-shot sequence, hard cuts, match on action"
            if n >= 2 else "Cinematic single continuous shot")
    parts = [lead]
    if ctx.style:
        parts.append(ctx.style)
    # sequence-wide capture grammar: stock/lens, shot size, motion/shutter.
    if ctx.cap_chips:
        parts.append(ctx.cap_chips)
    elif not ctx.pack and not ctx.user_capture and ctx.cap_on:
        parts.append(packs.capture_default(ctx.lang))
    if ctx.shot_tok:
        parts.append(ctx.shot_tok)
    if ctx.motion_tok:
        parts.append(ctx.motion_tok)
    if ctx.subject:
        parts.append(ctx.subject)
    # include the top-level action, but NOT if a per-shot beat already restates it.
    _beats_blob = " ".join(rendered).lower()
    _na = re.sub(r"\s+", " ", ctx.action.strip().strip(".,").lower())
    if ctx.action and _na and _na not in _beats_blob:
        parts.append(ctx.action)
    if ctx.setting:
        parts.append(ctx.setting)
    if ctx.lighting:
        parts.append(_prefixed("Lighting", ctx.lighting))
    for i, body in enumerate(rendered, 1):
        parts.append(f"Shot {i}: {body}")
    for tok in chips_mod.chip_tokens(ctx.chips):
        parts.append(tok.rstrip("."))
    _audio_dialogue(parts, ctx)
    prompt = _dedupe(". ".join(p for p in parts if p).strip())
    if prompt and not prompt.endswith("."):
        prompt += "."
    ratio = ctx.aspect or "9:16"
    unit = "shot" if n == 1 else "shots"
    footer = (f"Total: {ctx.dur}s / {n} {unit} / {ratio}" if ctx.dur
              else f"Total: {n} {unit} / {ratio}")
    prompt = f"{prompt} {footer}."
    return (_maybe_truncate(prompt, ctx)
            or _result(prompt, ctx.negatives, ctx.genre, ctx.ignored + extra_ignored))


def _render_single(ctx: _Ctx) -> dict:
    """Single-shot, film-language order: shot-size + capture opener, then the
    formula body, then the aspect/duration footer."""
    shot = ctx.shot_tok or ctx.fmt or "Cinematic medium shot"
    if ctx.cap_chips:
        opener = f"{shot}, {ctx.cap_chips}"
    elif not ctx.pack and not ctx.user_capture and ctx.cap_on:
        opener = f"{shot}, {packs.capture_default(ctx.lang)}"
    else:
        opener = shot

    parts = [opener, ctx.subject, ctx.action]
    move_phrase = _move_phrase(ctx.move_tok, ctx.energy_tok)
    # If the free-text Camera override already names the move, it wins — drop the
    # chip's move (keep its energy). Require a distinctive (>=8 char) word match so
    # a short noun like "orbit" in prose can't silently drop the chosen move.
    _head = ctx.move_tok.split(",")[0].strip().lower()
    if (ctx.move_tok and ctx.camera and len(_head) >= 8
            and re.search(r"\b" + re.escape(_head) + r"\b", ctx.camera.lower())):
        move_phrase = ctx.energy_tok
    if move_phrase:
        parts.append(move_phrase)
    if ctx.camera:
        parts.append(_prefixed("Camera", ctx.camera))
    if ctx.setting:
        parts.append(ctx.setting)
    if ctx.lighting:
        parts.append(_prefixed("Lighting", ctx.lighting))
    if ctx.motion_tok:
        parts.append(ctx.motion_tok)
    if ctx.style:
        parts.append(ctx.style)
    for tok in chips_mod.chip_tokens(ctx.chips):
        parts.append(tok.rstrip("."))
    _audio_dialogue(parts, ctx)
    prompt = _dedupe(". ".join(p for p in parts if p).strip())
    if prompt and not prompt.endswith("."):
        prompt += "."

    truncated = _maybe_truncate(prompt, ctx)
    if truncated is not None:
        return truncated

    # Carry aspect + duration into the COPYABLE single-shot body.
    ratio = ctx.aspect or "9:16"
    foot = f"Format: {ratio}" + (f", {ctx.dur}s" if ctx.dur else "")
    prompt = f"{prompt} {foot}."
    return _result(prompt, ctx.negatives, ctx.genre, ctx.ignored)


def assemble(
    fields: dict, pack: str | None, realism: bool = True,
    chips: dict | None = None, lang: str = "en", model: str = "",
    shots: list | None = None, aspect: str = "", duration: str = "",
    capture_baseline: bool = True,
) -> dict:
    """Assemble an English prompt in FILM-LANGUAGE order, always leading with a
    shot-size + 35mm capture opener (owner directives: 35mm default + always
    film language). Order: [FORMAT+capture] · [SUBJECT] · [ACTION] · [CAMERA] ·
    [SETTING] · [LIGHTING] · [STYLE/pack+realism] · [chips] · [audio] · [dialogue].

    When `shots` is non-empty, builds a Seedance MONTAGE instead: a structure line,
    the style block + subject/world anchor, one `Shot N:` block per shot (each with
    its own move + energy + beat, match-on-action), and the `Total:` footer.
    Bare AI-slop is stripped; Kling/Hailuo over the word ceiling drop the realism
    spine. Chinese output is a separate translation pass.
    """
    chips = chips or {}
    shots = shots or []
    # Honesty: truly-empty in → empty out (no realism boilerplate from nothing). A
    # pack/chip-only preview still renders — that's expressed intent, not nothing.
    g = lambda k: _strip_slop((fields.get(k) or "").strip().rstrip("."))  # noqa: E731
    subject, action = g("subject"), g("action")
    has_shot = any((s.get("move") or s.get("beat") or s.get("energy")) for s in shots)
    has_chip = any(any(v if isinstance(v, list) else [v]) for v in chips.values())
    if not (subject or action or has_shot or pack or has_chip):
        return _result("", "", "", chips_mod.unresolved(chips))

    ctx = _resolve_context(fields, pack, realism, chips, lang, model, shots,
                           aspect, duration, capture_baseline)
    if ctx.shots:
        montage = _render_montage(ctx)
        if montage is not None:
            return montage
    return _render_single(ctx)
