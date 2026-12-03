---
name: spatial-audio
description: >-
  The SOUND layer for multi-shot AI video and the third leg of the spatial
  trilogy. Consumes `spatial-architect`'s locked geometry and `spatial-engineer`'s
  shot-manifest.json and PLACES the soundfield in that same locked space: it
  computes ROOM ACOUSTICS (RT60/reverb character) from the set's dimensions +
  surface materials via the Sabine equation, derives per-shot SOUND PERSPECTIVE
  (close-up = dry/intimate, wide = roomy/distant) from camera distance + shot
  size, builds a DIEGETIC / OFF-SCREEN / SCREEN-DIRECTION map (off-frame sources,
  panning that tracks on-screen motion, the audio 180-rule), locks a continuous
  room tone + ambience bed across a set's shots, and emits a paste-ready
  prompt-injection block for native-audio video models. Default path is FREE and
  LOCAL (numpy + stdlib reverb math, optional ffmpeg) and NEVER burns Higgsfield
  credits; `generate_audio` is an opt-in, credit-flagged exception. Use when the
  user says "sound design this", "sound bible", "what should this scene sound
  like", "room tone", "add the audio layer", "reverb for this set", "spatial
  audio", "how should this room sound", or wants audio that matches the geometry.
  Runs AFTER `spatial-architect` + `spatial-engineer`, alongside/before
  `video-prompting`/`seedance-director`, feeding `video-editing` for the post mix.
  Owns the SOUNDFIELD; `spatial-architect` owns WHERE-in-words, `spatial-engineer`
  owns BUILD+RENDER. Outputs a `sound-bible-<slug>.md` (+ an optional free local
  ambience/reverb bed).
---

# Spatial Audio

A stone temple courtyard and a carpeted bedroom must SOUND different — and that
difference is not a vibe, it is **computable from the same geometry the set was
built from**. The courtyard rings; the bedroom is dead. Give both scenes the same
flat "footsteps, wind, ambient" SFX list and they collapse into the same
undifferentiated mush — the audio equivalent of the sofa teleporting frame to
frame. The cause is identical to the geography drift `spatial-architect` fixes:
**the acoustic facts were guessed per prompt instead of derived from one locked
model.**

> **A flat SFX list describes sound; a soundfield places it.** Audio is not a
> bolt-on. It CONSUMES the architect's Set Sheet (dimensions + materials) and the
> engineer's shot-manifest (camera position, the ONE move, FG/MG/BG) and turns
> them into reverb, perspective, panning, and off-screen sources that agree —
> numerically — with the set you can see. That is the whole reason audio belongs
> in this trilogy.

`spatial-architect` owns WHERE in words. `spatial-engineer` owns BUILD + RENDER.
This owns the **SOUNDFIELD** that fills the same locked space. They are three
orthogonal locks on one place: architect designs WHERE, engineer builds + shoots
it, **audio fills it.**

## The dual-layer principle (inherited from both siblings)

Video and audio models **cannot parse RT60 seconds, dB, Hz, or pan degrees**. They
*can* honor named acoustic WORDS: "distant echoing footsteps on stone," "dry
intimate breath up close," "warm crackle from behind," "a long bright stone
reverb." So this skill runs two layers at once, exactly as the architect does:

```
  LAYER A — INTERNAL MODEL (precise; for the human; never shipped)
  RT60 per band (s) + pre-delay (ms) + abar absorption + pan degrees + dB levels,
  computed from dims + materials (Sabine) and from camera.position vs source pos
        │  the numbers are what keep the WORDS consistent shot-to-shot
        ▼  TRANSLATE
  LAYER B — PROMPT-FACING LANGUAGE (shipped; what the model honors)
  "long bright stone-courtyard reverb; warm brazier crackle from the background;
   footsteps present and dry, growing more reverberant as she walks away; dusk
   wind; faint road murmur off-screen behind camera through the gate."
```

