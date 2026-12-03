# AI-Video Prompt Mapping

The **bridge** from real cinematography craft to AI-video prompts. Every other
module in this knowledge base catalogs a real-world variable — a lens, a light,
a move, a stock — and what it *conveys dramatically*. This module answers the
only question the app actually has to get right at generation time:

> **Given a craft intention, what exact words make Seedance / Kling / Veo / Sora
> render it — and what will they ignore, fake, or distort?**

This is the app glue. The sibling modules tell you *what a 25mm anamorphic on
50D pushed two stops looks like and means*; this module tells you that
Seedance will honor "anamorphic lens flare" but no model honors a stop-push, so
you ship the *result* ("warm halation, lifted blacks, fine grain") instead.

## The governing principle: always speak film, never speak "AI"

These four models were trained on film, TV, ads, and stock footage that was
**described in cinematographic language** — shot lists, ASC notes, color-grade
vocabularies, lens catalogs. The training distribution rewards the language of
the craft and punishes the language of the prompt-engineer.

Three rules follow, and they apply to every model:

1. **Name the real-world referent, not the vibe.** "Shot on Kodak Vision3 500T,
   35mm anamorphic" beats "cinematic." "Rembrandt key, practical tungsten
   sources" beats "moody lighting." Concrete craft tokens land on a dense region
   of the model's training data; abstract mood words land on a smear of
   everything ever tagged "cinematic," which is why they produce the generic
   teal-and-orange default. (Seedance explicitly interprets `shot on 35mm film`
   and `cinematic noir lighting` as composition/lighting instructions.[^scenario])
2. **Stock + lens, not "filmic."** The single highest-leverage upgrade to any
   prompt is replacing one adjective with a *named stock and a named focal
   length/format*. See `film-stocks-formats.md` and `lenses-optics.md` for the
   catalog; this module tells you which tokens survive the trip into each model.
3. **Describe the photographable result, not the physical process.** Models
   render *appearances*, not *causes*. "Pushed two stops" is a process; ship its
   look. "f/1.4" is a setting; ship "shallow depth of field, subject sharp,
   background dissolved." This is the master move that makes the whole craft KB
   usable: every process term in the sibling modules has a *result* phrasing,
   and the result phrasing is what goes in the prompt.

Sibling modules feeding this one: `camera-movement.md` (the move grammar +
axis-vs-translation, the #1 thing models confuse), `lenses-optics.md` (focal
length, DOF, flare, compression), `lighting.md` (named setups + quality),
`film-stocks-formats.md` (stock/format look), `composition-framing.md` (shot
size + angle), `exposure.md` and `motion-framerate.md` (shutter/motion-blur
look). The generation layer that consumes this lives in `../video-prompting/`
(`SKILL.md` universal formula, `models.md` per-model presets, `realism.md`,
`color-grades.md`, `genre-packs.md`).

---

## What models reliably render vs. ignore vs. distort

This is the core reference table. "Render" = the token reliably changes output.
"Distort" = the token *does* something but not what the craft term means.
"Ignore" = the token is noise; ship the result instead.

### Reliably rendered (use the real term)

| Craft variable | Why it survives | Phrase it as |
|---|---|---|
| **Shot size** (wide / medium / close-up / ECU / two-shot) | Densely tagged in training; near-universal | Named size, front of prompt |
| **Camera angle** (low / high / eye-level / overhead / Dutch) | Strongly learned framing token | Named angle |
| **Named translation moves** (dolly in/out, tracking, crane/jib, orbit, drone/aerial, push-in) | Heavily represented; visible motion | Named move + direction |
| **Pan / tilt** (rotational) | Learned, *but* see distortions | Named + direction + speed |
| **Depth of field** (shallow / deep, rack focus, bokeh) | Strong look signal | "shallow depth of field," "rack focus to…" |
| **Lighting setup & quality** (rim, silhouette, low-key, golden hour, neon, hard/soft) | Look-defining, well-tagged | Named setup + quality |
| **Film stock / format look** ("shot on 35mm," "16mm grain," "Super 8") | Seedance/Veo/Sora respond to it | Named stock/format |
| **Lens flare type** (anamorphic streak, halation) | Visually distinct, common in data | "anamorphic lens flare," "warm halation" |
| **Time of day / weather / palette** | Foundational scene tokens | Plain description + 3–5 color anchors |
| **Genre/era as a look** ("1970s film," "noir," "documentary handheld") | Carries a whole look bundle | Named genre + medium |

