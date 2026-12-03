# Color Science & Grading

> Module of the **cinematography** knowledge base. Sibling modules referenced below:
> `lighting.md` (motivation, contrast ratios, practicals), `lenses-optics.md` (flares, coatings,
> filtration), `camera-movement.md`, `composition.md`, `film-stocks-formats.md`, and the
> generation-facing `video-prompting` skill. This file owns **color**: temperature, encoding,
> log/RAW/ACES, the digital intermediate (DI), the grade itself, and named looks.

Color is the last great lever of tone. Two identical takes — same blocking, same lens, same
light — read as a fairy tale or a crime scene depending entirely on the grade. Color decides
**time of day, season, climate, era, sobriety, memory vs. present, safety vs. threat**, and the
audience's emotional temperature, often below conscious notice. The technical chain (sensor →
encoding → working space → look → display) exists to protect creative latitude until the moment
an artist makes those choices, and to make the result reproducible across every screen.

This module is organized as: (1) the physics of color temperature and white balance, (2) color
spaces and gamuts, (3) the acquisition/encoding chain — log, RAW, ACES, (4) LUTs and print
emulation, (5) the DI and the mechanics of grading, and (6) named looks and exactly how each is
achieved. The final section maps everything to AI-prompt tokens.

---

## 1. Color Temperature, Kelvin & White Balance

### Kelvin and the blackbody locus

Correlated color temperature (CCT) describes the color of a light source by the temperature (in
**kelvin, K**) of an idealized blackbody radiator emitting a similar hue. Counter-intuitively,
**low Kelvin = warm/orange, high Kelvin = cool/blue** — the opposite of the everyday "hot/cold"
metaphor.

| Source | Approx. CCT | Reads as |
|---|---|---|
| Candle flame / firelight | 1500–1900 K | Deep amber, intimate, primal |
| Tungsten household bulb | 2700–3000 K | Warm domestic, nostalgic |
| Tungsten studio (3200 K standard) | 3200 K | Reference "warm" |
| Sunrise / sunset ("golden hour") | 3000–4000 K | Romantic, transitional |
| Moonlight (perceptual / cinematic) | ~4100 K real, graded ~ "cool blue" | Night, melancholy |
| Horizon daylight / early morning | ~5000 K | Neutral-ish |
| Noon daylight (D55/D65 reference) | 5500–6500 K | Clean, objective, "real" |
| Overcast / open shade | 6500–7500 K | Cold, flat, somber |
| Deep shade / clear north sky | 8000–10000 K+ | Steely, isolating |

**Reference white points:** **D55** (5500 K, cinema/daylight balance), **D65** (6504 K, the
white point of Rec.709/sRGB/Rec.2020 and most monitors), **DCI white** (~6300 K, theatrical
projection). Tungsten film/cameras balance to **3200 K**; daylight film/cameras to **5600 K**.

### Tint / the green–magenta axis

CCT only moves along the **blue↔orange** axis. The perpendicular axis is **tint: green↔magenta**
(expressed as **Duv** — distance from the blackbody locus). This axis matters because real
sources are not pure blackbodies: **fluorescent and many cheap LEDs spike green**; HMIs and
sodium vapor have their own casts. White balance is therefore a *2-axis* correction (temperature
+ tint), and getting tint wrong is the most common reason "the white balance looks off but I
can't say why." A subtle green push reads as **institutional, sickly, fluorescent-lit
interiors** (hospitals, offices, *The Matrix* interiors); a magenta push warms skin and reads
**filmic**.

### White balance as a creative tool, not just a correction

White balance is the camera's (or grade's) decision about *what counts as neutral white*.
Setting it "correctly" neutralizes the dominant source. Setting it **deliberately wrong** is
expressive:

- **WB warmer than the scene** (tell the camera the light is cooler than it is) → image goes
  **blue/cold** → night, dread, clinical, dawn.
- **WB cooler than the scene** → image goes **warm/amber** → comfort, memory, sunset, candlelight.
- **Mixed color temperature** in one frame (warm practical tungsten interior + cool blue
  daylight/moonlight through a window) is one of the most reliable cinematic looks — see
  `lighting.md`. The grade preserves or exaggerates this separation.

