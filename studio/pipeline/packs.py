#!/usr/bin/env python3
"""Genre / style packs — runnable mirror of the video-prompting skill.

A pack is a swappable token set that bends the universal realism spine toward a
genre. The spine (real camera, motivated light, physics, imperfection) stays
constant; the pack supplies the aesthetic vocabulary. Keep this in sync with
skills/video-prompting/{realism.md,genre-packs.md}.

Pure data + pure functions — no I/O, importable from prompt.py.
"""

from __future__ import annotations

import re

# Universal photoreal spine (rides under every photoreal pack). Claymation
# overrides the skin axis via its own ``realism`` field.
# Subject-agnostic photoreal tail — true for any subject.
REALISM_BASE = ("Real parallax, natural motion blur. Restrained filmic contrast, "
                "gentle halation")
# Subject-class-specific detail clause (prepended to the base). The human spine is
# WRONG on dogs/products/interiors — that's the #1 100-user QA finding.
REALISM_DETAIL = {
    "human": "Visible skin pores and subsurface scattering, natural facial asymmetry, eye catchlights, peach-fuzz, faint sweat sheen",
    "animal": "Detailed coat and fur texture, wet nose and natural eye moisture, true-to-species anatomy and movement",
    "product": "True material reflectance and microtexture, crisp accurate labels and edges, realistic specular highlights and contact shadows",
    "landscape": "Natural atmospheric depth and haze, realistic light falloff, true-to-life scale and weathering",
    "graphic": "",  # graphic/2D doesn't want photoreal skin/material detail
    "generic": "Lifelike surface texture and material detail, true-to-life light response",
}
REALISM_NEG_BASE = ("no airbrushed smoothness, no morphing, no flicker, "
                    "no oversaturation, no floating weightless motion, no CGI sheen")
REALISM_NEG_DETAIL = {
    "human": "no waxy or plastic skin, no over-symmetry, no mannequin stare, no warped hands, no extra fingers",
    "animal": "no human hands, no anthropomorphic features, no warped limbs, no extra legs",
    "product": "no warped or melted edges, no garbled text or logos, no impossible reflections, no distorted geometry",
    "landscape": "no warped horizon, no blown-out windows, no impossible architecture, no bent straight lines",
    "graphic": "no warped text, no jpeg artifacts",
    "generic": "no warped geometry, no garbled text",
}

# Lightweight subject-class detection for the "Auto" subject type. Matched as WHOLE
# words (word-boundary) so "he" can't match "the", "can" can't match "candle", etc.
_SUBJECT_HINTS = {
    "animal": ("dog", "cat", "puppy", "kitten", "horse", "bird", "wolf", "fox",
               "lion", "tiger", "bear", "deer", "fish", "shark", "dragon",
               "creature", "animal", "pet", "owl", "eagle", "rabbit", "snake",
               "retriever", "hound", "cow", "sheep", "goat", "elephant", "monkey"),
    "product": ("product", "bottle", "can", "jar", "perfume", "watch", "shoe",
                "sneaker", "phone", "laptop", "cosmetic", "lipstick", "package",
                "packaging", "gadget", "device", "drink", "beverage", "label",
                "cup", "mug", "headphones", "handbag"),
    "landscape": ("landscape", "mountain", "forest", "ocean", "sea", "beach", "city",
                  "skyline", "desert", "valley", "interior", "room", "kitchen",
                  "office", "building", "architecture", "street", "garden", "field",
                  "house", "lake", "river", "canyon", "cliff", "hall", "lobby"),
    "graphic": ("logo", "typography", "graphic", "icon", "infographic", "wordmark",
                "chart", "title", "wireframe"),
    "human": ("man", "woman", "girl", "boy", "person", "people", "face", "she",
              "he", "her", "his", "model", "dancer", "actor", "child", "crowd",
              "portrait", "men", "women", "kids", "guy", "lady",
              # appearance-anchor words typical of a story-bible human subject
              "skin", "hair", "eyes", "beard", "freckles", "smile", "lips",
              "wearing", "dressed", "jacket", "dress", "suit", "hoodie", "makeup",
              "tattoo", "wrinkles", "stubble"),
}
_SUBJECT_RE = {cls: re.compile(r"\b(" + "|".join(words) + r")\b", re.IGNORECASE)
               for cls, words in _SUBJECT_HINTS.items()}


def detect_subject_class(subject: str) -> str:
    """Best-effort subject class from free text (for subject_type='auto')."""
    s = (subject or "").strip()
    if not s:
        return "generic"
    for cls in ("animal", "product", "graphic", "landscape", "human"):
        if _SUBJECT_RE[cls].search(s):
            return cls
    return "generic"


def realism_spine(subject_class: str = "generic", lang: str = "en") -> str:
    if lang == "zh":
        return REALISM_SPINE_ZH  # ZH output is via Claude translation; legacy path
    if subject_class == "graphic":
        return ""  # 2D/graphic doesn't want a photoreal parallax/halation spine at all
    detail = REALISM_DETAIL.get(subject_class, REALISM_DETAIL["generic"])
    return f"{detail}. {REALISM_BASE}" if detail else REALISM_BASE


def realism_negatives(subject_class: str = "generic", lang: str = "en") -> str:
    if lang == "zh":
        return REALISM_NEGATIVES_ZH
    detail = REALISM_NEG_DETAIL.get(subject_class, REALISM_NEG_DETAIL["generic"])
    return f"{detail}, {REALISM_NEG_BASE}" if detail else REALISM_NEG_BASE


# Back-compat constants (= the human composition).
REALISM_SPINE = f'{REALISM_DETAIL["human"]}. {REALISM_BASE}'
REALISM_NEGATIVES = f'{REALISM_NEG_DETAIL["human"]}, {REALISM_NEG_BASE}'

# Chinese mirror of the verbose realism payload. On Chinese-native models
# (Kling/Kuaishou, Seedance/ByteDance, Wan/Alibaba) common Chinese words encode
# as single dense tokens AND adherence is higher, so rendering the heavy realism
# prose in Chinese both fits more under the prompt-length ceiling and lifts
# obedience. NOT for Veo/Sora/Runway (Western tokenizers → more tokens, worse
# adherence). Proper nouns (ARRI, Kodak 2383, director names) stay Latin.
REALISM_SPINE_ZH = (
    "可见的皮肤毛孔与次表面散射，自然的面部不对称，眼神光，面部绒毛，"
    "微微的汗光；真实视差，自然运动模糊；"
    "克制的电影胶片反差，柔和的光晕"
)

