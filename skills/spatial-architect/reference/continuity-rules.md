# Continuity Rules — the spatial laws, each with wrong/right

Short, actionable rules. Each is a thing the model **cannot infer on its own**
(there is no "cut" in a single generation), so it must be authored into the plan
and restated in every prompt. Run this as a pre-flight checklist before handing to
`video-prompting` / `seedance-director`.

## 1. The 180-degree rule (axis of action)

Draw an imaginary line through your two key subjects (or subject → goal). Keep
EVERY camera on ONE side of it. Cross it and screen-left/right flip between cuts —
the subject appears to jump sides (the same break as a face change).

- **Wrong:** Shot 1 camera south of the axis (figure reads screen-center moving
  away); Shot 2 camera north of the axis → figure suddenly faces/moves the other
  way; viewer is lost.
- **Right:** Both camera marks on the south side. "Figure moves away from camera
  toward the shrine" holds across both shots. Pick the axis on the floor plan
  FIRST; mark which side every camera sits on.

## 2. Screen direction (author it — the model won't hold it)

A subject's travel/gaze direction must stay stable across cuts. The model has no
memory of the previous shot, so write the direction into each prompt.

- **Wrong:** Shot 1 "she walks frame-right"; Shot 2 (continuing the same walk) no
  direction stated → model defaults to center or reverses.
- **Right:** Shot 1 "walks toward frame-right"; Shot 2 "continues walking toward
  frame-right." For a reverse/match-on-action cut: "exits frame-right" → next shot
  "enters from frame-left in the same motion."

## 3. Eyeline match

Looker and looked-at must be framed on matching screen sides and complementary
heights, or they don't read as sharing a space.

- **Wrong:** A looks frame-right at B; the reverse of B also looks frame-right →
  they're both looking the same way, can't be facing each other.
- **Right:** A looks frame-right (toward B who is off-screen right); reverse: B
  looks frame-left (back toward A). Build a sight-lines table: for each exchange,
  who must see whom, and confirm the camera positions allow it.

## 4. Light-direction lock

Key-light direction is a continuity fact. Flip it between cuts and the set reads as
a different place / time.

- **Wrong:** Shot 1 warm light from screen-right; Shot 2 (same room, same minute)
  warm light from screen-left.
- **Right:** Lock "warm key from screen-right, cool fill from screen-left" in the
  bible and paste it into every shot of the set. Lock sky/color too.

## 5. Scale anchoring

The floor-plan scale must match the location plate, and walk/travel durations must
match the scale, or motion timing breaks.

- **Wrong:** Plate shows a 40 m villa; plan assumes 200 m; "she walks across the
  room" is timed for 8 s but renders a 2 s dash (or floats to cover the gap).
- **Right:** Set sheet states `1 cell ≈ 2 m`; the center walk is ~12 m ≈ ~10 s at a
  slow pace; the storyboard duration agrees. Cross-check before locking.

## 6. Gravity + contact anchoring (no floating)

For any airborne, jumping, falling, or impact beat, state violent gravity and a
physical consequence — "airborne" alone makes the model levitate the subject.

- **Wrong:** "the warrior is airborne, hovering above the courtyard."
- **Right:** "GRAVITY IS VIOLENT — never floats, never hovers; the leap is a fast
  heavy ballistic arc: launched off the steps, falling hard, crashing onto the
  flagstones in a debris burst, dust kicking up." Pair every superhuman beat with
  a consequence (crater, recoil, sliding, dust). Same for cloth: "fabric settles
  with weight, reacts to contact and air — never weightless drift."

## 7. Pin everything; only the named mover moves (geography lock data)

State explicitly which element moves; everything else is pinned in place. This is
the DATA `seedance-director` turns into its geography-lock prose line — you supply
the positions, it writes the sentence.

- **Wrong:** "a chase through the courtyard" → walls, well, and shrine drift, the
  runner teleports.
- **Right:** "the shrine stays background frame-center; the well stays midground
  center; ONLY the figure moves, traveling from the gate toward the shrine; no
  axis breaks."

## 8. Verbatim phrase lock (no paraphrase)

The set-defining spatial phrases must appear identically in every prompt of the
set. Paraphrase = drift.

- **Wrong:** Shot 1 "the red chair, stage-right"; Shot 5 "a chair on the side."
  Over 20 shots the chair migrates and recolors.
- **Right:** Bible defines `the red chair stays frame-right in the midground`;
  every prompt pastes that exact string.

## 9. One camera move per shot

(Restated here because it's a spatial law, not just prompt syntax.) Exactly one
named move per generation; more than one = motion mush. Need a second move? It's a
second shot with a cut.

## 10. Hard cuts over continuous one-shots for multi-location

A continuous uninterrupted shot across many places forces the model to animate the
connective tissue (travel, falling, catch-up) and it jitters. Use hard cuts (or
matched whip-pans / particle-dissolves where the world dissolves into its own
matter). Each shot = one clean spatial beat.

## Pre-flight blocking checklist

Before handing off, confirm:

- [ ] An axis is chosen and drawn; every camera mark is on one side of it
- [ ] Each subject has a stable screen-side + primary depth plane, restated per shot
- [ ] Every camera path is physically clear of walls and furniture
- [ ] Every look/dialogue exchange has a verified clear sight-line
- [ ] Light-direction (and sky/color) is locked and pasted into each shot
- [ ] Scale matches the plate; travel durations agree with the storyboard
- [ ] Airborne/falling/impact beats carry violent-gravity + contact anchors
- [ ] Exactly one camera move per shot
- [ ] Set-defining phrases are pasted verbatim, never paraphrased
- [ ] Multi-location sequences use hard cuts, not one continuous shot