White balance interacts with the grade: a colorist can re-balance an image far in post if it was
shot **RAW or log** (see §3), but baked-in extreme WB on a Rec.709 file is hard to fully undo.

---

## 2. Color Spaces, Gamuts & Encoding

A **color space** is defined by three things: **primaries** (the chromaticity coordinates of
red/green/blue, which set the boundary of the *gamut* — the range of colors representable), a
**white point**, and a **transfer function** (the gamma/tone curve relating code values to
light). Mismatching any of these is the root cause of most "why does it look wrong on the other
machine" problems.

### Display & delivery gamuts

| Space | Gamut size | White pt | Transfer | Use |
|---|---|---|---|---|
| **Rec.709 / sRGB** | Smallest (HDTV) | D65 | ~2.4 gamma / sRGB | SDR broadcast, web, most monitors |
| **DCI-P3** | ~25% wider than 709 | DCI ~6300 K (D65 for displays) | 2.6 gamma | Digital cinema projection, Apple displays |
| **Rec.2020** | Very wide | D65 | PQ or HLG (HDR) | UHD/HDR delivery (largely a container) |
| **Rec.2100** | Rec.2020 primaries | D65 | **PQ (ST 2084)** or **HLG** | HDR standard (HDR10, Dolby Vision base) |

**PQ (Perceptual Quantizer, SMPTE ST 2084)** is absolute — code values map to absolute nits
(up to 10,000). **HLG (Hybrid Log-Gamma)** is relative and backward-compatible with SDR. HDR
grading is a separate craft: more headroom for speculars and emissive sources without crushing
midtones; see `film-stocks-formats.md` for delivery specs.

### Working / scene-referred spaces

Grading and VFX are best done in a **scene-referred linear or log** wide-gamut working space, not
in a display space, so that math (exposure, blending, light) behaves physically and you don't
clip the source's full range. This is the purpose of camera log encodings and of ACES (§3).

**Display-referred vs. scene-referred** is the key mental model:
- *Display-referred* (Rec.709): values map directly to what a screen emits; 1.0 = max white.
- *Scene-referred* (linear/log/ACES): values map to **light in the scene**; highlights can far
  exceed "1.0" and are preserved for later tone-mapping. This is why a scene-referred pipeline
  can recover blown-looking skies and re-balance exposure convincingly.

---

## 3. Acquisition & Encoding: Log, RAW, ACES

### Log encoding

Camera sensors capture far more dynamic range (often **14–17 stops**) than display gamma curves
can hold. **Log (logarithmic) encoding** redistributes that range into a 10/12-bit signal by
allocating code values roughly the way human vision does — more precision to shadows/midtones,
compressing highlights — so the full latitude survives into post. Log footage looks **flat,
low-contrast, milky, desaturated** on a normal monitor *by design*; it is not the final image,
it is a container for grading latitude.

| Log curve | Vendor | Companion gamut | Notes |
|---|---|---|---|
| **Log-C / Log C4** | ARRI | AWG / AWG4 (Wide Gamut) | The reference "filmic" log; Log C3 widely emulated |
| **S-Log3** | Sony | S-Gamut3 / S-Gamut3.Cine | Venice/FX cameras |
| **Log3G10 / Log3G12** | RED | REDWideGamutRGB | RAW-native |
| **V-Log** | Panasonic | V-Gamut | |
| **Canon Log 2/3** | Canon | Cinema Gamut | |
| **BMDFilm / Gen 5** | Blackmagic | BM Wide Gamut | |
| **Cineon / DPX log** | Kodak (film scans) | — | Historical; basis of "print film" math (§4) |

Each vendor's log+gamut pair must be correctly **identified** to the pipeline (the IDT in ACES);
treating S-Log3 as Log-C produces wrong color and contrast.

### RAW

**RAW** stores the sensor's per-photosite values **before debayering and before white-balance/ISO
are baked in** (RAW formats: **ARRIRAW, REDCODE/.R3D, Sony X-OCN, Blackmagic RAW, ProRes RAW,
CinemaDNG**). Because WB, exposure (within reason), and color matrix are *metadata*, RAW gives
the colorist the maximum re-balancing latitude — you can effectively re-white-balance the scene
in post. Cost: huge files and heavier processing. Log-encoded ProRes/compressed is the common
middle ground: most of the latitude, manageable data rate.

