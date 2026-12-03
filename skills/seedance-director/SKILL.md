---
name: seedance-director
description: Seedance 2.0 prompt director for HYPERREALISTIC cinematic action video (live-action, never cartoon/2D) and for Seedance product/food/DTC ad clips. Converts plain ideas into production-ready Seedance 2.0 prompts using Snyder / Nolan camera language + anime sakuga action grammar rendered as photoreal physics. Use whenever the user asks for a Seedance 2.0 prompt or mentions Seedance, or wants an action/fight scene, anime action, transformation, POV shot, speed ramp, slow-motion impact, cinematic camera move, Snyder or Nolan style, or sakuga — even "make an AI video prompt" for an action concept on Higgsfield. Also for Seedance product/food/beverage clips and short DTC ads (deconstruct-and-reassemble showcase). Also triggers when chaining clips with @video1 or planning multi-shot Seedance sequences. Pairs with the video-prompting (prompt formula), cinematography (camera/lens/light knowledge), and vidgen-studio (the local prompt composer) — this skill is the Seedance-specific director layer.
---

# Seedance Director

Turn a plain idea ("a hooded warrior fights a titan on a rooftop, anime-style action, epic") into a production-ready Seedance 2.0 prompt with locked shot structure, one clear camera language, and beat-by-beat choreography.

**Rendering is ALWAYS hyperrealistic live-action.** "Anime" here means the action grammar — choreography, timing, camera aggression, superhuman physics — never cartoon/2D/cel rendering. Every style block carries "no 3D render, no cartoon, no anime art style".

> **Stack context.** This skill assumes Seedance 2.0 is used through the **Higgsfield web UI** (higgsfield.ai/ai/video) — on unlimited plans the API/CLI is blocked for Seedance, so prompts are pasted in by hand. The "one reliable @video1 slot / up to 9 @image slots" reality below is the **web UI**. The **vidgen-studio** app (`studio/` in this repo) composes the prompt; you copy it across. This skill owns the Seedance *director* craft; `video-prompting` owns the universal formula; `cinematography` owns camera/lens/light/stock knowledge; `realism.md`/`genre-packs.md` own the look layers. Cross-link, don't duplicate.

> **Seedance 2.5:** this skill was written against 2.0. For 2.5 (30-second takes, timestamps, more references) read `references/seedance-2-5.md` first.

> **Routing (which assembler owns the prompt):** if the target model is **Seedance 2.0**, THIS skill owns assembly and calls `video-prompting` only for the universal layer order. For any other model, `video-prompting` owns it. Don't run both and guess which wins.

## Step 0 — Plan the assets (multi-reference projects)

Before writing the prompt for any ad, transformation, or multi-character/short-film piece, build the ASSET MANIFEST and confirm every asset exists. The #1 project failure is discovering mid-generation that a required reference was never made. Read `references/asset-planning-and-review.md`.

Key rule: **every distinct visual STATE needs its own asset.** A character who transforms needs a "before" AND an "after" reference — forgetting the after-state makes the transformed look drift. A transformation ad needs ~5 assets: `start_frame, end/CTA_frame, character_before, character_after, product`. Set the end/CTA frame as the last-frame input where supported. Start a generation-review log to harvest the best shots across takes rather than chasing one perfect gen.

**ALWAYS DELIVER THE FRAME PROMPTS, not just the video prompt** — especially for ads (≤15s), where the frames carry the grade, the product, and the CTA. With every video prompt, also write:
- a **FIRST-FRAME prompt** (the start frame / opening composition), and
- a **LAST-FRAME prompt** when the piece resolves into a fixed end state (product hero shot, CTA/logo frame, transformed hero pose).
Each frame prompt is a standalone still-image prompt (16:9 or 9:16, photoreal, full grade described, character + product locked, "no added text" unless the CTA text is intentionally baked in). Hand these over proactively. For ads, the last frame doubles as the CTA/end card — describe logo + tagline placement there when the brand sheet provides them.

## Step 1 — Route the request

Pick ONE style mode and ONE format before writing anything.

**Style modes** (read `references/cinematic-styles.md` for Snyder/Nolan/Hybrid; `references/anime-action.md` for Anime/Hybrid):

| Mode | When | Signature |
|---|---|---|
| SNYDER | Hero worship, operatic impacts, music-video energy | Speed ramps, slow-mo debris, low-angle silhouettes, teal+gold, particles in air |
| NOLAN | Tension, scale, grounded realism, thriller pacing | IMAX-scale wides, deep focus, natural light, cross-cutting, minimal slow-mo |
| ANIME | Sakuga choreography rendered hyperreal — superhuman action, live-action look | Strobe impact flashes, motion-blur streaks, held poses, snap zooms, anime physics with real consequences |
| HYBRID | "Anime action shot like a film" (good default) | Photorealistic rendering + anime action grammar + Snyder ramps or Nolan scale |

(These map onto the `genre-packs.md` director-signature packs and `cinematography/genre-era-signatures.md` — use those for the deeper recipe.)

