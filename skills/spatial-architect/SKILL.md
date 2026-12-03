---
name: spatial-architect
description: >-
  The WHERE layer for multi-shot AI video. Locks set geometry, an overhead floor
  plan, a coordinate vocabulary, and per-shot camera paths + blocking into a
  Spatial Bible so prompts stay spatially coherent across cuts — no geography
  drift, no flipped object placement, no teleporting subjects, no axis/eyeline
  breaks, no floating/scale errors. Keeps a precise INTERNAL grid for the human
  and TRANSLATES it into the spatial language video models actually honor (depth
  planes, screen-left/right, camera height, ONE move per shot, light direction).
  Use when the user says "lock the geography", "spatial bible", "block this
  scene", "keep the set consistent", "floor plan for the shoot", "coordinate the
  camera move", "make sure characters don't teleport between shots", "how do the
  shots flow through the space", or is planning a multi-shot AI video and needs
  geometry to stay coherent across cuts. Typically runs AFTER `narrative-structure`
  and `story-bible`, alongside/after `storyboard` and `production-design`, and
  BEFORE `video-prompting`/`seedance-director`. Owns WHERE; `story-bible` owns
  WHO/what-looks-like. Outputs a `spatial-bible-<slug>.md`.
---

# Spatial Architect

Geography drift is as much an AI-slop tell as a drifting face. The sofa jumps from
frame-left to frame-right, the character exits a doorway on the left and enters
the next shot from the left (impossible), a body floats instead of falling, the
camera "pushes in" through a wall. The cause is always the same: **the spatial
facts were re-invented in prose for each prompt instead of derived from one locked
map.** This skill fixes that once, upstream, so every downstream prompt inherits a
consistent WHERE.

`story-bible` owns WHO and what-it-looks-like (identity anchors, palette, lens,
grade). This owns **WHERE** — space, geometry, blocking, camera position, the
180-line. They are orthogonal locks; a piece needs both.

> One spatial bible = one location/set. Store it as a file and treat it as the
> source of truth — `storyboard`, `video-prompting`, and every generation prompt
> copy the spatial phrases *from* it verbatim, never paraphrase. **Coordinate
> vocabulary drift by paraphrase is the silent killer.**

## The dual-layer principle (the spine of this skill)

Video models (Seedance, Veo, Sora, Kling — t2v or i2v) **cannot parse literal
coordinates**, degree angles, metric focal lengths, or the 180-degree rule. They
*can* reliably render named **depth planes** (foreground/midground/background),
**screen-position** words (screen-left/right/center, near/far), **camera height +
angle** words (low/high/eye-level/overhead), **lens EFFECT** cues (shallow DOF,
wide establishing), **one named camera move** per shot, and **light direction**.

So this skill runs two layers at once:

```
  LAYER A — INTERNAL MODEL (for the architect; precise, never shipped)
  overhead floor-plan grid + compass + landmarks + numbered camera marks (C1,C2)
  + actor marks (A1,A2) + the explicit 180-line drawn through the subjects
        │  the map is what makes the language consistent shot-to-shot
        ▼  TRANSLATE
  LAYER B — PROMPT-FACING LANGUAGE (shipped; what the model honors)
  "sofa stays frame-left in the midground; subject crosses from the doorway
   (background) toward the window (foreground); low, eye-level camera, one slow
   push-in; warm light from screen-right."
```

Maintaining Layer A is **the only reason** Layer B stays consistent across cuts.
If you write Layer B freehand per shot, the chair migrates by shot 5. The grid is
the memory; the translation is mechanical.

## Where it sits in the pipeline

```
narrative-structure (beats)
  └► story-bible (WHO + look)          [identity locks]
      └► storyboard (shot list)        [the plan: size/angle/move/subject]
          └► production-design (location plates)  [WHAT the place looks like]
              └► SPATIAL-ARCHITECT  ◄── you are here  (WHERE: grid + blocking + paths)
                  └► video-prompting / seedance-director  (prompt SYNTAX, per model)
                      └► higgsfield / grok / fal / remotion  (generate)
```

It consumes the beat + shot list (`storyboard`), the location plate + area
descriptions (`production-design`), and the avatar + physique (`casting-director`).
It outputs the spatial-bible file plus a paste-ready **prompt-injection block** per
shot that drops into the existing `video-prompting` formula and the
`seedance-director` 8-layer assembly.

> **Forward pointer.** This skill designs the space in *words*. The sibling
> **spatial-engineer** (built) *builds* it: greybox the set in 3D, render
> control frames, and feed them as i2v / depth-ControlNet conditions so geometry is
> *guaranteed by an image* rather than *described in text*. The third leg,
> **spatial-audio** (built), then fills the same space with sound — computing
> reverb from the dimensions + materials you lock in the Set Sheet. Architect
> plans; engineer builds; audio fills. The floor plan and coordinate vocabulary you
> lock here become both the greybox's blueprint and the room's acoustic model.

