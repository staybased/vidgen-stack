"""Structure engine — derived from a private screenplay-structure study (derived,
PD-only, SFW layer). Turns dramatic STRUCTURE into renderable MULTI-SHOT data:
framework lenses, reusable beat banks, turn→token map, and pacing profiles.

This is the data backend for a future Studio "Structure" mode: pick a framework /
beat bank → emit a beat-mapped shot list that drops straight into the montage
assembler (prompt_build.assemble(shots=...)). Camera-move ids match chips.py
CAMERA_MOVE; energy ids match chips.py MOVEMENT_ENERGY.

Only the
abstracted/derived patterns are included — no corpus text, no copyrighted scripts.
"""

from __future__ import annotations

# 12 framework lenses (the picker) — id, label, grain, what it's primarily for.
FRAMEWORKS = [
    {"id": "three_act", "label": "Three-Act", "grain": "coarse", "for": "Hollywood feature / genre film"},
    {"id": "save_the_cat", "label": "Save the Cat (15 beats)", "grain": "beat", "for": "genre features; clear beat turns"},
    {"id": "eight_sequence", "label": "8-Sequence", "grain": "sequence", "for": "tightly-engineered thriller / heist"},
    {"id": "truby", "label": "Truby 22 Steps", "grain": "beat", "for": "character-driven, theme-first drama"},
    {"id": "heros_journey", "label": "Hero's Journey", "grain": "arc", "for": "myth, fantasy, coming-of-age quest"},
    {"id": "story_circle", "label": "Story Circle", "grain": "arc", "for": "TV episode / serialized / short-form"},
    {"id": "yorke_five_act", "label": "Yorke Five-Act", "grain": "coarse", "for": "serialized arc, symmetry pivot"},
    {"id": "mckee", "label": "McKee value-shifts", "grain": "scene", "for": "scene-by-scene validation"},
    {"id": "freytag", "label": "Freytag Pyramid", "grain": "coarse", "for": "stage play, climax-mid"},
    {"id": "poetics", "label": "Aristotle Poetics", "grain": "coarse", "for": "theory bedrock (recognition/reversal)"},
    {"id": "kishotenketsu", "label": "Kishōtenketsu", "grain": "coarse", "for": "conflict-OPTIONAL mood / anime / ad"},
]

# Turn type → ONE renderable gesture (move + transition). From turn-vocabulary.md.
TURN_TOKENS = {
    "recognition": {"move": "push_in", "note": "defining close-up, slow push to a held face/object"},
    "reversal": {"move": "whip_pan", "note": "single reframe that redraws what's in frame"},
    "threshold": {"move": "track_lr", "note": "threshold wide; figure crosses the boundary"},
    "midpoint": {"move": "boom_down", "note": "scale-reveal crane — the problem resizes"},
    "all_is_lost": {"move": "static", "note": "locked low/high wide, held; subject small, isolated"},
    "ten": {"move": "pull_back", "note": "pictorial turn shot entered via particle-dissolve (NEVER smash cut)"},
    "nonlinear": {"move": "static", "note": "match-on-action between timelines; one gesture spans the cut"},
    "catalyst": {"move": "crash_zoom", "note": "one fast move onto the disturbing element"},
    "climax": {"move": "push_in", "note": "accelerating push-in to impact, then hold"},
}

# Pacing profiles → edit logic. From pacing-curves.md.
PACING_PROFILES = {
    "freytag": {"label": "Freytag-symmetric", "peak": "~50% center",
                "asl": "long → shortest at the central peak → long",
                "bold_move_at": "midpoint", "for": "stage play, classical 5-act"},
    "back_loaded": {"label": "Back-loaded action", "peak": "~85–95% late",
                    "asl": "gradual taper, then collapses into the climax",
                    "bold_move_at": "late climax", "for": "three-act / Save the Cat / 8-sequence"},
    "slow_burn": {"label": "Sustained slow-burn", "peak": "high plateau, deferred release",
                  "asl": "long and stable; tension decoupled from cuts",
                  "bold_move_at": "single imperceptible push across a long take",
                  "for": "kishōtenketsu, character / art-horror"},
}