### Distorted (the token does *something else*)

| Craft variable | What you mean | What the model tends to do | Fix |
|---|---|---|---|
| **Pan vs. dolly** | rotation vs. translation (`camera-movement.md`) | Models routinely *translate* when you say "pan" and *rotate* when you say "dolly"; parallax cue is unreliable | Add the *intent*: "camera **rotates in place**, panning left" vs. "camera **physically travels** alongside the subject, tracking left" |
| **Specific focal length** (e.g., "85mm") | exact compression + DOF + FOV | Treated as a vague "longer-lens look," not metrically | Pair the number with its *effect*: "85mm, compressed background, shallow focus" |
| **Exact f-stop / shutter / ISO** | metric exposure | Largely ignored as numbers | Ship the look: f-stop → DOF words; shutter → "motion blur"/"crisp"; ISO → "fine grain"/"heavy grain" |
| **Dolly-zoom / Vertigo effect** | simultaneous dolly + counter-zoom | Often half-renders (one of the two) | Spell the result: "background **warps and rushes** while subject stays the same size" |
| **Whip-pan / fast cut** | a violent rotational blur or a cut | May produce a slow drift or a dissolve, not a snap | "fast **whip-pan**, heavy motion blur, **then** the next beat" (Kling/Seedance timeline) |
| **"Cinematic"** | your specific look | Collapses to the model's generic default grade | Delete it; replace with stock + lens + light |
| **Frame rate / slow-mo** | a true conformed slow-motion | Some models slow *playback* convincingly, some just lower energy | "slow motion, **high-shutter crisp** detail" for Veo/Sora; for Kling use a slow action verb |

### Ignored (ship the result, not the cause)

| Process / setting term | Ships as |
|---|---|
| Push/pull processing, bleach bypass *as a process* | The *look*: "lifted blacks, fine grain, muted saturation" / "high-contrast, silver-retained, desaturated" |
| Specific ND / filter stack | Its visible effect: "long-exposure motion smear," "soft diffusion glow," "polarized deep-blue sky" |
| Sensor model / camera body name (mostly) | The look it's famous for, or a stock proxy |
| Crew/rig nouns (steadicam **operator**, gimbal, dolly **track**) | The *motion quality*: "smooth gliding move," "locked-off," "weighted handheld" |
| Color-space / LUT names | The grade in plain terms (see `color-grades.md`) |

> Craft note: the dividing line is always **cause vs. appearance**. If a sibling
> module describes a term by its mechanism, find its result phrasing before it
> goes in a prompt. The model is a renderer of appearances, full stop.

---

## How to phrase each craft layer (the dual-token rule)

Every craft token ships as a **pair**: the *named term* (lands on the training
density) **plus a plain-language clause** (disambiguates what the model would
otherwise distort). The named term alone is brittle; the clause alone is generic.
Together they're robust across all four models.

| Layer | Named term | + Plain clause |
|---|---|---|
| Shot size | `medium close-up` | `framing the subject from chest up` |
| Move (translation) | `slow dolly-in` | `the camera physically glides toward her` |
| Move (rotation) | `slow pan left` | `the camera turns in place, sweeping across the room` |
| Lens look | `85mm, shallow depth of field` | `background dissolved into soft bokeh, subject tack-sharp` |
| Flare | `anamorphic lens flare` | `a horizontal blue streak crossing the frame` |
| Light setup | `low-key rim lighting` | `a single hard light edging the silhouette, shadows swallowing the rest` |
| Stock | `shot on Kodak 500T, 35mm` | `warm tungsten grain, gentle halation on highlights` |
| Grade | `bleach-bypass look` | `desaturated, high-contrast, retained silver sheen` |
| Motion energy | `weighted handheld` | `subtle organic camera shake, as if shoulder-mounted` |

