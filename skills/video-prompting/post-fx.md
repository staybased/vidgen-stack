# Finish / FX layer

Post-production / after-effects **texture & effects** overlays — the finishing a
colorist/editor/VFX artist adds. Composes on top of a genre/color pack. **Keep to
1–3 FX tokens per prompt** (models truncate and muddy on overload). Sourced from a
post-FX research sweep (2026-06-19).

| Name | Promptable token (FX only) | Category | When |
|---|---|---|---|
| 35mm grain | `organic 35mm film grain, soft contrast roll-off` | film-texture | warm cinematic, period |
| 16mm grain | `heavy 16mm film grain, slightly soft, documentary texture` | film-texture | indie/doc, gritty |
| Super-8 | `Super 8 aesthetic, fine grain, soft vintage patina` | film-texture | flashback, nostalgia |
| Halation bloom | `subtle halation around highlights, warm red bloom` | film-texture | neon/window highlights, romantic |
| Print fade | `faded film print, vintage patina, muted dye colors` | film-texture | archival, decayed |
| Filmic combo | `film grain overlay, subtle edge vignette, natural film texture` | film-texture | universal "filmic finish" |
| Anamorphic streak | `anamorphic lens, horizontal blue streak flares` | optical | wide cinematic, neon/night |
| Chromatic aberration | `subtle chromatic aberration, color fringing at edges` | optical | retro/glitch, lo-fi |
| Vignette | `subtle vignette, darkened corners` | optical | focus attention, moody |
| Lens flare | `cinematic lens flare, light streaks across frame` | optical | sun/practical hits, epic |
| Tilt-shift | `tilt-shift, shallow miniature focus plane` | optical | cityscape/aerial, toy world |
| Bokeh | `soft creamy bokeh, blurred background highlights` | optical | portrait/CU, dreamy |
| VHS decay | `VHS aesthetic, tracking lines, scanlines, color bleed` | analog ⚠ | retro/horror/dreamcore |
| CRT phosphor | `CRT scanlines, phosphor glow, slight screen curvature` | analog ⚠ | retro tech, cyberpunk UI |
| Datamosh | `datamosh, pixel-bleed smearing, motion vector tearing` | analog ⚠ | glitch art, transition |
| Glitch | `glitch art, RGB shift, digital distortion, pixel tears` | analog ⚠ | cyberpunk, error-aesthetic |
| Light leaks | `intentional light leak, amber and red wash across frame` | light | nostalgia, organic transitions |
| God-rays | `volumetric god rays, light beams through haze` | light | forests/windows, mystical |
| Atmospheric haze | `subtle atmospheric haze, volumetric mist, depth fog` | light | landscapes, layered depth |
| Bloom / glow | `soft bloom, glowing highlights, light diffusion` | light | dream/neon, ethereal |
| Crushed blacks | `crushed blacks, heavy contrast, deep shadows` | contrast | noir/low-key, punchy |
| Cross-process | `cross-process look, green-magenta casts, high contrast` | contrast | edgy/fashion, surreal |
| Sepia / mono | `sepia tone, warm monochrome wash` | contrast | period/memory, antique |
| Speed ramp | `speed ramp, fast-to-slow motion with motion blur` | motion | action beats, emphasis |
| Slow-motion | `slow motion, 120fps look, smooth weighted movement` | motion | impact/emotion moments |
| Motion blur | `natural motion blur, 180-degree shutter` | motion | fast subjects, kinetic realism |
| Light trails | `long-exposure light trails, streaking motion paths` | motion | traffic/night/neon |
| Time-lapse | `time-lapse, accelerated motion, drifting clouds` | motion | skies/cities, passage of time |
| Double exposure | `double exposure, blended overlapping imagery` | film-texture | poetic, conceptual, dreamlike |

## What AI video models actually render vs ignore
- **Reliable (continuous, baked-in):** grain, halation, anamorphic flares, bloom,
  vignette, motion blur — these align with the model's lens/film simulation. Safe
  composable overlays.
- **Works but weak — prompt the CAUSE not the effect name:** slow-mo, speed ramps,
  light trails, god-rays, day-for-night land better as physics (`fast-moving light
  source`, `long-exposure aesthetic`, `moonlight tint`) than editorial jargon.
- **⚠ Fights the model — VHS / datamosh / glitch / CRT / hard scanlines:** modern
  models enforce temporal coherence and suppress tearing/flicker, so analog-decay
  tokens render faint, inconsistent, or flickery. Generate "analog from the start"
  (use the `analoghorror`/`retro80s` packs) or do these as a real post-pass.
- **Newer models (Seedance 2.0) reward concrete embedding over effect-stacking:**
  `subtle Kodak Portra 400 grain` beats `film grain, cross-process, gate weave`.
  Tie the texture to a specific lens/stock/light cue; keep to 1–3 tokens.

---
*Composes with `genre-packs.md`, the director-signature packs, and
`color-grades.md`. Spine: `realism.md`.*