REALISM_NEGATIVES_ZH = (
    "避免蜡感或塑料感皮肤，避免过度磨皮，避免过度对称，避免人偶式呆滞眼神，"
    "避免形变，避免扭曲的手，避免多余手指，避免闪烁，避免过饱和，"
    "避免漂浮失重的运动，避免CGI塑料光泽"
)

# Models that natively understand Chinese (render the style payload in zh here).
CHINESE_NATIVE_MODELS = ("seedance", "kling", "wan")


def is_chinese_native(model: str) -> bool:
    m = (model or "").lower()
    return any(tag in m for tag in CHINESE_NATIVE_MODELS)


# --- Capture baseline (owner directive: 35mm is the default) ---------------
# An always-on film-grammar capture clause. Injected ONLY when nothing already
# names a camera/lens/stock — so it never double-states grain (the realism spine
# / pack suffixes own grade) and never overrides a deliberately-digital pack or a
# user's explicit lens. It adds stock + lens + DOF, NOT grain.
CAPTURE_DEFAULT = "shot on 35mm film, 35mm lens, shallow depth of field"
CAPTURE_DEFAULT_ZH = "以 35mm 胶片拍摄，35mm 镜头，浅景深"

# Precise detector for "a camera/lens/stock/format is already specified" → skip
# the 35mm default. Regex (not substring) so it never false-matches "filmic",
# "symmetrical", "shimmering", etc.
_CAPTURE_RE = re.compile(
    r"\d\s?mm|\b(?:anamorphic|spherical|lens|alexa|arri|sony\s+venice|"
    r"red\s+(?:komodo|raptor|one|epic)|imax|vision3|kodak|portra|ektachrome|"
    r"fuji(?:film)?|super[\s-]?8|super[\s-]?16|16mm|35mm|65mm|camcorder|vhs|"
    r"macro|telephoto|drone|fpv|on\s+film|film\s+stock|shot\s+on)\b",
    re.IGNORECASE,
)


def has_capture(text: str) -> bool:
    """True if the text already names a camera body, lens, stock, or format."""
    return bool(_CAPTURE_RE.search(text or ""))


def capture_default(lang: str = "en") -> str:
    return CAPTURE_DEFAULT_ZH if lang == "zh" else CAPTURE_DEFAULT