This pairing is the function the app should expose: craft selection →
`{named_term, plain_clause}` → assembled per the target model's structure below.

---

## Per-model behavior (the part that actually differs)

The craft vocabulary is shared; the **structure, ordering, length, and quirks**
are not. Get these wrong and a perfect craft token lands in the wrong slot.

### Veo (Google) — camera-first, audio-native

Official formula (Veo 3.1):
**`[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]`** —
cinematography is deliberately **first**.[^veo]

- **Camera-first ordering.** Lead with shot size + move + lens. Veo was trained
  on cinematic data and "responds to shot types, camera moves, and lens specs
  far better than plain description."[^geminomni] Front-loading the camera block
  is the single biggest Veo-specific lever.
- **Reliable camera tokens (verbatim from Google):** `Dolly shot`,
  `Tracking shot`, `Crane shot`, `Aerial view`, `Slow pan`, `POV shot`,
  `180-degree arc shot`; composition `Wide shot`, `Close-up`,
  `Extreme close-up`, `Low angle`, `Two-shot`, `Medium shot`, `Reverse shot`,
  `High-angle crane shot`; lens `Shallow depth of field`, `Wide-angle lens`,
  `Soft focus`, `Macro lens`, `Deep focus`.[^veo]
- **Audio is native.** Dialogue in quotes (`A woman says, "We have to leave
  now."`); SFX as `SFX: thunder cracks in the distance`; ambience as
  `Ambient noise: the quiet hum of a starship bridge`.[^veo] This is a Veo
  advantage — it generates synced audio in the same pass.
- **Negative prompts must be descriptive, not negations.** Google: write
  *"a desolate landscape with no buildings or roads"*, **not** *"no man-made
  structures."*[^veo] Naked negations can summon the very thing you're excluding.
- **Timestamped multi-shot** in a single generation:
  `[00:00-00:02] [cinematography] [subject] [action] SFX: …`.[^veo]
- **Specs / limits:** 720p–1080p, 16:9 or 9:16, clips of **4 / 6 / 8 s**; all
  output carries a SynthID watermark.[^veo]

### Kling (Kuaishou) — formula-strict, beat-timeline, density-tolerant

Official formula:
**`Subject + Subject Movement + Scene + (Camera Language + Lighting +
Atmosphere)`.**[^atlas]

- **Word/character budget.** Hard limit **2,500 characters** for the prompt and
  a *separate* 2,500-char negative prompt; the practical **sweet spot is ~30–60
  words** (some guides stretch to 100).[^veed_kling][^atlas] Past the sweet spot,
  Kling starts dropping or averaging instructions — so keep one move + one
  action and spend the rest of the budget on the consistency anchor. The
  often-cited "~50-word ceiling" is this sweet spot, not the hard limit.
- **Explicit camera language is mandatory.** "Cinematic movement" yields
  inconsistent results; Kling honors explicit terms: `dolly-in` (slow/fast),
  `push-in`, `tracking shot`, `orbit` (directional, e.g. "orbit left"),
  `whip-pan`, `handheld` (+ "subtle shake"), `tilt-up`, drone
  movements.[^atlas]
- **Beat / sequential-action handling.** Kling reads sequenced beats well when
  you phrase them as ordered clauses ("she turns, **then** the camera pushes in")
  rather than two simultaneous instructions. For true multi-beat timing, use a
  beat list; one decisive action per beat.
- **i2v rule:** with an input image, do **not** restate what the image shows —
  spend the prompt on *motion and camera language* only.[^atlas]
- **Chinese-native density.** Kling is a Chinese-origin model; its training and
  internal handling are dense Chinese-language video data. It tolerates — and
  sometimes rewards — **denser, comma-stacked descriptive prompts** than the
  airy English style Sora prefers. When a complex look underperforms in English,
  packing the descriptors tighter (or prompting in Chinese) can help.
- **Negatives** go in the dedicated field, not inline.

### Sora (OpenAI) — prose + blocks, causality engine, anti-overspecification

Recommended structure (OpenAI cookbook): a **prose scene description**, then a
**cinematography** section, an **actions** section (timed beats/counts), a
**dialogue** block, and optional **background sound**.[^sora]