## What it owns — and the boundaries

**Owns:** set geometry (walls/doors/furniture positions), the overhead floor plan,
the coordinate vocabulary (internal grid ↔ prompt language), per-shot camera
marks + camera paths, blocking zones + actor marks, the 180-line / axis choice,
sight-lines, and the spatial continuity-lock phrases.

**Does NOT own (hand these back):**

| Want to… | That's | not spatial-architect |
|---|---|---|
| write character/face descriptions | `casting-director` / `story-bible` | — |
| describe what the location *looks like* (materials/palette) | `production-design` | — |
| write the shot list (sizes, durations, audio) | `storyboard` | — |
| assemble the final prompt string / per-model token order | `video-prompting` / `seedance-director` | — |
| decide the story beats / arc | `narrative-structure` | — |
| explain WHY a lens/move conveys a feeling | `cinematography` (reference) | — |
| write the geography-lock *prose line* in a Seedance prompt | `seedance-director` (you supply the DATA it's built from) | — |

## The six artifacts (the `spatial-bible-<slug>.md`)

Full fill-in skeleton in `templates/spatial-bible-template.md`. Six sections:

1. **Set Sheet (per location)** — dimensions + scale notation (e.g. `1 cell = 1m`),
   walls/boundaries, entrances/exits, key landmarks/furniture *with positions*,
   surfaces/materials (pointer to `production-design`, don't re-describe), light
   sources *by position + quality*, atmosphere.
2. **Overhead Floor Plan** — an ASCII top-down grid with compass orientation,
   labeled landmarks, camera marks (C1, C2…) and actor marks (A1, A2…), and the
   180-line drawn through the subjects.
3. **Coordinate Vocabulary** — the controlled internal terms AND their
   prompt-facing translations (see `reference/coordinate-vocabulary.md`).
4. **Per-Shot Camera + Blocking Spec** — camera mark/height/facing, the single
   movement path, subject blocking + facing + movement, screen direction, FG/MG/BG
   contents, and which side of the 180-line the camera sits on.
5. **Continuity Lock** — the exact descriptive phrases that must appear VERBATIM in
   every shot of a set; axis + screen-direction rules; light-direction lock; scale
   + gravity anchors (see `reference/continuity-rules.md`).
6. **Prompt-Injection Block** — the exact spatial sentence(s) to paste, anchored in
   the first 20–30 words, exactly ONE camera move, plain-English negatives.

## Workflow

0. **Gather inputs.** Confirm the `storyboard` shot list, the `production-design`
   plate(s), and any `casting-director` physique are locked. You are adding the
   spatial layer to an approved plan, not inventing the plan.
1. **Validate geometry against the plate.** Before drawing anything: does the plate
   actually show the walls/doors/windows your shots assume? ("Shot 5 arcs toward a
   north window — does the aerial show one?") If not, revise the plan or ask
   `production-design` to regenerate. **Location scouting validates the floor plan,
   not the reverse.**
2. **Draw the overhead floor plan.** Grid + compass + scale + landmarks. Place
   camera marks and actor marks. **Pick the 180-line** through the two key
   subjects and draw it — every camera mark must sit on one side of it.
3. **Assign stable spatial identity.** Give each recurring subject a stable
   screen-side and a primary depth plane for the sequence. Write it down; restate
   it every shot.
4. **Spec each shot** (artifact 4): mark, height/angle, the ONE move + its
   start→end path, FG/MG/BG contents, screen direction, gaze.
5. **Run the continuity + blocking checklist** (`reference/continuity-rules.md`):
   no axis flips, sight-lines clear, camera path doesn't clip furniture/walls,
   scale matches plate, gravity/contact stated for airborne or falling beats.
6. **Translate to injection blocks** (artifact 6) and **save the bible** as
   `spatial-bible-<slug>.md` in the project.
7. **Hand to `video-prompting` / `seedance-director`** — they paste the block,
   add per-model token order, and generate.

## Inline example — overhead floor plan

A small temple courtyard, viewed top-down. `N` is up. Scale: `1 cell ≈ 2 m`.
The figure walks from the gate (south) to the shrine (north) — **that path IS the
axis of action**, so it runs vertically and the cameras sit on it, looking north.

```
          N (uphill)
          ▲
  ┌────────────────────────────┐
  │  ▓▓▓ SHRINE STEPS ▓▓▓▓▓▓▓   │   landmark: lit shrine, north wall — BG
  │          [brazier]          │   light: warm key, center-north — from BG
  │              ·              │
  │           [well] A2         │   A2: figure stops at the well — MG
  │              ·              │
  │             C2▲             │   C2: eye-level, follows from behind (on axis)
  │              ·              │
  │             A1●             │   A1: figure enters at the gate — FG
  │             C1▲             │   C1: low + wide, at the gate, looking N
  └──────────[ GATE ]──────────┘
          ▼ S (downhill, road)
```

Key: `●`=start mark, `▲`=camera (point = facing), `·`=movement path = **the axis of
action**, `[ ]`=furniture/prop. **Both cameras sit on the axis at the south end,
looking north**, so the figure always recedes screen-center and can never flip
sides. The moment a shot needs an off-axis angle (a profile or 3/4), pick EAST *or*
WEST of this line and keep every camera on that one side — that is the 180-degree
rule (`reference/continuity-rules.md`). Worked end-to-end in
`reference/worked-example.md`.

## Prompt-injection format — before / after

The block is one or two sentences, **front-loaded** (spatial facts inside the first
20–30 words, per the `seedance-director` law), with exactly ONE camera move and
plain-English negatives. It slots in **after the subject anchor, before the world/
camera layer** in the 8-layer assembly.

**BEFORE (freehand prose — drifts):**

> A lone figure walks into a temple courtyard at dusk. The camera moves around as
> they approach the shrine. It's atmospheric and moody.

Problems: no depth planes (flat), no screen-side (axis can flip next shot), "moves
around" = multiple ambiguous moves (mush), nothing pinned (shrine can teleport),
no light direction (set drift), no gravity/scale anchor.

**AFTER (spatial-architect injection block):**

> *Spatial anchor:* the stone shrine stays in the background frame-center; the
> figure enters from the gate in the foreground and walks straight away from
> camera toward the shrine, staying screen-center. Low eye-level camera, ONE slow
> push-in along the central path; warm brazier light from the background. Clear
> foreground (worn flagstones), midground (the figure), background (lit shrine
> steps) — strong depth separation. No axis breaks, no floating, center-safe.

Every noun is pinned, the move count is exactly one, the light has a direction,
depth is spelled out, and the negatives are inline (never `--no x`). Paste this
verbatim into shot after shot; only the *figure's* state changes.

## Failure modes it prevents

| Symptom | Diagnosis | Fix (this skill provides) |
|---|---|---|
| Subject teleports (exits frame-left, re-enters from left) | no floor plan / axis not chosen | overhead plan + 180-line; restate screen-side every shot |
| Object flips sides shot-to-shot (sofa left→right) | spatial facts re-invented in prose | pin everything; only the named mover moves; verbatim phrase lock |
| Eyeline mismatch (two characters don't read as sharing space) | no sight-line validation | sight-lines table + both cameras same side of axis |
| Flat / depthless output | multiple subjects, no plane assigned | name FG/MG/BG contents + "strong depth separation" |
| Camera-move mush | 2+ moves in one generation | enforce exactly ONE named move per shot |
| Camera clips wall/furniture | path planned in 2D only, ignores objects | camera-path checks furniture; height/angle words, not metrics |
| Floating body / weightless airborne | model levitates on "airborne" | violent-gravity anchor: launched→falls→crashes with consequence |
| Scale mismatch (walk takes wrong time) | floor-plan scale not cross-checked vs plate + duration | scale notation in set sheet; cross-ref move duration |
| Set drift (light/sky changes per shot) | anchor facts not restated | light-direction lock; verbatim anchor block every prompt |
| Coordinate literalism ("2m left, 45°, 35mm") | shipped internal grid to the model | TRANSLATE to screen-side + height word + lens effect |
| Tried to write the face/material here | wrong skill | hand to `casting-director` / `production-design` |

## Consistency mantras (parallel to `story-bible`)

- **Coordinate-vocabulary drift by paraphrase is the silent killer** — paste, never rewrite.
- **No floor plan = weak lock** — draw the grid before the first prompt.
- **One spatial bible per location** — fork the bible and you fork the geometry.
- **The model holds no "cut"** — author screen direction into *every* prompt; it won't infer the axis.

## Pairs with

- `storyboard` — receives the beat + shot list; spatial-architect enriches each row with mark #, depth plane, screen-side, sight-line note.
- `production-design` — receives the location plate + area descriptions; spatial-architect validates geometry against it (bidirectional loop).
- `casting-director` — receives the avatar + physique; spatial-architect checks doorway clearance + sight-lines fit the build.
- `video-prompting` — consumes the coordinate vocabulary + camera-path block into the CAMERA layer.
- `seedance-director` — consumes the geography-lock DATA + blocking zones; it owns the prose phrasing, this owns the geometry.
- `cinematography` — reference for shot sizes, the 180-system theory, and the one-move grammar (consult, don't re-derive).
- **spatial-engineer** (built) — the 3D/greybox/control-frame layer that builds what this skill designs in words.
- **spatial-audio** (built) — the third leg: fills the locked space with sound, deriving room acoustics (RT60) from this skill's Set Sheet dimensions + materials.
