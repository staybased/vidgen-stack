---
name: screenwriting
description: >-
  Writes the actual SCRIPT — formatted scenes with sluglines, lean present-tense
  action, and distinct dialogue — from a logline or beat sheet. The page layer
  between structure and storyboard: `narrative-structure` owns the ARC (beats),
  `story-bible` owns WHO, this owns the SCENES + DIALOGUE, `storyboard` breaks the
  script into shots. Tuned for AI video: short, visual, one-location scenes that
  map cleanly to generated shots, action favored over long dialogue. Use when the
  user says "write the script", "script this", "write this scene", "give me the
  dialogue", "screenplay", "write the cold open", "turn this idea into a script",
  or wants scripted scenes before storyboarding. Outputs a `script-<slug>.md`
  (Fountain-flavored markdown). PD-only/SFW — never reproduces or trains on
  copyrighted scripts.
---

# Screenwriting

Turns a logline or beat sheet into **shootable pages**: scenes with sluglines,
action, and dialogue that a director (or `storyboard`) can break into shots
without guessing. This is the "from script" step in the video pipeline.

> **Owns the PAGE.** `narrative-structure` owns the arc, `story-bible` owns the
> characters + look, `storyboard` owns the shot breakdown. Cross-link, don't
> duplicate — pull the beat sheet from narrative-structure and the character
> anchors from the bible; don't re-derive them here.

## Hard guardrails (non-negotiable)

- **PD-only / no infringement.** Reference structure + voice from your own
  structure notes (frameworks, director-signatures, patterns) and public-domain
  works only. NEVER reproduce, paraphrase at length,
  or "train on" copyrighted scripts (ScriptSlug/IMSDb are off-limits). Write
  ORIGINAL scenes; the corpus teaches *form*, not text to copy.
- **SFW.** All output stays SFW (it ultimately feeds Higgsfield's wordlist). No content that would trip an NSFW filter.

## Inputs (gather first)

1. **Logline** — one sentence: protagonist + want + obstacle + stakes.
2. **Beat sheet** — from `narrative-structure` (or pick a framework by genre if
   none exists; consult the corpus `frameworks/`).
3. **Characters** — from `story-bible` (names + the verbatim look anchor).
4. **Format target** — short film / ad / reality-scenario / episode, + runtime.
   This sets scene count (≈ 1 script page ≈ 1 screen-minute).

## Method

### 1. Dramatic question + spine
State the ONE question the piece answers ("Does she make the jump?") and the
protagonist's want (external) vs need (internal). Every scene serves it.

### 2. Scene list (before prose)
Break the beats into scenes. Each scene is **one value-shift** (McKee: it must
turn + to −, or − to +; a scene where nothing changes is a deleted scene). For
each: location, time, who's present, the want, the obstacle, the turn. One want,
one obstacle per scene. Enter late, leave early.

### 3. Write the scenes (Fountain-flavored)
```
INT. ZODIAC ARENA - NIGHT

Torchlight gnaws at twelve stone archways. ARIES (fiery red
armor, scarred jaw) plants a boot on the dais. The crowd goes
silent.

ARIES
Let the others wait their turn.

He draws — slow, deliberate. Steel rings.
```
- **Slugline:** `INT./EXT. LOCATION - TIME`. New slug only on a real location/time change.
- **Action:** present tense, visual, lean. Describe what the CAMERA can see — no
  inner thoughts, no "we sense." Cut adjectives; favor strong verbs.
- **Character cue:** NAME in caps, first appearance gets a one-line visual tag
  (pull the bible anchor verbatim so it rides every scene).
- **Dialogue:** each character distinct; conflict or subtext in every exchange;
  cut to the bone. Parentheticals only for a non-obvious read. No on-the-nose
  ("I'm so angry") — show it.
- **Voice:** optionally adopt a director signature from the corpus
  (`director-signatures/` — Coen deadpan, PTA roving energy, etc.) for tone.

### 4. AI-video adaptation (this is not a feature film)
Each scene becomes a handful of *generated* shots, so:
- Keep scenes **short and single-location** (a generated clip can't hold a long
  walk-and-talk across rooms).
- **Favor action and behavior over long dialogue** — lip-sync is fragile/costly
  and long takes drift. A 15s ad is ~1–3 beats, not a scene.
- Make every scene **visually concrete** — a model can render "she slams the
  ledger shut," not "she reconsiders her life."
- Note the **emotional value** of each scene so `storyboard` can pace it.

### 5. Output
Write `script-<slug>.md`: title + logline + character tags, then the scenes in
Fountain. End with a one-line **handoff note** ("→ storyboard: 6 scenes, ~8 shots,
9:16, cinematic pacing"). The script is the source of truth; `storyboard` reads
FROM it.

## Format variants

- **Reality / scenario** (e.g. a dating-show series): write **scenario beats + a few
  scripted lines**, not a full screenplay — reality is blocked, not fully
  scripted. Slugline + the situation + the one or two planted lines/moments.
- **Ad / DTC** (e.g. a product spot): a **shot-script**, not a screenplay — VO/
  on-screen-text lines + the visual beat per shot; open on the hook, close on the
  product + CTA. ≤15s = ~5 beats.
- **Narrative short / episode:** full scenes as above.

## Checklist before handing to storyboard
- [ ] Every scene turns a value (no static scenes)
- [ ] One want + one obstacle per scene
- [ ] Character anchor pasted verbatim on first appearance
- [ ] Action is visual + present-tense; no un-renderable interiority
- [ ] Dialogue is lean, distinct, subtext over statement
- [ ] Scenes are short/single-location enough to generate
- [ ] SFW; original (no copyrighted text)