- **Causality is the headline strength.** Sora models physical consequence:
  a missed catch ricochets rather than vanishing; a dropped cup shatters.[^artlist]
  Lean into this — describe *forces and consequences* ("her heel catches on a
  loose board, she stumbles") and Sora renders believable follow-through that
  other models fake or skip.
- **Beats and counts, not vibes.** Ground actions in time: *"Actor takes four
  steps to the window, pauses, and pulls the curtain in the final second."*[^sora]
  This is Sora's native control surface for timing.
- **No official lens/token system.** Use **millimeter references** (32 mm, 50 mm,
  85 mm) and **plain descriptors** ("shallow DOF, volumetric light"); there is no
  proprietary syntax.[^sora][^skywork]
- **Over-specification *hurts*.** OpenAI warns: *"Longer, more detailed prompts
  restrict the model's creativity… might not always [follow] reliably."* Keep
  **one clear move + one decisive action per clip.**[^sora] This is the opposite
  of Kling's density tolerance — the same look needs a leaner prompt for Sora.
- **Shorter is more reliable; stitch in the edit.** OpenAI: *"better results by
  stitching together two 4-second clips… instead of generating a single 8-second
  clip."* `seconds` accepts 4/8/12/16/20.[^sora]
- **Dialogue block** with speaker labels, alternating turns, 1–2 exchanges per
  4 s; background sound is a *rhythm cue* ("distant traffic hiss"), not a
  soundtrack.[^sora]
- **Identity drifts on rephrase.** *"Small changes in phrasing can alter
  identity, pose, or focus"*; same prompt yields variation by design.[^sora] Lock
  looks with image references and keep phrasing identical across shots.

### Seedance (ByteDance) — timeline-prompting, directed motion, Chinese-native

Formula (1.0): subject + motion + camera work + environment + lighting/atmosphere
+ style.[^veed_seed] 2.0 adds true **timeline prompting**.

- **Timeline prompting (2.0).** Distribute the narrative across timestamped
  beats: `[0s] … [3s] … [6s] … [8s]` for 10 s, `[0s] [2s] [4s]` for 5 s; each
  beat = **one** shot type + **one** camera move + scene description.[^mindstudio]
  Beat counts: 5 s → 2–3 timestamps, 10 s → 3–4. Structure each as
  **Establish → Develop → Land.**[^mindstudio] Overloading a single timestamp
  with multiple actions causes "prioritization confusion."[^mindstudio]
- **Camera terms it honors (verbatim):** `Dolly in/out`, `Pan left/right`,
  `Tilt up/down`, `Tracking shot`, `Crane/jib up`, `Handheld`, `Rack focus`;
  lens: `shallow depth of field`, `anamorphic lens flare`, `long lens
  compression`; lighting: `motivated lighting`, `hard rim light`, `low-key
  lighting`, `silhouette`, color grades.[^mindstudio]
- **Directed, physical motion.** Pro outputs feel "directed": pans *accelerate
  and decelerate naturally* and "character motion reflects believable physical
  forces."[^scenario] You can lean on natural easing instead of spelling it out.
- **No hard cuts within one generation.** Seedance produces *flowing* sequences,
  not distinct cuts — for real cuts, generate separately and merge in
  post.[^mindstudio]
- **Cinematic descriptors land.** `shot on 35mm film`, `cinematic noir lighting`
  and similar guide composition/lighting directly.[^scenario]
- **Chinese-native density.** Like Kling, ByteDance's model is trained heavily on
  Chinese-language video; dense descriptor stacking is well-tolerated, and
  Chinese prompting can outperform English for nuanced looks.
- **Specs:** 480p/720p/1080p (Pro), 2–12 s, ~24–30 fps, ratios 16:9 / 4:3 / 1:1
  / 3:4 / 9:16 / 21:9 / 9:21.[^scenario]

### One-screen comparison

| Axis | Veo | Kling | Sora | Seedance |
|---|---|---|---|---|
| Structure | Cinematography **first**, formula | Strict formula, fixed order | Prose + labeled blocks | Formula; 2.0 = timeline beats |
| Length sweet spot | Moderate, camera-led | ~30–60 words (2,500-char cap) | **Lean** (over-spec hurts) | Moderate; beats for 2.0 |
| Multi-shot | Timestamps in one gen | Ordered beat clauses | Distinct shot blocks (stitch is better) | **Timestamped timeline** |
| Audio | **Native** (quotes, SFX, ambience) | Limited | Dialogue/sound blocks | Limited |
| Native-language edge | English-first | **Chinese-native, dense OK** | English-first | **Chinese-native, dense OK** |
| Signature strength | Synced audio + camera obedience | Explicit camera control | **Physics/causality** | **Directed motion easing** |
| Cuts in one clip | Limited | Limited | One setup/clip advised | **No hard cuts** — merge |

---

## Negative-prompt craft

Negatives are a craft surface, not an afterthought — but the *form* differs by
model.

- **Dedicated field (Kling, Seedance, most i2v UIs):** put exclusions in the
  negative field as a comma list. Standard stability negatives:
  `deformed hands, extra fingers, warped face, morphing, flickering, jitter,
  duplicated limbs, text artifacts, watermark, low resolution, oversaturated`.
- **Inline-descriptive (Veo, Sora):** there is *no* clean negative field; you
  must phrase the absence **positively and descriptively**. Veo's rule is
  explicit — *"a desolate landscape with no buildings or roads,"* never *"no
  man-made structures."*[^veo] A bare "no X" can cue the model to render X.
- **Don't over-negate.** Long negative lists fight the positive prompt and can
  flatten the result. Negate the **failure modes** (anatomy, flicker, drift),
  not aesthetic preferences — express aesthetics positively.
- **Motion-specific negatives** that earn their place: `no abrupt cuts`,
  `no sudden teleporting`, `no warping background` — useful when a translation
  move keeps collapsing into a morph.

---

## The app contract (how this module is consumed)

The tool's job is a deterministic mapping:

1. **User picks craft intentions** (shot size, move, lens, light, stock, grade,
   mood) — each backed by a sibling module.
2. **Resolve each to its `{named_term, plain_clause}` pair**, dropping/translating
   any term flagged *distort* or *ignore* above into its result phrasing.
3. **Assemble in the target model's structure** (Veo camera-first;
   Kling formula within 2,500 chars / ~30–60 words; Sora prose+blocks, lean;
   Seedance formula or timeline beats).