PACKS: dict[str, dict] = {
    "fantasy": {
        "label": "Fantasy / epic",
        "seedance_genre": "epic",
        "suffix": (
            "Epic fantasy. Shot on ARRI Alexa 65, 40mm anamorphic, deep focus, "
            "Vision3 grade. Volumetric god-rays and motivated firelight, drifting "
            "mist, embers and dust motes. Weathered armor and heavy layered cloth "
            "with real weight. Slow majestic crane with deep parallax, vast scale. "
            "Rich painterly teal-and-amber, gentle halation"
        ),
        "negatives": (
            "no plastic armor, no floating cloth, no video-game CGI sheen, "
            "no flat lighting, no cartoon proportions"
        ),
        "realism": "",  # inherit REALISM_SPINE
    },
    "action": {
        "label": "Action / blockbuster",
        "seedance_genre": "action",
        "suffix": (
            "Action blockbuster. Shot on ARRI Alexa 35, 32mm anamorphic, crisp "
            "fast shutter, strong anamorphic flares. Hard directional light, high "
            "contrast, rim-lit silhouettes. Kinetic handheld with whip-pans and "
            "real parallax; debris, sparks, dust hits, sweat and grime. "
            "Teal-and-orange bleach-bypass grade, crushed blacks"
        ),
        "negatives": (
            "no weightless motion, no clean untouched surfaces, no floaty slow-mo, "
            "no CGI debris sheen, no flat lighting"
        ),
        "realism": "",
    },
    "horror": {
        "label": "Horror / thriller",
        "seedance_genre": "horror",
        "suffix": (
            "Horror / thriller. 35mm film, 40mm spherical, shallow focus, heavy "
            "grain. Low-key single motivated source, deep negative fill, pools of "
            "darkness, cold underexposed practicals. Slow creeping dolly held too "
            "long, subtle unease. Damp decaying surfaces, dust drifting in the "
            "light beam. Desaturated green-cyan grade"
        ),
        "negatives": (
            "no bright even lighting, no high-key, no clean palette, "
            "no fast cuts, no comic energy"
        ),
        "realism": "",
    },
    "scifi": {
        "label": "Sci-fi / cyber",
        "seedance_genre": "auto",
        "suffix": (
            "Sci-fi. Shot on ARRI Alexa 35, 35mm anamorphic, blue-purple flares, "
            "shallow DOF. Hard neon practicals and volumetric haze, motivated "
            "screen-glow, cyan-vs-magenta color separation, rain-slick reflective "
            "surfaces. Controlled dolly with subtle drone scale. Cyan-magenta "
            "split-tone grade, deep blacks, neon bloom"
        ),
        "negatives": (
            "no flat daylight, no warm cozy tones, no cluttered randomness, "
            "no plastic CGI, no over-bright UI"
        ),
        "realism": "",
    },
    "claymation": {
        "label": "Claymation / stop-motion",
        "seedance_genre": "auto",
        "suffix": (
            "Claymation stop-motion. Macro lens on a miniature handmade set, "
            "tilt-shift shallow focus, 12fps stop-motion stutter with slight "
            "frame-to-frame jitter. Soft warm tungsten tabletop key. Small "
            "incremental stop-motion moves. Warm storybook grade, gentle grain"
        ),
        # Replaces the human-skin spine with clay-material realism.
        "realism": (
            "Matte modeling-clay characters with visible thumbprints, sculpt seams "
            "and tool marks, slightly uneven handmade shapes, felt and fabric "
            "textures, miniature-set parallax"
        ),
        "negatives": (
            "no smooth 60fps motion, no photoreal skin, no glossy plastic, "
            "no CGI-clean surfaces, no perfect symmetry, no liquid morphing"
        ),
    },
    # --- material / toy packs (realism flips to the physical material) ---
    "lego": {
        "label": "LEGO / brick-built",
        "seedance_genre": "comedy",
        "suffix": (
            "LEGO brick-built world. Macro toy photography on a miniature brick "
            "set, tilt-shift shallow focus, slight brickfilm stop-motion stutter. "
            "Bright even key light with glossy specular highlights on plastic. "
            "Minifigure characters with cylindrical hands and printed faces, "
            "modular studded brick architecture. Playful saturated primary colors"
        ),
        "realism": (
            "Glossy ABS-plastic bricks and minifigures, visible stud-and-tube "
            "connections, fine injection-mold seam lines, modular brick-built "
            "sets, toy scale, clean plastic sheen"
        ),
        "negatives": (
            "no photoreal skin, no organic curves, no cloth physics, "
            "no realistic human proportions, no melting, no CGI gloss beyond plastic"
        ),
    },
    "papercraft": {
        "label": "Paper-craft / cut-paper",
        "seedance_genre": "auto",
        "suffix": (
            "Paper-craft animation. Layered cut-paper and folded origami forms, "
            "visible paper grain, fold creases and torn edges, soft drop-shadows "
            "between stacked layers, tabletop macro with shallow focus, gentle "
            "stop-motion stutter. Soft warm key, storybook palette"
        ),
        "realism": (
            "Folded and cut construction-paper characters and sets, paper grain "
            "and crease lines, layered flat shapes casting soft shadows, handmade"
        ),
        "negatives": (
            "no photoreal skin, no smooth 3D, no glossy plastic, "
            "no realistic motion blur, no liquid morphing"
        ),
    },
    # --- animation-style packs (realism flips to the drawn/rendered medium) ---
    "anime": {
        "label": "Anime / cel",
        "seedance_genre": "auto",
        "suffix": (
            "Japanese anime, hand-drawn cel animation. Clean ink linework, flat "
            "cel shading with crisp light/shadow boundaries, painterly background "
            "art, expressive large eyes, dramatic speed-lines on motion, "
            "limited-frame timing. Vivid harmonious palette, soft highlight bloom"
        ),
        "realism": (
            "2D cel-drawn characters, flat color fills, hard-edged shadow shapes, "
            "hand-painted backgrounds, no photoreal skin texture"
        ),
        "negatives": (
            "no photorealism, no 3D render, no skin pores, no live-action, "
            "no uncanny realism"
        ),
    },
    "pixar": {
        "label": "Pixar-style 3D",
        "seedance_genre": "comedy",
        "suffix": (
            "Stylized 3D animated feature, Pixar/DreamWorks look. Appealing "
            "exaggerated character proportions, soft rounded forms, warm cinematic "
            "key with soft global illumination and gentle subsurface, polished but "
            "tactile surfaces, shallow depth of field, expressive performance"
        ),
        "realism": (
            "Stylized 3D-CG characters with smooth appealing features and soft "
            "subsurface, polished materials, animated-film proportions"
        ),
        "negatives": (
            "no photoreal humans, no live-action, no horror realism, "
            "no flat 2D, no uncanny valley"
        ),
    },
    "pixel": {
        "label": "Pixel-art / 16-bit",
        "seedance_genre": "auto",
        "suffix": (
            "16-bit pixel-art animation. Limited retro palette, chunky visible "
            "pixels, ordered dithering, crisp sprite silhouettes, "
            "parallax-scrolling backgrounds, low-framerate sprite motion, "
            "glowing CRT-style highlights"
        ),
        "realism": (
            "Pixelated sprite characters on a fixed grid, limited palette, "
            "dithered shading, hard pixel edges, no smooth gradients"
        ),
        "negatives": (
            "no photorealism, no smooth anti-aliasing, no 3D render, "
            "no high-resolution detail, no realistic lighting"
        ),
    },
    # --- live-action director / era looks (photoreal — keep the spine) ---
    "noir": {
        "label": "Film noir (B&W)",
        "seedance_genre": "noir",
        "suffix": (
            "Classic 1940s film noir, high-contrast black and white. Hard low-key "
            "light, deep shadows, venetian-blind shadow patterns, cigarette-smoke "
            "haze, wet city streets, dramatic chiaroscuro. 35mm film grain, vignette"
        ),
        "negatives": (
            "no color, no flat lighting, no high-key, no modern look, "
            "no clean digital sheen"
        ),
        "realism": "",
    },
    "wesanderson": {
        "label": "Wes Anderson",
        "seedance_genre": "comedy",
        "suffix": (
            "Wes Anderson style. Perfectly symmetrical centered composition, flat "
            "head-on framing, deliberate snap-zoom and whip-pan, pastel storybook "
            "palette, meticulous production design, deadpan staging, even soft light"
        ),
        "negatives": (
            "no off-center chaos, no handheld shake, no dark grime, "
            "no muddy color, no random framing"
        ),
        "realism": "",
    },
    "western": {
        "label": "Spaghetti western",
        "seedance_genre": "drama",
        "suffix": (
            "Spaghetti western. Sun-baked desert vistas, dusty haze, extreme wide "
            "landscapes cut against tight squinting close-ups, anamorphic, hard "
            "noon sun, warm amber-and-dust grade, 35mm grain, slow deliberate tension"
        ),
        "negatives": (
            "no modern elements, no cool blue grade, no clean air, "
            "no fast cutting, no neon"
        ),
        "realism": "",
    },
    "retro80s": {
        "label": "80s synthwave / VHS",
        "seedance_genre": "auto",
        "suffix": (
            "1980s retro-futurism, synthwave. Neon magenta-and-cyan glow, VHS "
            "scanlines and chromatic aberration, analog grain and tracking "
            "artifacts, hazy backlit smoke, chrome and sunset gradients, "
            "soft anamorphic flares"
        ),
        "negatives": (
            "no modern clean digital, no muted realism, no neutral daylight, "
            "no 4K crispness"
        ),
        "realism": "",
    },
    "naturedoc": {
        "label": "Nature documentary",
        "seedance_genre": "drama",
        "suffix": (
            "BBC-style nature documentary. Epic wildlife cinematography, long "
            "telephoto lens with compressed depth, pristine golden-hour natural "
            "light, slow-motion animal motion, vast establishing drone vistas, "
            "crisp detail, rich naturalistic grade"
        ),
        "negatives": (
            "no stylization, no artificial light, no human-made clutter, "
            "no cartoon, no oversaturation"
        ),
        "realism": "",
    },
    # ===== batch 2 (2026-06-19): opensource + community + craft research =====
    # --- photoreal genre/mood packs (inherit the realism spine) ---
    "neonnoir": {
        "label": "Neon-noir (color)",
        "seedance_genre": "noir",
        "suffix": (
            "Neon-noir. Rain-slick reflective streets at night, neon signs as "
            "motivated practical light in clashing color temperatures, "
            "magenta-and-cyan glow, wet-pavement reflections, smoke and "
            "atmosphere, wide-angle anamorphic, slow dolly through a rain-soaked "
            "alley, melancholic saturated mood"
        ),
        "negatives": (
            "no daylight, no bright high-key, no black-and-white, "
            "no clean dry surfaces, no flat lighting"
        ),
        "realism": "",
    },
    "steampunk": {
        "label": "Steampunk",
        "seedance_genre": "epic",
        "suffix": (
            "Steampunk. Antique brass-and-copper machinery, exposed gears and "
            "rivets, Victorian industrial design, leather and aged metal with "
            "patina, warm gaslamp and ember glow, drifting steam and haze, "
            "intricate clockwork, anamorphic, slow reveal"
        ),
        "negatives": (
            "no modern technology, no plastic, no clean minimalism, "
            "no neon, no flat daylight"
        ),
        "realism": "",
    },
    "gothic": {
        "label": "Gothic",
        "seedance_genre": "horror",
        "suffix": (
            "Gothic. Ornate cathedral architecture, dramatic chiaroscuro with "
            "deep shadows, candlelight and cold moonlight as motivated source, "
            "desaturated cold grade, fog and dust, slow creeping camera, "
            "oppressive grandeur, 16:1 low-key contrast"
        ),
        "negatives": (
            "no cheerful tone, no bright high-key, no warm sunny palette, "
            "no modern setting, no clean digital sheen"
        ),
        "realism": "",
    },
    "analoghorror": {
        "label": "Analog horror (VHS)",
        "seedance_genre": "horror",
        "suffix": (
            "Analog found-footage horror. Handheld camcorder, underexposed "
            "flickering fluorescent light, VHS tracking errors and "
            "head-switching noise, chroma bleed, low-light grain, faint "
            "timestamp overlay, 4:3 home-video framing, eerie liminal realism, "
            "muffled dread"
        ),
        "negatives": (
            "no clean modern footage, no cinematic polish, no vivid color, "
            "no stabilized camera, no bright lighting"
        ),
        "realism": "",
    },
    "tiltshift": {
        "label": "Tilt-shift miniature",
        "seedance_genre": "auto",
        "suffix": (
            "Tilt-shift miniature effect. Selective focus plane with blurred top "
            "and bottom, high-angle view, toy-world diorama look, vibrant "
            "saturated color, perspective-control lens, tiny-world charm, gentle "
            "time-lapse motion"
        ),
        "negatives": (
            "no full-frame sharp focus, no eye-level angle, no muted color, "
            "no realistic scale cues"
        ),
        "realism": "",
    },
    "dronefpv": {
        "label": "Drone / FPV aerial",
        "seedance_genre": "action",
        "suffix": (
            "Sweeping FPV drone cinematography. Aggressive diving fly-through, "
            "fast forward ground-rush, circling aerial orbit, wide-angle, vivid "
            "color, dynamic motion blur, epic scale reveal, continuous single take"
        ),
        "negatives": (
            "no static tripod, no slow pacing, no flat framing, no locked-off shot"
        ),
        "realism": "",
    },
    "fashionfilm": {
        "label": "Fashion film",
        "seedance_genre": "epic",
        "suffix": (
            "Avant-garde haute-couture fashion film. Dramatic hard key against "
            "deep shadow, slow-motion fabric movement, editorial glossy grade, "
            "anamorphic widescreen, confident model stride, impossible "
            "silhouettes, sculptural lighting, high-fashion atmosphere"
        ),
        "negatives": (
            "no casual snapshot, no flat even lighting, no cluttered background, "
            "no amateur framing"
        ),
        "realism": "",
    },
    # --- animation / illustrated media (realism flips to the medium) ---
    "watercolor": {
        "label": "Watercolor",
        "seedance_genre": "drama",
        "suffix": (
            "Watercolor animation. Soft painterly washes, wet-on-wet pigment "
            "bleed, translucent layered color, visible cold-press paper grain, "
            "gentle diffused light, hand-painted frames, dreamy storybook mood"
        ),
        "realism": (
            "Soft watercolor washes with bleeding pigment edges, visible "
            "paper grain, translucent layered brushstrokes, hand-painted texture"
        ),
        "negatives": (
            "no photorealism, no 3D render, no sharp digital edges, "
            "no skin pores, no glossy plastic"
        ),
    },
    "comic": {
        "label": "Comic book / halftone",
        "seedance_genre": "action",
        "suffix": (
            "Comic-book graphic-novel art. Bold black ink outlines, flat cel "
            "color fills, Ben-Day halftone dot shading, newsprint texture, "
            "dynamic action panels, high-contrast pop-print palette, motion lines"
        ),
        "realism": (
            "Inked comic-book linework, flat color fills, halftone dot shading, "
            "hard graphic edges, newsprint grain"
        ),
        "negatives": (
            "no photorealism, no 3D render, no soft gradients, "
            "no realistic skin, no muted color"
        ),
    },
    "ukiyoe": {
        "label": "Ukiyo-e woodblock",
        "seedance_genre": "drama",
        "suffix": (
            "Ukiyo-e Japanese woodblock print. Flat planes of vibrant color, "
            "bold confident ink linework, carved-grain texture, washi paper, "
            "stylized waves and clouds, traditional composition, no perspective "
            "shading"
        ),
        "realism": (
            "Woodblock-print flat color planes, bold carved ink outlines, "
            "visible wood-grain and washi-paper texture, no photoreal shading"
        ),
        "negatives": (
            "no photorealism, no 3D render, no gradient shading, "
            "no realistic depth, no skin pores"
        ),
    },
    "ghibli": {
        "label": "Ghibli hand-drawn",
        "seedance_genre": "drama",
        "suffix": (
            "Studio Ghibli-style 2D hand-drawn animation, soft watercolor "
            "backgrounds, pastel palette, gentle rim light, painterly skies and "
            "clouds, hand-inked character lines, quiet everyday wonder, warm "
            "nostalgic mood"
        ),
        "realism": (
            "Hand-drawn 2D characters with soft ink lines, painterly watercolor "
            "backgrounds, flat gentle shading, no cel-gloss, no CGI"
        ),
        "negatives": (
            "no photorealism, no 3D render, no cel-shading gloss, "
            "no harsh outlines, no skin pores"
        ),
    },
    # --- material / toy ---
    "feltcraft": {
        "label": "Needle-felt stop-motion",
        "seedance_genre": "comedy",
        "suffix": (
            "Stop-motion needle-felt animation. Wool-felted puppets with visible "
            "fiber texture and embroidery-thread detail, handmade craft set, soft "
            "warm studio key, tactile fuzzy surfaces, slight 12fps frame stutter, "
            "cozy storybook charm"
        ),
        "realism": (
            "Needle-felted wool characters with visible fiber and thread texture, "
            "soft handmade seams, matte fuzzy surfaces, 12fps stop-motion stutter"
        ),
        "negatives": (
            "no photoreal skin, no smooth 60fps motion, no glossy plastic, "
            "no CGI-clean surfaces, no liquid morphing"
        ),
    },
    # --- director / DP signature looks (photoreal — inherit the spine) ---
    "deakins": {
        "label": "Deakins (signature)",
        "seedance_genre": "drama",
        "suffix": (
            "Roger Deakins signature. ARRI Alexa with Zeiss Master Primes, "
            "deep-focus T-stop, a single motivated source key, hard low-key "
            "shadows and clean silhouettes, vanta-black shadows, restrained "
            "naturalistic palette, precise minimal lighting, deliberate composed "
            "framing"
        ),
        "negatives": (
            "no over-lit scene, no busy lighting, no oversaturation, "
            "no handheld chaos, no flat contrast"
        ),
        "realism": "",
    },
    "fincher": {
        "label": "Fincher (signature)",
        "seedance_genre": "noir",
        "suffix": (
            "David Fincher signature. Clinical locked-off precision framing, "
            "digital RED/Alexa, motivated practicals, desaturated green-amber "
            "grade, deep crisp focus, controlled subtle dolly moves, deep "
            "shadows, immaculate composition, cold unease"
        ),
        "negatives": (
            "no handheld shake, no warm cozy grade, no soft focus, "
            "no cluttered framing, no bright high-key"
        ),
        "realism": "",
    },
    "villeneuve": {
        "label": "Villeneuve (signature)",
        "seedance_genre": "epic",
        "suffix": (
            "Denis Villeneuve signature. ARRI Alexa 65 large-format, Master "
            "Primes, high contrast, cold earth tones against incandescent "
            "practicals, slow deliberate camera, monumental negative space, "
            "atmospheric haze, immense scale, vanta-black shadows"
        ),
        "negatives": (
            "no fast cutting, no busy clutter, no warm comedic palette, "
            "no handheld jitter, no small-scale framing"
        ),
        "realism": "",
    },
    "kubrick": {
        "label": "Kubrick (signature)",
        "seedance_genre": "epic",
        "suffix": (
            "Stanley Kubrick signature. Perfect one-point-perspective symmetry, "
            "wide-angle deep focus, available and practical light incl. "
            "candlelit interiors, slow deliberate zoom, locked precise tracking, "
            "meticulous centered composition, cold controlled palette"
        ),
        "negatives": (
            "no off-center chaos, no handheld shake, no warm muddy grade, "
            "no shallow snapshot framing, no fast cuts"
        ),
        "realism": "",
    },
    "nolan": {
        "label": "Nolan (signature)",
        "seedance_genre": "action",
        "suffix": (
            "Christopher Nolan signature. 65mm/IMAX large-format film, practical "
            "effects and real locations, documentary handheld energy, natural "
            "lighting, deep cool desaturated palette, grounded weight and scale, "
            "deep focus, minimal CGI"
        ),
        "negatives": (
            "no obvious CGI, no oversaturation, no studio gloss, "
            "no slow-motion excess, no cartoonish color"
        ),
        "realism": "",
    },
    "snyder": {
        "label": "Snyder (signature)",
        "seedance_genre": "action",
        "suffix": (
            "Zack Snyder signature. High-contrast desaturated-yet-vivid palette, "
            "crisp blue versus fiery orange, speed-ramp slow-motion in action "
            "beats, hard rim light, heavy contrast, stylized backlit haze, "
            "monochromatic mood passages"
        ),
        "negatives": (
            "no flat lighting, no naturalistic soft palette, "
            "no documentary realism, no even mid-tones"
        ),
        "realism": "",
    },
    # --- commercial / product (NO human-skin spine; material realism) ---
    "product_hero": {
        "label": "Product hero",
        "seedance_genre": "commercial",
        "suffix": (
            "Clean studio product commercial. Seamless sweep backdrop, soft boxlight "
            "key with controlled speculars and gentle gradient falloff, crisp macro "
            "detail, shallow depth of field, premium glossy finish, accurate label "
            "and true material color, tasteful contact shadow"
        ),
        "negatives": (
            "no warped or melted edges, no garbled text or logos, no impossible "
            "reflections, no cluttered background, no human skin texture"
        ),
        "realism": "",
    },
    "food_tabletop": {
        "label": "Food / tabletop",
        "seedance_genre": "commercial",
        "suffix": (
            "Appetizing food commercial, warm directional key with soft fill, glossy "
            "fresh highlights, rising steam and condensation beads, shallow macro "
            "focus, clean styled tabletop, rich saturated natural food color"
        ),
        "negatives": (
            "no plastic or fake food, no garbled text, no messy spills, "
            "no human skin texture, no unappetizing grey tones"
        ),
        "realism": "",
    },
    "logo_reveal": {
        "label": "Logo / motion-graphic",
        "seedance_genre": "commercial",
        "suffix": (
            "Sleek motion-graphic brand reveal, clean negative space, controlled "
            "gradient lighting, crisp geometric forms, smooth premium animation, "
            "minimal high-end finish"
        ),
        "negatives": (
            "no warped text, no jpeg artifacts, no clutter, no photoreal skin, "
            "no busy background"
        ),
        "realism": "",
    },
}

