---
name: storyboard
description: >-
  The connective tissue from idea to generated shots. Turns a brief into a locked
  story (via `narrative-structure`) → scenes → a shot list (size, angle, camera
  move, subject+action, light, duration, audio, transition, consistency) →
  per-shot image/video prompts → handoff to the generation backend (Higgsfield,
  grok CLI, fal, Remotion) and assembly (faceless-shorts, video-editing). Optional
  visual pre-viz: generate a cheap thumbnail per shot before spending video
  credits. Use when the user says "storyboard this", "plan the shots", "shot
  list", "previz", "turn this script into a video", or wants product/explainer/ad
  content planned before generation. Owns the PLAN; `video-prompting` owns prompt
  syntax, `story-bible` owns consistency, `narrative-structure` owns the arc.
---

# Storyboard

The missing layer between "I have an idea" and "the model made shots." It produces
a **decision-grade shot list** where every row already carries everything
`video-prompting` needs, so generation is mechanical, not improvised — and you can
see/approve the whole piece before spending a credit.

```
brief
 └► 1. lock story        (narrative-structure → beat sheet)
     └► 2. lock world     (story-bible → anchors + look tokens; casting-director → seed image)   [if recurring/series]
         └► 3. scenes      (beats → sequences)
             └► 4. SHOT LIST  (the deliverable — template.md)
                 ├► 4b. lock SPACE   [MULTI-SHOT only — keeps geometry coherent across cuts]
                 │       production-design → spatial-architect (WHERE in words → spatial-bible)
                 │       → spatial-engineer (3D greybox → a FREE i2v control frame per shot)
                 │       → spatial-audio   (SOUND from the set's acoustics → sound-bible)
                 └► 5. previz   (cheap thumbnail per shot — optional, recommended)
                     └► 6. per-shot prompts  (video-prompting / seedance-director)
                         └► 7. generate   (higgsfield / grok / fal / remotion)
                             └► 8. assemble  (faceless-shorts / video-editing / remotion)
```

> **Optional spatial branch (4b)** — only for MULTI-SHOT pieces where a set repeats
> across cuts. The single-shot linear path skips it entirely. When used, the
> `spatial-engineer` control frames become the per-shot i2v init images at step 7,
> and the `sound-bible` feeds the Audio column / native-audio at step 6.
>
> **Fast path to generation:** the finished shot list imports straight into
> **vidgen-studio** — *Import storyboard .md* in the Shots panel parses this table
> into the composer's montage shots (move + beat + aspect/duration), no retyping.

## Step 0 — brief intake (don't skip)

Get these before planning; if missing, ask (max 3 questions):
- **Goal + platform** (ad / product film / explainer / brand short; TikTok / YT /
  landing hero) and **runtime**.
- **Audience** and the **one thing** they should feel or do after.
- **Subject** — product, character, or topic; any assets/refs that exist.
- **Look direction** — or note that we'll set it in `story-bible`.

## Step 1 — lock the story

For a ready-made skeleton with a camera move per beat, see `beat-banks.md`.
Call `narrative-structure`: pick the framework by format+runtime, fill beats, run
the And/But/Therefore test, map the value shift. Output = an ordered **beat sheet**.
Do not proceed on a beat sheet that fails the failure tests.

## Step 2 — lock the world (recurring char / series / brand)

Call `story-bible`: author/confirm identity anchors + visual-language tokens +
voice. For a one-off with no recurring character you can inline a mini look-lock
(palette + lens + lighting + grade) instead of a full bible.

## Step 3 — beats → scenes

Group beats into scenes (a continuous time+place). A 45s short is often 1 scene
per beat; a 3-min film may be several shots per scene. Note each scene's **value
charge** (+/−) from the beat map so pacing stays alternating and escalating.

## Step 4 — the shot list (the deliverable)

Fill `template.md`. One row per shot; columns map 1:1 onto the `video-prompting`
formula so generation is copy-assembly:

| Col | Feeds video-prompting layer | Notes |
|---|---|---|
| # | — | shot index |
| Beat / scene | — | which story beat this serves |
| Shot size | FORMAT/SHOT | wide…ECU, POV, OTS, two-shot |
| Angle | CAMERA | eye / low / high / overhead / dutch |
| Camera move | CAMERA | locked-off, push-in, track, orbit, crane |
| Subject + action | SUBJECT + ACTION | **paste the bible anchor** + **ONE present-tense verb** |
| Setting | SETTING | reuse the world's recurring location words |
| Light / color | LIGHTING | reuse the look tokens |
| Dur (s) | platform preset | see pacing math below |
| Audio / VO | AUDIO | the line, or music/SFX cue |
| Transition | assembly | cut / xfade / match-cut / whip |
| Consistency | STABILITY | seed image, frame-chain from shot N-1, anchor reminder |