### ACES — Academy Color Encoding System

ACES is a **standardized, device-independent color-management framework** from the Academy of
Motion Picture Arts and Sciences (SMPTE ST 2065-x). Its purpose: a single, future-proof
interchange and working pipeline so footage from any camera, CGI, and archival sources all live
in one consistent color world and grade predictably.

**The pipeline:**

```
Camera/CG → [IDT] → ACES2065-1 (AP0, linear) → [working: ACEScg / ACEScct] → [grade] → [RRT] → [ODT] → display
```

- **IDT (Input Device Transform / Input Transform):** converts each source's native log+gamut
  into ACES. Picking the right IDT for the camera/log is mandatory.
- **ACES2065-1:** the master interchange/archival space. Uses **AP0** primaries — the largest
  set, *encompassing the entire visible spectrum* (some primaries are imaginary). Linear. Not for
  grading directly.
- **AP1 ("ACES Primaries #1"):** a slightly narrower, more practical primary set used by the
  working spaces. (Confirmed: ACES uses two primary sets, AP0 and AP1.) [1][3]
- **ACEScg:** linear, AP1 — the **CGI/VFX rendering & compositing** working space (linear math
  for light is correct). [3]
- **ACEScct / ACEScc:** **log-like, AP1 — the grading working spaces.** ACEScct adds a slight
  toe (a "milky" lift near black) that makes lift/offset behave like traditional log grading;
  ACEScc is pure log. Colorists generally grade in **ACEScct**. [4]
- **RRT (Reference Rendering Transform):** the fixed, filmic "look" that maps scene-referred
  ACES into a pleasing display-referred image (an S-curve / tone-map analogous to film's
  characteristic curve). [1][2]
- **ODT (Output Device Transform):** the final per-display conversion — Rec.709, P3-D65,
  Rec.2100 PQ, etc. RRT+ODT together = the **Output Transform**. [2][5]

Newer **ACES 2.0** merges/redefines the RRT+ODT into unified, better-behaved **Output Transforms**
and improves highlight/saturation handling. The historical mental model (IDT→working→RRT→ODT)
still holds.

**Why it matters dramatically:** ACES guarantees that the look survives across cameras, VFX
vendors, monitors, and the theatrical/HDR/SDR deliverables — the *intended* emotional color is
what the audience actually sees. Trade-off: it's opinionated; some colorists prefer a manual
"DaVinci YRGB / Resolve Color Managed (DRT)" pipeline for more control over the rendering curve.

---

## 4. LUTs & Print Film Emulation

### LUTs

A **LUT (Look-Up Table)** is a precomputed mapping from input color values to output color
values. Two kinds:

- **1D LUT:** per-channel curve only (gamma/contrast/balance). Cannot change hue relationships.
- **3D LUT (.cube etc.):** maps the full RGB cube — can do complex, cross-channel hue/sat
  changes. This is what "a look in a file" means.

Functional categories:
- **Technical / transform LUTs** — convert color spaces (e.g. Log-C→Rec.709). Lossless intent;
  just a math conversion. (In ACES this job is done by transforms, not LUTs.)
- **Display/viewing LUTs** — applied on set/monitors so a flat log image previews with contrast
  and color, *without baking into the recording*. Essential for exposure and lighting judgment.
- **Creative / "show" LUTs** — bake an artistic look. Useful for consistency and dailies, but a
  LUT is a blunt instrument: **grade first, then LUT, or use the LUT as a starting point and
  grade around it.** Slapping a strong creative LUT on un-graded footage is the #1 amateur tell
  (clipped highlights, crushed/clipped color). [Kodak 2383 LUTs "can come on strong"; pros often
  run them at 50–70% or rebuild as a node graph.] [from PFE LUT vendor guidance]

LMTs (**Look Modification Transforms**) are the ACES-native equivalent of a creative LUT, applied
in the ACES working space before the Output Transform. [from ACES/Resolve LMT discussion]

### Print Film Emulation (PFE) and Kodak 2383