ALIASES = {
    "fantasy/epic": "fantasy",
    "epic": "fantasy",
    "action/blockbuster": "action",
    "blockbuster": "action",
    "horror/thriller": "horror",
    "thriller": "horror",
    "sci-fi": "scifi",
    "sci-fi/cyber": "scifi",
    "cyber": "scifi",
    "clay": "claymation",
    "stop-motion": "claymation",
    "stopmotion": "claymation",
    "brick": "lego",
    "minifig": "lego",
    "minifigure": "lego",
    "paper": "papercraft",
    "cut-paper": "papercraft",
    "origami": "papercraft",
    "cel": "anime",
    "anime/cel": "anime",
    "sakuga": "anime",
    "anime-sakuga": "anime",
    "pixar-style": "pixar",
    "3d-animation": "pixar",
    "3d animation": "pixar",
    "pixel-art": "pixel",
    "pixelart": "pixel",
    "8-bit": "pixel",
    "16-bit": "pixel",
    "retro-game": "pixel",
    "film-noir": "noir",
    "film noir": "noir",
    "wes-anderson": "wesanderson",
    "wes anderson": "wesanderson",
    "symmetrical": "wesanderson",
    "spaghetti-western": "western",
    "spaghetti western": "western",
    "synthwave": "retro80s",
    "vaporwave": "retro80s",
    "vhs": "retro80s",
    "80s": "retro80s",
    "retro": "retro80s",
    "nature": "naturedoc",
    "wildlife": "naturedoc",
    "nature-doc": "naturedoc",
    "documentary": "naturedoc",
    "neon-noir": "neonnoir",
    "steam-punk": "steampunk",
    "comic-book": "comic",
    "comicbook": "comic",
    "halftone": "comic",
    "ukiyo-e": "ukiyoe",
    "woodblock": "ukiyoe",
    "studio-ghibli": "ghibli",
    "miyazaki": "ghibli",
    "analog-horror": "analoghorror",
    "vhs-horror": "analoghorror",
    "found-footage": "analoghorror",
    "tilt-shift": "tiltshift",
    "miniature": "tiltshift",
    "drone": "dronefpv",
    "fpv": "dronefpv",
    "aerial": "dronefpv",
    "felt": "feltcraft",
    "needle-felt": "feltcraft",
    "needlefelt": "feltcraft",
    "fashion": "fashionfilm",
    "fashion-film": "fashionfilm",
    "couture": "fashionfilm",
    "dune": "villeneuve",
    "wong-kar-wai": "neonnoir",
}

