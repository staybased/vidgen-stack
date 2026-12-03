---
name: spatial-engineer
description: >-
  The 3D BUILD layer for multi-shot AI video — the sibling that turns
  `spatial-architect`'s Spatial Bible into a real 3D greybox/blockout and RENDERS
  a control frame from every shot's camera mark. Those frames become
  image-to-video INIT/first frames (and, where supported, first+last
  interpolation anchors and local depth/canny ControlNet conditions), so set
  geometry is GUARANTEED BY AN IMAGE instead of described in text — true
  cross-shot consistency because every shot renders the SAME model from a
  different angle. Default build path is FREE and LOCAL (vanilla Three.js page
  served by `python3 -m http.server`, screenshotted per camera mark via
  Playwright) and NEVER burns Higgsfield credits; `generate_3d` for a hero prop
  is an opt-in, credit-flagged exception. Use when the user says "build the
  greybox", "block out the set in 3D", "render control frames", "previz this
  scene", "turn the spatial bible into 3D", "lock geometry with a 3D blockout",
  or wants image-to-video with guaranteed-consistent geometry. Runs AFTER
  `spatial-architect`, BEFORE `video-prompting`/`seedance-director`/higgsfield
  i2v. Owns BUILD + RENDER; `spatial-architect` owns WHERE-in-words,
  `video-prompting`/`seedance-director` own the prompt. Outputs a per-shot
  control-frame folder + a `shot-manifest.json`.
---

# Spatial Engineer

`spatial-architect` proves that text-described geometry drifts: the shrine
teleports, the sofa flips sides, the dusk light reverses between cuts. The
architect's fix is a locked floor plan + a coordinate vocabulary that every
prompt restates verbatim. This skill closes the loop one level harder:

> **A sentence describes geometry; an image *guarantees* it.** Build the set
> ONCE as a 3D greybox, then render the SAME model from each shot's camera mark.
> Hand those renders to image-to-video as the init/first frame and the model
> inherits the geometry from a picture, not from a paragraph it can paraphrase
> wrong. Every shot is the same building photographed from a new angle — that is
> what makes a multi-shot sequence read as one continuous place.

Architect plans WHERE in words; engineer **builds** it in 3D and **renders** the
control frames. The two are a pair: the floor plan and coordinate vocabulary the
architect locks are *literally this greybox's blueprint*.

## What it does, in one breath

1. **Consume** the architect's `spatial-bible-<slug>.md` (the six artifacts:
   Set Sheet, Overhead Floor Plan, Coordinate Vocabulary, Per-Shot Camera +
   Blocking Spec, Continuity Lock, Prompt-Injection Block).
2. **Translate** its WORDS into 3D numbers — grid cells → meters, height words →
   camera Y, lens words → FOV, floor-plan position + compass → world xyz +
   lookAt, the ONE move + start→end → a camera animation (see
   `reference/camera-mapping.md`).
3. **Build** a flat-shaded grey blockout from the Set Sheet (walls/props as
   boxes; one optional `generate_3d` hero prop).
4. **Render** a beauty control frame per camera mark at the delivery aspect
   (and, for a move, a second frame at the END pose = the last-frame anchor).
5. **Emit** a per-shot folder of frames + a `shot-manifest.json` that hands off
   to `video-prompting` / `seedance-director` / higgsfield i2v.

## The build-method ladder (default to what runs here)

Full detail + the env scan in `reference/build-methods.md`. The short version:

| Tier | Path | Cost | When |
|---|---|---|---|
| **DEFAULT** | vanilla Three.js greybox in one HTML page → `python3 -m http.server` → Playwright screenshot per `?mark=N` | **$0, local** | every set, every shot. This is the path on this Mac. |
| optional | Blender headless multi-pass (real depth/normal EXR) | $0 but **Blender absent here** | only if Blender is installed; richer passes |
| opt-in | `generate_3d` (image→GLB) for ONE hero prop | **costs Higgsfield credits** | a single specific statue/vehicle, never a whole set |
| future | gaussian-splat / photogrammetry of a real location | n/a | when you have real-world capture |

> **Why a browser, not headless-gl or Blender?** Chromium ships its own GL stack
> (ANGLE/SwiftShader), so a Three.js page screenshotted via Playwright Just
> Works on macOS — no native headless-WebGL build, no Blender (which is absent
> on this box and whose EEVEE has no true-headless on macOS anyway). The
> template `templates/greybox-scene.html` is verified-runnable this way.

## The architect → 3D mapping (the spine)

This is the whole skill: mechanical translation of Layer-A grid facts into
camera + scene params. Conversion tables and worked numbers in
`reference/camera-mapping.md`; here is the spine.

