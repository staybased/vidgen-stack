---
name: video-prompting
description: >-
  Write and debug prompts for ANY AI image/video generation model (Seedance,
  Kling, Veo, Sora, Runway, Wan, Higgsfield, fal.ai, Nano Banana, Flux, GPT
  Image). Covers the universal shot-grammar prompt formula, camera/lighting/
  motion vocabulary, character & scene consistency (i2v seed, prompt anchoring,
  frame-chaining, multi-shot storyboard), prompt-language↔model matching,
  negative/stability terms, and platform presets. Use when the user writes or
  improves a generation prompt, asks "prompt for <model>", "make this more
  cinematic", "why does my generation look wrong / melt / drift", or wants
  consistent characters across shots. Model-specific facts live in models.md.
---

# Video & Image Prompting

A model-agnostic craft layer. The same shot grammar drives every generator —
only the syntax quirks and param names differ (see `models.md`). Use this to
turn a vague idea into a prompt that holds identity, reads cinematic, and the
model actually obeys.

> **Routing (which skill assembles the prompt):** for a **Seedance 2.0** job,
> `seedance-director` owns assembly and calls THIS skill only for the universal
> layer order. For every other model, this skill owns assembly. So you never read
> both and guess which one wins.

## The universal formula

Order matters — front-load what matters most; models weight earlier tokens more.

```
[FORMAT/SHOT] · [SUBJECT + identity anchor] · [ACTION: one present-tense verb]
· [CAMERA: size + move + angle + lens] · [SETTING] · [LIGHTING + color]
· [STYLE/medium reference] · [AUDIO/dialogue] · [STABILITY / negatives]
```

Drop layers you don't need, but keep the order. One idea per shot — a prompt
describing two actions or two camera moves usually gets neither.

| Layer | What it does | Example |
|---|---|---|
| **Format/shot** | sets the genre + framing up front | `Reality-TV confessional, vertical 9:16, medium close-up` |
| **Subject + anchor** | the *identical* detailed description reused every shot (consistency) | `Skye, mid-20s, sun-warmed skin, freckles, tousled honey-brown waves` |
| **Action** | ONE clear present-tense verb — motion, not a static scene | `she leans in and laughs` |
| **Camera** | shot size + movement + angle + lens | `slow push-in, eye-level, 50mm, shallow depth of field` |
| **Setting** | where, time of day | `luxury Tulum villa at golden hour` |
| **Lighting + color** | the look | `warm gold rim-light, teal shadows, film grain` |
| **Style** | one visual anchor (medium/film/era), not five | `cinematic 35mm, A24 grade` |
| **Audio/dialogue** | for audio-native models (Seedance/Veo/Sora) | `she says: "I'm not here to make friends."` |
| **Stability** | suppress artifacts | `stable face, natural blinks, no morphing, no extra fingers` |

## Realism & genre packs

Two companion files turn "make it more cinematic" into a repeatable recipe:

- **`realism.md`** — the **physical-capture spine**: describe a real camera
  capturing a real world, then add the imperfection real footage always has
  (skin pores, lens artifacts, camera weight, motivated light, atmosphere). The
  drop-in *realism suffix* + *anti-AI negative block* live here. Genre-agnostic —
  rides under every shot.
- **`vocabulary.md`** — every ready-made phrase the dashboard offers (shot
  sizes, 26 camera moves, lenses, stocks, light, grades, effects, score), so
  the same prompt can be built here without the app.
- **`genre-packs.md`** — **swappable look packs** on top of that spine (33,
  grouped: *photoreal* genres, *material/toy*, *animation/illustrated*, and
  director *signature* looks — e.g. fantasy, action, horror, scifi, noir,
  neon-noir, western, claymation, lego, anime, ghibli, watercolor, comic, ukiyo-e,
  Deakins, Villeneuve, Nolan…). Each = a token set + ready suffix + per-pack
  anti-style negatives + the Seedance `genre` value. One pack per shot.

Runnable mirror: `studio/pipeline/packs.py` in this repo
(`pack_suffix`, `pack_negatives`, `list_packs`).

