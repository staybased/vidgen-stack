# Worked Example — building the temple courtyard in 3D

Carries `spatial-architect`'s worked example ("A lone figure enters a temple
courtyard at dusk") forward end-to-end: take its locked Spatial Bible, map every
camera mark to 3D numbers, build the greybox, serve it, screenshot a control frame
per shot, fill the manifest, and hand the stills to i2v. All free, all local. The
exact `SCENE` spec used here ships in `templates/greybox-scene.html`; the
screenshots described were verified by serving + Playwright.

## Step 0 — inputs (from the architect, already locked)

The `spatial-bible-temple-courtyard.md` gives us:

- **Set Sheet:** stone courtyard ~20 m (E-W) × 16 m (N-S), `1 cell ≈ 2 m`,
  N up. Shrine on the north wall (BG), well dead-center (MG), gate in the south
  wall (FG), brazier center-north (warm key, BG).
- **Floor plan + 180-line:** the gate→shrine walk IS the axis of action; every
  camera sits on it at the south end, looking north. The figure always recedes
  screen-center, moving away — cannot flip sides.
- **Per-Shot spec:** C1 (gate, low, wide, static); C2 (mid, eye-level, slow
  follow-push from behind); C3 (well, eye-level, static look); C4 (well, low,
  slow push-in to the shrine).
- **Continuity lock:** shrine BG frame-center; well MG frame-center; warm light
  from BG, cool dusk from screen-left; figure screen-center moving away; strong
  FG/MG/BG separation; no axis breaks, center-safe.

We add only the BUILD + RENDER.

## Step 1 — map the architect words to 3D numbers

World convention: **N=+Z, E=+X, up=+Y**, room centered on the origin. Scale
`1 cell ≈ 2 m` → 1 unit = 1 m, room `width=20, depth=16`. Shrine at the north wall
→ a box near `z = +7`. Well at center → `[0, .., 0]`. Gate at the south wall →
`z ≈ −8`.

Camera marks, resolved with `reference/camera-mapping.md` (delivery 9:16, so
hFOV→vFOV per the conversion):

| Shot | Mark | Height word → y | Lens word → hFOV | vFOV @9:16 | position | lookAt |
|---|---|---|---|---|---|---|
| S1 establish | C1 | low → 0.5 | wide → 74° | 106.5° | `[0, 0.5, -7.6]` | `[0, 1.6, 5]` |
| S2 approach (start) | C2 | eye-level → 1.6 | wide-normal → 54° | 78.7° | `[0, 1.6, -4]` | `[0, 1.4, 7]` |
| S2 approach (end) | C2-end | eye-level → 1.6 | (same) | 78.7° | `[0, 1.6, -1]` | `[0, 1.4, 7]` |
| S3 look | C3 | eye-level → 1.6 | normal → 50° | 73.6° | `[0, 1.6, -2]` | `[0, 1.4, 7]` |
| S4 reach (start) | C4 | low → 0.6 | normal → 50° | 73.6° | `[0, 0.6, -1.5]` | `[0, 1.6, 7]` |
| S4 reach (end) | C4-end | low → 0.6 | (same) | 73.6° | `[0, 0.6, 1.5]` | `[0, 1.6, 7]` |

Notice the move shots (S2, S4) each get TWO marks — the push's start and end pose.
Render both → first frame + last frame, the i2v interpolation anchors. Static shots
(S1, S3) render once.

## Step 2 — the SCENE SPEC

This is the editable block at the top of `templates/greybox-scene.html` (abridged;
the file holds the full version):

```js
const SCENE = {
  name: 'temple-courtyard',
  room: { width: 20, depth: 16, wallHeight: 4 },
  aspect: '9:16',
  props: [
    { id: 'north-wall', position: [0, 2, 8],   size: [20, 4, 0.4], tone: 0.42 },
    { id: 'shrine',     position: [0, 1.4, 7], size: [4, 2.8, 1.2], tone: 0.72 },
    { id: 'shrine-step',position: [0, 0.25, 6],size: [5, 0.5, 0.8], tone: 0.6 },
    { id: 'brazier',    position: [0, 0.9, 6.2],size:[0.5, 1.8, 0.5],tone: 0.5 },
    { id: 'east-wall',  position: [10, 2, 0],  size: [0.4, 4, 16], tone: 0.34 },
    { id: 'west-wall',  position: [-10, 2, 0], size: [0.4, 4, 16], tone: 0.34 },
    { id: 'well',       position: [0, 0.5, 0], size: [1.6, 1.0, 1.6],tone: 0.55 },
    { id: 'gate-post-w',position: [-2.5,1.6,-8],size:[5, 3.2, 0.4], tone: 0.4 },
    { id: 'gate-post-e',position: [2.5,1.6,-8], size:[5, 3.2, 0.4], tone: 0.4 },
    { id: 'gate-arch',  position: [0, 3.4, -8], size:[5, 0.6, 0.4], tone: 0.4 },
    { id: 'figure',     position: [0, 0.9, -5.5],size:[0.5,1.8,0.4],tone: 0.85 },
  ],
  marks: [
    { name: 'C1-establish', position:[0,0.5,-7.6], lookAt:[0,1.6,5], fovDeg:74 },
    { name: 'C2-approach',  position:[0,1.6,-4],   lookAt:[0,1.4,7], fovDeg:54 },
    { name: 'C2-approach-end',position:[0,1.6,-1], lookAt:[0,1.4,7], fovDeg:54 },
    { name: 'C3-look',      position:[0,1.6,-2],   lookAt:[0,1.4,7], fovDeg:50 },
    { name: 'C4-reach',     position:[0,0.6,-1.5], lookAt:[0,1.6,7], fovDeg:50 },
  ],
};
```

