---
name: vidgen
description: >-
  The single entry point for ANY video-generation request — a series, a product ad,
  or any fun project/idea. Routes by project, then drives the whole
  pipeline from SCRIPT to production-ready, credit-safe prompts: screenwriting →
  story-bible → (spatial-architect/engineer/audio for multi-shot) → storyboard →
  vidgen-studio (compose + copy). Checkpoints at every stage for approval and
  ALWAYS stops at the credit gate — it never auto-spends a generation credit. Use
  when the user says "vidgen", "make a video", "generate a video", "build a
  sequence", "turn this idea into a video", or any request to produce video from an idea/script. This is the
  orchestrator; the named sub-skills own each craft layer.
---

# vidgen — the video pipeline orchestrator

One command for any video request. It figures out what you're making, runs the
right chain in the right order, shows you each artifact, and stops before any
credit is spent. The sub-skills do the craft; `vidgen` owns the **flow + the
guardrails**.

```
brief ─► [route] ─► 1. SCRIPT ─► 2. WORLD ─► 3. SPACE+SOUND* ─► 4. STORYBOARD
                    (screenwriting) (story-bible) (spatial-*, multi-shot only)
   ─► 5. PROMPTS (vidgen-studio: import storyboard → compose → review/LOCK)
       ─► 6. ⛔ CREDIT GATE ── greenlight ──► copy prompt → generate by hand
*  the spatial branch is multi-shot only; single-shot/ads skip it.
```

## Standing orders (ALWAYS enforce — these override convenience)

- **Never auto-spend a credit.** `vidgen` plans, composes, and reviews. A video
  generation happens only **after an explicit human greenlight** at the gate.
  Images/storyboards/control frames are free — generate those freely.
- **Series: lock the whole season first.** No video gen for a series until the
  ENTIRE season is storyboarded AND every prompt is reviewed + locked. Plan the
  full arc before spending one video credit. (Images are fine meanwhile.)
- **SFW always.** Every prompt must be SFW (it goes into Higgsfield, whose
  NSFW wordlist risks the account). No filter-evasion.
- **PD-only sourcing.** Structure/voice come from your own structure notes +
  public-domain works; never copyrighted scripts.
- **Checkpoint, don't sprint.** Produce each artifact, then pause for approval
  before the next stage. The operator can see/approve the whole piece for free
  before generation.

## Step 0 — intake + route

Get the brief (idea/script/logline), then classify the project and load its
profile. Ask only what's missing (runtime, aspect, count of shots).

| Project | Shape | Pipeline emphasis | Gate rule |
|---|---|---|---|
| **Series** | reality-TV / episodic, season | `screenwriting`(scenario beats + planted lines) → bible → **spatial** (recurring arena set) → storyboard | **whole season locked** before any video gen |
| **Product ad** | DTC/product ad, ≤15s | `screenwriting`(shot-script: hook→product→CTA) → bible(brand/product) → storyboard → **commercial/product packs** | per-spot greenlight; first/last frame = product + CTA |
| **Fun / idea** | narrative short/episode | full chain; **spatial** if a set repeats across shots | per-piece greenlight |

If it doesn't match a known project, treat as **Fun / idea** and ask the format
target.

## The pipeline (run in order; checkpoint each)

1. **SCRIPT — `screenwriting`** → `script-<slug>.md`. Scenes/dialogue (or a
   scenario/shot-script per the profile). *Checkpoint: read the script.*
2. **WORLD — `story-bible`** (+ `casting-director` for the seed image) →
   `BIBLE.md`. Locks the anchor string every shot reuses + the look tokens.
   *Checkpoint: confirm anchors + seed.*
3. **SPACE + SOUND — multi-shot only** — `production-design` →
   `spatial-architect` (`spatial-bible`) → `spatial-engineer` (3D greybox + a
   **free** i2v control frame per shot) → `spatial-audio` (`sound-bible`). Skip
   for single-shot pieces and most ads. *Checkpoint: control frames + sound bible.*
4. **STORYBOARD — `storyboard`** → `storyboard-<slug>.md`. The decision-grade
   shot list; every row carries everything the prompt needs. *Checkpoint: approve
   the board (previz stills are cheap — do them before any video credit).*
5. **PROMPTS — `vidgen-studio`** (`studio/` in this repo, `./run.sh` → :8765):
   - Import the board: **Shots panel → "↥ Import storyboard .md"** (parses the
     shot list into native montage shots — no retyping).
   - Compose each prompt with `video-prompting` / `seedance-director` (Seedance →
     seedance-director owns assembly; else video-prompting). Apply the realism
     spine + the right genre/commercial pack; attach the control frame as the i2v
     seed where available.
   - Run `prompt-doctor` pre-flight on each prompt (budget, references, locks,
     filter wording).
   - **Review + LOCK every prompt.** *Checkpoint: the locked prompt set.*
6. **⛔ CREDIT GATE.** Present the full locked set. **Stop.** Only on an explicit
   "go" (and, for a series, only once the whole season is locked) does anyone
   generate. Even on an unlimited plan the gate stands — the human decides when
   to generate.

## Handoff + assembly (after the gate)

Generation is by hand: vidgen-studio's **Scene Runner** shows each shot's prompt
(Copy) and its reference image (Reveal in Finder) → paste + drag into
higgsfield.ai → Generate. Stills can come from any image tool. Post: an editor
assembles the clips + the `sound-bible` mix.

## What `vidgen` does NOT do
- Does not write craft from scratch — it **invokes** the named sub-skills.
- Does not generate video without a greenlight, ever.
- Does not skip the spatial branch silently on a multi-shot piece (offer it; the
  free control frames are the cheapest cross-shot-consistency insurance).

## Cross-links
`screenwriting` (script) · `narrative-structure` (arc) · `story-bible` (who) ·
`casting-director` (seed) · `production-design` + `spatial-architect`/`-engineer`/
`-audio` (where/build/sound) · `storyboard` (shots) · `video-prompting` +
`seedance-director` (prompt) · `cinematography` (camera/lens/light reference) ·
`prompt-doctor` (pre-flight + fixing a bad render) · `reverse-prompt` (start
from a reference clip) · `vidgen-studio` app (compose + copy).