```
  SPATIAL BIBLE (words)                      3D GREYBOX (numbers)
  ─────────────────────                      ────────────────────
  scale "1 cell ≈ 2 m"            ───►       1 grid cell = 2.0 world units (meters)
  floor-plan pos + compass        ───►       world xyz  (N=+Z, E=+X, up=+Y here)
  "looking north"                 ───►       camera.lookAt a point at +Z
  height word: low / eye / high   ───►       camera.position.y ≈ 0.3 / 1.6 / 3.0 m
  lens word: wide / normal / tight ──►       horizontal FOV ≈ 74° / 50° / 24°
                                              (FOV = 2·atan(sensor / (2·focal)),
                                               36×24 mm full-frame sensor)
  the ONE move, start→end mark    ───►       camera tween from pose A to pose B
                                              ⇒ render FRAME A (first) + FRAME B (last)
  FG / MG / BG contents           ───►       props placed at near / mid / far Z
  light direction lock            ───►       directional light from that side, fixed
```

Three.js wants a **vertical** FOV; convert the architect's horizontal lens word
with `vFOV = 2·atan(tan(hFOV/2) / aspect)` (a 74° wide lens at 9:16 → ~106° vFOV;
at 16:9 → ~46°). The template does this for you.

Critically, the ONE move yields **two renders**: the camera's start pose and its
end pose. That is exactly the first-frame + last-frame pair `seedance-director`
always asks for — so a "slow push-in, gate→shrine" becomes a real i2v
interpolation with both endpoints sharing identical geometry.

## Render passes → control modalities (be honest)

Per camera mark the greybox can emit several passes; each feeds a different
control surface, and the support is uneven. Full matrix in
`reference/render-passes.md`. The honest summary:

| Pass | Feeds | Reality in 2026 |
|---|---|---|
| **beauty / flat-shaded** | **i2v INIT / first frame; first+last keyframe** | **NEAR-UNIVERSAL** — Seedance, Kling, Veo, Hailuo, Luma, Pika, Wan, Runway. THE always-works path. |
| depth | depth ControlNet | local-only: Wan Fun-Control / VACE / LTX-2 in ComfyUI (GPU). Hosted APIs have NO depth channel. |
| canny / edge | canny ControlNet | local-only, same as depth. |
| normal | normal ControlNet | niche/local-only. |
| segmentation / matte | masks, compositing | upstream only, not a video-gen input. |

> **Lead with the beauty-frame-as-init path; it works everywhere.** Treat
> depth/canny ControlNet as an advanced LOCAL-GPU tier and never promise
> frame-perfect geometry lock on Seedance/Kling/Veo/Sora — they take
> image + text + camera-move WORDS, not a depth channel. (And if you render a
> depth pass for that tier: ControlNet depth is inverse-depth — **near = white,
> far = black** — the opposite of a raw engine Z-buffer, so normalize AND
> invert.)

## Output contract — the manifest

One shot → one folder of frames + one row in `shot-manifest.json`. Schema and a
filled temple-courtyard example in `templates/shot-manifest.json`. Each shot
record carries the frame filenames, the resolved camera params, and the ONE
move, so the downstream prompt skills know which still to seed and how to
describe the motion:

```jsonc
{
  "shot_id": "S2-approach",
  "frames": { "init": "S2/init.png", "first": "S2/first.png", "last": "S2/last.png",
              "depth": null, "edge": null },
  "camera": { "mark": "C2", "position": [0,1.6,-4], "lookAt": [0,1.4,7],
              "fov_h_deg": 54, "fov_v_deg": 78.7, "height_word": "eye-level",
              "lens_word": "normal-wide" },
  "move": { "name": "push-in", "rhythm": "slow", "start_mark": "C2",
            "end_mark": "C2-end", "clause": "camera physically travels toward the shrine" },
  "aspect": "9:16",
  "handoff": "i2v init = init.png; first+last = first.png/last.png"
}
```

## Where it sits in the pipeline

```
narrative-structure → story-bible → storyboard → production-design
  → SPATIAL-ARCHITECT      (WHERE, in words: grid + blocking + camera paths)
      → SPATIAL-ENGINEER   ◄── you are here  (BUILD the set in 3D + RENDER control frames)
          → video-prompting / seedance-director   (the prompt: syntax + prose)
              → higgsfield i2v / grok / fal        (generate, seeded by the control frame)
```

You receive the locked `spatial-bible-<slug>.md` and produce the control-frame
folder + manifest. The render still is the bridge: it becomes the `--image`
init for higgsfield i2v, and the seedance-director discipline of shipping
explicit FIRST + LAST frame prompts is satisfied by your start-pose / end-pose
renders.

## What it owns — and the boundaries

**Owns:** the 3D blockout (scene geometry from the Set Sheet), camera placement
+ FOV + lookAt from the bible's words, the ONE-move camera animation, the
rendered control frames (beauty always; depth/edge for the local tier), and the
`shot-manifest.json` handoff contract.

**Does NOT own (hand these back):**