`fovDeg` is the **horizontal** FOV (the lens word); the page converts it to
three.js vertical fov for the 9:16 aspect. The `figure` prop is parked at the gate
(A1, FG) for the establishing default; move its `position.z` to `0` for the well
shots (A2) and `+5` for the shrine (A3) before re-rendering those marks.

## Step 3 — serve + screenshot (the exact commands)

```bash
# 1) serve the greybox (run from the templates folder)
python3 -m http.server 8799
#    (free, local, $0 — no Higgsfield call of any kind)

# 2) per camera mark: navigate ?mark=N, wait for paint, screenshot.
#    The orchestrator's Playwright MCP does this:
#      browser_navigate  http://127.0.0.1:8799/greybox-scene.html?mark=0
#      browser_wait_for  (the #ready[data-state=ready] flag / window.__greyboxReady)
#      browser_take_screenshot -> S1-establish/init.png
#    repeat for mark=1 (S2 first), mark=2 (S2 last), mark=3 (S3), mark=4 (S4),
#    moving the figure prop for the well/shrine shots.
#
#    add &hud=1 to overlay the camera math while authoring;
#    drop it for the clean control-frame capture.
#    bust the browser cache between edits with &v=N.
```

No `?mark` param renders a 3/4 bird's-eye OVERVIEW of the whole set — use it to
sanity-check geometry (walls, well, gate, shrine all in place; no camera clipping)
before shooting marks.

## Step 4 — the resulting control frames

Each render is a flat-shaded grey 9:16 frame from that mark's camera, at the
converted FOV, with the locked north/west lighting:

- **S1 (mark=0):** low wide from the gate — figure (FG) reading screen-center
  against the courtyard depth, shrine block at the far +Z wall (BG). The
  establishing init.
- **S2 first/last (mark=1, mark=2):** eye-level from mid-courtyard pushing toward
  the shrine; the two poses share identical geometry, differing only in distance —
  the interpolation endpoints.
- **S3 (mark=3):** eye-level static at the well; figure (MG) between the well rim
  (FG) and the lit shrine (BG).
- **S4 first/last (mark=4 + its end pose):** low push to the shrine steps.

The geometry is identical across all of them because they're the SAME model from
different angles — exactly the cross-shot lock the architect designs and this skill
enforces with an image.

## Step 5 — fill the manifest

Drop the frame paths + the resolved camera params + the ONE move into
`shot-manifest.json` (the filled temple-courtyard version ships as the template).
Every shot record carries `frames.init` (and `frames.last` for moves), the camera
block (position/lookAt/fov_h/fov_v/height_word/lens_word), and the move
(name/rhythm/clause/start_pos/end_pos).

## Step 6 — hand off to i2v

- **Hosted (works everywhere):** send each shot's `init.png` as the
  image-to-video INIT to higgsfield i2v (Seedance/Kling/Veo) with the architect's
  prompt-injection block as the text (one move, plain-English negatives, SFW).
  For S2/S4, send `first.png` + `last.png` as the first+last keyframe pair.
- **Credit discipline:** the engineer STOPS here, at the stills. The human fires
  the video step (free web-app/Prompt-Runner path for unlimited Seedance, or a
  deliberately-chosen credit-charged CLI clip). The render never spent a credit.

## What this bought us

Four cuts, one greybox. The shrine and well never move, the figure never flips
sides, the dusk key never reverses, every shot carries exactly one move, and the
FG→MG→BG drift is the intended depth story. Because every i2v init is the same 3D
model from a new angle, the geometry is guaranteed by the picture — not described
in prose the model can drift on. Architect designed the WHERE; engineer built it
and shot it.
