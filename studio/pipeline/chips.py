"""Chip taxonomy for the prompt composer — data-driven chip groups the UI renders
generically and the assembler turns into prompt tokens.

Each group: {key, label, section, multi, options:[{id,label,tokens}]}.
Sections: look · scene · effects · audio. Reuses the director/color/fx overlay
data from packs; adds lighting, atmosphere, scene-detail, effects, and score.
"""

from __future__ import annotations

import packs


def _o(table: dict) -> list[dict]:
    """Convert an {id:(label,tokens)} table to option dicts."""
    return [{"id": k, "label": v[0], "tokens": v[1]} for k, v in table.items()]


LIGHTING = {
    "golden_hour": ("Golden hour", "warm golden-hour light, long soft shadows"),
    "blue_hour": ("Blue hour", "cool blue-hour twilight, soft ambient light"),
    "moonlight": ("Moonlight", "cool moonlight, low-key night ambience"),
    "chiaroscuro": ("Chiaroscuro", "chiaroscuro, hard low-key single-source contrast"),
    "neon_practical": ("Neon practical", "motivated neon practicals, colored light pools"),
    "volumetric": ("Volumetric rays", "volumetric light rays through atmosphere"),
    "overcast": ("Overcast diffuse", "soft overcast diffuse light, even and flat"),
    "firelight": ("Firelight", "warm flickering firelight, motivated glow"),
    "interior_lamp": ("Interior lamp", "interior practical lamp, warm tungsten pool"),
    "hard_noon": ("Hard noon", "hard overhead noon sun, crisp shadows"),
}

ATMOSPHERE = {
    "rain": ("Rain", "falling rain, wet reflective surfaces"),
    "fog": ("Fog", "low rolling fog, soft depth haze"),
    "dust": ("Dust", "fine airborne dust motes"),
    "smoke": ("Smoke", "drifting smoke haze"),
    "heat_haze": ("Heat haze", "shimmering heat haze"),
    "snowfall": ("Snowfall", "falling snow, cold air"),
    "embers": ("Embers", "floating embers and sparks"),
    "steam": ("Steam", "rising steam and vapor"),
}

TIME_OF_DAY = {
    "pre_dawn": ("Pre-dawn", "pre-dawn, faint cool light"),
    "sunrise": ("Sunrise", "sunrise, warm low light"),
    "morning": ("Morning", "bright morning light"),
    "midday": ("Midday", "hard midday light"),
    "afternoon": ("Afternoon", "warm afternoon light"),
    "golden": ("Golden hour", "golden hour"),
    "blue": ("Blue hour", "blue hour twilight"),
    "night": ("Night", "night"),
    "deep_night": ("Deep night", "deep night, 3AM dead hour"),
}

WEATHER = {
    "deep_winter": ("Deep winter", "deep winter cold"),
    "spring_rain": ("Spring rain", "spring rain"),
    "summer_heat": ("Summer heat", "summer heat"),
    "autumn": ("Autumn", "autumn tones, falling leaves"),
    "storm": ("Storm", "stormy weather, dramatic sky"),
    "snowfall": ("Snowfall", "snowfall"),
    "desert": ("Desert", "arid desert heat"),
    "tropical": ("Tropical", "humid tropical air"),
}

MOTION_SPEED = {
    "stillness": ("Stillness", "near stillness, minimal movement"),
    "slow_deliberate": ("Slow / deliberate", "slow deliberate movement"),
    "natural": ("Natural pace", "natural pace"),
    "brisk": ("Brisk stride", "brisk purposeful stride"),
    "running": ("Running", "running"),
    "full_sprint": ("Full sprint", "full sprint"),
    "explosive": ("Explosive burst", "explosive burst of motion"),
}

PACING = {
    "slow_burn": ("Slow burn", "slow-burn pacing"),
    "measured": ("Measured", "measured, deliberate pacing"),
    "staccato": ("Staccato", "staccato cutting rhythm"),
    "frenetic": ("Frenetic", "frenetic energetic pacing"),
    "escalating": ("Escalating", "escalating intensity"),
    "beat_locked": ("Beat-locked", "beat-locked to the music"),
}

BACKGROUND = {
    "desolate": ("Desolate", "desolate, empty background"),
    "sparse": ("Sparse", "sparse background activity"),
    "populated": ("Populated", "populated background"),
    "dense_crowd": ("Dense crowd", "dense crowd in the background"),
    "crowd_chaos": ("Crowd chaos", "chaotic crowd"),
}

