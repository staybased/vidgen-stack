---
name: cinematography
description: >-
  Reference knowledge base for real-world cinematography craft and how it maps to
  AI video/image generation. Use when the user asks about camera hardware or
  bodies (ARRI/RED/Sony/film), sensors, dynamic range, ISO, shutter, bit depth,
  RAW/log; lenses and optics (focal length, anamorphic vs spherical, f/T-stop,
  depth of field, bokeh, flare, named lens families); exposure, ND filters,
  metering; frame rate and motion (24/48/120 fps, 180-degree shutter, motion blur,
  slow-mo, time-lapse, stop-motion); film stocks, gauges, grain, halation, the
  35mm default; color science and grading (Kelvin/white balance, color spaces,
  LUTs, Kodak 2383 print emulation, teal-orange, bleach bypass, day-for-night);
  lighting (three-point, Rembrandt, ratios, practicals, gels, chiaroscuro, CRI);
  camera movement and support (dolly, crane, Steadicam, gimbal, dolly-zoom,
  whip-pan, drone); composition and framing (shot sizes, aspect ratios, rule of
  thirds, 180-degree line, Dutch angle, depth); crew roles and the
  capture-to-finish pipeline; and genre/era/DP signature looks (noir, neon-noir,
  teal-orange, Deakins, Villeneuve, Wong Kar-wai, Fincher, Kubrick, Malick,
  Snyder). Also use to ground or correct cinematography vocabulary, and to support
  the vidgen-studio video tool (chip axes, defaults, token mappings). Each module
  ends with an AI-prompt-token section flagging what Seedance/Kling/Veo/Sora
  honor, distort, or ignore. Detail lives in the 12 modules; pair with the
  video-prompting skill for prompt assembly.
---

# Cinematography

A 12-module reference decomposing real film craft — the camera, the glass, the
light, the grade, the move, the frame — into facts plus the AI-prompt tokens that
actually steer text-to-video models. This skill is the **craft knowledge**;
`video-prompting` is the **prompt-assembly craft**. They pair: look up *why* a
choice reads a certain way and *which token lands* here, then assemble the prompt
there.

## The 12 modules

| Module | Covers |
|---|---|
| [cameras-sensors.md](cameras-sensors.md) | Sensor formats, dynamic range/latitude, native & dual-native ISO, shutter type, bit depth, RAW vs log vs baked, notable bodies (ARRI/Sony/RED/Blackmagic/film) and what each implies |
| [lenses-optics.md](lenses-optics.md) | Focal length, prime vs zoom, anamorphic vs spherical, f-stop vs T-stop, depth of field, bokeh, breathing, flare, vignette, aberration, named lens families (Cooke/Panavision/Zeiss/Helios/Atlas) |
| [exposure.md](exposure.md) | Exposure triangle, ISO/EI & dual-base, exposing for log/RAW (ETTR, highlight protection), ND/IRND filtration & IR pollution, false color/zebras/waveform metering, high-key vs low-key |
| [motion-framerate.md](motion-framerate.md) | Capture/playback cadence (24–240 fps), 180-degree shutter rule & shutter-angle chart, motion blur, over/undercrank & conform, slow-mo vs speed ramp, judder/strobing, time-lapse/hyperlapse, stop-motion on twos |
| [film-stocks-formats.md](film-stocks-formats.md) | Film gauges (8/16/35/65/IMAX), Kodak Vision3 & other stocks, grain/halation/gate-weave artifacts, the 35mm cinematic default, digital-vs-film tells |
| [color-grading.md](color-grading.md) | Kelvin & white balance, color spaces/gamuts, log/RAW/ACES encoding, LUTs & Kodak 2383 print emulation, DI & lift-gamma-gain, secondaries, named looks with recreation recipes |
| [lighting.md](lighting.md) | Light properties (hard/soft, direction), three-point & motivated lighting, named portrait patterns, lighting ratios, high/low key, practicals, color temp & gels, fixtures, CRI/TLCI/SSI, chiaroscuro |
| [camera-movement.md](camera-movement.md) | Every move (rotational, translational, stabilized/body-borne, compound/specialty), what each conveys, the rig that makes it, a dramatic cheat-sheet, gear-to-move map |
| [composition-framing.md](composition-framing.md) | Shot sizes, aspect ratios, rule of thirds/headroom/leadroom, centered composition, 180-degree line & screen direction, depth/layering, Dutch angle, framing for scope vs vertical |
| [crew-workflow.md](crew-workflow.md) | Crew roles (director, DP, operator, 1st/2nd AC, gaffer, key grip, DIT, editor, colorist) and the capture-to-finish pipeline, with production-register → prompt-token mapping |
| [genre-era-signatures.md](genre-era-signatures.md) | Iconic looks (noir, 70s/80s, neon-noir, teal-orange, doc/vérité, music video) and signature DPs/directors as reproducible lens+light+capture+grade+movement stacks |
| [ai-video-mapping.md](ai-video-mapping.md) | The cross-cutting map: which terms each model renders/distorts/ignores, per-model phrasing & structure (Veo/Kling/Sora/Seedance), negative-prompt craft, full craft→token table |

## How to use

- **Look up one concept** → open the single module above; each is self-contained
  and ends with an *AI-prompt tokens* section flagging the named term, a
  plain-language clause, and whether models **render / distort / ignore** it.
- **Translate craft to a prompt** → start in `ai-video-mapping.md` (the
  cross-cutting per-model map), then pull specific tokens from the topic module.
- **Ground or correct vocabulary** → the body of each module is fact-checked and
  source-cited; use it to fix loose terms (e.g. "cinematic" is not a camera
  instruction; f-stop ≠ T-stop; perspective comes from distance, not focal length).
- **Don't max every axis.** Realism is *believable*, not *maximal* — 4–6 strong
  tokens on the axes that matter beat 20 weak ones (mirrors `video-prompting`'s
  realism spine).

## How it pairs with `video-prompting`

| This skill (`cinematography`) | `video-prompting` |
|---|---|
| The **craft facts** — what each camera/lens/light/grade/move *is* and *conveys* | The **prompt formula** — order, anchoring, consistency, negatives, presets |
| The **token → model behavior** map (render/distort/ignore) per concept | The **assembly** — which model, what syntax, Chinese-native lever, cheap-first |
| `realism.md` axes' *underlying physics* (why pores/halation/parallax sell real) | `realism.md` / `genre-packs.md` — the drop-in suffixes & swappable look packs |

Use this skill to **decide and justify** a cinematographic choice; use
`video-prompting` to **write the prompt that delivers it**. For the vidgen-studio
tool, this knowledge base is the source of truth for chip axes (shot size, lens,
move, shutter look, stock), the 35mm-film default, and the per-model token routing
already wired through `packs.py` / `chips.py` / `prompt_build.py`.
