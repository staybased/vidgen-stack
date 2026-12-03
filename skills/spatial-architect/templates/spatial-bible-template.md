---
project: <project name>
location_slug: <kebab-slug>
version: 1
date: <YYYY-MM-DD>
story_bible: <path to BIBLE.md, or n/a>
storyboard: <path / link to the shot list this serves>
location_plate: <path to production-design plate, or n/a>
---

# Spatial Bible — <location name>

> One file per location. Copy the spatial phrases FROM here into prompts verbatim.
> The internal grid (Layer A) is for you; only the prompt-facing language
> (Layer B) gets shipped.

---

## 1. Set Sheet

| Field | Value |
|---|---|
| **Dimensions** | <e.g. ~20 m × 16 m courtyard> |
| **Scale notation** | <e.g. 1 grid cell ≈ 2 m> |
| **Walls / boundaries** | <N/E/S/W: what bounds each edge> |
| **Entrances / exits** | <gate (S), side door (E), …> |
| **Atmosphere** | <dusk haze, smoke, dust motes — pointer to production-design> |

**Landmarks / furniture (with positions):**

| Landmark | Position (grid term) | Depth plane (default) | Screen-side (default) |
|---|---|---|---|
| <shrine> | <north wall, center> | <background> | <center> |
| <well> | <center> | <midground> | <center> |
| <brazier> | <center-north> | <background> | <center> |

**Light sources (by position + quality):**

| Source | Position | Quality | Prompt-facing direction |
|---|---|---|---|
| <brazier> | <center-north> | <low, warm, flickering> | <warm light from background> |
| <sky> | <west horizon> | <fading dusk, cool> | <cool ambient from screen-left> |

> Materials/palette live in `production-design` — link, don't duplicate.

---

## 2. Overhead Floor Plan

Top-down. North is up. `●`=actor start mark · `▲/▶/◀/▼`=camera (point=facing) ·
`·`=movement path / **axis of action** · `[ ]`=prop/furniture.

```
          N
          ▲
  ┌────────────────────────────┐
  │  ▓▓▓▓ <NORTH LANDMARK> ▓▓▓  │
  │           [<prop>]          │
  │              ·              │   ← AXIS OF ACTION: the line through your two
  │             A?              │     key subjects (or subject → goal). Draw it,
  │           [<prop>]          │     then keep EVERY camera on ONE side of it
  │              ·              │     (or on the line, looking along it).
  │             C?▲             │   camera marks: point of ▲ = facing
  │              ·              │
  │             A?●             │
  │             C?▲             │
  └──────────[ <ENTRANCE> ]─────┘
          ▼ S
```

> Redraw the axis through YOUR two key subjects. If the action is lateral
> (left ↔ right), the axis is horizontal and cameras stay all-above OR all-below it;
> if a subject walks toward/away (as drawn), the axis is vertical.

**Camera marks:**

| Mark | Grid position | Height / angle | Lens effect | Axis position (which side, or on-axis) |
|---|---|---|---|---|
| C1 | <gate, S> | <low, eye-level> | <wide establishing> | <on axis, looking N> |
| C2 | <center, S> | <eye-level> | <normal> | <on axis, looking N> |

**Actor marks:**

| Mark | Grid position | Belongs to | Notes |
|---|---|---|---|
| A1 | <gate, S> | <figure> | entry point |
| A2 | <center> | <figure> | stop at well |

---

## 3. Coordinate Vocabulary (internal ↔ prompt-facing)

| Internal grid term | Prompt-facing translation |
|---|---|
| <upstage-center / north wall> | <background, frame-center> |
| <C1 at gate, low> | <low camera, near the ground> |
| <A1→A2 walk> | <walks straight away from camera, toward the shrine> |
| <subject screen-side> | <stays screen-center> |

> See `reference/coordinate-vocabulary.md` for the full translation tables.

---

## 4. Per-Shot Camera + Blocking Spec

| Shot | Cam mark | Height/angle | ONE move (start→end path) | Subject blocking + facing + move | Screen dir | FG / MG / BG | Camera vs axis |
|---|---|---|---|---|---|---|---|
| 1 | <C1> | <low, eye-level> | <slow push-in, gate→center> | <figure enters at gate, faces away, walks N> | <away from cam> | <flagstones / figure / shrine> | <on axis, looking N> |
| 2 | <C2> | <eye-level> | <static (no move)> | <figure at well, turns to face shrine> | <looks frame-N> | <well rim / figure / brazier> | <on axis, looking N> |
| 3 | <…> | <…> | <…> | <…> | <…> | <…> | <…> |

---

## 5. Continuity Lock

**Verbatim phrases — paste into EVERY shot of this set:**

- `<the shrine stays in the background, frame-center>`
- `<warm brazier light from the background; cool dusk from screen-left>`
- `<strong foreground/midground/background separation>`

**Axis + screen-direction rule:** axis runs <subjectX ↔ subjectY>; ALL cameras stay
<south> of it; <figure> always reads screen-<center>; on cut, motion continues in
the same screen direction (exit frame-R → enter frame-L).

**Light-direction lock:** key light from <background/screen-right>; never flip it.

**Scale + gravity anchors:** <1 cell ≈ 2 m, so the center walk ≈ N m ≈ ~Ns at a
slow pace>; airborne/falling beats use violent gravity (`reference/continuity-rules.md`).

---

## 6. Prompt-Injection Block (per shot)

Front-loaded (spatial facts in first 20–30 words), exactly ONE move, plain-English
negatives. Drops in after the subject anchor, before the world/camera layer.

**Shot 1:**

> *Spatial anchor:* <the shrine stays in the background frame-center; the figure
> enters from the gate in the foreground and walks straight away from camera toward
> the shrine, staying screen-center>. <Low eye-level camera, ONE slow push-in along
> the central path>; <warm light from the background>. <Clear foreground (flagstones),
> midground (figure), background (lit shrine) — strong depth separation>. No axis
> breaks, no floating, center-safe.

**Shot 2:**

> *Spatial anchor:* <…>

---

## Coverage checklist (hand to production-design if anything is missing)

- [ ] Every wall/door/window a shot relies on exists in the plate
- [ ] Every camera mark is plausible from the establishing master
- [ ] Every camera path is clear of furniture and walls
- [ ] Every dialogue/look pair has a verified clear sight-line
- [ ] Scale matches the plate (no 40 m villa rendered as 200 m)
- [ ] Airborne/falling beats carry a gravity + contact anchor