CAMERA_STABILITY = {
    "imax": ("IMAX stable", "IMAX-stable locked motion"),
    "gimbal": ("Gimbal smooth", "gimbal-smooth stabilized motion"),
    "steadicam": ("Steadicam sway", "Steadicam glide with subtle sway"),
    "handheld": ("Handheld", "handheld camera, natural shake"),
    "aggressive": ("Aggressive", "aggressive unstabilized handheld"),
    "chaotic": ("Chaotic", "chaotic violent camera movement"),
}

PROPS = {
    "firearm": ("Firearm", "a firearm"),
    "blade": ("Blade", "a bladed weapon"),
    "vehicle": ("Vehicle", "a vehicle"),
    "document": ("Document", "a document"),
    "phone": ("Phone / screen", "a phone screen glow"),
    "cash": ("Cash", "stacks of cash"),
    "briefcase": ("Briefcase", "a briefcase"),
    "drink": ("Drink", "a drink in hand"),
    "fire_torch": ("Fire / torch", "a torch flame"),
    "clock": ("Clock / watch", "a ticking clock"),
}

SURFACE = {
    "wet_concrete": ("Wet concrete", "wet concrete"),
    "aged_brick": ("Aged brick", "aged brick"),
    "marble": ("Marble", "polished marble"),
    "rusted_metal": ("Rusted metal", "rusted metal"),
    "glass_steel": ("Glass + steel", "glass and steel"),
    "stone_earth": ("Stone / earth", "stone and earth"),
    "wood": ("Wood", "weathered wood"),
    "fabric": ("Fabric", "textured fabric"),
    "neon_asphalt": ("Neon asphalt", "neon-lit wet asphalt"),
    "sand": ("Sand / dunes", "sand dunes"),
}

MOTION_FX = {
    "slow_motion": ("Slow motion", "slow motion"),
    "phantom": ("Phantom slow-mo", "phantom high-speed slow motion"),
    "speed_ramp": ("Speed ramp", "speed ramp"),
    "timelapse": ("Time-lapse", "time-lapse"),
    "hyperlapse": ("Hyperlapse", "hyperlapse"),
    "bullet_time": ("Bullet time", "bullet-time freeze orbit"),
    "reverse": ("Reverse", "reverse motion"),
    "freeze": ("Freeze frame", "freeze frame"),
}

TRANSITION_FX = {
    "match_cut": ("Match cut", "match cut"),
    "whip_pan": ("Whip pan cut", "whip-pan cut"),
    "smash_cut": ("Smash cut", "smash cut"),
    "light_leak": ("Light leak wipe", "light-leak wipe"),
    "split_diopter": ("Split diopter", "split-diopter focus"),
    "invisible_cut": ("Invisible cut", "seamless invisible cut"),
    "double_exposure": ("Double exposure", "double exposure"),
    "mirror": ("Mirror effect", "mirror symmetry effect"),
    "tilt_shift": ("Tilt-shift", "tilt-shift miniature"),
}

PHYSICAL_FX = {
    "explosion": ("Explosion", "explosion"),
    "glass_shatter": ("Glass shatter", "shattering glass"),
    "water_splash": ("Water splash", "water splash"),
    "fire": ("Fire", "fire"),
    "lightning": ("Lightning", "lightning"),
    "cloth_sim": ("Cloth sim", "flowing cloth simulation"),
    "particle_burst": ("Particle burst", "particle burst"),
    "fluid_sim": ("Fluid sim", "fluid simulation"),
    "impact_hit": ("Impact hit", "impact hit"),
}

SCIFI_FX = {
    "energy_beam": ("Energy beam", "energy beam"),
    "force_field": ("Force field", "force field"),
    "teleport": ("Teleport", "teleport effect"),
    "transformation": ("Transformation", "transformation effect"),
    "levitation": ("Levitation", "levitation"),
    "glitch": ("Glitch", "digital glitch"),
    "portal": ("Portal", "portal"),
    "invisibility": ("Invisibility", "invisibility shimmer"),
    "gravity_warp": ("Gravity warp", "gravity warp"),
}

