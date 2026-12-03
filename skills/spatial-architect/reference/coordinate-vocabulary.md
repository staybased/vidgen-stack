# Coordinate Vocabulary — internal grid ↔ prompt language

The core translation tables. **The left column is for the architect (Layer A — the
floor plan). The right column is what gets shipped (Layer B — what the model
honors).** Never ship the left column: models ignore coordinates, degrees, and
metric focal lengths, so a literal "2 m left, 45°, 35 mm" loses the spatial intent
entirely. Translate, then paste the translation verbatim.

## 1. Horizontal position

| Internal grid term | Prompt-facing (honored) |
|---|---|
| stage-left / west edge | screen-left, frame-left |
| stage-right / east edge | screen-right, frame-right |
| center column | screen-center, frame-center, center-safe |
| crossing left→right | moves from frame-left to frame-right |

> Models have a strong **centering bias**. If you want a subject off-center, you
> must SAY "frame-left" / "frame-right" explicitly or it collapses to dead-center.

## 2. Depth (the Z-axis — must be spelled out or output goes flat)

| Internal grid term | Prompt-facing (honored) |
|---|---|
| downstage / nearest camera | foreground (FG), nearground, close to camera |
| mid-room | midground (MG) |
| upstage / far wall | background (BG), deep background, far |
| toward camera (−Z move) | walks toward camera / push the subject forward |
| away from camera (+Z move) | walks away from camera, into the background |

**Always name what occupies each plane** and add **"strong depth separation"**:
> "out-of-focus railing in the foreground, the figure in the midground, the lit
> shrine in the background."
Multiple subjects with no plane assignment is a documented flat-output failure.

## 3. Camera height + angle (words, never degrees)

| Internal grid term | Prompt-facing (honored) |
|---|---|
| camera below subject, lens up | low-angle, looking up, worm's-eye (extreme) |
| camera at subject's eyes | eye-level |
| camera above subject, lens down | high-angle, looking down |
| camera directly overhead | overhead, top-down, bird's-eye |
| tilt of N degrees | (drop the number) "tilted slightly down" |

## 4. Lens — describe the EFFECT, not the millimetres

| Internal grid term | Prompt-facing (honored) |
|---|---|
| 24–35 mm | wide, establishing, lots of room, mild edge stretch |
| 50 mm | natural perspective, normal |
| 85 mm+ | tight, compressed background, flattering portrait compression |
| f/1.4 shallow | shallow depth of field, creamy background blur, subject isolated |
| f/8 deep | deep focus, everything sharp front to back |

## 5. Camera move cheatsheet — ONE per shot (hard rule)

Exactly **one** named move per generation. Two simultaneous moves average into
mush. Variety comes from CUTS, not from cramming moves into a shot. Each move pairs
a **named term** with a plain disambiguating clause (the dual-token rule).

| Move (named) | Disambiguating clause (what physically happens) | Internal note |
|---|---|---|
| push-in / dolly-in | camera physically travels toward subject | start mark → end mark on +Z |
| pull-back / dolly-out | camera physically travels away from subject | end mark behind start |
| track / truck left·right | camera slides sideways, parallel to subject | path along X, parallel to axis |
| pedestal / boom up·down | camera rises or lowers vertically, frame holds | Y move only |
| pan left·right | camera ROTATES IN PLACE horizontally (does not travel) | mark fixed, facing rotates |
| tilt up·down | camera ROTATES IN PLACE vertically | mark fixed, facing rotates |
| crane / jib | camera arcs on a boom, rising/lowering while moving | curved path |
| orbit / arc left·right | camera circles around the subject | arc keeping subject centered |
| drone / aerial | camera flies high and over | top-down approach |
| static | locked off, no movement | one fixed mark |

> **Pan vs dolly is the #1 confusion.** "Pan" = rotate in place; "dolly/push" =
> physically travel. Add the intent clause every time ("rotates in place" vs
> "physically travels") or the model swaps them.

Rhythm words modify the move (they are NOT a second move): slow, smooth, gradual,
abrupt, violent, snap. e.g. "one slow smooth push-in."

## 6. Camera-path notation (Layer A → Layer B)

Describe a path as **start mark → end mark, what it clears, the ONE move:**

- Internal: `C1(gate, low) → C3(window-center), arc over the [well]`
- Shipped: "one slow crane that rises from a low gate-level view up and forward to
  frame-center at the window, clearing the well in the midground."

Keep it to one move + one path. If the plan needs the camera in two genuinely
different places doing two things, that is **two shots** with a cut.

## 7. Light direction (a continuity lock, not decoration)

| Internal grid term | Prompt-facing (honored) |
|---|---|
| key at north wall, warm | warm light from the background |
| key at screen-right window | warm light from screen-right; long shadows to screen-left |
| sky, west, cool, fading | cool ambient from screen-left, dusk |
| practical lamp in frame | motivated glow from the [lamp] in the midground |
| emitter on an object/body | light radiating outward FROM the [source]; no glow from behind the body |

**Lock the key-light direction for the whole set** and restate it every shot —
flipping it between cuts reads as set drift. Also lock sky/color ("consistent dusk
sky, lighting direction constant").

## 8. Stage-direction labels for the plan (theatre terms, model-safe on the map)

Use on the floor plan (Layer A) to label zones; translate before shipping:
stage-left / stage-right (from the *subject's* POV — note this is the mirror of
screen-left/right, a classic trap), upstage (far from camera = background),
downstage (near camera = foreground), center. On the plan they keep zones
unambiguous; in the prompt they become screen-side + depth-plane words.