Maintaining Layer A is the ONLY reason Layer B stays consistent across cuts. Ship
the numbers and the model ignores them; guess the words per shot and the room's
size drifts by shot 5.

## The geometry -> acoustics spine (the centerpiece)

This is why audio is in the trilogy. Reverb is **derived, not chosen**, from the
Set Sheet via the Sabine equation:

```
  RT60 = 0.161 * V / (S * abar)          [Sabine, live rooms]
  RT60 = 0.161 * V / (-S * ln(1 - abar)) [Eyring, dead rooms, abar >= 0.2]

  V    = room volume (m^3)            from dimensions
  S    = total interior surface (m^2) from dimensions
  abar = sum(S_n * alpha_n) / S        area-weighted absorption from MATERIALS
```

The constant 0.161 = 55.3/c at ~20 C. Bigger volume -> longer RT60 + longer
pre-delay (`pre-delay_ms ~= 2*d/343*1000`, d = source-to-nearest-wall). Harder/
smoother materials (stone, glass, marble) -> low absorption -> long, BRIGHT
reverb; soft/porous (carpet, curtains, bedding) -> high absorption -> short, DARK,
dry. **Open-air / missing walls are an APERTURE, not a perfect absorber** — most
energy reflects off the enclosing stone many times before escaping upward, so a
roofless stone courtyard still rings (~1.5-2.5 s), but drier-upward than a sealed
hall of the same size (~3-4 s). That open-vs-roofed contrast is a real signature,
not decoration. Full table + worked numbers in
`reference/acoustics-from-geometry.md`; the runnable derivation is
`templates/room-acoustics.py`.