SCORE_MOOD = {
    "no_score": ("No score", "no music"),
    "orchestral": ("Orchestral swell", "swelling orchestral score"),
    "sparse_piano": ("Sparse piano", "sparse piano"),
    "bass_drone": ("Bass drone", "low bass drone"),
    "electronic": ("Electronic pulse", "pulsing electronic score"),
    "percussion": ("Percussion", "driving percussion"),
    "silence_impact": ("Silence — impact", "sudden silence then impact"),
    "lofi": ("Lo-fi ambient", "lo-fi ambient bed"),
    "choir": ("Choir / spiritual", "spiritual choir"),
}

# --- CAPTURE axes (from the cinematography skill): structural single-selects
# the assembler places into the film-grammar opener/camera slots (not appended
# as trailing tokens). Tokens = named term + plain clause models actually honor.
SHOT_SIZE = {
    "ews": ("Extreme wide", "extreme wide shot, the subject tiny in a vast frame"),
    "wide": ("Wide", "wide shot, full environment around the subject"),
    "full": ("Full", "full shot, head to toe"),
    "medium_wide": ("Medium wide", "medium-wide shot, knees up"),
    "medium": ("Medium", "medium shot, waist up"),
    "mcu": ("Medium close-up", "medium close-up, chest and head"),
    "cu": ("Close-up", "close-up, the face fills the frame"),
    "ecu": ("Extreme close-up", "extreme close-up, only the eyes fill the frame"),
    "two_shot": ("Two-shot", "two-shot framing both subjects"),
    "ots": ("Over-the-shoulder", "over-the-shoulder shot"),
    "pov": ("POV", "first-person POV shot"),
    "overhead": ("Overhead", "top-down overhead shot"),
}
LENS = {
    "ultrawide": ("Ultra-wide 18mm", "18mm ultra-wide lens, exaggerated perspective"),
    "wide24": ("Wide 24mm", "24mm wide lens, expansive immersive perspective"),
    "normal35": ("Normal 35mm", "35mm lens, natural perspective"),
    "portrait50": ("Portrait 50mm", "50mm lens, natural portrait perspective"),
    "tele85": ("Telephoto 85mm", "85mm telephoto, compressed background, shallow depth of field"),
    "long135": ("Long 135mm", "135mm long lens, strong compression and isolation"),
    "macro": ("Macro", "macro lens, extreme detail at close focus"),
    "anamorphic": ("Anamorphic 40mm", "40mm anamorphic lens, oval bokeh and horizontal blue flares"),
}
CAMERA_MOVE = {
    "static": ("Locked-off", "locked-off static shot, camera completely still"),
    "push_in": ("Push-in", "slow push-in, camera creeps gradually toward the subject"),
    "pull_back": ("Pull-back reveal", "pull back to reveal, camera retreats to expose the wider scene"),
    "tracking": ("Tracking", "tracking shot, camera follows the subject matching speed"),
    "low_tracking": ("Low tracking", "ultra-low tracking shot racing just above the ground alongside the subject"),
    "steadicam": ("Steadicam", "smooth Steadicam glide following the subject"),
    # directional moves ("bottom to up, left to right")
    "boom_up": ("Boom up ↑", "boom up, camera rises vertically from a low angle to a high wide"),
    "boom_down": ("Boom down ↓", "boom down, camera descends from a high wide to a low hero angle"),
    "tilt_up": ("Tilt up ↑", "low-angle tilt up, camera cranes its gaze upward following the subject skyward"),
    "tilt_down": ("Tilt down ↓", "tilt down, camera angles its gaze downward over the scene"),
    "pan_lr": ("Pan L→R", "pan left to right, camera sweeps horizontally across the scene"),
    "pan_rl": ("Pan R→L", "pan right to left, camera sweeps horizontally across the scene"),
    "track_lr": ("Track L→R", "lateral tracking shot moving left to right alongside the subject"),
    "track_rl": ("Track R→L", "lateral tracking shot moving right to left alongside the subject"),
    "crane_up": ("Crane up", "crane up, camera lifts high into the air"),
    # energetic / aggressive grammar (from the seedance-director bank)
    "whip_pan": ("Whip-pan", "whip pan, camera whips sideways with directional motion blur"),
    "crash_zoom": ("Crash-zoom", "crash zoom, camera rushes in fast onto the impact"),
    "snap_zoom": ("Snap-zoom", "abrupt snap zoom onto the subject"),
    "crash_in": ("Crash-in", "camera crashes forward toward the action, shuddering on arrival"),
    "dolly_zoom": ("Dolly-zoom", "vertigo dolly-zoom, camera moves back while zooming in"),
    "orbit": ("Orbit", "orbit, camera arcs around the subject"),
    "arc_left": ("Arc left", "camera arcs to the left around the subject"),
    "arc_right": ("Arc right", "camera arcs to the right around the subject"),
    "criss_cross": ("Criss-cross", "camera sweeps in from behind, dips low under and around the subject, then rises to settle locked at their shoulder"),
    "fpv": ("FPV drone", "FPV drone dive, aggressive diving fly-through"),
    "handheld": ("Handheld", "handheld camera, natural shake and float"),
}