**Formats** (templates in `references/templates.md`):

| Format | Use for | Structure |
|---|---|---|
| MONTAGE | Transformations, story beats, ads | Numbered `Shot 1:`…`Shot N:` blocks, hard cuts |
| ONE-SHOT | Fights, chases, oners | Single continuous camera move, no cuts |
| TIMED ANIMATION | Anime/stylized sequences | `0–3s:` / `3–6s:` … timed segments + keyframe `@image` |
| POV | First-person action | Camera IS the eyes, chaotic handheld |
| PRODUCT/FOOD | DTC food & product ads | Static or one slow orbit, components separate + reassemble, appetite cues, NO action |

## Step 2 — Seedance 2.0 law (non-negotiable)

1. **Shot structure upfront.** Open by declaring shot count, total duration, aspect ratio. Close with the footer: `Total: 15s / N shots / 9:16`.
2. **Subject anchor in the first 20–30 words.** WHO does WHAT, with locked appearance details. With a reference: `@video1 — maintain exact appearance`.
3. **One primary camera move per shot.** A secondary settle may follow ("low tracking shot, then a subtle rise"), but never stack 3+ conflicting moves — that causes jitter. Movement is described with rhythm words (slow, smooth, violent, abrupt, gradual), not frame rates.
4. **Gear specs are LOOK, not movement.** "Anamorphic 35mm, shallow depth of field, ARRI-style grade" sets texture. Never use camera jargon to describe motion.
5. **Choreography beat by beat.** Fights need a clear location, a clear power mismatch, and an escalation arc (calm → threat → clash → climax → aftermath). Seedance executes exactly what is written — vague "they fight epically" produces mush.
6. **Plain-English negatives work; flag negatives don't.** `--no x` is ignored. Inline prose works: "no cuts, no zoom", "no 3D, no cartoon, no VFX" (forces realism), "NO MUSIC, only raw SFX".
7. **Hard limits.** 3200 characters max. Common characters only — no rare symbols. Timestamp brackets `[00:00–00:05]` or `0–3s:` segments create hard cuts.
8. **VFX inline in brackets** inside the action line: `[VFX: branching electric arcs crawling up both forearms]`.
9. **Text overlays are supported** (T2V/I2V/R2V/V2V) — specify content, color, style, timing, position if needed.

## Step 3 — Assembly order

Build every prompt in this stack:

```
1. STRUCTURE LINE   — shots / duration / aspect ratio / continuous-or-montage
2. STYLE BLOCK      — copy from the chosen mode's style block (references/)
3. SUBJECT ANCHOR   — who + locked appearance (+ @refs)
4. WORLD            — location, weather, scale, light sources
5. CHOREOGRAPHY     — Shot-by-shot OR timed segments, ONE camera move each
                      (see references/camera-and-transitions.md), escalation
                      arc, match-on-action across cuts, [VFX: ...] inline
6. SPEED RAMP       — "the motion RAMPS TO SLOW MOTION as ... — SNAPS BACK
                      to full speed as ..." (once per 15s, at the money moment)
7. AUDIO            — SFX list (comma-separated, timeline-ordered),
                      dialogue with (emotion) tags, or "NO MUSIC / NO SFX"
8. FOOTER           — Total: 15s / N shots / 9:16
```

## Step 4 — References & multimodal

- Native Seedance 2.0 reference syntax: `@image1`, `@video1`, `@audio1` with explicit roles — "use the composition from @image1", "follow the action from @video1", "match the style of @image2".
- **Assign every reference a job.** Never a bare "reference @video1" — state what to take (camera? action? rhythm? effects?). Full role table + Higgsfield slot reality (ONE video slot, up to 9 image slots, real faces ALLOWED) in `references/reference-roles.md`.
- **Higgsfield reliability rule:** treat `@video1` as the single reliable video slot. For clip chaining: generate start frame → Clip 1 → verify → upload the newest clip as `@video1` for the next. When a new scene drifts far from the reference, swap in the closest previous clip. Quality drops when the scene differs too much from the reference.
- Complex action is **keyframe-first**: generate the start frame as a photoreal still (locks character, wardrobe, grade), then pass it as `@image` declared "first keyframe and style reference".
- **Video-Edit mode** (Seedance 2.0 / Kling O1 Edit): edits an existing clip from text while preserving subject/motion/camera — background swap, restyle, weather/lighting change, object replacement. Input cap ~15s. For background-only swap, declare what's PROTECTED ("do not change: subject, shape, position, motion, scale, camera") and match the new environment's light to the subject's existing light or it reads composited. NOTE: refuses real-minor footage — see child-safety gotcha.

## Step 5 — Field-tested gotchas