Film's beloved "look" is partly the **print stock**. **Kodak Vision 2383** is a **color print
(positive) film stock** — the stock a release print is struck onto for projection. A **2383 PFE
LUT** emulates the response of a scanned camera negative *printed onto 2383 and projected*. Its
signature: **deep, dense blacks, gently rolled-off (filmic) highlights, characteristic
saturated-yet-controlled color, and pleasing warm skin tones** — the "cinema" feeling digital
sensors lack natively. PFE typically expects a **Cineon/log (negative) input** (often via a
color-space transform to Cineon first), then the 2383 print LUT. [from PFE LUT guidance &
Blackmagic forum on 2383 LMT/CST workflow]

Other common emulations: **Kodak 2393** (slightly different print look), **Fuji 3513** print
stock, and *negative* stock emulations like **Kodak 5219 (500T)** and **5207 (250D)** that add
the camera-negative grain/color personality. Pairing a negative emulation + a print emulation +
grain is how colorists build a convincing "shot on film" look from digital. See
`film-stocks-formats.md` for stock characteristics and grain.

---

## 5. The Digital Intermediate (DI) & the Grade

### The DI

The **Digital Intermediate (DI)** is the post stage where the conformed, finished edit is color
graded as a whole and rendered to the deliverables (DCP, HDR/SDR masters, broadcast). It is where
the film's final color identity is decided, in a calibrated **grading theater** (reference
projector/monitor, controlled-luminance dark surround). The grade is the cinematographer's and
director's last creative pass — defended look-by-look against what the lighting and lenses
captured. Historically "intermediate" meant the photochemical interpositive/internegative; the
*digital* intermediate replaced that chemistry with scanning + digital grade + film-out/DCP.

### Primary grading

**Primary** corrections affect the **whole image** at once. Tools:

- **Lift / Gamma / Gain (LGG)** — the classic three-way correction:
  - **Lift** = shadows/blacks (and the black point). Raising lift "milks"/fades blacks (low
    contrast, vintage); a colored lift tints the shadows (e.g. teal shadows).
  - **Gamma** = midtones (skin lives here). The most perceptually loaded control.
  - **Gain** = highlights/whites (and white point). A colored gain tints highlights (e.g. warm
    sun, cool overcast).
  - Each has a master (luminance) and an RGB color wheel. **Offset** (a 4th control) shifts the
    *entire* signal linearly — the log-grading workhorse for exposure/balance.
- **Contrast & Pivot** — steepen/flatten the tone curve around a chosen pivot luminance.
- **Saturation** and **Color Boost / vibrance**.
- **Curves** — the most precise tool: per-channel **R/G/B curves** sculpt hue relationships
  (e.g. pull blue down in the highlights to warm the sun). **Custom luma curve** = surgical
  contrast. **Hue-vs-Hue, Hue-vs-Sat, Hue-vs-Luma, Sat-vs-Sat** curves are the bridge into
  secondaries.

### Secondary grading

**Secondaries** isolate **part of the image** and grade only that:

- **Qualifiers / keys** — select by **hue/sat/luma** (e.g. isolate skin, sky, foliage). Skin-tone
  keys to protect or warm faces; sky keys to deepen blue or add sunset.
- **Power windows / masks / Power Curves** — geometric shapes (often **tracked** to follow a
  subject) to vignette, relight, or draw the eye. A subtle darkening vignette is near-universal.
- **Relighting / shaping** — windows + gain to fake light falloff, add a "lighting" that wasn't
  there, separate subject from background.
- **Skin smoothing / face refinement**, denoise, **sky replacement** edges, etc.

### A typical grade order

1. **Color management / normalize** (IDT or input transform; balance every shot to neutral).
2. **Primary balance** — exposure (offset), white balance, contrast pivot, shot matching across
   the scene so cuts are seamless.
3. **Creative primary** — the look's overall temperature/contrast/saturation.
4. **Secondaries** — skin protection, sky, eyes, set elements, windows/vignette.
5. **Look layer** — creative LUT/LMT, **print film emulation**, grain, halation, bloom.
6. **Output transform / trim passes** — per deliverable (HDR master → SDR/Rec.709 trim, P3 DCP).