# Grouping metadata (structural upgrade from the research): lets the Studio UI
# group the dropdown, and signals which packs need a `realism` override (all
# "material" + "animation" packs do; "photoreal"/"signature" inherit the spine).
CATEGORY = {
    # photoreal genres / moods
    "fantasy": "photoreal", "action": "photoreal", "horror": "photoreal",
    "scifi": "photoreal", "noir": "photoreal", "wesanderson": "photoreal",
    "western": "photoreal", "retro80s": "photoreal", "naturedoc": "photoreal",
    "neonnoir": "photoreal", "steampunk": "photoreal", "gothic": "photoreal",
    "analoghorror": "photoreal", "tiltshift": "photoreal", "dronefpv": "photoreal",
    "fashionfilm": "photoreal",
    # material / toy
    "claymation": "material", "lego": "material", "papercraft": "material",
    "feltcraft": "material",
    # animation / illustrated
    "anime": "animation", "pixar": "animation", "pixel": "animation",
    "watercolor": "animation", "comic": "animation", "ukiyoe": "animation",
    "ghibli": "animation",
    # director / DP signature
    "deakins": "signature", "fincher": "signature", "villeneuve": "signature",
    "kubrick": "signature", "nolan": "signature", "snyder": "signature",
    # commercial / product
    "product_hero": "commercial", "food_tabletop": "commercial",
    "logo_reveal": "commercial",
}