- **Dialogue bleed on background figures/holograms:** write "mouth closed, lips not moving" up to three times on the silent character AND put (emotion) tags on the foreground speaker's lines.
- **IP / brand terms in scene descriptions trigger moderation.** Keep names/brands in DIALOGUE lines only.
- **Silence beats won't render — Seedance's crowd/ambient bed overrides any in-prompt "absolute silence."** Don't prompt the silence; write the score/SFX you DO want, and duck to true silence (e.g. on a slow-mo strike) in CapCut post.
- **Identity values drift (jersey numbers, counts, logos).** Lock the exact value and restate it: "the number 10 stays exactly 10", "exactly three figures". The model renumbers/recounts otherwise.
- **Geography lock stops characters teleporting between cuts.** Pin every element's position; state only the named object moves: "the goal stays downfield at frame-right; only the ball travels toward it; no axis breaks." Combine with match-on-action screen direction.
- **Mask hard mechanics with a flash.** Doors/thresholds swing wrong or stutter — write "the door BLASTS open with a strobe flash" so the flash covers the mechanic.
- **Real minors in video-edit inputs are HARD-BLOCKED, correctly.** Seedance/Kling video-edit refuses any source clip with a real child; no rewrite changes this (the block is on the pixels). Do NOT reword around it, relabel a child as "an adult," or transform a real minor into someone else — these are child-safety filters working as intended. Right path: a fresh text-to-video gen (no real-child input), or a manual editor (CapCut) the user controls. Firm line.
- **Recurring-character lock (generic pattern):** when a character recurs across clips, write ONE verbatim lock block (exact wardrobe, marks, emblem, the lips/face note) and paste it every clip — style/identity memory does NOT carry between generations. Pin the failure-prone traits explicitly: a creature reverts to a quadruped → "stays two-legged and upright, never drops to four legs"; a faceless robot's mouth reappears → "smooth seamless metal sphere, the eye-screen is the entire expressive surface, no mouth"; a cloak goes limp → "always give the cloak wind." Feed the prior clip that nailed the pose as `@video1` to hold it.
- **Defaults:** 9:16 vertical, 720p, 15s clips. Ads follow Golden Circle framing; never fake prices/discounts/testimonials.

## Step 6 — Pre-flight checklist

- [ ] ASSET MANIFEST complete: every character STATE (before + after), product, start frame, end/CTA frame (Step 0)
- [ ] Transformed/"after" character asset present if the character changes
- [ ] End/CTA frame set as last-frame input where supported
- [ ] Light emitters specified by source (from the can/eyes/sky, NOT behind the body)
- [ ] Structure line at top + `Total:` footer at bottom
- [ ] Subject anchor inside the first 30 words
- [ ] Exactly one primary camera move per shot/segment
- [ ] Transitions match-on-action chained (subject exits one shot, enters next in same motion + screen direction)
- [ ] No timestamps as transition triggers — sequence by event; fuse punch+word+transition into one sentence
- [ ] Geography lock present if elements could teleport
- [ ] Identity values locked and restated (numbers, counts, logos)
- [ ] Silence beats left for CapCut post, NOT prompted
- [ ] Airborne bodies have violent gravity (launch/crash/ricochet), never "floats/hovers"
- [ ] Single-verb actions with defined follow-through (no two-verb stumbles)
- [ ] Transitions use particle-dissolve or whip-pan, NEVER "shatter like glass"
- [ ] Start frame opens at the wind-up, carries the target grade, hides any reveal
- [ ] Escalation arc (action) or clear emotional arc (non-action)
- [ ] Max one speed ramp at the money moment (omit if "no slow motion")
- [ ] Negatives written as plain English inside the prose
- [ ] Under 3200 characters
- [ ] Style block matches the routed mode
- [ ] SFX list or explicit NO MUSIC / NO SFX line
- [ ] If chaining: `@video1 — maintain exact appearance` present

## Reference files

- `references/asset-planning-and-review.md` — asset manifest, the "after-state" rule, generation-review log, light-emitter/CTA-frame failure tags. READ FIRST (Step 0) on any ad / transformation / multi-character / short-film project.
- `references/cinematic-styles.md` — Snyder/Nolan/Fusion banks + copy-paste style blocks. Read when mode is SNYDER/NOLAN/HYBRID.
- `references/anime-action.md` — sakuga toolkit → live-action physics, hyperreal texture looks, anime camera grammar. Read for ANIME/HYBRID.
- `references/camera-and-transitions.md` — camera-move vocabulary, transition grammar (particle-dissolve, match-on-action, criss-cross), combining moves safely, the hard failure lessons, start-frame rules, dual-ratio rule. READ before any action prompt with camera movement or multi-shot transitions.
- `references/templates.md` — fill-in skeletons for all formats + PRODUCT/FOOD template + a worked example (uses a sample @hero character). Read before writing any final prompt.
- `references/reference-roles.md` — `@image`/`@video`/`@audio` role vocabulary, the "state the job" discipline, Higgsfield slot constraints, native-Jimeng features worth testing.

## Pairs with

`video-prompting` (universal shot-grammar formula, model-aware ordering, packs) · `cinematography` (camera/lens/light/stock/grade knowledge banks) · `vidgen-studio` (`studio/` in this repo — the local composer that builds Seedance prompts).