**Shot matching** (continuity of color across a scene) is as important as the look itself — the
audience must never *notice* color jumping at a cut. See `lighting.md` (the grade can only match
what the light gave it).

---

## 6. Named Looks & How Each Is Achieved

### Teal-and-Orange (complementary skin separation)

**What it conveys:** modern, glossy, "blockbuster," high production value; subject pops off the
background. Overused, so it now also reads as *generic Hollywood*.

**How it's achieved:** human **skin sits in the orange/amber** part of the color wheel. **Teal
(cyan-blue) is its complement** (opposite on the wheel) → maximum contrast/separation. The
colorist **warms skin/midtones toward orange** and **pushes shadows/background toward teal**
(colored lift to teal, skin protected via a secondary key, often a cool gain). The complementary
clash makes faces leap forward. Restraint and a skin qualifier are what separate tasteful from
cartoonish.

### Bleach Bypass (silver retention / ENR / skip-bleach)

**What it conveys:** harsh, gritty, desaturated, brutal realism, war/dystopia, memory of
violence — *Saving Private Ryan, Minority Report, Se7en* territory.

**How it's achieved (photochemical origin):** skipping or reducing the **bleach step** in
processing **retains the metallic silver** in the emulsion alongside the color dyes. Result: a
**superimposed silver black-and-white image over the color image** → **much higher contrast,
crushed/heavy blacks, blown highlights, strongly reduced saturation, and increased apparent
grain**. Lab-branded variants: **ENR** (Technicolor), **ACE/CCE**, "skip bleach." [silver
retention process]

**Digital recreation:** **lower saturation substantially**, **raise contrast / crush blacks**,
add a slight cool or neutral cast, lift midtone "muddiness," and **add grain**. A
luma-mix/overlay of a desaturated high-contrast version simulates the retained-silver layer.

### Two-strip & Three-strip Technicolor

**What it conveys:** lush, hyper-saturated, candy-bright fantasy and Golden-Age Hollywood
spectacle (*The Wizard of Oz, Gone with the Wind*) for three-strip; a strange limited
red/cyan-leaning palette for early two-strip.

**How it was achieved:**
- **Two-strip Technicolor (Process 2–3):** captured only **two color records (red-orange and
  green-cyan)** — **no true blue**. Skies and blues go murky; the palette skews warm/teal. Reads
  as "very early color," dreamlike/limited.
- **Three-strip Technicolor (Process 4):** a beam-splitter camera exposed **three separate B&W
  negatives** through red, green, and blue filters; final prints made by **dye-transfer
  (imbibition) printing** of cyan/magenta/yellow matrices. Result: **intensely saturated,
  stable, glowing color** with a distinctive dense, slightly unreal richness.

**Digital recreation:** push saturation hard (especially primaries), boost contrast, add a warm
bias and the characteristic glow/halation; for *two-strip*, deliberately **suppress/contaminate
the blue channel** and skew toward red-orange/teal.

### Day-for-Night (DFN)

**What it conveys:** night, moonlight, with the safety/control of shooting in daylight.

**How it's achieved:** shoot in day, then **underexpose (1.5–2 stops), shift white balance
strongly to blue/cold, crush and tint the shadows blue, desaturate (night is rod-vision /
low-color), and protect or add a "moon" key light.** Classic film did it in-camera with
underexposure + a blue/ND filter (red filter in B&W); digitally it's a grade. Tells to avoid:
**bright/blue skies and visible shadows from a high sun** — keep the sky dark, watch shadow
direction. Moonlight is graded **cool** by convention even though real moonlight is roughly
daylight-balanced — see white balance note in §1.

### Cross-Processing (cross-process / "xpro")

**What it conveys:** edgy, off-kilter, music-video/fashion, retro-analog wrongness.

**How it's achieved (photochemical origin):** developing film in the **wrong chemistry** — e.g.
**C-41 color-negative chemicals on E-6 slide film, or E-6 on C-41**. Produces **wild color
crossover (different casts in shadows vs. highlights), boosted contrast, blown/clipped highlights,
shifted/oversaturated colors** (often yellow-green highlights, cyan-blue shadows).