**Rules:** one idea per shot, one action verb per shot, anchor pasted verbatim
every row, look tokens repeated every row. An open and close that rhyme (Final
Image mirrors Opening Image) read as intentional.

### Pacing math (shot count from runtime)

| Style | Avg shot len | 30s | 45s | 60s |
|---|---|---|---|---|
| Fast social / faceless | 1.5–2.5s | ~12–18 | ~18–26 | ~24–36 |
| Standard brand / product | 3–4s | ~8–10 | ~11–15 | ~15–20 |
| Cinematic | 4–6s | ~5–7 | ~8–11 | ~10–15 |

Open on your strongest 1–2s (the hook earns the rest). Vary shot *size* between
adjacent shots — two same-size shots in a row read as a mistake.

## Step 5 — previz (cheap, recommended)

Before spending video credits, generate **one still per shot** to see the board:
- grok CLI native image: `grok --always-approve -p "<shot still prompt> … save as shot01.png"`
- or `higgsfield generate_image` / `fal-ai-media`.

Seed each still from the bible's character seed image so the board is on-model.
This is the video-prompting "cheap pass first" doctrine applied to pre-viz — catch
composition/identity problems for cents, not credits. Lay the stills out as a
contact sheet for approval.

## Step 6 — per-shot prompts

Hand each shot row to `video-prompting`: it assembles the formula
(`[shot]·[anchor]·[action]·[camera]·[setting]·[light]·[style]·[audio]·[stability]`),
picks the model by job (dialogue → Seedance/Kling; quality+audio → Veo; physics →
Sora), and adds seed/frame-chain notes from the Consistency column.

## Step 7 — generate

Drive the user's proven backend:
- **Higgsfield** — `higgsfield generate create <model>` (model is **positional**;
  `--image` = i2v seed); jam-safe create→poll→download. Wrapper:
  `studio/pipeline/higgsfield_gen.py` (this repo). See `higgsfield` skill.
- **grok CLI** — native image tool for stills/boards.
- **fal-ai-media** — generated B-roll / alt models.
- **Remotion / Manim** — for precise text, motion graphics, diagrams (never ask a
  video model for on-screen text — add it in post).

Cheap pass first (fast, 720p, short) to lock each shot → final pass at res/upscale.

## Step 8 — assemble + ship

- **faceless-shorts** — fast auto-narrated assembly (edge-tts VO + xfade stitch);
  reuse its three retention recipes for fast-cut shorts.
- **video-editing** — manual cut, grade, captions, music.
- **Remotion** — code-driven assembly with exact timing/text.
- Then `crosspost` / `social-engine` to schedule + post; optional virality triage
  first (`higgsfield virality_predictor`).

## Output format

Deliver **(a)** the filled shot-list `template.md` as a markdown doc in the project
(e.g. `<project>/storyboard-<slug>.md`), and **(b)** optionally the
previz contact sheet of stills. The shot list is the artifact everything else
consumes — keep it the source of truth and edit it, not the prompts.

## Product / explainer variant

For product films and explainers, overlay **StoryBrand SB7** (customer = hero,
product = guide) from `narrative-structure` onto the beats, then map:
hook (problem) → stakes (agitate) → the turn (meet the guide / the mechanism) →
proof (it works) → transformation (success) → CTA. Demo/screen capture shots come
from `demo-recorder`; UI mockup shots from `frontend-slides`/`pptx`.

## Gotchas

- **Don't generate before the board is approved** — fixing story at the shot stage
  is the expensive way to find out the arc was wrong.
- **One action verb per shot.** Two actions = the model obeys neither.
- **Anchor + look tokens on every row**, copied from the bible, never paraphrased.
- **On-screen text** never from a video model — Remotion/ffmpeg in post.
- **Match runtime to shot count** with the pacing table or the edit will feel
  rushed or draggy.

## Related skills

- `narrative-structure` — step 1, the arc and beat sheet.
- `story-bible` — step 2, the anchors + look tokens every row inherits.
- `video-prompting` — step 6, per-shot prompt syntax + seed/chain consistency.
- `higgsfield`, `fal-ai-media`, `remotion-video-creation`, `manim-video` — generate.
- `faceless-shorts`, `video-editing` — assemble. `demo-recorder`, `frontend-slides` — product shots.
- `crosspost`, `social-engine`, `ai-ugc-ads`, `scroll-stopping-creative` — ship + paid variants.