# Rhythm-word qualifier for a move ("energetic movement"). Seedance law:
# describe movement energy in words, never frame rates.
MOVEMENT_ENERGY = {
    "energetic": ("Energetic", "energetic, kinetic camera movement"),
    "smooth": ("Smooth", "smooth, controlled camera movement"),
    "violent": ("Violent", "violent, aggressive camera movement"),
    "gradual": ("Gradual", "gradual, gentle camera movement"),
    "abrupt": ("Abrupt", "abrupt, snapping camera movement"),
    "urgent": ("Urgent", "urgent, driving camera movement"),
}
MOTION_LOOK = {
    "cine24": ("24fps cinematic", "natural cinematic motion blur, 24fps 180-degree shutter"),
    "staccato45": ("45° staccato", "crisp staccato motion, 45-degree shutter, minimal blur"),
    "slowmo": ("Slow motion", "smooth slow motion, overcranked"),
    "longblur": ("Long-shutter blur", "dreamy long-shutter motion blur"),
    "timelapse": ("Time-lapse", "time-lapse, accelerated motion"),
    "stopmotion": ("Stop-motion", "stop-motion animated on twos, slight stutter"),
}
FILM_STOCK = {
    "v3_500t": ("Vision3 500T", "Kodak Vision3 500T, fine grain, wide latitude"),
    "v3_250d": ("Vision3 250D", "Kodak Vision3 250D, clean daylight, excellent skin"),
    "portra400": ("Portra 400", "Kodak Portra 400, warm flattering skin, gentle saturation"),
    "ektachrome": ("Ektachrome", "Ektachrome reversal, punchy saturated cool"),
    "eterna": ("Fuji Eterna", "Fuji Eterna, soft muted, smooth night skin"),
    "super16": ("Super-16 grain", "Super-16, visible grain, organic documentary texture"),
    "super8": ("Super-8", "Super-8, heavy grain and gate weave, nostalgic"),
    "digital": ("Clean digital", "clean modern digital capture, minimal grain"),
}

# Structural capture chips: pulled into the opener/camera by the assembler, so
# they're skipped by chip_tokens (which only appends trailing look/scene/fx tokens).
STRUCTURAL = ("shot_size", "camera_move", "movement_energy", "lens", "film_stock", "motion_look")