4. **Route negatives** to the dedicated field (Kling/Seedance) or fold them in
   descriptively (Veo/Sora).
5. **Always emit film language.** If the assembled prompt contains the word
   "cinematic" with no stock/lens/light behind it, the mapping has failed.

---

## AI-prompt tokens

The exhaustive craft → prompt map. Each row: the **named term** (lands on
training density) + a **plain clause** (disambiguates) + the **flag**
(render / distort → translate / ignore → ship-result). Front-load earlier rows.

### Shot size & angle — `composition-framing.md`

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| Wide / establishing | `wide establishing shot` | `the full environment, subject small in frame` | render |
| Medium | `medium shot` | `subject from the waist up` | render |
| Close-up | `close-up` / `medium close-up` | `face fills the frame` / `chest up` | render |
| Extreme close-up | `extreme close-up` | `just the eyes / detail` | render |
| Two-shot | `two-shot` | `both characters framed together` | render |
| Low / high angle | `low angle` / `high angle` | `camera looks up at / down on subject` | render |
| Overhead | `top-down aerial / overhead shot` | `camera directly above, looking straight down` | render |
| Dutch / canted | `Dutch angle` | `horizon tilted off-level, world askew` | render |

### Camera movement — `camera-movement.md`

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| Push toward subject | `slow dolly-in` / `push-in` | `the camera physically glides toward the subject` | render |
| Pull back | `dolly-out` / `pull-back` | `the camera retreats, revealing the wider scene` | render |
| Travel alongside | `tracking shot` | `the camera moves with the subject, keeping pace` | render |
| Orbit | `orbit left/right` | `the camera circles around the subject` | render |
| Pan (rotation) | `slow pan left` | `camera **turns in place**, sweeping the view` | distort → add "turns in place" |
| Tilt (rotation) | `tilt up/down` | `camera **pivots** up/down without moving` | render |
| Crane / jib | `crane up` / `jib down` | `the camera rises / descends through space` | render |
| Aerial / drone | `aerial view` / `drone shot` | `high wide view descending over the landscape` | render |
| Whip-pan | `fast whip-pan` | `a violent blurred swing, then settles` | distort → pair with motion blur |
| Dolly-zoom | — (avoid the term) | `background **warps and rushes** while subject stays the same size` | distort → ship result |
| Handheld | `weighted handheld` | `subtle organic shake, shoulder-mounted feel` | render |
| Locked-off | `static locked-off shot` | `the camera does not move at all` | render |
| Steadicam glide | `smooth gliding move` | `floating, weightless motion` (drop "steadicam **operator**") | render (drop rig noun) |