**Digital recreation:** use **R/G/B curves** to create **color crossover** — e.g. lift blue in
shadows, pull blue / add yellow-green in highlights, S-curve each channel differently — plus
extra contrast and selective saturation. It's fundamentally a **per-channel curve** look.

### Other staple looks (quick reference)

| Look | Conveys | Core technique |
|---|---|---|
| **Faded / lifted blacks ("milky")** | Vintage, melancholy, indie | Raise **lift**, lower black contrast, slight desaturation |
| **High-key, low-contrast pastel** | Wes-Anderson whimsy, comedy, dream | Lift shadows, low contrast, controlled pastel hues, symmetrical neutral skin |
| **Film-noir high contrast B&W** | Menace, moral ambiguity | Deep blacks, hard contrast, no color, hard light (see `lighting.md`) |
| **Warm nostalgia / sepia / "memory"** | Past, flashback, warmth | Warm gamma+gain, slightly desat, lifted blacks, halation |
| **Cool clinical / institutional green** | Hospital, corporate dread, *The Matrix* | Green tint (Duv+), cool WB, desaturated skin |
| **Sun-baked / golden** | Heat, desert, Westerns | Warm WB, orange gain, raised contrast, slight yellow-green |
| **Cyberpunk neon** | Night city, tech-noir | Magenta/cyan duo-tone via secondaries, deep blacks, bloom on neon practicals |
| **HDR specular** | Realism, immersion, scale | PQ grade preserving emissive/spec highlights without crushing mids |

---

## Cross-references

- **`lighting.md`** — color temperature *at the source* (gels, practicals, mixed-temperature
  motivation, contrast ratios). The grade refines; lighting decides what's recoverable.
- **`lenses-optics.md`** — halation/bloom, flares, coating color, diffusion/filtration that the
  grade complements (a "filmic" look is light + glass + grade together).
- **`film-stocks-formats.md`** — stock characteristics, grain, HDR/SDR & DCP delivery specs,
  print-stock personalities behind PFE.
- **`composition.md` / `camera-movement.md`** — the vignette/window work in secondaries serves
  the same eye-leading job as framing.
- **`video-prompting`** — consumes the AI-prompt tokens below.

---

## AI-prompt tokens

