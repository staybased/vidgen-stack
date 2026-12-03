# Sound Bible — <SET NAME>

> One sound bible = one location/set. Source of truth for the soundfield.
> Consumes the locked `spatial-bible-<slug>.md` (Set Sheet + blocking) and
> `shot-manifest.json` (keyed by shot_id). Downstream skills paste the
> prompt-injection blocks VERBATIM. Save as `sound-bible-<slug>.md`.
>
> CREDIT SAFETY: this file is a FREE/LOCAL spec. It does not fire any paid gen.
> The human triggers any `generate_audio`/ElevenLabs/fal step. Everything SFW.

## 1. Acoustic profile (computed, not chosen)

From the Set Sheet dims + materials (READ materials from `production-design`). Run
`templates/room-acoustics.py` to compute; paste the numbers here.

| Field | Value |
|---|---|
| Dimensions (L x W x H) | `__ x __ x __ m` |
| Volume V / Surface S | `__ m^3` / `__ m^2` |
| Surfaces (material : area) | `floor stone : 320 ; walls stone : 288 ; open roof : 320` |
| Mean absorption abar (mid) | `0.__` (Sabine if <0.2, Eyring if >=0.2) |
| **Headline RT60 (500 Hz-1 kHz)** | `__ s` |
| Pre-delay (first reflection) | `__ ms` |
| **Reverb character (the words that ship)** | size: `__` ; decay: `__ s` ; brightness: `bright/dark` ; liveness: `__` ; slap-back: `yes/no` |
| Open-air note | `roofless -> drier-upward than a sealed version (~__ s)` or `sealed` |
| ffmpeg bed recipe | `aecho=0.8:0.88:__|__:__|__` |

## 2. Continuity lock (paste VERBATIM into every shot)

- **Set-defining acoustic phrase:** `"<long bright stone-courtyard reverb; warm
  brazier crackle from the background; dusk wind>"`
- **Ambience bed (pinned, runs under all shots):** `Ambient: <open-air dusk wind
  with settling birds; faint distant road murmur>`
- **Source-direction lock (key-sound, restate every shot):** `brazier = background-
  center ; road = off-screen south/behind camera ; wind = diffuse`
- **Dialogue:** anchored CENTER for intelligibility; hard pan reserved for SFX/
  ambience.
- **Diegetic layer reverb-matched to the RT60 above; non-diegetic (score/VO) stays
  dry + centered + ducked.**

## 3. Per-shot sound perspective + pan map

One row per `shot_id` from `shot-manifest.json`. Perspective from shot size /
lens_word; pan from blocking.screen_dir + fg/mg/bg; the move = two audio states.

| shot_id | shot size / lens | Perspective (dry<->wet) | Subject sound | Pan | Off-screen source | Move audio (start->end) |
|---|---|---|---|---|---|---|
| `S1-…` | wide | distant, roomy | footsteps reverberant | center | road behind camera | static |
| `S2-…` | medium | present->more reverberant | footsteps dry->wetter | center | — | walks away: near->far |
| `S3-…` | normal/CU | dry, present | breath audible | center | — | static |
| `S4-…` | low push-in | present, closing | footsteps -> step on stone | center | — | push-in: present->drier |

## 4. Diegetic / off-screen / screen-direction map

| Source | Diegetic? | Position (from floor plan) | Pan | Reverb-matched? | Notes |
|---|---|---|---|---|---|
| dialogue | yes | follows subject | CENTER | yes (room RT60) | <= ~8 s lines |
| footsteps (Foley) | yes | subject | tracks subject | yes | on `<surface>` |
| brazier crackle | yes | background-center | center | yes | warm, pinned |
| wind | yes | diffuse | wide | partial | bed |
| road murmur | yes | off-screen south | toward south | distant | through the gate |
| score | NO | — | center/wide | NO | dry, ducked under dialogue |

## 5. Prompt-injection block (per shot, drops into layer 7 / [AUDIO])

Front-loaded, plain-English negatives inline, native-audio syntax. Paste verbatim;
only the per-shot perspective changes. Keep terse (Seedance 3200-char cap).

**<shot_id>:**

> *Audio anchor:* <set-defining acoustic phrase>; <subject sound + this shot's
> perspective>; <pan + off-screen source>. `Ambient:` <bed>. `SFX:` <discrete
> events>. `<Name> says: "<line, <=8s>"` (in a <delivery> voice). NO MUSIC, only
> the raw diegetic bed.

## 6. Mix spec (for `video-editing` post; quiet beats live HERE)

| Layer | Level vs dialogue | Reverb | Pan |
|---|---|---|---|
| dialogue | reference 0 (anchor) | room RT60 | center |
| SFX | at / just under | room RT60 | tracks source |
| ambience | -18 to -30 dB | partial | wide |
| score | ducked during speech | none | center |

- Loudness target: film ~ -24 LUFS integrated; streaming mux `loudnorm=I=-16:TP=-1.5`.
- Silence/quiet beats: duck the bed in CapCut/ffmpeg (Seedance can't render silence).
