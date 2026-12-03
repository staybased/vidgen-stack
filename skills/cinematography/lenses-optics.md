# Lenses & Optics

The lens is the single most influential physical choice in the image after the
camera body. It dictates *how much* of the world is in frame (focal length),
*how the world recedes* into and out of focus (depth of field, bokeh), *how light
misbehaves productively* (flare, vignetting, aberration), and *what era and budget
the picture feels like* (the "look" of a named glass family). Two shots of the
same actor, same blocking, same light, on a 24mm vs an 85mm read as two different
emotional registers. This module is the vocabulary for steering that on purpose.

This is the optics layer. It pairs with:

- **Composition & framing** — focal length and aspect ratio (anamorphic) constrain
  what a frame can hold.
- **Lighting** — flare, veiling glare, and bokeh shape are products of how light
  enters the glass; a hard backlight is what *makes* an anamorphic streak.
- **Camera movement** — focus breathing and depth of field interact with dolly/push moves.
- **Color & grade** — lens coating warmth/coolness and chromatic aberration are
  baked-in color decisions the grade inherits.
- **Sensor & format** — focal length is only meaningful relative to a sensor size
  (crop factor); anamorphic squeeze only resolves against a known capture format.

---

## 1. Focal length — the primary storytelling dial

Focal length (in millimeters) is the distance from the lens's optical center to the
sensor when focused at infinity. It sets the **angle of view** and, combined with
**where you stand**, the **apparent perspective** (how compressed or stretched
depth looks). Numbers below assume a full-frame / Super-35-ish reference; on a
smaller sensor multiply by the crop factor to get the equivalent angle of view.

| Focal length | Class | Horizontal AoV (FF, approx) | What it says dramatically |
|---|---|---|---|
| 14mm | Ultra-wide | ~104° | Vertigo, environment swallows subject, edges bow. Aggressive, disorienting, godlike or claustrophobic. |
| 24mm | Wide | ~74° | The "you are in the room" lens. Energetic, immersive, hand-of-the-operator feel. Faces near edges distort. |
| 35mm | Wide-normal | ~54° | Reportage / naturalism. Enough context to keep a body in its world; classic two-shot and walk-and-talk. |
| 50mm | Normal | ~40° | "Neutral" — closest to human central perspective. Honest, unstylized, observational. |
| 85mm | Short telephoto | ~24° | The portrait/intimacy lens. Flattering facial rendering, subject lifts off a soft background. |
| 135mm | Telephoto | ~15° | Isolation, voyeurism, longing. Compresses space, flattens distance, pulls a far subject "close" while keeping them unreachable. |

### What focal length actually conveys

