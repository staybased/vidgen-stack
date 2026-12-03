---
name: production-design
description: >-
  Build and LOCK a visual location/set bible for an AI video production so every
  shot of a place is the SAME place (AAA consistency). The set/location counterpart
  to casting-director. Use when the user wants reference images for locations,
  sets, the villa/house, environments, date settings, establishing/aerial plates,
  or asks "do we have enough reference content / is the location big enough", or
  wants to streamline generating reference imagery. Data-driven: define locations
  once → generate cheap reference plates → QC → use as i2v seeds. Composes with
  casting-director, storyboard, video-prompting, reality-tv-show.
---

# Production Design (location & set bible)

Inconsistent locations are as much an AI-slop tell as drifting faces — the villa
is a different building every shot. Fix it the same way you fix faces: **define
the world as data, generate a locked reference plate per place, and seed every
establishing shot from that plate.**

## The data-driven model
One source of truth (e.g. `locations.json`):
- **areas** — every set in the main location, with a written description (materials,
  palette, key features) so all plates share the same place.
- **time_of_day** — day / golden / dusk / night plates (continuity: a scene picks one).
- **offsite / dates** — locations away from the main set (their own look).
- **aerials / establishers** — overhead/exterior plates that sell scale + open scenes.
Prompts and plates both derive from this — change the data, regenerate the plates.

## The plate workflow (cheap, QC'd, locked)
1. **Generate one plate per place × time-of-day** — `nano_banana_2`, 9:16/16:9, ~2 cr
   each, text from the location description (no people). These are *both* the visual
   bible *and* the i2v seeds.
2. **QC** — sharpness check (PIL `FIND_EDGES` mean < ~5 = blurry/failed) → regenerate.
   nano soft-blurs ~20% of gens; auto-retry.
3. **Contact sheet** — lay all plates out for one-look approval.
4. **Lock** — these become the canonical references.

## The consistency lever: plate-seeded establishing
Establishing / group / no-cast shots → **i2v-seed from the matching location plate**
(not text-to-video). Cast shots seed from the avatar (face-lock); the location text
comes from the plate's description. Result: the same building/place every episode.

## Coverage checklist (don't ship a thin bible)
- [ ] **Public/social** spaces (entry, gathering, kitchen, ceremony spot)
- [ ] **Intimate interiors** (bedrooms, private suite, dressing/prep room, bathroom)
- [ ] **Transitional** spaces (terrace, hallway, daybeds) for 1-on-1s
- [ ] **Offsite / date** locations (the variety beats)
- [ ] **Aerials / establishers** (open scenes; VO/music breathers)
- [ ] **Day AND night** for every key area (continuity)
- [ ] **Scale check** — does the location plausibly hold the cast? (e.g. a 24-person
      show needs a compound that *reads* as sleeping 24 — generate the aerial that proves it)

## Aerial / drone b-roll bin
Reusable overhead establishers are connective tissue — they open scenes and play
under VO or music. Treat them as no-dialogue shots seeded from the aerial plate;
batch them once into a b-roll bin and reuse across every episode.

## Cost discipline
- **Reference plates = images** → cheap (~2 cr); generate freely, on CLI is fine.
- **Establisher/aerial CLIPS = video** → expensive on API; route through the
  unlimited web-app handoff (see the project's shot-sheet pipeline), not the billing CLI.

## Composes with
- `casting-director` — the cast half of the same bible.
- `storyboard` / `video-prompting` — each shot names an area+time → inherits the plate.
- `reality-tv-show` — the set-pieces (fire pit, hideaway, etc.) that drive which sets you need.
