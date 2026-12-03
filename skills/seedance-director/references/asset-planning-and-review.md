# Asset Planning & Generation Review — production workflow

Two production disciplines learned on real ad/short-film jobs. Apply BOTH on
any multi-reference project (ads, transformations, character pieces, episodic).

---

## PART 1 — ASSET PRIORITIZATION (do this BEFORE writing the prompt)

The single most common project failure is discovering mid-generation that a
required reference asset was never made. List EVERY asset the script needs up
front, as a checklist, and confirm each exists before generating. Treat this
like a shot-list / asset-manifest a real production would build.

### The rule: every distinct visual STATE needs its own asset

A character who CHANGES during the piece is not one asset — it's one asset per
state. A transformation ad needs the "before" AND the "after" as separate
references. If you only reference the "before," the model invents the "after"
and it drifts.

### Asset manifest template (fill before prompting)

For each project, enumerate and confirm:

1. **START FRAME** — the opening composition (first frame). Often doubles as
   the "before"-state character reference.
2. **END FRAME / PRODUCT SHOT** — the final composition the video resolves
   into (especially for ads — this is also the CTA/end card if it has the
   logo + tagline baked in).
3. **CHARACTER — STATE A** ("before": tired/weak/normal clothes, etc.).
4. **CHARACTER — STATE B** ("after": transformed/gym gear/powered-up/new
   wardrobe). REQUIRED if the character changes appearance. This is the one
   most often forgotten.
5. **PRODUCT / HERO PROP** (the can, weapon, item) — clean reference so the
   label/design renders accurately every shot.

A transformation ad therefore needs ~5 assets minimum:
`start_frame, end/product_frame, character_before, character_after, product`.
Episodic/short-film work adds: each recurring character, each location plate,
each key prop — list them all before shooting frame one.

### Why this matters

- Forgetting the "after" asset = the transformed look drifts or reverts.
- Forgetting the end/CTA frame = the ad has no resolve / no logo landing (a
  real failure that cost a re-gen: "forgot the CTA on the ending frame").
- Confirming assets up front turns 5 hopeful gens into 1–2 targeted ones.

### Generic shareable slot names (when handing the prompt to others)

Strip private reference IDs; use self-describing placeholders:
`@start_frame, @product_shot, @hero, @hero_after, @can/@product`.
Add a one-line legend at the top mapping each slot.

---

## PART 2 — GENERATION REVIEW LOG (track takes, harvest the best)

You rarely get a perfect single take. The professional move is to LOG what
each generation got right and wrong, then assemble the final from the best
pieces across takes — a "Frankenstein cut." Diagnose footage frame by frame
(extract frames at intervals) rather than eyeballing at speed.

### Log format (keep per project)

```
GEN 1 — [what worked] / [what broke]      → harvest: [usable shot]
GEN 2 — [what worked] / [what broke]      → harvest: [usable shot]
GEN 3 — [what worked] / [what broke]      → harvest: [usable shot]
FINAL CUT = GEN3 shots 1-5 + GEN1 shot 2 (the crack)
```

### Worked real example (XTREME transformation ad)

```
GEN 1 — good overall / energy light emitted from WRONG place (behind/below
         the character, "from his backside") → harvest: the can-crack beat
GEN 2 — good / FORGOT the CTA on the ending frame → harvest: the run
GEN 3 — 95% perfect / only the can-crack moment was off
FINAL CUT = GEN3 (almost everything) + GEN1's can-crack
```

The lesson: GEN3 + one borrowed shot = a finished ad from 3 gens, no 4th.
Always keep earlier "failed" gens — a flawed take usually still contains one
clean shot worth harvesting.

### Common failure tags to watch for (extract frames and check)

- **Light source placement** — energy/glow/rim light must emit from the
  intended source (the can, the eyes, the sky), NOT from behind/below the
  body. Specify the emitter explicitly: "green light radiating outward FROM
  the can and from his chest/eyes," and negate "no glow from behind the body."
- **Missing CTA / end-frame resolve** — if the ad resolves into a product/CTA
  frame, that frame must be set as the END frame (last-frame input) or
  explicitly described as the final beat. Verify it's present before calling a
  gen good.
- **Crack/open/impact micro-beats** — the small precise actions (cracking a
  tab, a key-press, a latch) are where models fumble; if one breaks, harvest
  that beat from a take that nailed it rather than re-rolling the whole clip.
- **Wardrobe/state drift** — confirm the "after" state holds across all
  post-transformation shots; if not, the after-state reference was missing or
  under-tagged.

### First-and-last-frame mode

When the tool supports BOTH a start and end frame, use them — set the opening
as start, the product/CTA shot as end. The model interpolates the journey
between them, which makes transformations and product-resolves land far more
reliably than a start frame alone. This directly fixes the "forgot the CTA
ending" failure: the CTA frame IS the locked end frame.

---

## PART 3 — FRAME-PROMPT DELIVERY (always provide, especially for ads ≤15s)

Every video prompt ships WITH its frame prompts. The frames carry the grade,
the product, and the CTA — for short ads they ARE the spec. Deliver them
proactively so the user generates frames first, then the video. Never make
them ask.

### FIRST-FRAME prompt template

```
[16:9 or 9:16] cinematic photorealistic still, [full grade: film stock,
tones, halation, grain, flares, contrast]. [Subject + exact appearance +
wardrobe STATE] in [setting], [lighting + mood]. [Key prop/product with exact
design if present]. [Composition note — open at the START of the action /
wind-up, not the peak]. [ARRI ALEXA aesthetic], no 3D render, no cartoon,
no added text, no extra logos.
```
Rules: opens at the wind-up (not mid-impact); carries the FULL target grade
(the video inherits frame 1's look); hides any climax reveal; locks the
character's STATE-A wardrobe.

### LAST-FRAME prompt template (when the piece resolves to a fixed end)

Use for ads (product hero / CTA card), transformations (final powered pose),
or any piece with a designed ending. This frame is the last-frame input and,
for ads, doubles as the END CARD.

```
[16:9 or 9:16] cinematic photorealistic still — [matching grade]. [Final
composition: product hero shot OR transformed character pose]. [Product with
exact design, hero-lit, mist/sparks/droplets as fitting]. [If brand provides
them: logo placement + tagline text + CTA line, exact wording and position].
[Backlight / hero angle]. Premium, polished.
```
Rules: matches the video's end grade so the resolve lands seamlessly; if the
brand sheet has a tagline/CTA ("FUEL YOUR LIMITS", "GRAB ONE. GO HARDER."),
bake the real text into THIS frame so no separate CapCut card is needed —
text in a still stays crisp, text generated inside video smears.

### When a LAST-FRAME is NOT needed

Open-ended action pieces, loops, or clips that end on motion don't need a
fixed end frame — only deliver it when the ending is a designed static beat
(product, CTA, hero silhouette, logo).

---

## QUICK PRE-PRODUCTION CHECKLIST (run before any multi-asset project)

- [ ] Asset manifest written: every character STATE, product, start frame, end/CTA frame listed
- [ ] "After"/transformed-state character asset exists (not just "before")
- [ ] End/CTA frame exists and is set as the last-frame input where supported
- [ ] Product/prop reference is clean and tagged in every shot it appears
- [ ] Every reference tagged in EVERY beat (not just the anchor block)
- [ ] Light emitters specified by source; "no glow from behind the body" if relevant
- [ ] Generation log started to track + harvest best shots across takes
- [ ] FIRST-FRAME prompt delivered; LAST-FRAME prompt delivered if the piece resolves to a fixed end state