## Camera vocabulary (use the real terms — models are trained on them)

- **Shot size:** extreme wide · wide · full · medium · medium close-up · close-up · extreme close-up · POV · over-the-shoulder · two-shot
- **Movement:** locked-off/static · slow push-in (dolly in) · pull-out · pan L/R · tilt up/down · tracking/follow · crane up · orbit/arc · handheld · whip-pan · dolly-zoom (vertigo)
- **Angle:** eye-level · low angle (heroic) · high angle (vulnerable) · top-down/overhead · dutch tilt (unease)
- **Lens / DOF:** wide 24mm · normal 50mm · telephoto 85–135mm · macro · shallow vs deep depth of field · anamorphic flare

**Rule:** "cinematic" is not a camera instruction. Specify the move. For a calm
hero/B-roll loop: `locked-off camera, subtle ambient motion only` (low motion =
less face-melt).

## Lighting vocabulary

golden hour · blue hour · hard noon · soft overcast · rim/back light · key+fill ·
practical lights · neon · candle/firelight · volumetric god-rays · chiaroscuro ·
high-key (bright, airy) · low-key (moody, dark) · motivated light (from a source
in frame).

## Motion & action — the #1 cause of dead clips

- Always include **one present-tense action verb**. "A woman in a café" is a
  photo; "a woman *sets down her cup and glances at the door*" is a shot.
- One action per clip. Stack beats across multiple clips, not one prompt.
- Match motion to model strength (see `models.md`): physics-heavy action →
  Sora/Seedance; controlled human performance/dialogue → Kling/Seedance.

## Character & scene consistency (the headline problem)

Ranked strongest → weakest:

1. **i2v seed image (strongest).** Seed every shot of a recurring subject with
   the *same reference portrait*. The model anchors the face to that image
   instead of re-inventing it. This single move solves most "they all look
   different / too similar" complaints.
2. **Prompt anchoring.** Paste an *identical, detailed* subject description into
   every prompt — same hair, skin, build, wardrobe words, every time.
3. **Frame-chaining.** Export the last frame of shot N and use it as the seed
   (or `--start-image`) for shot N+1 → continuous identity across a sequence.
4. **Multi-shot storyboard** (Kling 3.0, Seedance 2.0). Define the whole shot
   list in one batch so the model keeps character/wardrobe/lighting coherent
   across shots.
5. **Native character/reference features** (e.g. Higgsfield Popcorn multi-frame
   awareness, reference-element libraries).
6. **Lock the non-subject too.** Reuse identical setting, lighting, lens, and
   color words across shots — drift in the *world* reads as inconsistency as
   much as drift in the face.

## Prompt language ↔ model origin (Chinese is a real lever — but only here)

Not the naive "Chinese always fits more" myth, and not "never bother" either —
the truth is regime-specific:

- **On a model's OWN tokenizer, the length ceiling is a token/attention budget,
  not a word count.** Chinese-native models (**Kling**/Kuaishou,
  **Seedance**/ByteDance, **Wan**/Alibaba) tokenize common Chinese words as
  *single dense tokens* (电影感 = "cinematic feel" in one token). So translating a
  verbose payload to Chinese **both compresses it** (more meaning under the
  ceiling — directly mitigating the Kling 20–50-word limit, lever 5 above) **and
  lifts adherence** (native-language training match). This is why Chinese prompts
  get impressive Kling/Seedance results.
- **It backfires on Western models.** Veo/Sora/Runway use English-BPE tokenizers
  where Chinese often costs *more* tokens and adherence *drops*. Keep those English.
- **Proper nouns stay Latin** even inside a Chinese prompt: `ARRI Alexa 65`,
  `Kodak 2383`, `Wong Kar-wai`. The compressible part is the descriptive prose
  (the realism spine) — which is exactly the bulk that hits the ceiling.
- **Practice / tooling:** keep an English master prompt (readable, versionable);
  render the verbose **realism payload in Chinese for Chinese-native models only**.
  `packs.py` ships this: `pack_suffix(name, lang='zh')` /
  `pack_negatives(name, lang='zh')` swap in `REALISM_SPINE_ZH` /
  `REALISM_NEGATIVES_ZH`, and `is_chinese_native(model)` gates it. In
  vidgen-studio it's the **中文 mode** toggle (use with Kling/Seedance/Wan).