def resolve(name: str) -> str:
    """Normalize a user-typed pack name to a canonical key. Tries the alias map,
    then a separator-insensitive match (neon_noir / neon-noir → neonnoir)."""
    key = (name or "").strip().lower()
    if key in ALIASES:
        return ALIASES[key]
    if key in PACKS:
        return key
    stripped = key.replace("_", "").replace("-", "").replace(" ", "")
    for canon in PACKS:
        if canon.replace("_", "") == stripped:
            return canon
    return key


def list_packs() -> list[str]:
    return list(PACKS)


def pack_category(name: str) -> str:
    return CATEGORY.get(resolve(name), "photoreal")


def pack_info() -> list[dict]:
    """Catalog rows for a UI: id, label, category, seedance genre."""
    return [
        {
            "id": key,
            "label": PACKS[key]["label"],
            "category": CATEGORY.get(key, "photoreal"),
            "seedance_genre": PACKS[key]["seedance_genre"],
        }
        for key in PACKS
    ]


def pack_suffix(name: str, realism: bool = True, lang: str = "en",
                inject_capture: bool = True, subject_class: str = "generic") -> str:
    """Return the style suffix for a pack, with the realism spine folded in.

    The pack's own ``realism`` override (e.g. claymation's clay-material tokens)
    takes precedence over the global spine. ``lang='zh'`` swaps the shared
    realism spine to its dense Chinese form for Chinese-native models; a pack's
    own English material override is kept (it's proper-noun/material-descriptive).
    """
    key = resolve(name)
    pack = PACKS.get(key)
    if not pack:  # unknown/stale id → degrade to the bare film-grammar baseline
        spine = realism_spine(subject_class, lang)
        base = capture_default(lang) + ((". " + spine) if realism else "")
        return base + "."
    parts = [pack["suffix"]]
    if realism:
        spine = realism_spine(subject_class, lang)
        parts.append(pack["realism"] or spine)
    result = ". ".join(p.strip().rstrip(".") for p in parts if p) + "."
    # 35mm default: photoreal/signature packs that don't already name optics get
    # the capture clause up front. Material/animation packs keep their own medium.
    cat = CATEGORY.get(key, "photoreal")
    if inject_capture and cat in ("photoreal", "signature") and not has_capture(result):
        result = capture_default(lang) + ". " + result
    return result


