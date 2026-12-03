# Build Methods — the greybox/render ladder

How to turn the Set Sheet into a renderable 3D blockout, ranked by what actually
runs on this Mac. **Default to Tier 1.** The others are situational; two of them
cost credits or require software that is absent here.

## What's on this box (env scan, 2026-06-22)

| Tool | Status | Role |
|---|---|---|
| node | v25.6.0 ✓ | (build-time only; not needed at render) |
| python3 | 3.14.5 ✓ | `python3 -m http.server` — the free static server |
| three.js | 0.160.1 ✓ | the greybox renderer; template loads it from a pinned CDN |
| Playwright | ✓ (orchestrator MCP + `~/Library/Caches/ms-playwright`) | screenshots each camera mark |
| ffmpeg | 8.1 ✓ | optional frame→clip / encode / seamless-loop |
| grok CLI | 0.2.56 ✓ | the FREE still generator (textures/refs), no API key |
| higgsfield CLI / MCP | 0.2.2 ✓ | VIDEO + Soul + `generate_3d` only — **spends credits** |
| **Blender** | **ABSENT** (no binary, no `/Applications/Blender.app`) | excluded from the default path |

The render verb on this box is therefore: **serve a Three.js page, drive a real
Chromium with Playwright, screenshot per `?mark=N`.** No native headless-WebGL
build, no Blender.

## Tier 1 — vanilla Three.js + http.server + Playwright (DEFAULT, $0, local)

The recommended path for every set and every shot.

- **What:** one self-contained HTML page (`templates/greybox-scene.html`) with an
  editable `SCENE` object. It builds flat-shaded grey boxes from the spec, reads
  `?mark=N` from the URL to select the active camera, and renders it full-bleed at
  the delivery aspect — so a screenshot IS that shot's control frame.
- **How:**
  1. Drop your set into the `SCENE` spec (room dims, props as boxes, camera marks).
  2. `python3 -m http.server 8799` in the template's folder.
  3. Navigate `http://127.0.0.1:8799/greybox-scene.html?mark=0`, wait for the
     `#ready[data-state=ready]` flag (or `window.__greyboxReady`), screenshot.
  4. Repeat for each mark / each move's start+end pose.
- **Cost:** $0. **Fidelity:** massing/blocking/camera-accurate flat-shaded
  greybox — exactly what an i2v init frame needs.
- **Reliability recipe (or you get a blank capture):**
  `new THREE.WebGLRenderer({ preserveDrawingBuffer: true, antialias: true })`,
  render, then wait for a **double `requestAnimationFrame`** before
  `page.screenshot()` / `canvas.toDataURL()`; add a ~200–500 ms settle for heavy
  scenes. The template bakes all of this in and exposes `window.captureFrame()`.
- **Cache gotcha:** Chromium (and the MCP chrome profile) hot-caches HTML/JS.
  Bust with a `?v=N` query param or `rm -rf` the
  `~/Library/Caches/ms-playwright-mcp/mcp-chrome-*` profile dir — killing the
  server process alone does NOT clear the browser's disk cache. If you hit
  "Browser is already in use", remove the profile's `SingletonLock`.
- **Why not headless-gl / node `gl`?** Fiddly on macOS (needs xvfb/libGL-style
  deps, no GPU, brittle text-in-texture). The browser path uses Chromium's own
  ANGLE/SwiftShader stack and avoids all of it.

## Tier 2 — Blender headless multi-pass (OPTIONAL, richer, NOT available here)

Only if Blender gets installed. Gives real multi-pass renders (true linear depth,
normals, cryptomatte) via the Compositor.

- **What:** `blender -b set.blend -P render.py`; wire the Render Layer **Depth**
  socket → Composite **Z**, save OPEN_EXR with Z-buffer for a real depth pass.
- **Hard caveat:** **EEVEE has no true-headless support on macOS/Windows**
  (Linux-only since 3.4, and still needs a GL context). On a Mac, headless
  Blender = **Cycles only** (CPU/Metal, slow). Combined with Blender being absent
  on this box, **this is not the default** — keep it as a Linux/Cycles tier if a
  project ever needs real depth/normal EXR passes for a local ControlNet run.
- **Cost:** $0 (once installed). **Fidelity:** highest of the local options
  (genuine multi-pass), at the price of setup + render time.
- The camera params from `reference/camera-mapping.md` port directly to a Blender
  camera (same FOV math; Blender's `lens`/`sensor_fit` mirrors the 36×24 mm model).

## Tier 3 — `generate_3d` for ONE hero prop (OPT-IN, COSTS CREDITS)

To make the init frame look *specific* (a particular statue/vehicle/idol) instead
of a grey box, you may convert a single reference image to a GLB and drop it into
the Three.js scene.

- **What:** image → GLB via higgsfield `generate_3d` (on-box, no separate 3D-gen
  key), or TRELLIS 2 / Hunyuan3D / Tripo / Rodin externally. Load the GLB with
  `GLTFLoader` and place it at the prop's grid position.
- **Hard rules:**
  - **It costs Higgsfield credits.** Flag it explicitly and get a human yes
    before calling — the standing order reserves credits for VIDEO + Soul.
  - **Single objects only.** Image→3D degrades on multi-object scenes; never use
    it to reconstruct a whole set. Greybox the set with primitives; splurge on at
    most one hero prop.
- **Cost:** credits (one prop). **Fidelity:** a real specific mesh in an otherwise
  grey set.

## Tier 4 — gaussian-splat / photogrammetry (FUTURE NOTE)

For a *real* location you can capture: photogrammetry (RealityCapture-class) or
3D Gaussian Splatting (e.g. an iPhone capture pipeline) reconstructs the actual
space as a mesh or splat you can fly a virtual camera through. Not wired up on
this box today; note it as the upgrade path when real-world capture exists —
it makes the greybox the *actual* set, not an approximation.

## Choosing

```
Need a control frame for a shot?
  └─ Yes → Tier 1 (Three.js + http.server + Playwright)   ← almost always this
       └─ Need true depth/normal EXR for a local ControlNet run, and Blender installed?
            └─ Tier 2 (Blender Cycles headless)
       └─ One specific hero object must look real in the init?
            └─ Tier 3 (generate_3d, credit-flagged, human yes)   ← one prop only
       └─ Have a real location captured?
            └─ Tier 4 (splat/photogrammetry, future)
```

When in doubt: Tier 1. It is free, local, verified-runnable, and produces the
beauty init frame that works on every hosted video model.