## Negative / stability terms

Many models lack a separate negative field — bake stabilizers into the prompt:

> stable facial features, consistent identity, natural blinks, no morphing,
> no warping, no flicker, no extra fingers, no extra limbs, no distorted hands

For low-motion loops add: `minimal motion, no camera shake, seamless`.

## Platform presets

| Target | Aspect | Duration | Res start |
|---|---|---|---|
| TikTok / Reels / Shorts | 9:16 | 5–8s | 720p (upscale later) |
| YouTube / landscape hero | 16:9 | 5–10s | 720p→1080p |
| Square feed | 1:1 | 5s | 720p |
| Cinematic | 21:9 | 5–10s | 1080p |

Always **generate cheap first** (fast mode, 720p, short) to lock the prompt,
*then* re-run final at higher res / std mode / upscale. Don't burn the good pass
on an unproven prompt.

## Ready templates

**Confessional / talking-head (audio-native):**
> `Reality-TV confessional, vertical 9:16, medium close-up. [SUBJECT ANCHOR]. She looks into the lens and speaks in a [tone] tone: "[line]". Slow push-in, eye-level, 50mm, shallow depth of field. [setting], [lighting]. Cinematic film grain. Stable face, natural blinks, no morphing.`

**Product / UGC:**
> `UGC selfie video, vertical 9:16. A [persona] holds up [product, exact material/color], turns it to the camera, and smiles. Handheld, eye-level, natural daylight, [setting]. Authentic phone-camera look. Clear front-facing audio.`

**Cinematic B-roll:**
> `Wide establishing shot. [scene + one motion: e.g. wind moves through tall grass]. Slow crane up, golden hour, volumetric light, anamorphic, 35mm film grain. No people.`

**Ambient hero loop (web background):**
> `[scene]. Locked-off camera, subtle ambient motion only (e.g. drifting embers, slow steam), loopable, minimal motion, no camera shake, stable, seamless.`

**Explainer / motion (use Manim/Remotion, not a video model)** — see the
`manim-video` / `remotion-video-creation` skills; generators are wrong for
precise diagrams/text.

## Prompt-quality levers (what actually moves results)

Corroborated across vendor docs (Google Veo, Higgsfield/Seedance, Kling/fal) and
community testing. Ranked by impact:

