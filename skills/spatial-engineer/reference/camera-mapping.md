# Camera Mapping — architect words → 3D numbers

The translation tables that turn Layer-A grid facts (and the architect's
prompt-facing words) into concrete Three.js camera + scene parameters. This is
the mechanical core of the skill. The `templates/greybox-scene.html` applies all
of it; this file is the reference + the math so you can verify or hand-place.

## 0. World convention (used by the template)

Right-handed, **Y-up**. Compass mapping: **NORTH = +Z, EAST = +X, UP = +Y**. So
"looking north" means the camera's `lookAt` is a point at greater +Z. Keep the
compass fixed for a set; the camera rotates around the world, the world does not
rotate. (If a project prefers a different north axis, pick one and keep it
consistent — the template centers the room on the origin.)

## 1. Grid cells → meters

The Set Sheet gives a scale notation. Apply it literally.

| Bible says | 3D |
|---|---|
| `1 cell ≈ 2 m` | 1 grid cell = 2.0 world units |
| courtyard `20 m × 16 m` | `room.width = 20` (E-W, X), `room.depth = 16` (N-S, Z) |
| landmark "shrine, north wall, frame-center" | a box at `[0, h/2, +depth/2 − wallInset]` |
| actor mark `A2` at the well (center) | figure prop at `[0, 0.9, 0]` |

Center the footprint on the origin so screen-center maps to `x = 0`. A landmark
"frame-center" lives at `x = 0`; "screen-right" at `x > 0`; "screen-left" at
`x < 0` (viewer's POV — the mirror of stage-left/right; the architect already
did that flip in the Coordinate Vocabulary).

## 2. Height word → camera Y (meters)

Read the architect's height word; never a degree. Eye height ≈ 1.6 m is the
anchor.

| Height word | camera.position.y | lookAt bias |
|---|---|---|
| worm's-eye (extreme low) | ~0.2 m | lookAt.y noticeably ABOVE camera.y (lens points up) |
| low-angle / low | ~0.3–0.5 m | lookAt.y above camera.y (slight up) |
| eye-level | ~1.6 m | lookAt.y ≈ camera.y (level) |
| high-angle / high | ~2.5–4 m | lookAt.y BELOW camera.y (looking down) |
| overhead / top-down / bird's-eye | directly above target | lookAt straight down (lookAt = target.xz, y≈0) |

"Tilted slightly down" = put the lookAt point a touch lower than the camera; do
not introduce a degree number.

## 3. Lens word → FOV (with the math)

The architect ships a lens EFFECT word; convert to a **horizontal FOV**, then to
Three.js's required **vertical FOV** for your aspect.

Canonical virtual camera = **full-frame 36 × 24 mm sensor** (diagonal 43.27 mm).

```
hFOV = 2 · atan( 36 / (2 · focal) )        # horizontal, degrees after ·180/π
vFOV = 2 · atan( 24 / (2 · focal) )        # vertical
focal = 36 / (2 · tan(hFOV/2))             # inverse: hFOV → focal
```

Reference values (horizontal FOV on full frame — verified):

| Lens word | focal | hFOV | vFOV (sensor) |
|---|---|---|---|
| ultra-wide | 14 mm | ~104° | ~81° |
| wide / establishing | 18 mm | ~90° | ~67° |
| wide (default establish) | 24 mm | ~74° | ~53° |
| wide-normal | 35 mm | ~54° | ~38° |
| normal / natural | 50 mm | ~40° | ~27° |
| tight / portrait / compressed | 85 mm | ~24° | ~16° |

Pick by word: **wide → ~74° hFOV (≈24 mm); normal → ~40° (≈50 mm); tight →
~24° (≈85 mm).** DOF words (shallow/deep) are post/prompt hints, not FOV — a
greybox has deep focus by default; declare "shallow depth of field" in the prompt
if wanted (or add an `EffectComposer` bokeh pass for a fancier render).

### hFOV → Three.js vertical FOV (REQUIRED — this trips people up)

`THREE.PerspectiveCamera` takes **vertical** fov + aspect. Convert:

```
vFOV = 2 · atan( tan(hFOV/2) / aspect )      # aspect = width/height
```

Worked: a **74° wide lens**
- at **16:9** (aspect 1.778) → vFOV ≈ **45.9°**
- at **9:16** (aspect 0.5625) → vFOV ≈ **106.5°**

(The template prints exactly this in its HUD; the verified 9:16 capture shows
`hFOV 74° vFOV 106.5°`.) So the SAME lens word gives wildly different three.js fov
numbers per aspect — always pass the aspect through the conversion. The template's
`hFovToVFov(hFovDeg, aspect)` does it; if hand-coding, do not skip it.