The payoff: the AI/recorded-dry dialogue gets reverb-MATCHED to the computed RT60
(convolve it with the room's impulse response) so the voice belongs in the set. A
dry voice in a stone courtyard reads as fake; matching the ~1.8 s bright tail makes
it real.

## The build-method ladder (default to what runs here)

Full detail + the env scan in `reference/model-audio-support.md`. Short version:

| Tier | Path | Cost | When |
|---|---|---|---|
| **DEFAULT** | the `sound-bible-<slug>.md` SPEC + prompt-injection WORDS for native-audio video models | **$0** | every set, every shot — the words path works everywhere |
| **DEFAULT** | LOCAL bed: `room-acoustics.py` (numpy + stdlib `wave`) -> RT60 + IR + dry.wav/wet.wav; ffmpeg `aecho`/`afir`/`pan`/`amix`/`loudnorm` for the assembled bed | **$0, local** | when the model is silent, or you want a real spatial mix |
| native | audio produced BY the video gen (Veo 3.1 / Sora 2 / Kling 3.0 / Seedance 2.0 / Runway Gen-4 …), fed by our injection block | **already 'video' spend the human triggers** | the human's existing video generation carries the audio |
| opt-in | ElevenLabs VO / fal ThinkSound / Higgsfield `generate_audio` / `dubbing` / `voice_change` | **costs credits** | only on a human yes; the skill STOPS at the spec, never auto-fires |

> **Lead with the words + the free local bed.** They cost nothing and work
> everywhere. Treat paid generation as the opt-in top of the ladder, exactly as
> `spatial-engineer` treats `generate_3d`.

## Per-shot sound perspective (the cross-link to the engineer's camera)

Mic distance MATCHES shot size — the same per-shot rule the engineer's lens word
encodes. As a shot widens, sound gets distant and roomy; as it pushes in, dry and
intimate. Read it straight from `shot-manifest.json`:

| Shot size / lens word | direct:reverb | Prompt-facing audio words |
|---|---|---|
| close-up / tight | high (dry, present) | "dry, intimate, present, minimal reverb, breath audible" |
| medium / normal | balanced | "natural room presence, moderate reverb" |
| wide / establishing | low (wet, distant) | "distant, reverberant, roomy, ambience forward" |

FG/MG/BG depth sets the same dry/wet + level split per source: FG = loud + dry, BG
= quiet + reverberant. And **the move is two audio states** — the engineer's
first/last FRAME pair has an audio twin: a moving camera/subject = a START state
(pan-from, near/far level) + an END state, computed from `move.start_pos`/
`move.end_pos`. A push-in that follows a figure from behind goes from present to a
touch drier as she nears the wall; a figure walking away goes present -> more
reverberant. Detail in `reference/sound-design.md`.

## The diegetic / off-screen / screen-direction map

- **Diegetic vs non-diegetic.** Diegetic (dialogue, footsteps, the brazier, wind)
  exists in the world and MUST obey the room's acoustics — reverb-matched, panned,
  perspective-correct. Non-diegetic (score, VO) ignores the room: dry, centered,
  ducked under dialogue. Reverb-match ONLY the diegetic layer.
- **Off-screen sound** implies space beyond the frame, derived from the Set
  Sheet's apertures: the gate the figure came from, the road behind camera. Pan it
  toward the off-frame geography in the locked floor plan.
- **The audio 180 / screen-direction.** A source screen-left pans left; a mover
  crossing L->R sweeps the field L->R; respect the SAME axis the picture uses so
  left/right never flips on a cut. **Dialogue stays anchored center** for
  intelligibility even when the speaker is off-center; hard panning is for SFX and
  ambience. This is the audio twin of the architect's light-direction lock: lock
  where each diegetic source sits and restate it every shot (key-light ->
  key-sound).
- **Room tone / continuity lock.** Every location needs one continuous low-level
  ambient bed that runs under everything, pinned across the set's shots, with the
  room's reverb baked in. Only the named mover moves; the bed stays pinned. The
  set-defining acoustic phrase pastes VERBATIM into every shot — paraphrase = drift.

## Prompt-injection format — before / after (with an honest support note)

The block is one or two sentences, **front-loaded** (acoustic facts in the first
20-30 words), plain-English negatives inline (never `--no music` — flag negatives
are ignored), dropped into **layer 7 (AUDIO)** of the `seedance-director` 8-layer
assembly / the `[AUDIO]` slot of the `video-prompting` universal formula. Use the
native-audio syntax: `Name says: "..."` (the colon = speak the exact words + lip-
sync + suppress subtitles; keep each line <= ~8 s), `SFX:` / parentheticals,
`Ambient:` for the bed.

**BEFORE (freehand — flat, drifts):**

> Footsteps, wind, some atmospheric reverb. Birds. It sounds like a temple.

Problems: no perspective (every shot sounds the same), no pan/off-screen, no
specified reverb (room size drifts), generic "atmospheric" yields generic noise,
no verbatim lock.

**AFTER (spatial-audio injection block, S2 of the courtyard):**

> *Audio anchor:* long bright stone-courtyard reverb; warm brazier crackle pinned
> in the background-center; her footsteps on stone flagstones present and dry,
> growing slightly more reverberant as she walks away from camera; soft dusk wind;
> faint road murmur off-screen behind camera through the gate. `Ambient:` open-air
> dusk wind with settling birds. NO MUSIC, only the raw diegetic bed.

Every source is pinned and panned, the perspective is stated, the reverb is the
computed character, the negatives are inline. Paste it verbatim across the set;
only the figure's per-shot perspective changes.

> **Honest model-audio reality (2026):** native-synced audio is now the MAJORITY
> of hosted majors — Veo 3.1 (dialogue leader), Sora 2/Pro, Kling 3.0, Seedance
> 2.0, Vidu Q3, LTX-2.3, and Runway Gen-4 (added audio May 2026) generate
> dialogue/SFX/ambience from the prompt. The SILENT tier is now mostly OLDER
> versions and bare open-weights local diffusion video. **Verify per exact
> model+version, never per brand.** But even native-audio models take WORDS only —
> they do NOT take a true multichannel spatial mix, depth-accurate reverb, or
> precise pan automation. **Never promise frame-perfect spatial audio out of a
> hosted video gen.** Real panning/reverb/perspective is a LOCAL POST step
> (ffmpeg/CapCut). And **silence cannot be prompted into Seedance** (its ambient
> bed overrides "silence"); quiet beats are authored as POST instructions.

## The output

A `sound-bible-<slug>.md` (skeleton in `templates/sound-bible-template.md`):
acoustic profile (computed RT60 + character), per-shot sound perspective, the
diegetic/off-screen/screen-direction map, the continuity lock, and a per-shot
prompt-injection block. Optionally, a FREE LOCAL ambience/reverb bed from
`templates/room-acoustics.py` (dry.wav + wet.wav + an ffmpeg recipe) for
`video-editing` to sync in post. Worked end-to-end on the temple courtyard in
`reference/worked-example.md`.

## Where it sits in the pipeline

```
narrative-structure -> story-bible -> storyboard -> production-design
  -> SPATIAL-ARCHITECT     (WHERE, in words: grid + blocking + camera paths)
      -> SPATIAL-ENGINEER  (BUILD the set in 3D + RENDER control frames)
          -> SPATIAL-AUDIO ◄── you are here  (FILL the soundfield: RT60 + perspective + pan)
              -> video gen with native audio (fed the injection block)
                 OR a separate free local bed synced via video-editing
```

You receive the locked `spatial-bible-<slug>.md` and the locked
`shot-manifest.json` (keyed by `shot_id`) and add ONLY the soundfield — exactly as
the engineer adds only build + render. You do not redesign geometry or pick the
180-line.

## What it owns — and the boundaries

**Owns:** the acoustic model of the set (RT60/reverb character/absorption from
dims+materials), the per-shot sound perspective + pan + off-screen-source plan, the
verbatim sound-continuity-lock phrases (room tone + ambient bed), the audio
injection block for layer 7, and the FREE/LOCAL mix spec + bed.

**Does NOT own (hand these back):**

| Want to… | That's | not spatial-audio |
|---|---|---|
| design the floor plan / pick the 180-line / camera marks | `spatial-architect` | — |
| build / render the 3D set | `spatial-engineer` | — |
| write the picture prompt / pick model token order | `video-prompting` / `seedance-director` | — |
| describe materials / palette (you READ them for absorption) | `production-design` | — |
| decide beats / shot list / durations | `narrative-structure` / `storyboard` | — |
| run the final NLE mix / loudnorm pass | `video-editing` (you supply the spec it executes) | — |
| actually fire paid audio/video generation | the human (you stop at the spec + bed) | — |

## CREDIT SAFETY (a hard constraint, not a preference)

> **The acoustics-compute + ffmpeg/numpy assembly path is FREE and LOCAL and must
> NEVER burn Higgsfield credits.** Standing order on this box: Higgsfield credits
> are reserved for VIDEO + Soul-file generation ONLY. So:
>
> - Default audio = the `sound-bible` SPEC + the words-in-prompt block + the local
>   numpy/ffmpeg bed. $0. No Higgsfield call of any kind.
> - Audio that rides on a video the human ALREADY triggers (Veo/Sora/Seedance
>   native synced audio) is 'video' spend, not separate audio spend — fed by our
>   injection block.
> - `generate_audio` / `dubbing` / `voice_change` (Higgsfield), and paid
>   ElevenLabs / fal, are the ONE opt-in tier — they **cost credits**, so flag
>   them explicitly and get a human yes. The skill **STOPS at the spec + bed** and
>   never auto-fires a credit-charging gen; the human triggers any paid step.
> - Everything reaching a hosted model must be **SFW** — spell sound cues out in
>   plain English ("warm brazier crackle", not bare jargon) so they don't
>   false-trip the NSFW filter. No filter-bypass, ever.

## Failure modes it prevents

| Symptom | Diagnosis | Fix (this skill provides) |
|---|---|---|
| Every room sounds the same | reverb guessed, not derived | compute RT60 from dims+materials; ship the room's character words |
| Dry AI voice floats on top of the set | dialogue not reverb-matched | convolve dialogue with the room IR / match the computed RT60 |
| Footsteps stay dry as a figure walks away | no per-shot perspective | map shot size + FG/MG/BG to dry/wet; the move = two audio states |
| A source flips sides on a cut | pan re-guessed per shot | lock source direction; restate pan every shot (audio 180) |
| Dialogue unintelligible under SFX | hard-panned / wrong level | anchor dialogue center; SFX/ambience under it; level hierarchy |
| World feels empty / cuts feel abrupt | no continuous bed | one pinned room-tone/ambience bed across the set |
| Off-screen space ignored | sources only placed on-screen | place sources at the Set Sheet's apertures, panned off-frame |
| Promised spatial audio out of Veo/Seedance, didn't hold | hosted models take WORDS only | words-in-prompt path + LOCAL post mix for true pan/reverb |
| "Absolute silence" beat won't render | Seedance ambient bed overrides it | author quiet/silence as a POST (ffmpeg/CapCut) duck, not a prompt |
| `--no music` ignored | flag negatives don't work | plain-English inline ("NO MUSIC, only raw SFX") |
| Burned credits making a "bed" | called `generate_audio` for routine audio | free local numpy/ffmpeg is the default; gen is opt-in |
| Re-described the materials here | wrong skill | READ materials from `production-design`; don't re-author them |

## Mantras (parallel to the architect's and engineer's)

- **A flat SFX list describes sound; a soundfield places it** — derive, don't guess.
- **Reverb is computed, not chosen** — RT60 comes from the same dims+materials as the greybox.
- **The room is the gap between dry and wet** — match dialogue to the set's tail or the voice floats.
- **The move is two audio states** — pan-from/pan-to, near/far, mirroring the engineer's first+last frame.
- **The model holds no cut** — author perspective, pan, and the ambient bed into EVERY shot.
- **Free and local by default** — the bed never spends a credit; the human fires the gen.

## Pairs with

- **`spatial-architect`** (backward pointer) — supplies the Set Sheet (dims +
  apertures + light/atmosphere) the acoustics are derived from, and the per-shot
  blocking the perspective/pan come from. Build no soundfield without a locked
  bible.
- **`spatial-engineer`** (backward pointer) — supplies `shot-manifest.json`; you
  key your audio block by the SAME `shot_id` and read `camera.position`/`lookAt`,
  `move.start_pos`/`end_pos`, `blocking.screen_dir`/fg/mg/bg, `scale.room_m`,
  `light_lock`. Together the three legs lock one place from one source of truth.
- `production-design` — owns materials/palette; you READ its surfaces for
  absorption coefficients, you do not re-describe them.
- `seedance-director` — consumes your spatially-correct WORDS into layer 7 (AUDIO);
  it owns the prose phrasing + the silence-in-post gotcha, you supply the DATA.
- `video-prompting` — your block fills the `[AUDIO/dialogue]` layer of the
  universal formula; honor per-model native-audio reality from its `models.md`.
- `storyboard` — your per-shot output lands in its shot-list 'Audio / VO' column.
- `video-editing` — executes your mix spec (pan/level/reverb/duck) in CapCut/
  ffmpeg; `afir`/`aecho`/`pan`/`amix`/`loudnorm` is the free local backbone.
- `faceless-shorts` — its free edge-tts VO + `acrossfade` stitch lays your VO
  perspective + per-scene ambient under stock footage (zero credits).
- `higgsfield` / `fal-ai-media` / ElevenLabs — the opt-in, human-triggered paid
  generation tier; never auto-fired.
- **This COMPLETES the trilogy.** Architect designs WHERE, engineer builds + shoots
  it, **audio fills it.**