1. **One primary camera move per shot.** Stacking moves ("orbit while zooming and
   craning") warps geometry — Kling's #1 failure mode. Pick one; name it + describe
   it (see cheatsheet below).
2. **Lighting is the single highest-leverage style token.** Always specify it
   (golden hour, rim, motivated practical, harsh fluorescent). Validates the
   realism spine's "motivated light" axis.
3. **Subject + active verb in the first sentence.** Lead with `a glass falls and
   shatters`, not `beautiful woman, 4k, masterpiece`. (Our formula already does
   this.)
4. **Shorter clips are more stable.** A 5–6s take holds far better than 10s+;
   chain shots instead of asking for one long one.
5. **Keep prompts tight — ~20–100 words; Kling 20–50.** Over-stuffing makes the
   model drop instructions. ⚠️ Our realism suffix is long — for **Kling**, trim it
   or toggle realism off and lean on the i2v seed.
6. **Motion-strength ladder** (adjectives control it): `imperceptible / barely` →
   `slow / gentle / gradual` → `smooth / controlled` → `dynamic / swift`. "Fast" is
   the most likely to degrade quality — default to slow/controlled.
7. **Emotion → physical action.** `tears rolling down her cheek` beats `sad`;
   `hands trembling, jaw clenched` beats `nervous`. Models render motion, not states.
8. **Negatives target temporal/identity failures, not "bad quality":** `no jitter,
   no bent limbs, no temporal flicker, no identity drift, no morphing`. Our packs
   now also carry **anti-style** negatives (negate the look you're bending away
   from). ⚠️ **Veo prefers exclusions phrased positively** ("a desolate landscape
   with no buildings" > "no buildings").
9. **One lighting logic per shot.** Mixing `golden hour` + `studio lighting`
   muddies output.
10. **Ref-image mode:** when you attach an i2v seed, put appearance in the *image*
    and keep the *text* to camera + action only — repeating looks in text causes
    morphing. (In vidgen-studio: toggle realism off when seeding.)

### Model-aware token order (NOT one universal order)

Our default order (subject+action → camera → style → negatives) is right for
**Seedance** and **Kling**. But:
- **Veo 3.1** leads with **cinematography**: `[Camera/lens] + [Subject] + [Action]
  + [Context] + [Style]`; native audio syntax — `A woman says, "…"`, `SFX: …`,
  `Ambient: …`; supports `[00:00-00:02] …` timestamp blocks for multi-shot.
- **Sora 2** rewards **causality first** — describe the physical event and *why*
  (friction, gravity, impact), it fills cause/effect.
- **Runway** rewards **physics first** (`Physics: hood crumples inward, high
  resistance`).
- **Kling** rewards a **beat timeline** (`Beat 0-4s: wide establishing… 4-8s: push
  in…`) and an explicit shot count.

### Camera-move phrasing cheatsheet

Pair the **named move** with a plain "camera does X" clause + a speed — models obey
the description more than the jargon.

| Move | Phrasing that gets adherence |
|---|---|
| Push-in | `slow push-in, camera creeps gradually toward the subject` |
| Pull-back reveal | `pull back to reveal, camera retreats to expose the wider scene` |
| Tracking (follow) | `following shot, camera follows behind matching the subject's speed` |
| Steadicam | `smooth Steadicam glide following the subject, stabilized float` |
| Crane up | `crane up, camera lifts high into the air` |
| Whip-pan | `whip pan, camera whips sideways with extreme directional motion blur` |
| Dolly-zoom | `vertigo dolly-zoom, camera moves back while zooming in` |
| Orbit | `orbit 180, camera arcs in a half-circle around the subject` |
| FPV drone | `FPV drone dive, aggressive diving motion down a vertical structure` |
| Snorricam | `snorricam, camera rigid-mounted to the actor, background swings, subject fixed` |
| Locked-off | `locked-off static, camera completely still on a tripod, no movement` |

Rules: name the speed (models default to mid); for stillness say `no camera
movement` explicitly or it drifts.

## How to apply (workflow)

1. **Pick the model by job**, not habit (`models.md`): dialogue/performance →
   Seedance/Kling; max quality + native audio → Veo; physics/style → Sora;
   open-source/local → Wan.
2. **Write the prompt** with the formula above; front-load subject + action.
3. **For recurring characters**, attach the i2v seed image and reuse the anchor.
4. **Cheap pass first** (fast, 720p, 5s) → judge → fix the prompt → final pass.
5. **Drive it** via the user's installed paths:
   - Higgsfield CLI — model is a **positional** arg; `--image` = i2v seed;
     jam-safe create→poll→download. Wrapper: `studio/pipeline/higgsfield_gen.py` (this repo).
   - `higgsfield` / `fal-ai-media` skills for MCP paths; `ai-ugc-ads`,
     `faceless-shorts` for assembled output.
6. **Triage before posting** with a virality predictor / your eye; then
   `crosspost`.

## Failure modes → fixes

| Symptom | Fix |
|---|---|
| Face melts / morphs | lower motion, add i2v seed, add stability terms, shorter clip |
| Wrong / generic subject | move subject to the FRONT of the prompt, add detailed anchor |
| Too static / boring | add ONE present-tense action verb + a camera move |
| Ignores half the prompt | shorten; one idea per shot; front-load the priority |
| Identity drifts across shots | same i2v seed every shot, or frame-chain N→N+1 |
| Garbled on-screen text | don't ask video models for text; add it in post (Remotion/ffmpeg) |
| Audio/lip mismatch | clean, short dialogue line; front-facing shot; audio-native model |

---
*Companion: `models.md` (per-model strengths, prompt style, params, audio).
Keep that file current as models ship; this craft layer rarely changes.*