| Want to… | That's | not spatial-engineer |
|---|---|---|
| design the floor plan / pick the 180-line / choose camera marks | `spatial-architect` | — |
| write the prompt sentence / pick the model token order | `video-prompting` / `seedance-director` | — |
| decide the story beats / shot list / durations | `narrative-structure` / `storyboard` | — |
| describe materials / palette / atmosphere (it's a GREYBOX) | `production-design` | — |
| write the character/face/wardrobe | `casting-director` / `story-bible` | — |
| explain WHY a lens/move conveys a feeling | `cinematography` (reference) | — |
| actually fire the paid video generation | the human, via higgsfield (you stop at the still) | — |

It is downstream of WHERE-in-words and upstream of the prompt. It builds and
renders; it does not author beats, prose, or geometry decisions.

## CREDIT SAFETY (a hard constraint, not a preference)

> **The greybox/render path is FREE and LOCAL and must NEVER burn Higgsfield
> credits.** Standing order on this box: Higgsfield credits are reserved for
> VIDEO + Soul-file generation ONLY. So:
>
> - Default render = Three.js + `python3 -m http.server` + Playwright screenshot.
>   $0. No Higgsfield call of any kind for building or previewing.
> - Stills (a texture/reference, if ever needed) go to the **grok CLI** (free,
>   no key), never to `generate_image`.
> - `generate_3d` (image→GLB) is the ONE opt-in exception, for a **single hero
>   prop** — and it **costs credits**, so flag it explicitly and get a human
>   yes before calling it. Never use it to reconstruct a whole set.
> - The engineer **stops at the control frame**. It does not auto-fire any
>   credit-charging video gen — the human triggers Queue/Generate. If a video
>   step is wanted, hand off via the free web-app/Prompt-Runner path, never an
>   auto CLI/MCP gen.
> - Anything that could reach Higgsfield must be **SFW** and spell camera moves
>   out fully ("slow cinematic move toward the shrine", not bare jargon that can
>   false-trip the NSFW filter).

## Failure modes it prevents

| Symptom | Diagnosis | Fix (this skill provides) |
|---|---|---|
| Geometry drifts across cuts despite a good bible | prompts re-describe the set per shot in prose | render ALL shots from ONE greybox; seed each i2v with the render |
| Shrine/well change size or position shot-to-shot | no shared 3D source of truth | one scene file, reused; only the camera changes per shot |
| Blank / white / black-stripe screenshot | captured before WebGL painted | `preserveDrawingBuffer:true` + double-rAF + small settle (template does this) |
| Depth control inverts (near reads far) | shipped a raw Z-buffer as a depth map | normalize AND invert to inverse-depth (near=white) for ControlNet |
| Init frame crops/letterboxes in the video | render aspect ≠ delivery aspect | render at the target 9:16 / 16:9 BEFORE handoff (template's `aspect`) |
| Promised depth-lock on Seedance/Veo, didn't hold | hosted APIs have no depth channel | beauty-init is the supported path; depth/canny is local-GPU only |
| Burned credits making a "greybox" | called `generate_3d` / `generate_image` for the set | free local Three.js is the default; `generate_3d` is one opt-in hero prop |
| Camera clips a wall / sits inside a prop | mark placed in 2D only | place + verify the camera in real 3D; the overview render reveals clips |
| FOV looks wrong (too wide/tight) | shipped horizontal FOV straight to three.js | convert hFOV→vFOV for the aspect (template + `reference/camera-mapping.md`) |
| Tried to texture/grade it here | wrong skill — this is a GREYBOX | hand look to `production-design`; the prompt carries the grade |

## Mantras (parallel to the architect's)

- **An image guarantees geometry; a sentence only describes it** — seed i2v with the render.
- **One greybox per location** — every shot is the same model from a new angle, or it isn't the same place.
- **Beauty-init works everywhere; depth-ControlNet is a local-GPU luxury** — never overpromise hosted-API geometry lock.
- **Free and local by default** — the render path never spends a credit; the human fires the video.
- **The move is two frames** — render the start AND end pose; that's the first+last anchor for free.

## Pairs with

- **`spatial-architect`** (backward pointer) — supplies the Spatial Bible you build from; its floor plan + coordinate vocabulary ARE this greybox's blueprint. Build nothing without a locked bible.
- `storyboard` — its shot-list columns (size, angle, move, lens) map 1:1 onto the camera-param parser.
- `production-design` — owns the LOOK; you stay greybox and let the prompt carry materials/grade.
- `video-prompting` — consumes the manifest's camera + move data into the CAMERA layer of the prompt.
- `seedance-director` — your start/end renders satisfy its always-ship-first/last-frame discipline; your init.png is its `@image` seed.
- `threejs-webgl` / `react-three-fiber` / `web3d-integration-patterns` — the 3D tech you implement the greybox in (template uses vanilla Three.js).
- `cinematography` — reference for the shot grammar the camera marks encode (consult, don't re-derive).
- `higgsfield` / `fal-ai-media` / grok CLI — the generation backend the control frame seeds (VIDEO only on Higgsfield; stills via grok).
- **`spatial-audio`** — the third leg of the trilogy (built): once the set is built and shot, it places the soundfield in the same locked space — computing room acoustics (RT60) from the architect's dimensions + materials and per-shot sound perspective from this skill's `shot-manifest.json`. Architect designs WHERE, engineer builds + shoots it, audio fills it.