def _is_prefix_words(a: str, b: str) -> bool:
    """True if a's words are a leading subsequence of b's ('no garbled text' ⊆ 'no
    garbled text or logos'). Word-based, so 'no clutter' is NOT a subset of 'no
    cluttered background' (distinct negatives must survive)."""
    wa, wb = a.lower().split(), b.lower().split()
    return bool(wa) and wa == wb[:len(wa)]


def _dedupe_negatives(text: str) -> str:
    """Clause-level dedupe for the negatives string (pack negs + realism negs ship
    verbatim repeats — the #1 100-user QA cluster). Drops exact dups AND prefix-word
    subsets, keeping the more specific superset IN PLACE (stable order)."""
    kept: list[str] = []
    for c in (p.strip() for p in re.split(r",\s*", text) if p.strip()):
        cl = c.lower()
        if any(cl == k.lower() or _is_prefix_words(c, k) for k in kept):
            continue  # exact dup, or c is a subset of an already-kept clause
        sup = next((i for i, k in enumerate(kept) if _is_prefix_words(k, c)), None)
        if sup is not None:
            kept[sup] = c  # c is the more specific superset — replace in place
        else:
            kept.append(c)
    return ", ".join(kept)


def pack_negatives(name: str, realism: bool = True, lang: str = "en", subject_class: str = "generic") -> str:
    pack = PACKS.get(resolve(name))
    parts = [pack["negatives"]] if pack else []
    if realism:
        parts.append(realism_negatives(subject_class, lang))
    if lang == "zh":  # ZH path keeps its own separators (no clause-dedupe pass)
        return "，".join(p.strip().rstrip("，,。. ") for p in parts if p) + "。"
    joined = ", ".join(p.strip().rstrip(",. ") for p in parts if p)
    return _dedupe_negatives(joined) + "."


def seedance_genre(name: str) -> str:
    pack = PACKS.get(resolve(name))
    return pack["seedance_genre"] if pack else ""


# ============================================================================
# Compositable overlay layers — stack on a genre pack (or the bare spine).
# Each is a SHORT token string (the research stressed brevity — models truncate).
# Director = the eye · Color = the grade · FX = the finish. All optional.
# Director condensed from the signature packs; Color from color-grades.md; FX
# from post-fx.md. value = (label, tokens).
# ============================================================================

DIRECTOR_LOOKS = {
    "deakins": ("Deakins", "Deakins-style single motivated key light, hard low-key shadows, vanta-black blacks, restrained naturalistic palette, precise composition"),
    "fincher": ("Fincher", "Fincher-style clinical locked-off framing, desaturated green-amber grade, deep crisp focus, cold precision"),
    "villeneuve": ("Villeneuve", "Villeneuve-style large-format scale, cold tones against incandescent practicals, monumental negative space, atmospheric haze"),
    "kubrick": ("Kubrick", "Kubrick-style one-point-perspective symmetry, wide-angle deep focus, slow deliberate move, cold controlled palette"),
    "nolan": ("Nolan", "Nolan-style IMAX scale, practical realism, documentary handheld energy, grounded cool desaturated palette"),
    "snyder": ("Snyder", "Snyder-style high-contrast desaturated-vivid grade, blue-versus-orange, speed-ramp slow-motion, hard rim light, backlit haze"),
    "wongkarwai": ("Wong Kar-wai", "Wong Kar-wai-style neon practical light, saturated reds and golds, step-printed motion smear, dreamy melancholy"),
    "malick": ("Malick", "Malick-style natural magic-hour light, wide-angle, restless drifting Steadicam, luminous naturalism"),
    "lubezki": ("Lubezki", "Lubezki-style available light, long unbroken take, roving Steadicam, luminous golden-hour, deep continuous space"),
    # abstracted from screenplay-structure/director-signatures (SFW; sequence/arc looks)
    "coen": ("Coen", "Coen-style locked level near-symmetry, dead-center framing, flat even bright daylight key, naturalistic muted palette, deadpan unflinching holds"),
    "pta": ("Paul Thomas Anderson", "PTA-style long continuous Steadicam follow, warm period-naturalistic palette, soft practical sources, shallow focus, slow psychological push-in"),
    "tarantino": ("Tarantino", "Tarantino-style warm-saturated retro film grain, lived-in interiors, patient locked two-shots, low container-POV angles, pools of practical light"),
    "bong": ("Bong Joon-ho", "Bong-style eye-level near-symmetry of unequal parties, vertical staircase geometry, layered deep-focus depth, cool architectural vs warm cramped spaces, rain-slicked surfaces"),
    "gerwig": ("Gerwig", "Gerwig-style dual-timeline temperature coding — warm golden past vs cool desaturated present, ensemble medium-wide group framing, naturalistic practical warmth"),
}

COLOR_GRADES = {
    "teal_orange": ("Teal & orange", "teal-pushed shadows, warm amber skin, complementary contrast, glossy highlights"),
    "bleach_bypass": ("Bleach bypass", "bleach bypass, desaturated, crushed inky blacks, harsh silver highlights, heavy contrast"),
    "technicolor": ("Technicolor", "three-strip Technicolor, ultra-saturated primary reds greens golds, high contrast, glossy vibrance"),
    "wes_pastel": ("Wes Anderson pastel", "flat pastel palette, cotton-candy pink, butter yellow, regal purple, low contrast, storybook tones"),
    "br2049": ("Blade Runner 2049", "amber-orange haze, blue-green slate tones, neon magenta accents, off-white desaturated midtones, deep contrast"),
    "sicario_earth": ("Sicario earth", "desaturated earth tones, dusty tan and olive, muted naturalism, sunbaked neutral grade"),
    "wkw_warm": ("Wong Kar-wai warm", "lush saturated reds, warm tungsten golds, deep greens, moody blacks, nostalgic warmth"),
    "fincher_cold": ("Fincher cold", "desaturated, cold sickly green-yellow tint, muted amber, crushed blacks, controlled contrast"),
    "drive_neon": ("Drive neon", "neon pink and electric blue, magenta and cyan glow, deep blacks, high-contrast nocturne"),
    "matrix_green": ("Matrix green", "monochromatic green tint, green-shifted spectrum, desaturated non-green hues, cool contrast"),
    "furyroad": ("Fury Road", "hyper-saturated orange sand, vivid stylized teal sky, extreme complementary contrast"),
    "moonlight": ("Moonlight", "rich blue and neon magenta, luminous dark skin tones, blue-lifted blacks, bright highlight glint"),
    "amelie": ("Amélie", "saturated warm grade, vivid red and amber gold, pushed green, teal-shifted blues, storybook glow"),
    "obrother_sepia": ("O Brother sepia", "sepia-golden grade, drained greens, faded sun-beaten yellows, dusty antique warmth, low saturation"),
    "joker": ("Joker sickly", "sickly green-yellow cast, sodium-vapor green-orange streetlight, muted grimy palette, low-key"),
    "euphoria": ("Euphoria neon gel", "expressionist neon gels, magenta purple and blue wash, warm-cool contrast, colored-light pools"),
    "day_for_night": ("Day-for-night", "day-for-night grade, cool blue moonlight cast, underexposed midtones, added contrast"),
    "golden_split": ("Golden-hour split-tone", "warm amber highlights, cool blue shadows, soft glow, gentle filmic contrast"),
}

