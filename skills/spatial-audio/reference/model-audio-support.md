# Model Audio Support — the honest 2026 matrix

Audio support is **version-specific, never brand-specific.** A brand can be silent
in one release and native-audio in the next. Verify per exact model+version before
promising native audio.

## 1. The matrix (as of June 2026)

| Tier | Models | What you get | How to feed it |
|---|---|---|---|
| **NATIVE synced audio (now the MAJORITY of hosted majors)** | Veo 3.1 (dialogue/speech leader, best ambient + event-synced SFX), Sora 2 / Sora 2 Pro (synced dialogue + SFX + ambience + lip-sync, 10-25 s), Kling 3.0, Seedance 2.0 (dual-channel/stereo), Vidu Q3 (16 s native A/V), LTX-2.3 (native stereo 24 kHz, even as open-weights), Runway Gen-4 (added native audio May 2026) | dialogue + SFX + ambience generated straight from the prompt, lip-synced | the spatial-audio injection block, WORDS only (no spatial mix) |
| **SILENT (now mostly OLDER versions + bare open-weights local)** | earlier Seedance/Kling/Runway-Gen-3 builds, most self-hosted open-weights diffusion video (older Wan, audio-less LTX), older Veo | PICTURE ONLY | assemble audio in post (the free local route below) |

> The old "Seedance & Kling are silent" framing is **OUTDATED** for current
> versions — do not repeat it as a present-tense fact. But also: even native-audio
> models take WORDS only — no true multichannel spatial mix, no depth-accurate
> reverb, no precise pan automation. **Never promise frame-perfect spatial audio
> out of a hosted video gen.** Real panning/reverb/perspective is a LOCAL POST
> step.

## 2. How to prompt audio on native-audio models

Use explicit, separated blocks, not buried prose:

- **Dialogue:** `CharacterName says: "exact line"` — the COLON tells the model to
  speak those exact words, sync lip movement, and SUPPRESS on-screen subtitles
  (omitting the colon risks subtitles + paraphrase). Keep each dialogue <= ~8 s.
  Prepend a delivery cue: `in a weary voice`, `shouting`.
- **SFX:** `SFX:` lines or parentheticals, e.g. `SFX: thunder cracks in the
  distance`, `(a key turning in a lock)`.
- **Ambience:** `Ambient:` / `Ambient noise:` defining the bed, e.g.
  `Ambient: open-air dusk wind with settling birds`.
- **Be PRECISE, not vague** — "faint road murmur, occasional bird settling" beats
  "atmospheric sounds," or the model fills with generic noise or goes silent.
- **Negatives are plain-English inline:** "NO MUSIC, only raw SFX" — `--no music`
  is ignored.

The block drops into layer 7 (AUDIO) of the `seedance-director` 8-layer assembly /
the `[AUDIO]` slot of the `video-prompting` universal formula. Seedance prompts cap
at 3200 characters and common characters only — keep the block terse enough to fit.

## 3. The separate-pass route for silent models (FREE + LOCAL)

When the model is silent (or its native audio needs work), assemble the audio in
post and sync it via `video-editing`. This is the free/local default tier.

**ffmpeg (this box has 8.1):**

```bash
# convolution reverb: apply a room IR to dry dialogue/SFX
ffmpeg -i dry.wav -i room_ir.wav -lavfi afir output.wav
# dry+wet blend
ffmpeg -i dry.wav -i room_ir.wav -filter_complex \
  "[0][1]afir=dry=10:wet=10[rev];[0][rev]amix=inputs=2:weights=10 1" mix.wav
# slap / early reflections (delays from the pre-delay math; not by feel)
ffmpeg -i dry.wav -af "aecho=0.8:0.88:47|89|103:0.42|0.29|0.23" wet.wav
# screen-direction pan (bias left; automate the weights to track a mover)
ffmpeg -i mono.wav -af "pan=stereo|FL=0.9*c0|FR=0.3*c0" panned.wav
# mix the stems per the hierarchy (dialogue 1, SFX/ambience/score progressively lower)
ffmpeg -i dlg.wav -i sfx.wav -i amb.wav -filter_complex \
  "amix=inputs=3:weights=1 0.6 0.3:duration=longest" bed.wav
# normalize for streaming delivery
ffmpeg -i bed.wav -af loudnorm=I=-16:TP=-1.5 final.wav
# mux the bed onto a generated/rendered video
ffmpeg -i picture.mp4 -i final.wav -c:v copy -c:a aac -shortest out.mp4
```

**Python (numpy + stdlib, no installs):** `templates/room-acoustics.py` derives the
IR straight from the set's dims + materials (Sabine), convolves a dry clip with it
via numpy FFT, and writes dry.wav + wet.wav via stdlib `wave`. This is the python
sibling of the ffmpeg `afir` path.

> **Optional upgrade only:** `pyroomacoustics` (ShoeBox(dims, materials) ->
> image-source RIR) and `soundfile` are NOT installed on this box; gate any use
> behind try/except + a clear `pip install` note. `scipy` (1.17.1) IS present and
> fine for FFT/convolution if you prefer it, but the template uses numpy so it
> runs without scipy too.

## 4. Env scan (this Mac, confirmed present)

| Tool | Status | Role |
|---|---|---|
| python3 3.14.5 | present | runtime |
| numpy 2.4.4 | present | DSP for `room-acoustics.py` |
| stdlib `wave` + `struct` | present | WAV read/write |
| scipy 1.17.1 | present | optional FFT/convolution |
| ffmpeg 8.1 / ffprobe | present (/opt/homebrew/bin) | optional production mux/encode/loudnorm |
| sox | present | optional secondary CLI DSP |
| soundfile | ABSENT | do not assume; gate behind try/except |
| pyroomacoustics | ABSENT | do not assume; `pip install` upgrade path only |
| higgsfield CLI | present | the credit-charging gen — opt-in, human-triggered ONLY |

## 5. Credit notes

- Native synced audio rides on a video the human ALREADY triggers = 'video' spend,
  not separate audio spend.
- The entire compute + ffmpeg/numpy assembly path is FREE and LOCAL — never burns
  credits.
- Higgsfield `generate_audio` / `dubbing` / `voice_change` (CLI `generate create
  <model>` POSITIONAL, or MCP), and paid ElevenLabs/fal, are the opt-in tier —
  flag explicitly, human triggers. The skill STOPS at the spec + bed.
- Everything reaching a hosted model is SFW, sound cues spelled out in plain
  English (no filter-bypass).