### Lens & optics — `lenses-optics.md`

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| Shallow DOF | `shallow depth of field` | `subject sharp, background dissolved into bokeh` | render |
| Deep focus | `deep focus` | `foreground and background both sharp` | render |
| Rack focus | `rack focus to the foreground` | `focus shifts from one subject to another` | render |
| Wide lens | `wide-angle lens` | `expansive view, slight edge distortion` | render |
| Long lens | `long lens, compressed background` | `flattened depth, subject isolated` | render (pair number + effect) |
| Exact focal length | `50mm` / `85mm` | always pair with the look it gives | distort → add effect |
| Anamorphic flare | `anamorphic lens flare` | `horizontal blue streak across frame` | render |
| Macro | `macro lens` | `extreme tiny-detail close-up` | render |
| Soft / diffusion | `soft focus` / `diffusion glow` | `dreamy halation on highlights` | render |
| Aperture number | f-stop | never as a number; ship as DOF words | ignore → ship result |

### Lighting — `lighting.md`

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| Low-key | `low-key lighting` | `deep shadows, single light source, high contrast` | render |
| High-key | `high-key lighting` | `bright, even, minimal shadow` | render |
| Rim / backlight | `hard rim light` | `a bright edge separating subject from dark background` | render |
| Silhouette | `silhouette` | `subject black against a bright background` | render |
| Golden hour | `golden hour` | `warm low sun, long soft shadows` | render |
| Neon / practical | `neon practical lighting` | `colored light from signs in the scene` | render |
| Motivated | `motivated lighting` | `light that appears to come from a visible source` | render (Seedance honors) |
| Volumetric | `volumetric light` | `visible beams / god rays through haze` | render |
| Rembrandt / setup names | `Rembrandt key` | `triangle of light on the shadow-side cheek` | render (pair the look) |

