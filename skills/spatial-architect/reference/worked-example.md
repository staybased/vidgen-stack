# Worked Example — "A lone figure enters a temple courtyard at dusk"

A generic-but-vivid 4-shot scene that exercises the whole skill: an establishing
wide, a tracking approach, an eyeline/insert, and a low push to the shrine. We hold
geometry across all four cuts so the figure never teleports, the shrine never moves,
and the dusk light never flips.

**Inputs assumed locked:** `storyboard` gives the 4 beats (arrive → approach →
look → reach the shrine); `production-design` plate shows a square stone courtyard,
shrine on the north wall, a central well, a gate on the south wall, brazier light;
`story-bible` gives the figure's identity anchor ("a hooded traveler in a dust-grey
cloak"). We add only the WHERE.

## Step 1 — Validate geometry vs the plate

Plate confirms: shrine = north wall (BG from a south camera), well = center (MG),
gate = south wall, brazier = center-north (warm key from BG). No north window, so we
plan no shot arcing toward one. Good — the geometry supports the shot list.

## Step 2 — Overhead floor plan

North up. Scale `1 cell ≈ 2 m` (courtyard ≈ 20 m × 16 m). The figure's journey —
gate (south) → shrine (north) — **IS the axis of action**, so it runs vertically.
Every camera sits on that axis at the south end, looking north, so the figure
always recedes **screen-center, moving away from camera**; nothing can flip sides.
(Push a camera off to one side for a profile and you must keep all of them on that
same side — the 180-degree rule.)

```
          N
          ▲
  ┌────────────────────────────┐
  │  ▓▓▓ SHRINE (north) ▓▓▓▓▓   │   landmark: lit shrine steps — BG
  │          [brazier]          │   light: warm, center-north — BG key
  │              ·              │
  │             A3              │   A3: base of the shrine
  │              ·              │
  │           [well] A2         │   A2: figure stops at the well — MG
  │              ·              │
  │             C3▲             │   C3: low/eye-level — static, then push-in
  │              ·              │
  │             C2▲             │   C2: eye-level — slow follow-push from behind
  │              ·              │
  │             A1●             │   A1: figure enters — FG
  │             C1▲             │   C1: wide, low, at the gate, looking N
  └──────────[ GATE ]──────────┘
          ▼ S (road)
```

Key: `●`=actor start · `▲`=camera (point=facing) · `·`=path / **axis of action** ·
`[ ]`=landmark. All four camera marks (C1, C2, C3 — C4 reuses C3's line) sit on the
gate→shrine axis looking north, so the figure reads consistently **screen-center,
moving away from camera (into the background)** across every cut.

## Step 3 — Stable spatial identity

- **Figure:** screen-center; primary plane shifts FG→MG→BG as she walks away (that
  shift IS the depth story); always moving north / away from camera.
- **Shrine:** background, frame-center, pinned.
- **Well:** midground, frame-center, pinned.
- **Key light:** warm, from the background (brazier); cool dusk fill from
  screen-left (west). Locked for all four shots.

## Step 4 — Per-shot camera + blocking spec

| Shot | Cam | Height/angle | ONE move (path) | Figure blocking | Screen dir | FG / MG / BG | Camera |
|---|---|---|---|---|---|---|---|
| 1 establish | C1 | low, wide | static | enters at gate (FG), faces away, steps in | moving away | flagstones / gate arch / shrine | on axis, looking N |
| 2 approach | C2 | eye-level | slow follow-push from behind (camera moves N with her) | walks gate→well, back to camera | moving away, screen-center | dust motes / figure / well+shrine | on axis, looking N |
| 3 look | C3 | eye-level | static | stops at well, turns head to look up at shrine | looks frame-N (up, away) | well rim / figure / lit shrine | on axis, looking N |
| 4 reach | C3 | low | slow push-in toward shrine | walks well→shrine base, climbs first step | moving away, screen-center | well / figure / shrine steps | on axis, looking N |

Checklist: axis held (all cameras on the gate→shrine line, looking N — none cross to
the other side) ✓; one move each ✓; sight-line shot 3 is figure→shrine, both lie
north along the axis, camera behind = clear ✓; paths clear of well/walls ✓; scale:
gate→shrine ≈ 14 m ≈ ~14 s of slow walking, split across shots 1–2 and 4, matches
the storyboard ✓; no airborne beats, so no gravity anchor needed ✓.

## Step 5 — Continuity-lock phrases (paste verbatim into all 4 shots)

- `the lit shrine stays in the background, frame-center`
- `the stone well stays in the midground, frame-center`
- `warm light from the background, cool dusk from screen-left`
- `the hooded figure stays screen-center, moving away from camera`
- `strong foreground / midground / background separation`
- `no axis breaks, center-safe`

## Step 6 — Paste-ready prompt-injection blocks

Each drops in after the subject anchor ("a hooded traveler in a dust-grey cloak…")
and before the world/camera layer. Spatial facts front-loaded, exactly one move,
plain-English negatives.

**Shot 1 — establish:**
> *Spatial anchor:* the lit shrine stays in the background frame-center; the figure
> enters from the gate in the foreground, back to camera, and steps in toward the
> shrine, screen-center. Low wide static camera, no movement; warm light from the
> background, cool dusk from screen-left. Clear foreground (worn flagstones),
> midground (gate arch), background (shrine steps) — strong depth separation. No
> axis breaks, center-safe, no floating.

**Shot 2 — approach:**
> *Spatial anchor:* the shrine stays background frame-center, the stone well stays
> midground frame-center; the figure walks away from camera toward the well,
> screen-center, back to lens. ONE slow tracking push from behind, following her and
> holding her center-frame; warm light from the background, cool dusk from screen-left. Dust
> motes foreground, figure midground, well and shrine background — strong depth
> separation. No axis breaks, center-safe.

**Shot 3 — look:**
> *Spatial anchor:* the figure stands at the well in the midground, screen-center,
> and tilts her head up to look toward the lit shrine in the background frame-center
> (gaze toward frame-top/north). Static eye-level camera, no movement; warm light
> from the background, cool dusk from screen-left. Well rim foreground, figure
> midground, shrine background — strong depth separation. No axis breaks, center-safe.

**Shot 4 — reach:**
> *Spatial anchor:* the lit shrine stays in the background frame-center; the figure
> walks away from camera from the well to the shrine base, screen-center, and steps
> up onto the first stone step. ONE slow low push-in toward the shrine; warm light
> from the background, cool dusk from screen-left. Well foreground, figure midground,
> shrine steps background — strong depth separation. No axis breaks, center-safe.

## What this bought us

Across four cuts: the shrine and well never move, the figure never flips sides, the
dusk key never reverses, depth is explicit every shot (so no flat output), and each
shot carries exactly one move. The figure's FG→MG→BG drift is intentional depth
storytelling, not drift. Hand these four blocks to `video-prompting` /
`seedance-director`, which add the identity anchor, the per-model token order, and
the footer — then generate.
