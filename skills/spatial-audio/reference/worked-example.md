# Worked Example — Temple Courtyard (the trilogy's third leg)

The architect designed this courtyard in words; the engineer built it in 3D and
rendered the control frames; **this fills the soundfield in the SAME locked space.**
Same 20 x 16 m stone courtyard, same shrine/well/gate/brazier, same hooded
traveler walking gate(S) -> shrine(N), same 4 shots S1-S4, same `light_lock`. We
add only the SOUND layer.

## 1. Acoustic profile (computed, not chosen)

From the Set Sheet: 20 m (E-W) x 16 m (N-S) x 4 m walls, stone floor + walls,
**open roof.** Run `python3 templates/room-acoustics.py`:

```
=== ROOM: temple courtyard (stone, open-roof) ===
dims 20.0 x 16.0 x 4.0 m   V = 1280 m^3   S = 928 m^2   mean alpha = 0.124
HEADLINE RT60 (500 Hz-1 kHz mid): 1.80 s
pre-delay (first reflection)    : 47 ms
size: large room / hall | decay: 1.80 s | brightness: bright | slap-back: yes
ffmpeg recipe: aecho=0.8:0.88:47|89|103:0.42|0.29|0.23
```

**Reverb character (the words that ship):** a long, bright stone-courtyard reverb
(~1.8 s), early reflections quiet enough to read large, a distinct far-wall slap-
back off the stone, ~47 ms pre-delay. Because the roof is open, the field is
drier-upward than a sealed stone hall of these dims would be (~7 s) — present but
not oppressive. This is the courtyard's acoustic signature, derived from the same
dims+materials the greybox was built from.

## 2. Continuity lock (paste VERBATIM every shot)

- **Set-defining acoustic phrase:** "long bright stone-courtyard reverb; warm
  brazier crackle from the background-center; soft dusk wind"
- **Ambience bed (pinned):** `Ambient:` open-air dusk wind with settling birds;
  faint distant road murmur beyond the gate
- **Source-direction lock:** brazier = background-center (north); road = off-screen
  south / behind camera (through the gate); wind = diffuse. Mirrors the picture's
  `light_lock` (warm key from the north/brazier).
- Diegetic layer reverb-matched to the 1.8 s tail; no score (or, if any, dry +
  centered + ducked).

## 3. Per-shot sound perspective (S1 wide ... S4 push-in)

Perspective read from each shot's lens_word + position in `shot-manifest.json`; the
move = two audio states from `move.start_pos`/`end_pos`.

| shot | camera (manifest) | perspective | footsteps | move audio |
|---|---|---|---|---|
| **S1-establish** | gate, low + wide, static | distant, roomy — ambience forward | reverberant on stone, far | static; figure recedes screen-center |
| **S2-approach** | mid, eye-level, slow push-in/follow | present, opening into the room | dry+present -> slightly wetter as she walks away | near->far over the shot |
| **S3-look** | well, eye-level, normal, static | natural room presence, intimate | she stops; cloth + breath audible, dry | static; gaze up to the shrine |
| **S4-reach** | well, low, slow push-in to shrine | present, closing on the steps | footsteps -> a single stone step | present -> a touch drier as she nears the wall |

## 4. Diegetic / off-screen / screen-direction map

| Source | Diegetic? | Position | Pan | Reverb-matched |
|---|---|---|---|---|
| footsteps (Foley) | yes | the figure, screen-center | center (she's on-axis) | yes — bright stone |
| brazier crackle | yes | background-center (north) | center | yes |
| dusk wind | yes | diffuse | wide | partial |
| settling birds | yes | off-frame, high | wide / slight L | distant |
| road murmur | yes | off-screen south, behind camera, through the gate | toward south (rear) | distant, gate-filtered |
| cloth / breath (S3) | yes | the figure | center | yes |
| score | NO (none here) | — | — | — |

**Panning notes:** the figure is on the axis of action (gate->shrine), so she stays
screen-center and her footsteps stay CENTER across all four cuts — no side-flip.
The road is the one strong off-screen source: panned to the rear/south because the
floor plan puts the gate (and the road beyond) behind every camera. Dialogue
(if any) stays centered; only wind/birds/road get width.

## 5. Prompt-injection blocks (per shot, layer 7 / [AUDIO])

**S1-establish (wide, distant):**

> *Audio anchor:* long bright stone-courtyard reverb, ambience forward; warm
> brazier crackle from the background-center; her footsteps reverberant and
> distant on stone flagstones as she steps in at the gate. `Ambient:` open-air
> dusk wind with settling birds, faint road murmur off-screen behind camera
> through the gate. NO MUSIC, only the raw diegetic bed.

**S2-approach (present, follows from behind):**

> *Audio anchor:* long bright stone-courtyard reverb; warm brazier crackle from
> the background-center; her footsteps on stone present and dry, growing slightly
> more reverberant as she walks away from camera toward the shrine; soft dusk
> wind. `Ambient:` open-air dusk wind with settling birds. NO MUSIC, only raw SFX.

**S3-look (intimate, static):**

> *Audio anchor:* long bright stone-courtyard reverb; she stops at the well — cloth
> rustle and a quiet breath, dry and present; warm brazier crackle from the
> background-center; soft dusk wind. `Ambient:` open-air dusk wind with settling
> birds. NO MUSIC.

**S4-reach (present, closing on the steps):**

> *Audio anchor:* long bright stone-courtyard reverb; her footsteps on stone
> present and steady, ending on a single stone step onto the shrine base; warm
> brazier crackle louder as she nears it, background-center. `Ambient:` open-air
> dusk wind with settling birds. NO MUSIC, only raw SFX.

## 6. The free ffmpeg / numpy bed (zero credits)

**Numpy/stdlib path (always works, no installs):**

```bash
python3 templates/room-acoustics.py --out-dir ./court-bed
# -> court-bed/dry.wav (1.60 s) + court-bed/wet.wav (~4.33 s, the 1.80 s tail)
```

`wet.wav` is audibly longer than `dry.wav` — that gap IS the courtyard. Use
`wet.wav` as the room's reverb signature; convolve recorded/AI dialogue or Foley
with the same IR to make them belong in the set.

**ffmpeg path (optional production):**

```bash
# slap + early reflections derived from the geometry (47 ms pre-delay)
ffmpeg -i footsteps_dry.wav -af "aecho=0.8:0.88:47|89|103:0.42|0.29|0.23" footsteps_wet.wav
# build the bed: footsteps (dry-ish) under wind/road, per the level hierarchy
ffmpeg -i footsteps_wet.wav -i wind.wav -i road.wav -filter_complex \
  "[2]pan=stereo|FL=0.3*c0|FR=0.3*c0[road]; \
   amix=inputs=3:weights=1 0.4 0.25:duration=longest" court_bed.wav
# normalize for delivery, then mux onto the rendered/generated picture
ffmpeg -i court_bed.wav -af loudnorm=I=-16:TP=-1.5 court_bed_norm.wav
ffmpeg -i S1.mp4 -i court_bed_norm.wav -c:v copy -c:a aac -shortest S1_with_audio.mp4
```

## 7. Handoff

For a native-audio video model (Veo 3.1 / Sora 2 / Seedance 2.0 / Runway Gen-4),
the per-shot blocks above drop into layer 7 / `[AUDIO]` and the model's existing
video generation (human-triggered = 'video' spend) carries the audio. For a silent
model, hand the free local bed to `video-editing` to sync against the picture.
Either way the skill STOPS here — the human fires any paid step. The courtyard you
see and the courtyard you hear were computed from one source of truth.