### Film stock, format & grade — `film-stocks-formats.md`, `../video-prompting/color-grades.md`

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| 35mm look | `shot on 35mm film` | `fine grain, filmic latitude` | render |
| 16mm look | `16mm film grain` | `coarser grain, slightly soft` | render |
| Super 8 | `Super 8 footage` | `heavy grain, gate weave, nostalgic` | render |
| Named stock | `Kodak Vision3 500T` | `warm tungsten grain, gentle highlight halation` | render (pair the look) |
| Bleach bypass | — (avoid process name) | `desaturated, high-contrast, retained silver sheen` | ignore → ship result |
| Push processing | — | `lifted blacks, fine grain, muted color` | ignore → ship result |
| Teal-orange grade | `teal-and-orange grade` | (use sparingly — it's the default trap) | render but cliché |
| LUT / color space | — | describe the grade in plain palette terms | ignore → ship result |
| "Cinematic" | — | **delete**; replace with stock + lens + light | ignore → always replace |

### Motion & exposure feel — `motion-framerate.md`, `exposure.md`

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| Slow motion | `slow motion` | `time stretched, crisp high-shutter detail` | render (varies by model) |
| Motion blur | `natural motion blur` | `believable blur on fast movement` | render |
| Crisp / high shutter | `high-shutter crisp motion` | `sharp, staccato, no blur` | distort → describe look |
| Long exposure | `long-exposure smear` | `light trails, smooth flowing motion` | render as look |
| Shutter angle / fps numbers | — | ship as blur/crisp words | ignore → ship result |

### Audio (Veo native; Sora blocks) — see per-model sections

| Concept | Named term | Plain clause | Flag |
|---|---|---|---|
| Dialogue | `A woman says, "…"` (Veo) / `Dialogue:` block (Sora) | keep to 1–2 short lines per 4 s | render (Veo/Sora only) |
| SFX | `SFX: thunder cracks in the distance` | one concrete sound | render (Veo) |
| Ambience | `Ambient noise: …` | a rhythm cue, not a soundtrack | render (Veo/Sora) |
| Music score | — | models won't compose; add in post | ignore |

### Negatives (route by model)

| Concept | Named term | Where | Flag |
|---|---|---|---|
| Anatomy failures | `deformed hands, extra fingers, warped face` | negative field (Kling/Seedance) | render |
| Temporal failures | `flickering, morphing, jitter, abrupt cuts` | negative field | render |
| Exclude an object (Veo/Sora) | describe the scene **without** it, positively | inline | distort → never use bare "no X" |

---

[^veo]: Google Cloud, *Ultimate prompting guide for Veo 3.1* — formula
`[Cinematography]+[Subject]+[Action]+[Context]+[Style & Ambiance]`, verbatim
camera/composition/lens terms, dialogue/SFX/ambience syntax, descriptive
negative-prompt rule, timestamp multi-shot, 4/6/8 s + SynthID specs.
https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
[^geminomni]: Gemini Omni, *Veo 3.1 Lite Prompt Guide* — Veo trained on cinematic
data, responds to shot types/camera moves/lens specs; Subject+Action+Scene+Style+Audio.
https://geminomni.com/blog/veo-3-1-lite-prompt-guide
[^atlas]: Atlas Cloud, *Kling AI Video Prompt Guide 2026* — formula Subject+Subject
Movement+Scene+(Camera Language+Lighting+Atmosphere), 2,500-char prompt + 2,500-char
negative limits, explicit camera terms (dolly-in, push-in, tracking, orbit,
whip-pan, handheld, tilt-up, drone), i2v "don't restate the image" rule.
https://www.atlascloud.ai/blog/guides/kling-ai-video-prompt-guide
[^veed_kling]: VEED, *Kling AI Prompts: Complete Guide* — 30–60 word sweet spot.
https://www.veed.io/learn/kling-ai-prompting-guide
[^sora]: OpenAI Cookbook, *Sora 2 Prompting Guide* — prose+cinematography+actions+
dialogue+sound structure, beats/counts timing, mm references (no proprietary
tokens), over-specification warning, "stitch two 4 s clips," dialogue block format,
identity-drift-on-rephrase, seconds 4/8/12/16/20.
https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide
[^artlist]: Artlist, *How to prompt with Sora 2* — causality: missed catch
ricochets, dropped cup shatters (not vanish); forces and consequences.
https://artlist.io/blog/sora-2-prompting/
[^skywork]: Skywork, *12 Essential Sora 2 Prompting Tips* — no official lens
parameter tokens; describe plainly and iterate one variable at a time.
https://skywork.ai/blog/sora-2-prompting-tips-2025/
[^mindstudio]: MindStudio, *Timeline Prompting with Seedance 2.0* — timestamp
markers ([0s][3s][6s][8s]), one shot/move/scene per beat, Establish→Develop→Land,
verbatim camera/lens/lighting terms, "no hard cuts" (merge in post), overloading
a timestamp causes prioritization confusion.
https://www.mindstudio.ai/blog/timeline-prompting-seedance-2-cinematic-ai-video
[^scenario]: Scenario, *Seedance 1.0 Video Models* — interprets `shot on 35mm
film`, `cinematic noir lighting`; pans accelerate/decelerate naturally, motion
reflects physical forces; Pro vs Lite, 480/720/1080p, 2–12 s, ratios.
https://help.scenario.com/en/articles/seedance-models-the-essentials
[^veed_seed]: VEED, *Seedance 1.0 Prompting Guide* — subject+motion+camera+
environment+lighting/atmosphere+style framework.
https://www.veed.io/learn/seedance-1-0-prompts