# Reusable beat banks. Each beat: {beat, charge, move (chip id), energy (chip id),
# instance (generic SFW anchor text), key (in the compressed short)}. move/energy
# ids are best-effort maps to chips.py; the Director/user can override.
BEAT_BANKS = {
    "stc_horror": {
        "label": "Save-the-Cat · short horror",
        "framework": "save_the_cat", "pacing": "back_loaded",
        "spectrum": "safety ↔ dread (+ = safe, − = exposed)",
        "beats": [
            {"beat": "Opening Image", "charge": "+", "move": "push_in", "energy": "smooth", "key": True,
             "instance": "Quiet house at dusk; the lone caretaker locks up, calm"},
            {"beat": "Catalyst", "charge": "−", "move": "whip_pan", "energy": "abrupt", "key": True,
             "instance": "a sound from behind the door that always sticks — once, then silence"},
            {"beat": "Break into Two", "charge": "−", "move": "track_lr", "energy": "gradual", "key": False,
             "instance": "the caretaker opens the door and steps through"},
            {"beat": "Midpoint", "charge": "−", "move": "pull_back", "energy": "urgent", "key": True,
             "instance": "false relief flips — the thing was never in the house; it is the house"},
            {"beat": "All Is Lost", "charge": "−", "move": "static", "energy": "gradual", "key": True,
             "instance": "the way out is gone; the caretaker is cornered, small in the frame"},
            {"beat": "Finale", "charge": "+", "move": "push_in", "energy": "violent", "key": True,
             "instance": "the caretaker faces it on its terms and the threat breaks"},
            {"beat": "Final Image", "charge": "+", "move": "static", "energy": "smooth", "key": True,
             "instance": "dawn; the door now simply a door — mirror of the opening, mood inverted"},
        ],
    },
    "kishotenketsu": {
        "label": "Kishōtenketsu · conflict-optional",
        "framework": "kishotenketsu", "pacing": "slow_burn",
        "spectrum": "perspective shift (neutral → neutral → SHIFT → resolve)",
        "beats": [
            {"beat": "Ki (intro)", "charge": "neutral", "move": "static", "energy": "smooth", "key": True,
             "instance": "establish the subject and its world plainly"},
            {"beat": "Shō (development)", "charge": "neutral", "move": "push_in", "energy": "gradual", "key": True,
             "instance": "deepen the same world — routine and texture, no twist, matched light"},
            {"beat": "Ten (turn)", "charge": "shift", "move": "pull_back", "energy": "smooth", "key": True,
             "instance": "an unexpected, seemingly unrelated element enters via a particle-dissolve"},
            {"beat": "Ketsu (reconciliation)", "charge": "resolve", "move": "pull_back", "energy": "gradual", "key": True,
             "instance": "reveal the hidden relationship; a frame that holds both new and old"},
        ],
    },
}


def list_frameworks() -> list[dict]:
    return FRAMEWORKS


def list_banks() -> list[dict]:
    return [{"id": k, "label": v["label"], "framework": v["framework"],
             "pacing": v["pacing"], "beats": len(v["beats"])} for k, v in BEAT_BANKS.items()]


def bank_to_shots(bank_id: str, compressed: bool = True) -> list[dict]:
    """Return a shots list ready for prompt_build.assemble(shots=...): each beat
    becomes {move, energy, beat}. compressed=True keeps only the load-bearing
    turns (the short-form cut)."""
    bank = BEAT_BANKS.get(bank_id)
    if not bank:
        return []
    beats = [b for b in bank["beats"] if (b.get("key") or not compressed)]
    return [{"move": b["move"], "energy": b["energy"], "beat": b["instance"]} for b in beats]