# Order here = order tokens are appended to the prompt.
CHIP_GROUPS = [
    # CAPTURE (structural — feed the film-grammar opener/camera)
    {"key": "shot_size", "label": "Shot size", "section": "capture", "multi": False, "options": _o(SHOT_SIZE)},
    {"key": "camera_move", "label": "Camera move", "section": "capture", "multi": False, "options": _o(CAMERA_MOVE)},
    {"key": "movement_energy", "label": "Movement energy", "section": "capture", "multi": False, "options": _o(MOVEMENT_ENERGY)},
    {"key": "lens", "label": "Lens / focal length", "section": "capture", "multi": False, "options": _o(LENS)},
    {"key": "film_stock", "label": "Film stock", "section": "capture", "multi": False, "options": _o(FILM_STOCK)},
    {"key": "motion_look", "label": "Motion / shutter", "section": "capture", "multi": False, "options": _o(MOTION_LOOK)},
    # LOOK
    {"key": "lighting", "label": "Lighting", "section": "look", "multi": False, "options": _o(LIGHTING)},
    {"key": "grade", "label": "Color grade", "section": "look", "multi": False, "options": _o(packs.COLOR_GRADES)},
    {"key": "director", "label": "Director look", "section": "look", "multi": False, "options": _o(packs.DIRECTOR_LOOKS)},
    {"key": "atmosphere", "label": "Atmosphere", "section": "look", "multi": True, "options": _o(ATMOSPHERE)},
    {"key": "fx_finish", "label": "Finish / FX", "section": "look", "multi": True, "options": _o(packs.FINISH_FX)},
    # SCENE DETAIL
    {"key": "time_of_day", "label": "Time of day", "section": "scene", "multi": False, "options": _o(TIME_OF_DAY)},
    {"key": "weather", "label": "Season & weather", "section": "scene", "multi": False, "options": _o(WEATHER)},
    {"key": "motion_speed", "label": "Subject motion", "section": "scene", "multi": False, "options": _o(MOTION_SPEED)},
    {"key": "pacing", "label": "Pacing / rhythm", "section": "scene", "multi": False, "options": _o(PACING)},
    {"key": "background", "label": "Background life", "section": "scene", "multi": False, "options": _o(BACKGROUND)},
    {"key": "camera_stability", "label": "Camera stability", "section": "scene", "multi": False, "options": _o(CAMERA_STABILITY)},
    {"key": "props", "label": "Key props", "section": "scene", "multi": True, "options": _o(PROPS)},
    {"key": "surface", "label": "Surface & texture", "section": "scene", "multi": True, "options": _o(SURFACE)},
    # EFFECTS
    {"key": "motion_fx", "label": "Motion & time", "section": "effects", "multi": False, "options": _o(MOTION_FX)},
    {"key": "transition_fx", "label": "Transition", "section": "effects", "multi": True, "options": _o(TRANSITION_FX)},
    {"key": "physical_fx", "label": "Physical / practical", "section": "effects", "multi": True, "options": _o(PHYSICAL_FX)},
    {"key": "scifi_fx", "label": "Sci-fi / stylized", "section": "effects", "multi": True, "options": _o(SCIFI_FX)},
    # AUDIO
    {"key": "score_mood", "label": "Score mood", "section": "audio", "multi": False, "options": _o(SCORE_MOOD)},
]

_TOKENS = {g["key"]: {o["id"]: o["tokens"] for o in g["options"]} for g in CHIP_GROUPS}


def chip_groups() -> list[dict]:
    return CHIP_GROUPS


def chip_tokens(selections: dict | None) -> list[str]:
    """Trailing look/scene/effects/audio tokens. Structural capture chips are
    skipped here — the assembler places them into the opener/camera slots."""
    out: list[str] = []
    if not selections:
        return out
    for g in CHIP_GROUPS:
        if g["key"] in STRUCTURAL:
            continue
        sel = selections.get(g["key"])
        if not sel:
            continue
        ids = sel if isinstance(sel, list) else [sel]
        toks = _TOKENS[g["key"]]
        for i in ids:
            t = toks.get(_norm(i, g["key"]))
            if t:
                out.append(t)
    return list(dict.fromkeys(out))  # drop exact-duplicate tokens (e.g. a repeated id)