Mapping each concept to phrasing that steers **Seedance, Kling, Veo, Sora**. Pair the **named
term** with a **plain-language clause** — generative models respond far better to *described
results* ("warm amber firelight, deep shadows") than to technical jargon alone ("2383 LUT, lift
-0.02"). Flags note where models ignore or distort the concept.

### Reliable — models respond well

| Concept | Token + plain-language clause |
|---|---|
| Warm color temperature | "warm golden lighting, amber tungsten glow, candlelit" — **very reliable** |
| Cool color temperature | "cool blue tones, cold steely light, moonlit blue cast" — **very reliable** |
| Golden hour | "golden hour, low warm sun, long shadows, soft amber light" — **excellent, strong prior** |
| Teal-and-orange | "teal and orange color grade, warm skin against cool blue shadows, blockbuster cinematic color" — **reliable** |
| Bleach bypass | "bleach bypass look, desaturated high-contrast, gritty muted colors, crushed blacks" — **reliable as a vibe** |
| Day-for-night | "moonlit night, cool blue, deep shadows, low-light" — better than literal "day for night"; **describe night directly** |
| Film look / print emulation | "shot on 35mm film, Kodak film color, filmic halation, subtle film grain, warm cinematic color" — **reliable**; brand names work as *style cues* |
| Faded / vintage | "faded film look, lifted blacks, muted vintage colors, slight sepia" — **reliable** |
| Neon / cyberpunk | "neon-lit night, magenta and cyan glow, deep blacks, cyberpunk color" — **reliable** |
| Technicolor | "vibrant Technicolor, lush saturated colors, Golden-Age Hollywood color" — **good** (skews very saturated) |
| Clinical/institutional | "cold fluorescent light, sickly green tint, desaturated, clinical" — **reliable** |
| High-key pastel | "soft pastel palette, low contrast, bright airy light, gentle whimsical color" — **reliable** |
| HDR / contrast | "high dynamic range, bright speculars, deep rich shadows, high contrast" — **reliable** |
| Monochrome | "black and white, high contrast film noir, deep shadows" — **reliable** |

### Use with care — partial / inconsistent

| Concept | Token + note |
|---|---|
| Cross-process | "cross-processed film, surreal color shift, cyan shadows yellow-green highlights" — models get *some* color shift but **rarely the true shadow/highlight crossover**; specify both ends explicitly |
| Green/magenta tint | "green tint" / "magenta cast" — works, but models often confuse tint with overall saturation; say "subtle green tint in the shadows" |
| Specific Kelvin values | "3200K" / "5600K" — **mostly ignored as numbers**; translate to "warm tungsten" / "neutral daylight" |
| Mixed color temperature | "warm interior light with cool blue daylight through the window" — **works only if you name both sources and where they are**; abstract "mixed temperature" is ignored |
| Two-strip Technicolor | "early two-strip Technicolor, red and teal palette, no blue, antique color" — inconsistent; lean on "antique limited color, red-orange and cyan" |

### Largely ignored or distorted — don't rely on

| Concept | Note |
|---|---|
| LUT / PFE filenames ("Kodak 2383", "FilmConvert") | Used only as loose *style words*; the model does **not** apply the actual transform. Describe the *result* instead. |
| Color space / gamut ("Rec.709", "ACEScct", "P3", "log") | **Ignored** — these are pipeline concepts with no visual prior the model can act on. Omit. |
| Lift/Gamma/Gain, curves, "offset -0.02" | **Ignored** — grading-tool vocabulary. Translate to perceptual description ("lifted milky blacks," "warm highlights"). |
| ACES / RRT / ODT / IDT | **Ignored.** No effect. |
| Precise tint/Duv, white-point names (D65) | **Ignored.** Use "neutral white balance" or a described cast. |
| "color graded" alone | Too vague; almost no effect. Always specify the *direction* (warm/cool/teal-orange/etc.). |

**Practical rule for prompting:** state **(1) temperature direction, (2) contrast/black level,
(3) saturation level, (4) any tint, (5) a named look as a style anchor, (6) film vs. digital**.
Example: *"cinematic teal-and-orange grade, warm amber skin tones against cool blue shadows, rich
deep blacks, moderate saturation, shot on 35mm film with subtle grain and halation."*

---

### Sources

1. Academy Color Encoding System — Wikipedia (AP0/AP1 primaries, five color spaces):
   https://en.wikipedia.org/wiki/Academy_Color_Encoding_System
2. Chris Brejon, "Chapter 1.5: Academy Color Encoding System (ACES)" (IDT/ACEScg/RRT/ODT roles):
   https://chrisbrejon.com/cg-cinematography/chapter-1-5-academy-color-encoding-system-aces/
3. ARRI, "About ACES / Image Science" (AP0 vs AP1, ACEScg linear working space):
   https://www.arri.com/en/learn-help/learn-help-camera-system/image-science/about-aces
4. Frame.io, "Why Every Editor, Colorist, and VFX Artist Needs to Understand ACES" (ACEScc/cct/cg,
   RRT/ODT, CTL): https://blog.frame.io/2019/09/09/guide-to-aces/  •  https://workflow.frame.io/guide/aces
5. Juan Melara, "Print Film Emulation in 2021" (Kodak 2383 PFE, 5207/5219 negative emulations,
   PowerGrade rebuilds): https://juanmelara.com.au/blog/print-film-emulation-luts-for-download
6. Blackmagic Forum, "LMT 2383 Kodak Print Emulation" (LMT vs LUT, Cineon→2383 node-tree workflow):
   https://forum.blackmagicdesign.com/viewtopic.php?f=38&t=202986
7. Preset Curator, "Kodak 2383 LUT — A Guide" (PFE LUTs run strong; 50–70% opacity guidance):
   https://presetcurator.com/kodak-2383-lut/

*Photochemical-process facts (bleach bypass / silver retention & ENR, two/three-strip Technicolor
dye-transfer, cross-processing C-41↔E-6, day-for-night) are long-established cinematography
craft knowledge; consult the American Cinematographer Manual and Kodak/Technicolor technical
literature for primary documentation.*