- **Wide (14–35mm): inclusion and distortion.** Wides put the subject *in* a space.
  Get close with a wide and you exaggerate the nearest feature (a nose, a reaching
  hand) and bend straight lines at the edges — useful for menace, comedy, or POV
  intensity. The trade is that faces near frame edges stretch ("wide-angle
  distortion"), so wides are flattering to environments, not portraits.
- **Normal (50mm): truth.** It approximates the perspective of human foveal vision,
  so it reads as unmediated. Directors reach for it when they want the audience to
  forget there's a lens.
- **Telephoto (85–135mm+): selection and compression.** Long lenses *flatten*
  perspective — background elements appear stacked and enlarged behind the subject.
  This is **perspective compression** (often loosely "lens compression"), and it is
  a function of *subject distance*, not the lens per se, but you only achieve it by
  standing far back, which a long lens forces. It conveys isolation, surveillance,
  fate closing in, or simple beauty (compressed sunsets, crowds dissolving behind a
  face).

### Crucial nuance: perspective comes from distance, not focal length

A 24mm and a 135mm shot to the *same framing of a face* (you walk back for the long
lens) produce wildly different backgrounds and facial geometry. The lens didn't
"compress" anything — your **camera-to-subject distance** did. Focal length just
made that distance practical. This is why "dolly counter-zoom" (the Vertigo/dolly
zoom) works: you change focal length and distance in opposite directions, holding
subject size constant while perspective warps around them.

---

## 2. Prime vs zoom

| | Prime | Zoom |
|---|---|---|
| Focal length | Fixed (one value) | Variable range (e.g. 24–70mm, 24–290mm) |
| Speed (max aperture) | Faster, often T1.3–T2 | Slower, typically T2.8–T4 (constant) or variable |
| Optical quality | Generally sharper, less distortion, cleaner bokeh per dollar | More elements → historically softer, more breathing/flare; modern cine zooms close the gap |
| Size/weight | Light, compact | Heavier, longer |
| Discipline | Forces you to *move* to recompose ("zoom with your feet") | Recompose without moving; live zoom moves on screen |
| Cost | Cheaper per lens, but you buy a set | Expensive per lens, but covers a range |

**Dramatic difference:** a **prime** rewards deliberate blocking and gives the
cleanest, fastest glass — the default for narrative work. A **zoom** enables the
*on-screen zoom move* (a distinct grammar from a dolly: a zoom changes magnification
without changing perspective, so it feels detached, observational, sometimes
nostalgic/1970s, sometimes documentary-urgent). Cine zooms (Angénieux Optimo,
Fujinon Premista) are built to hold focus and not breathe across the range, which
is what separates them from a stills zoom.

---

## 3. Anamorphic vs spherical

A **spherical** lens projects the scene at its true proportions onto the sensor.
An **anamorphic** lens optically **squeezes** the image horizontally during
capture, then it is **de-squeezed** in post to restore proportions — letting you
record a wider field of view onto the same sensor area. The squeeze factor is the
defining spec.

| Squeeze | Notes |
|---|---|
| 2x | Classic Hollywood scope. Squeezes width by half; needs a 4-perf Academy or 4:3 sensor to de-squeeze to ~2.39:1. The "full" anamorphic look. |
| 1.5x / 1.8x | Designed for native 16:9 / 3-perf and modern large-format sensors; de-squeezes to ~2.39 with less waste. |
| 1.33x | "Anamorphic-lite" for 16:9 sensors → ~2.39. Milder character. |

### The anamorphic "look" — and *why* it happens

The cylindrical/anamorphic element creates four signature artifacts, all of which
read as "cinematic / expensive / scope":

1. **Horizontal lens flares** — bright point sources (practical lights, sun, headlights)
   streak into long horizontal lines, often **blue** on classic glass. This is the
   single most imitated anamorphic tell.
2. **Oval (elliptical) bokeh** — out-of-focus highlights render as vertical ovals
   rather than circles, because the squeeze stretches the entrance pupil's rendering.
   Wide open, these become the recognizable "cat's-eye" ovals toward frame edges.
3. **Anamorphic "mumps"** — at close focus, faces can subtly widen/distort (a known
   side effect of older single-focus designs).
4. **Disproportionate / focus breathing and a shallow, painterly falloff** — many
   anamorphics breathe more and render background falloff in a stretched,
   "waterfall" way.

Spherical glass gives **round** bokeh, **radial/symmetric** flares, and no squeeze —
cleaner, more neutral, and the default for most non-scope work. Choosing anamorphic
is a statement: *this is a movie movie.* Choosing spherical is choosing the image to
get out of the way (or to match a documentary/naturalist register).

> Source on Atlas Orion behavior (2x squeeze, oval bokeh, blue streak flares):
> https://atlaslensco.com/products/orion-series-anamorphic-lenses and
> https://www.redstarpictures.com/atlas-orion/

---

## 4. Aperture: f-stop vs T-stop

The **aperture** (iris) controls how much light passes and is the primary depth-of-field
control alongside focal length and distance.

- **f-stop** is a *geometric* ratio: focal length ÷ entrance-pupil diameter. It is a
  theoretical value and ignores the light lost to absorption and reflection inside
  the glass.
- **T-stop** ("transmission stop") is a *measured* value: the actual light reaching
  the sensor, with each lens individually calibrated. An f/2 lens might transmit only
  T2.3 of light because of element count and coatings.

**Why cinema marks T-stops:** when you intercut shots from a 6-element prime and a
15-element zoom both "at f/2.8," they expose differently; matched at **T2.8** they
expose identically. Consistent exposure across a set, across the day, across angles,
is non-negotiable in production — so cine lenses are T-marked, stills lenses are
f-marked.
(Sources: https://www.toolsforfilm.com/glossary/t-stop ,
https://petapixel.com/2016/12/30/f-stops-vs-t-stops-difference-explained-plain-english/ )

**Dramatically**, a wide-open T1.3 isn't just "more light" — it's the shallow,
romantic, isolating look; a stopped-down T8 is the deep-focus, everything-matters,
Wellesian look. The number is a mood.

---

## 5. Depth of field, focus, and the circle of confusion

**Depth of field (DoF)** is the range of subject distances that appear acceptably
sharp. It shrinks with: **wider aperture**, **longer focal length**, **closer subject**,
and **larger sensor**.

The technical anchor is the **circle of confusion (CoC)**: a point that is out of
focus images as a small disc, not a point. As long as that disc is smaller than the
CoC threshold (a perceptual limit tied to output size and viewing distance), the eye
reads it as sharp. DoF is literally "the zone where defocus discs stay under the CoC."
A larger sensor uses a larger absolute CoC but is enlarged less for the same output —
the practical result is that bigger formats give shallower DoF at equivalent framing.

**Hyperfocal distance** is the focus setting that maximizes DoF — focus there and
everything from half that distance to infinity is acceptably sharp. The deep-focus
toolkit.

Dramatically: **shallow DoF** directs the eye, isolates, romanticizes, and signals
"prestige"; **deep DoF** democratizes the frame (foreground and background equally
legible), invites the eye to wander, and reads as classical, documentary, or
observational.

---

## 6. Bokeh

**Bokeh** is the *quality* (not quantity) of the out-of-focus rendering. It is shaped by:

- **Iris blade count and shape** — many rounded blades → circular highlights; few
  straight blades → polygonal "nuts." Cine lenses use many blades for round bokeh.
- **Spherical aberration / optical correction** — under-corrected lenses give soft,
  glowing, "creamy" bokeh; over-corrected give hard-edged "soap-bubble" rims.
- **Aperture position in frame** — edges of the frame clip the entrance pupil into
  **cat's-eye** shapes (mechanical vignetting).
- **Anamorphic squeeze** — vertical ovals (see §3).

Named bokeh signatures:

- **Swirly bokeh** — the **Helios 44-2 (58mm f/2)** is the cult example. It descends
  from the Zeiss **Biotar** double-Gauss design; field curvature plus astigmatism at
  the edges smears off-axis highlights into a swirling vortex around a sharp center.
  Reads as dreamlike, vintage, hand-made.
- **Soap-bubble bokeh** — Meyer-Optik Trioplan and similar; bright-rimmed discs.
- **Creamy/round** — modern fast primes (Master Primes, Signature Primes) aim for
  neutral, distraction-free round bokeh.

---

## 7. Focus breathing

**Focus breathing** is the apparent change in focal length (the image subtly zooming
in or out) as focus is racked from near to far. It is caused by the focusing group
shifting the effective focal length. Stills lenses breathe freely; **cine lenses are
specifically engineered to minimize breathing** so a focus pull doesn't visibly
reframe the shot. Heavy breathing is a tell of consumer glass — though some
anamorphics breathe "disproportionately" *on purpose* as part of their character.

---

## 8. Lens flares

**Flare** is non-image-forming light scattering inside the lens from a bright source.
Types:

- **Veiling glare** — overall contrast wash / haze lifting the blacks.
- **Ghosting** — discrete reflected shapes (often iris-polygon-shaped) marching
  across frame opposite the source.
- **Streaks** — horizontal blue lines on anamorphics; radial spikes (sunstars) on
  stopped-down spherical irises with straight blades.

Modern multi-coatings (Zeiss **T\***, etc.) suppress flare and raise contrast;
vintage/uncoated or single-coated glass flares readily, which is now *prized* for
warmth and "organic" texture (the entire vintage-rehousing market exists for this).
Dramatically, flare = energy, heat, the sublime, hope breaking in — or, used
ironically, the J.J. Abrams "everything is intense." A clean, flare-free image reads
controlled, clinical, modern.

---

## 9. Vignetting

**Vignetting** is darkening toward the frame corners. Three flavors:

- **Optical** — light falloff inherent to the design (the cos⁴ law), worse wide open.
- **Mechanical** — the lens hood/barrel physically clips the image circle.
- **Pixel/format** — sensor not fully covered (lens image circle too small).

It is a corner-darkening that **draws the eye inward** to the center and adds an
atmospheric, classical, sometimes ominous edge. Often added *deliberately* in the
grade even when the lens doesn't produce it. A perfectly even frame can feel flat or
"video."

---

## 10. Chromatic aberration

The lens fails to focus all wavelengths to the same point. Two kinds:

- **Longitudinal (axial) CA** — color fringing front-to-back of the focus plane
  (purple/green halos on out-of-focus high-contrast edges); visible even at center,
  reduces when stopped down.
- **Lateral (transverse) CA** — color fringing that grows toward the corners
  (red/cyan edges), correctable in post.

Heavily corrected modern glass shows almost none (clinical); vintage glass shows it
and that fringing reads as "filmic" / soft / characterful. It's a defect that
became a flavor.

---

## 11. Named lens families and their signatures

These are the "voices." Naming the family in conversation (and increasingly in
AI prompts) is shorthand for an entire visual register.

### Cooke (the "Cooke Look")
- **Signature:** warm, gentle, **flattering skin tones**; smooth, rounded falloff
  into focus; highlights that roll off softly rather than clipping harshly. Coined
  the phrase "the Cooke Look." Families: **Speed Panchro / Panchro Classic**
  (vintage 1920s–60s rehoused character — lower contrast, warm, painterly),
  **S4/i**, **Anamorphic/i**, **5/i**, **S7/i**.
- **Reads as:** humane, romantic, classic Hollywood warmth. The go-to when faces
  must look beautiful and unclinical.

### Panavision (anamorphic C-series and B-series)
- **C-Series anamorphic:** compact, lightweight; characterized by "graduated depth
  of field, predictable full-field performance, **pronounced anamorphic flare, and a
  flattering bokeh**" — the lower-contrast, dramatic-flare classic scope look.
  (Source: https://www.panavision.com/camera-and-optics/optics/product-detail/c-c-series )
- **B-Series anamorphic:** older, even more vintage/characterful and "imperfect" —
  prone to more pronounced aberrations and flare; sought when you want the rawest
  classic anamorphic personality.
- **E-Series / G-Series / T-Series:** progressively more modern/corrected anamorphics
  (E = more contrast and subtle flares; G = updated look with modern ergonomics).
  Panavision is rental-only, which is part of the "Filmed in Panavision" mystique.
- **Reads as:** big-screen, classic-American-cinema scope; the C/B end especially says
  "1970s–80s widescreen."

### Zeiss Master Primes & Super Speeds
- **Master Primes:** released 2005 (with ARRI) as the **Super Speed replacement** —
  extremely sharp, high-contrast, low-distortion, near-zero breathing, **clinical
  and neutral**. The reference for clean modern resolution.
- **Super Speeds (High Speed):** vintage Zeiss fast primes (the classic set opens to
  **T1.3**), first with Zeiss **T\*** coating from 1975; **warmer, softer, lower-contrast,
  characterful 1980s bokeh** relative to Master Primes. Now prized as a vintage look.
  (Sources: https://cinematechnic.com/resources/zeiss_super_speed_f1-2_lenses/ ,
  https://fjsinternational.com/news/guide-to-zeiss-super-speed-lenses/ )
- **Also:** Ultra Primes (neutral, lighter than Masters), Supreme Primes & Supreme
  Radiance (large-format, gentle controlled flaring), CP.2/CP.3 (affordable EF/PL cine).
- **Reads as:** Masters = pristine, surgical, "look how sharp"; Super Speeds = warm,
  fast, vintage glow.

### Angénieux
- **Signature:** legendary French **cine zooms** (the **Optimo** range — Optimo,
  Optimo Ultra, EZ; historically the 24–290 and 17–80) with a warm, gentle, "buttery"
  rendering and exceptional optical consistency across the zoom range. The
  **Angénieux look** = smooth color, pleasing skin, and zooms that hold sharpness/
  don't visibly breathe.
- **Reads as:** classic French/European warmth; the prestige zoom. When a production
  wants zoom flexibility without giving up the "feel," it reaches for Angénieux.

### Helios (44-2, 58mm)
- **Signature:** Soviet **Biotar-derived** 58mm f/2; the famous **swirly bokeh** from
  field curvature + edge astigmatism, plus warm, low-contrast, flare-prone rendering.
  Cheap, adaptable, beloved by music-video and indie shooters.
- **Reads as:** dreamy, nostalgic, lo-fi-romantic, hand-crafted.

### Atlas Orion (anamorphic)
- **Signature:** affordable **2x front-anamorphic** primes with classic
  **oval bokeh**, signature **blue streak flares**, low distortion, painterly
  "waterfall" bokeh and disproportionate breathing; pleasant spherical-aberration
  glow wide open, crisping up by ~T2.8. Brought a true vintage-flavored 2x anamorphic
  look to indie budgets. (Sources: https://atlaslensco.com/products/orion-series-anamorphic-lenses ,
  https://www.redstarpictures.com/atlas-orion/ , https://wolfcrow.com/my-experience-with-atlas-orion-anamorphic-lenses/ )
- **Reads as:** "we shot anamorphic on a real budget"; the modern indie scope look.

### Quick comparison

| Family | Era/feel | Sharpness/contrast | Skin tone | Flare | Headline trait |
|---|---|---|---|---|---|
| Cooke S4i / Panchro | Classic, warm | Soft–moderate | Very flattering, warm | Gentle | "The Cooke Look" |
| Panavision C/B anamorphic | 70s–80s scope | Lower (esp. B) | Flattering | Pronounced blue | Classic widescreen |
| Zeiss Master Primes | Modern | Very high | Neutral | Suppressed | Clinical sharpness |
| Zeiss Super Speeds | 80s vintage | Lower | Warm | Flares readily | Fast vintage glow |
| Angénieux Optimo | French prestige | Moderate–high | Pleasing | Controlled | Buttery cine zoom |
| Helios 44-2 | Lo-fi vintage | Low, soft edges | Warm | Strong | Swirly bokeh |
| Atlas Orion | Modern indie anamorphic | Crisp center | Good | Blue streaks | Affordable 2x scope |

---

## AI-prompt tokens

How to translate the above into phrasing that actually steers text/image-to-video
models (Seedance, Kling, Veo, Sora). Use the **named term + a plain-language clause**
together — models trained on photo/film captions recognize the jargon, but the plain
clause anchors it when the jargon is ignored. Caveats flagged where models distort.

### Focal length / field of view

| Token | Plain-language clause to pair | Model behavior |
|---|---|---|
| `shot on a 24mm wide-angle lens` | "wide field of view, immersive, slight edge distortion" | Reliable. Widens framing. |
| `35mm lens` | "natural reportage framing" | Reliable, neutral default. |
| `50mm lens, natural perspective` | "undistorted, eye-level realism" | Reliable. |
| `85mm portrait lens` | "tight on the face, soft separated background" | Reliable; strong driver of shallow DoF. |
| `135mm telephoto, compressed perspective` | "flattened depth, background stacked close behind subject" | Mostly reliable; "compression" sometimes ignored — back it with "background appears large and close." |
| `ultra-wide 14mm` | "expansive, distorted edges, dramatic depth" | Works but can over-fisheye; add "subtle distortion" to tame. |

### Depth of field / aperture / bokeh

| Token | Plain-language clause | Model behavior |
|---|---|---|
| `shallow depth of field` | "subject sharp, background heavily blurred" | Very reliable — strongest, safest DoF token. |
| `deep depth of field` | "everything in focus front to back" | Reliable. |
| `f/1.4` / `wide open aperture` | "creamy out-of-focus background" | Loosely interpreted; prefer "shallow depth of field." T-stops are ignored. |
| `bokeh` / `soft bokeh balls` | "round glowing out-of-focus highlights" | Reliable for highlight orbs. |
| `swirly bokeh, Helios lens` | "vintage swirling out-of-focus background around a sharp center" | Hit-or-miss; the plain clause carries it. "Helios" alone is unreliable. |
| `creamy bokeh` | "smooth blurred background" | Reliable. |

### Anamorphic / spherical

| Token | Plain-language clause | Model behavior |
|---|---|---|
| `anamorphic lens` | "widescreen 2.39:1, horizontal blue lens flares, oval bokeh" | The single word `anamorphic` is well-learned and triggers the whole look. Strong. |
| `horizontal lens flare` / `blue anamorphic streak` | "long blue horizontal light streak across frame from bright lights" | Reliable when a bright source is present; needs a light source in scene. |
| `oval bokeh` | "vertically stretched out-of-focus highlights" | Sometimes ignored; pair with `anamorphic`. |
| `2.39:1 cinemascope` / `widescreen aspect ratio` | "ultra-wide cinematic frame, letterboxed" | Aspect tokens are inconsistently honored; many models output 16:9 regardless. Set aspect ratio in the API/params, not the prompt. |
| `spherical lens, clean image` | "no distortion, round bokeh, neutral" | Use to *avoid* anamorphic artifacts. |

### Flare / vignette / aberration / character

| Token | Plain-language clause | Model behavior |
|---|---|---|
| `lens flare` | "light streaks and glow from a bright source" | Reliable; tends toward strong/JJ-Abrams unless toned ("subtle lens flare"). |
| `vignette` / `vignetting` | "darkened corners drawing the eye inward" | Reliable. |
| `chromatic aberration` | "subtle color fringing on high-contrast edges" | Often ignored or overdone; keep "subtle." |
| `vintage lens, soft low-contrast` | "faded, dreamy, slightly hazy filmic look" | Reliable as a general vibe; strong steerer. |
| `focus breathing` | (no useful clause) | Ignored — models don't simulate focus pulls/breathing. Skip it. |

### Named lens families

| Token | Pair with | Model behavior |
|---|---|---|
| `Cooke lens, warm flattering skin tones` | "soft gentle highlight rolloff, warm tones" | The named brand is weak; the *plain clause* does the work. |
| `Panavision anamorphic look` | "classic widescreen, blue horizontal flares, flattering bokeh" | Weak by name; lean on "anamorphic + blue flares." |
| `Zeiss Master Prime, clinically sharp` | "crisp, high-contrast, neutral color" | Brand weak; "sharp, high-contrast, neutral" works. |
| `Super Speed vintage glass` | "warm, soft, low-contrast 1980s look" | Brand ignored; vibe clause works. |
| `Atlas Orion anamorphic` | "2x anamorphic, blue streaks, oval bokeh" | Brand ignored; the described traits work. |

**General rules for the prompt layer:**
1. **Describe the *effect*, name the *lens* second.** Models learned "shallow depth
   of field" from millions of captions; they barely learned "Cooke S4/i." Always
   include the plain-language effect.
2. **`anamorphic` and `shallow depth of field` are your two most powerful, reliable
   optics tokens.** Use them deliberately.
3. **T-stops, f-numbers as exact values, focus breathing, and exact aspect ratios are
   unreliable in-prompt.** Control aspect ratio via the API parameter, control DoF via
   "shallow/deep," and don't bother prompting breathing.
4. **Flare and chromatic aberration overshoot — qualify with "subtle"** unless you
   want the heavy stylized version.
5. **Stack a focal-length cue + a DoF cue + an optional flare/vibe cue** for a
   coherent lens identity, e.g. *"85mm portrait lens, shallow depth of field, soft
   bokeh, subtle warm vintage flare."*

---

### Sources
- T-stop vs f-stop: https://www.toolsforfilm.com/glossary/t-stop ; https://petapixel.com/2016/12/30/f-stops-vs-t-stops-difference-explained-plain-english/ ; https://fstoppers.com/education/why-cinema-lenses-are-measured-t-stops-and-whats-difference-f-stop-158541
- Atlas Orion: https://atlaslensco.com/products/orion-series-anamorphic-lenses ; https://www.redstarpictures.com/atlas-orion/ ; https://wolfcrow.com/my-experience-with-atlas-orion-anamorphic-lenses/
- Panavision C-Series anamorphic: https://www.panavision.com/camera-and-optics/optics/product-detail/c-c-series ; https://www.newsshooter.com/2021/01/16/c-is-for-cinematic/
- Zeiss Super Speeds / Master Primes: https://cinematechnic.com/resources/zeiss_super_speed_f1-2_lenses/ ; https://fjsinternational.com/news/guide-to-zeiss-super-speed-lenses/