FINISH_FX = {
    "grain35": ("35mm grain", "organic 35mm film grain, soft contrast roll-off"),
    "grain16": ("16mm grain", "heavy 16mm film grain, slightly soft, documentary texture"),
    "super8": ("Super-8", "Super 8 aesthetic, fine grain, soft vintage patina"),
    "halation": ("Halation bloom", "subtle halation around highlights, warm red bloom"),
    "filmic": ("Filmic combo", "film grain overlay, subtle edge vignette, natural film texture"),
    "anamorphic_flare": ("Anamorphic streak", "anamorphic horizontal blue streak flares"),
    "chroma_ab": ("Chromatic aberration", "subtle chromatic aberration, color fringing at edges"),
    "vignette": ("Vignette", "subtle vignette, darkened corners"),
    "lens_flare": ("Lens flare", "cinematic lens flare, light streaks across frame"),
    "bokeh": ("Bokeh", "soft creamy bokeh, blurred background highlights"),
    "light_leaks": ("Light leaks", "intentional light leak, amber and red wash across frame"),
    "god_rays": ("God-rays", "volumetric god rays, light beams through haze"),
    "haze": ("Atmospheric haze", "subtle atmospheric haze, volumetric mist, depth fog"),
    "bloom": ("Bloom / glow", "soft bloom, glowing highlights, light diffusion"),
    "crushed_blacks": ("Crushed blacks", "crushed blacks, heavy contrast, deep shadows"),
    "sepia": ("Sepia / mono", "sepia tone, warm monochrome wash"),
    "slowmo": ("Slow-motion", "slow motion, smooth weighted movement"),
    "motion_blur": ("Motion blur", "natural motion blur, 180-degree shutter"),
    "light_trails": ("Light trails", "long-exposure light trails, streaking motion paths"),
    "vhs": ("VHS decay (best-effort)", "VHS aesthetic, tracking lines, scanlines, color bleed"),
}


# Reference films per overlay — shown in the UI so the user picks by look, not name.
DIRECTOR_REF = {
    "deakins": "Blade Runner 2049 · 1917",
    "fincher": "Se7en · Gone Girl",
    "villeneuve": "Dune · Sicario",
    "kubrick": "2001 · The Shining",
    "nolan": "Dunkirk · Oppenheimer",
    "snyder": "300 · Man of Steel",
    "wongkarwai": "In the Mood for Love",
    "malick": "The Tree of Life",
    "lubezki": "The Revenant · Birdman",
    "coen": "Fargo · No Country for Old Men",
    "pta": "There Will Be Blood · The Master",
    "tarantino": "Pulp Fiction · Reservoir Dogs",
    "bong": "Parasite · Snowpiercer",
    "gerwig": "Lady Bird · Little Women",
}
COLOR_REF = {
    "teal_orange": "blockbuster", "bleach_bypass": "Se7en",
    "technicolor": "Wizard of Oz", "wes_pastel": "Grand Budapest",
    "br2049": "Blade Runner 2049", "sicario_earth": "Sicario",
    "wkw_warm": "In the Mood for Love", "fincher_cold": "Se7en · Gone Girl",
    "drive_neon": "Drive", "matrix_green": "The Matrix",
    "furyroad": "Mad Max: Fury Road", "moonlight": "Moonlight",
    "amelie": "Amélie", "obrother_sepia": "O Brother",
    "joker": "Joker", "euphoria": "Euphoria",
    "day_for_night": "convention", "golden_split": "warm split-tone",
}


def _overlay_tokens(table: dict, key: str | None) -> str:
    row = table.get(key) if key else None
    return row[1] if row else ""


def _overlay_info(table: dict, refs: dict | None = None) -> list[dict]:
    refs = refs or {}
    return [
        {"id": k, "label": v[0], "tokens": v[1], "ref": refs.get(k, "")}
        for k, v in table.items()
    ]


def director_tokens(key: str | None) -> str:
    return _overlay_tokens(DIRECTOR_LOOKS, key)


def color_tokens(key: str | None) -> str:
    return _overlay_tokens(COLOR_GRADES, key)


def fx_tokens(key: str | None) -> str:
    return _overlay_tokens(FINISH_FX, key)


def director_info() -> list[dict]:
    return _overlay_info(DIRECTOR_LOOKS, DIRECTOR_REF)


def color_info() -> list[dict]:
    return _overlay_info(COLOR_GRADES, COLOR_REF)


def fx_info() -> list[dict]:
    return _overlay_info(FINISH_FX)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("packs:", ", ".join(list_packs()))
        print("usage: packs.py <pack> [--no-realism]")
        raise SystemExit(0)
    nm = sys.argv[1]
    rl = "--no-realism" not in sys.argv[2:]
    if resolve(nm) not in PACKS:
        print(f"unknown pack '{nm}'. known: {', '.join(list_packs())}")
        raise SystemExit(2)
    print(f"# pack: {PACKS[resolve(nm)]['label']}  (seedance genre={seedance_genre(nm)})")
    print(f"STYLE:    {pack_suffix(nm, rl)}")
    print(f"NEGATIVE: {pack_negatives(nm, rl)}")
