---
name: story-bible
description: >-
  The single source of truth for consistency across shots, episodes, and a whole
  brand world. Locks character identity anchors, world/setting, visual language
  (palette, lens, lighting, grade, grain, aspect), audio/voice, tone, and a
  continuity ledger — in the exact reusable-anchor format that `video-prompting`
  and the generators consume. Use when there's a recurring character, a series, a
  brand world, or any multi-shot piece where faces/wardrobe/tone must not drift;
  when the user says "keep the character consistent", "make it feel like one
  world", "set the look", or before a `storyboard` with >3 shots. Outputs a
  versioned bible doc (template.md) that every shot prompt pulls from.
---

# Story Bible

Inconsistency is the #1 tell of amateur AI content — the face changes shot to
shot, the palette wanders, the voice drifts. A bible fixes this **once** and every
downstream prompt inherits it. It is the upstream half of consistency;
`video-prompting` covers the per-shot half (i2v seeds, frame-chaining).

> One bible = one project/world. Store it as a file and treat it as the source of
> truth — `storyboard` and every generation prompt copy *from* it verbatim, never
> paraphrase.

## What goes in it

A bible has eight sections (full fill-in skeleton in `template.md`):

1. **Logline + premise** — one ABT sentence (see `narrative-structure`) + a short
   paragraph. Keeps every shot serving the same story.
2. **Tone & genre** — 3–5 adjectives (e.g. *warm, hopeful, hand-made, unhurried*)
   and 1–2 reference touchstones (a film/era/brand grade). This is the vibe lock.
3. **Themes** — what it's *about* underneath. Guides which beats earn screen time.
4. **Characters** — the load-bearing section. One **identity anchor** per
   character (see format below).
5. **World / setting** — locations, era, rules of the world; the recurring
   environment words that must repeat across shots ("drift in the world reads as
   inconsistency as much as drift in the face").
6. **Visual language** — palette, lens/DOF, lighting, color grade, grain, aspect
   ratio, motion default. The "look lock."
7. **Audio / voice** — VO voice + tone, music genre/energy, SFX motifs, the
   character's speech style (for audio-native models).
8. **Continuity ledger** — running do/don't list + facts established so far
   (wardrobe changes, scars, props, timeline) so later shots don't contradict.

## The identity anchor (the most important artifact)

`video-prompting` consumes an *identical, detailed subject description pasted into
every prompt*. The bible is where that canonical string is authored once. Format:

```
NAME — one-line role.
SEED IMAGE: path/to/reference_portrait.png        # the i2v anchor, strongest lever
ANCHOR (paste verbatim into every shot prompt):
  "<name>, <age/build>, <skin + distinguishing marks>, <hair: color+length+style>,
   <signature wardrobe: garment, material, color>, <one defining detail>"
VOICE: <tone, accent, cadence>  ·  pace <slow/measured/fast>
NEVER: <things that must never change — e.g. 'never glasses', 'always left scar'>
```

Example:
```
KITSUNE — the trickster guide of the Neo Yokai world.
SEED IMAGE: <project>/refs/kitsune_portrait.png
ANCHOR: "Kitsune, lithe androgynous figure, pale jade skin with faint ink-grain
  texture, long silver hair in a high tail, charcoal woodblock-print kimono with
  vermillion fox-mask motif, nine fox tails of drifting smoke"
VOICE: low, amused, unhurried; classical diction
NEVER: no modern clothing, tails always smoke (never solid fur), mask on hip not face
```

Rules:
- **Author the anchor once, reuse it byte-for-byte.** Paraphrasing = drift.
- Always pair the anchor with a **seed image** when one exists — the seed beats
  words every time for face lock.
- Keep a **per-character ref folder** of approved stills; the first good
  generation *becomes* the seed for the rest of the project.

## Visual language lock (token-style, like CSS design tokens)

Define the look as a small fixed vocabulary every shot reuses:

| Token | Lock to | Example |
|---|---|---|
| Palette | 3–5 named colors (hex/oklch + a word) | `ink #14110f · vermillion #c1352b · jade #7fae9b · paper #efe6d4` |
| Lens / DOF | one default | `50mm, shallow depth of field` |
| Lighting | one default mood | `low-key, motivated firelight, warm rim` |
| Grade | one grade reference | `muted woodblock, A24 warmth, lifted blacks` |
| Texture | grain/medium | `fine paper grain, subtle ink bleed` |
| Aspect | one | `16:9 (2.39 for hero shots)` |
| Motion default | calm vs kinetic | `locked-off + subtle ambient motion` |

Carry these words into *every* shot prompt. Deviate only on purpose, and log it in
the continuity ledger.

## How it feeds the pipeline

```
story-bible (anchors + look + voice)
        │  copied verbatim into every row
        ▼
storyboard (shot list) ──► video-prompting (per-shot prompt) ──► higgsfield / grok / fal / remotion
```

- `storyboard` pulls the anchor + look tokens into each shot row so the planner
  never re-invents them.
- `video-prompting` receives the anchor as its "[SUBJECT + identity anchor]" layer
  and the look tokens as camera/lighting/style layers.
- For a **series**, one bible spans episodes; bump a `version:` and append to the
  continuity ledger as the world grows.

## How to apply (workflow)

1. **Logline + tone first** (1 ABT line, 3–5 adjectives, 1 touchstone).
2. **Write each character's identity anchor**; generate or pick a **seed image**
   per character (grok CLI native image or `higgsfield generate_image`), drop it
   in a ref folder.
3. **Lock the visual-language tokens** and the audio/voice.
4. **Save `template.md` filled in** as `BIBLE.md` in the project (e.g.
   `<project>/BIBLE.md`).
5. **Hand to `storyboard`** — it inherits everything; you never retype anchors.
6. **Append to the continuity ledger** whenever a shot establishes a new fact.

## Gotchas

- **Anchor drift by paraphrase** is the silent killer — copy/paste, don't rewrite.
- **No seed image = weak lock.** Generate one good portrait early and freeze it.
- **Look tokens must repeat in the world too** — same setting/lighting words, or
  the background betrays the inconsistency.
- **One bible per world.** Two characters who must never co-vary still share the
  same look-token table; forking the bible forks the world.

## Related skills

- `video-prompting` — consumes the anchor + tokens; owns per-shot seed/chaining.
- `storyboard` — pulls the bible into every shot row.
- `narrative-structure` — supplies the logline/premise the bible opens with.
- `brand-voice` — for the VO/voice section when it must match an existing brand.
- `higgsfield` / `fal-ai-media` — generate the seed portraits and final shots.
