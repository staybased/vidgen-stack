# Render Passes → Control Modalities (and the honest support matrix)

A greybox can emit several render passes per camera mark. Each feeds a different
control surface in the video-gen world, and the support is **wildly uneven**. The
single most important fact in this file:

> **The beauty/flat-shaded render used as the image-to-video INIT/first frame is
> the only control surface that works on every hosted model. Lead with it. Treat
> everything else as a local-GPU luxury and never overpromise it.**

## The passes

| Pass | What it is | Cheapest way to make it (Tier 1 Three.js) |
|---|---|---|
| **beauty / flat-shaded** | the grey blockout as the eye sees it | the default render; just screenshot the canvas |
| **depth** | per-pixel distance from camera | a depth material / `WebGLRenderTarget` with a depth shader, or read the depth texture; **normalize + invert** (see below) |
| **normal** | surface orientation, RGB-encoded | a normal material (`MeshNormalMaterial`) render |
| **canny / edge** | sharp silhouette/detail edges | run Canny on the beauty render in post (OpenCV), or an edge shader |
| **segmentation / matte** | per-object region masks | render each prop with a flat unique color (ID pass) |

(For true multi-pass depth/normal as EXR, that's the Blender Cycles tier — see
`build-methods.md` — not needed for the default path.)

## What each pass FEEDS — and the 2026 reality

| Pass | Control modality | Where it actually works |
|---|---|---|
| **beauty** | **i2v INIT / first frame; first+last keyframe** | **NEAR-UNIVERSAL** — Seedance 2.0, Kling, Veo 3.1, Hailuo, Luma Ray, Pika, Wan, Runway Gen-4 |
| depth | depth ControlNet (per-frame) | **LOCAL ONLY** — Wan 2.1/2.2 Fun-Control, Wan VACE, LTX-2 ControlNet, in ComfyUI, on a GPU |
| canny | canny ControlNet (per-frame) | LOCAL ONLY — same stack as depth |
| normal | normal ControlNet | niche/local only |
| segmentation | masks / material assignment / compositing | upstream tooling, **not** a video-gen input |
| (pose, for characters not sets) | OpenPose/DWPose ControlNet | local only — Wan Fun-Control / VACE / LTX-2 |

### The honest split

- **Supported today on commodity hosted APIs:** a single INIT frame; FIRST+LAST
  keyframe interpolation (Kling O1 dual-keyframe, Veo 3.1 S/E frames, Pika 2.2
  Pikaframes, Luma keyframe, Wan first/last); camera-move **words**; multi-image
  **identity** references (Veo up to 3, Runway Gen-4 references, Sora 2 cameo) —
  which are semantic/identity, **NOT** geometric frame-lock.
- **Aspirational / local-GPU only:** true per-frame depth/canny/pose geometry
  lock. It needs Wan Fun-Control / VACE / LTX-2 in ComfyUI, a GPU, and a rendered
  control **video** (a per-frame sequence, not one image). 3D-consistency in video
  is an active 2026 research front (Geometry Forcing, etc.), not a knob in
  shipping consumer tools.

The big closed APIs — **Seedance / Kling / Veo / Sora — expose NO depth/canny/
normal channel.** They take image + text + camera-move words. So a greybox depth
map does nothing for them; the greybox **beauty render as the init** is what locks
their geometry. Do not tell a user a depth pass will frame-lock Seedance — it
won't.

## The two paths in practice

### Path A — beauty-as-init (DEFAULT, works everywhere)

1. Render the beauty frame at the camera mark, at the delivery aspect.
2. Send it as the image-to-video INIT to the hosted model + a text prompt
   carrying materials/lighting/style + ONE camera move.
3. For motion, also render the move's END pose and send both as FIRST+LAST.
4. Cross-shot consistency = reuse the SAME greybox + same props + same lighting +
   same style prompt across every shot's init; vary only the camera.

This is the whole job for 95% of work. The greybox guarantees the two endpoints
share identical geometry, so the interpolation stays on-set.

### Path B — depth/canny control video (ADVANCED, local GPU)

Only when frame-by-frame geometry lock is mandatory AND a GPU + ComfyUI are
available:

1. Render the FULL camera move as a per-frame **sequence** (one image per frame).
2. Convert to a depth (Depth Anything v2 convention) or canny control video.
3. Run Wan 2.2 Fun-Control / Wan VACE / LTX-2 ControlNet in ComfyUI.

This is the only path that genuinely "locks geometry across frames." Flag it as
local-GPU and don't default to it.

## Depth encoding — get this right or control inverts

ControlNet / Depth-Anything depth is **inverse depth (disparity)**, normalized to
0–255, with **NEAR = WHITE (255), FAR = BLACK (0)**. A raw Three.js or Blender
Z-buffer is the **opposite** convention (linear, and typically near=dark). So a
render-pass → depth-control bridge must:

1. read linear Z,
2. normalize to the scene's near/far range,
3. **invert** so near→white, far→black (convert to disparity),
4. write 8-bit grayscale.

Skip the invert and the geometry control comes out backwards. Depth Anything v2
(ViT-L) is the 2026 preprocessor of record (supersedes MiDaS) that VACE/Wan-Fun
expect — matching its convention is what makes the pass usable.

## Aspect — match the delivery before handoff

i2v models inherit the init frame's aspect. Render the greybox at the target
delivery aspect (**9:16** for shorts, **16:9** for wide) BEFORE handoff, or you
get crop/letterbox. The template's `SCENE.aspect` does this and letterboxes the
canvas so the screenshot is exactly the target frame.

## TL;DR for the skill

- Make the **beauty** render. Send it as the i2v init. Render the move's end pose
  too. That's the supported, universal path.
- Only reach for depth/canny if you have a local GPU + ComfyUI and need
  frame-perfect lock — and then normalize+invert the depth.
- Never claim a depth/canny pass controls a hosted API.