## 4. Floor-plan position + compass → world xyz + lookAt

A camera mark in the bible is `{ grid_pos, height_word, lens_word, facing }`.
Resolve each piece:

```
position = gridToWorld(grid_pos)            # cells→meters, centered on origin
position.y = heightWordToY(height_word)     # table §2
lookAt    = the facing target               # "looking north" → a point at +Z
                                            #   e.g. the shrine center [0, 1.6, +7]
fov_h     = lensWordToHFov(lens_word)       # table §3
fov_v     = hFovToVFov(fov_h, aspect)       # §3 conversion, then give to three.js
```

Azimuth form (camera circling a subject at radius r, height y):
`position = target + r·(sin az, 0, cos az)` then `camera.lookAt(target)`. For an
on-axis shot looking north, az = 180° (camera south of subject) — which is the
temple-courtyard case: every camera sits at the south end on `x=0`, looking at the
shrine at +Z.

## 5. The ONE move, start → end → first/last frames

The architect gives exactly one named move + a start→end path. Translate it into a
**camera tween from pose A to pose B**, then render **both endpoints**. Pose A's
render = the first frame; Pose B's render = the last frame. That pair is the
first+last interpolation anchor (`seedance-director` always wants it).

| Move | Pose A → Pose B (what changes) | Renders |
|---|---|---|
| push-in / dolly-in | position moves TOWARD subject (−distance) | A=far, B=near |
| pull-back / dolly-out | position moves AWAY | A=near, B=far |
| track / truck L·R | position slides on X (parallel to action) | A=left, B=right |
| pedestal / boom up·down | position.y changes only | A=low, B=high |
| pan L·R | **rotation only** — lookAt swings, position fixed | A,B share position; lookAt differs |
| tilt up·down | rotation only, vertical — lookAt.y swings | A,B share position; lookAt.y differs |
| crane / jib | position arcs (Y rises while moving) + lookAt holds | A=low/back, B=high/forward |
| orbit / arc | position circles subject (az changes) | A,B at different az, subject centered |
| drone / aerial | position high, sweeps over | A,B along the fly path |
| static | no change | single render (init only) |

Rhythm words (slow/smooth/gradual/abrupt/violent/snap) **modify** the move — they
do not add a second move and do not change the two endpoints; they describe the
interpolation, which the prompt (not the greybox) carries.

> **Pan/tilt are rotation-in-place**: pose A and pose B share `position` and
> differ only in `lookAt`. Push/track/pedestal/crane/orbit physically translate:
> `position` differs. Get this right or the two endpoints describe the wrong move.

In the template, model a move with TWO marks (e.g. `C2-approach` and
`C2-approach-end`) and screenshot both.

## 6. Depth-plane contents → Z placement

The architect names FG/MG/BG contents. Place them at distinct distances from the
camera so the render shows real separation (and so a depth pass, if you make one,
encodes it):

| Plane | Place at | Reads as |
|---|---|---|
| foreground (FG) | nearest the camera (small −distance from it) | close, may be soft/dark |
| midground (MG) | the action zone, mid distance | the subject, sharp/bright |
| background (BG) | far landmarks at the far wall | deep, muted |

"Strong depth separation" = make sure there's a meaningful Z gap between the three
and that something occupies each. The overview render is the fastest way to eyeball
the gaps before shooting marks.

## 7. Light direction → fixed lights

The bible locks ONE key-light direction for the set. Set it once in the scene and
never change it between shots (changing it = set drift):

| Bible says | 3D |
|---|---|
| "warm key from the background" | a directional light from the +Z / north side, slightly above |
| "cool dusk from screen-left" | a dimmer fill from −X / west |
| "motivated glow from the [lamp] in the midground" | a point light at the lamp prop |

The template uses a hemisphere fill + a north/up key + a west fill — flat enough
that faces shade for depth without crushing to black, and constant across marks.

## Quick worked example (one camera mark)

Bible: *"C1 — gate (south), low, wide, looking north."* Scale `1 cell ≈ 2 m`,
shrine at the north wall, 9:16 delivery.

- grid_pos gate (south, center) → `position ≈ [0, _, −7.6]` (south end, on x=0)
- height "low" → `position.y ≈ 0.5`
- facing "looking north" / at the shrine → `lookAt ≈ [0, 1.6, 5]`
- lens "wide" → hFOV ≈ 74° → at 9:16, vFOV ≈ 106.5° (give 106.5 to three.js)

That is exactly the verified `C1-establish` mark in the template.