# Natural-language → canonical id aliases, per group. Users and the model reach for
# "85mm" / "slow-push-in" / "close-up" first; without these they silently resolve to ''.
CHIP_ALIASES = {
    "camera_move": {
        "slow_push_in": "push_in", "push": "push_in", "pushin": "push_in",
        "dolly_in": "push_in", "zoom_in": "push_in", "punch_in": "push_in",
        "pull_out": "pull_back", "dolly_out": "pull_back", "zoom_out": "pull_back",
        "pullback": "pull_back", "reveal": "pull_back",
        "tracking_shot": "tracking", "track": "tracking", "follow": "tracking",
        "low_track": "low_tracking", "low_tracking_shot": "low_tracking",
        "pan_left": "pan_lr", "pan_right": "pan_rl",
        "track_left": "track_lr", "track_right": "track_rl",
        "crane": "crane_up", "jib_up": "crane_up", "boom_up_shot": "boom_up",
        "whip": "whip_pan", "whippan": "whip_pan", "whip_pan_transition": "whip_pan",
        "crash": "crash_in", "crashzoom": "crash_zoom",
        "snap": "snap_zoom", "snap_in": "snap_zoom",
        "vertigo": "dolly_zoom", "dolly_zoom_vertigo": "dolly_zoom",
        "orbit_left": "arc_left", "orbit_right": "arc_right", "arc": "orbit",
        "drone": "fpv", "fpv_drone": "fpv", "flythrough": "fpv",
        "handheld_shake": "handheld", "shaky": "handheld",
    },
    "lens": {
        "85mm": "tele85", "85": "tele85", "tele": "tele85", "telephoto": "tele85",
        "135mm": "long135", "135": "long135", "long_lens": "long135",
        "50mm": "portrait50", "50": "portrait50", "portrait": "portrait50", "nifty_fifty": "portrait50",
        "35mm": "normal35", "35": "normal35", "normal": "normal35",
        "24mm": "wide24", "24": "wide24", "wide": "wide24", "wide_angle": "wide24", "wideangle": "wide24",
        "18mm": "ultrawide", "16mm": "ultrawide", "ultra_wide": "ultrawide", "ultrawide_angle": "ultrawide",
        "macro_lens": "macro",
    },
    "shot_size": {
        "close_up": "cu", "closeup": "cu", "close": "cu",
        "extreme_close_up": "ecu", "extreme_closeup": "ecu", "xcu": "ecu", "macro_close": "ecu",
        "medium_close_up": "mcu", "medium_closeup": "mcu",
        "medium_shot": "medium", "mid": "medium", "mid_shot": "medium",
        "medium_wide_shot": "medium_wide", "cowboy": "medium_wide",
        "wide_shot": "wide", "long_shot": "wide", "establishing": "wide", "establishing_wide": "ews",
        "extreme_wide": "ews", "extreme_wide_shot": "ews", "extreme_long": "ews",
        "full_shot": "full", "full_body": "full",
        "over_the_shoulder": "ots", "two": "two_shot",
        "birds_eye": "overhead", "top_down": "overhead", "topdown": "overhead", "aerial": "overhead",
    },
    "motion_look": {
        "slow_motion": "slowmo", "slow_mo": "slowmo", "slo_mo": "slowmo",
        "long_exposure": "longblur", "long_blur": "longblur", "motion_blur": "longblur",
        "time_lapse": "timelapse", "stop_motion": "stopmotion",
        "cinematic": "cine24", "cine_24": "cine24", "24fps": "cine24", "film_motion": "cine24",
        "staccato": "staccato45", "staccato_45": "staccato45", "high_shutter": "staccato45",
    },
    "movement_energy": {
        "fast": "energetic", "kinetic": "energetic",
        "aggressive": "violent", "harsh": "violent",
        "slow": "gradual", "gentle": "gradual",
        "snappy": "abrupt", "sudden": "abrupt",
        "calm": "smooth", "controlled": "smooth",
        "driving": "urgent", "hurried": "urgent",
    },
}


def _norm(opt_id: str | None, group: str | None = None) -> str:
    """Canonicalize a chip/option id — lowercases, accepts hyphen variants
    ('push-in'), and maps natural-language synonyms ('85mm'→'tele85') to canonical
    ids so they don't silently resolve to ''."""
    oid = (opt_id or "").strip().lower().replace("-", "_").replace(" ", "_")
    return CHIP_ALIASES.get(group or "", {}).get(oid, oid)


def token(group_key: str, opt_id: str) -> str:
    """Look up a single option's prompt token by group + id (for the shot list)."""
    oid = _norm(opt_id, group_key)
    return _TOKENS.get(group_key, {}).get(oid, "") if oid else ""


def structural_token(key: str, selections: dict | None) -> str:
    """Token for a single-select STRUCTURAL capture chip, or '' if unset."""
    sel = (selections or {}).get(key)
    if not sel or isinstance(sel, list):
        return _TOKENS.get(key, {}).get(_norm(sel[0], key), "") if isinstance(sel, list) and sel else ""
    return _TOKENS.get(key, {}).get(_norm(sel, key), "")


def unresolved(selections: dict | None) -> list[str]:
    """Selected chip ids that resolve to NO token (after aliasing) — so the caller
    can surface 'X ignored' instead of silently dropping the user's choice."""
    out: list[str] = []
    if not selections:
        return out
    for g in CHIP_GROUPS:
        sel = selections.get(g["key"])
        if not sel:
            continue
        ids = sel if isinstance(sel, list) else [sel]
        toks = _TOKENS[g["key"]]
        for i in ids:
            if i and not toks.get(_norm(i, g["key"])):
                out.append(f'{g["key"]}:{i}')
    return out
