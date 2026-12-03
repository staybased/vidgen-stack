# Film Stocks & Formats

> Module of the **Cinematography** knowledge base. This is the authority on the physical medium — gauge, emulsion, and the grain/halation/weave artifacts that read as "cinema" to a human eye. It exists to justify and operationalize a **35mm-default** look for a cinematic AI-video prompt tool.

## Why this domain matters

Before any choice about lens, light, or movement, an image is recorded on *something*. For 120 years that something was photochemical film, and the entire visual grammar audiences read as "a movie" — as opposed to "a video," "a phone clip," or "a render" — was shaped by the physics of light hitting a silver-halide emulsion on a strip of acetate dragged through a gate. Even fully-digital productions and AI generators inherit this expectation: the "film look" is not nostalgia, it is the **trained baseline of cinematic literacy.**

This module covers two linked things:

1. **Gauge / format** — the physical width of the film (8mm → IMAX 65mm). Gauge sets resolution, grain prominence, depth-of-field feel, and aspect ratio, and each gauge carries strong dramatic connotations.
2. **Stock / emulsion** — the specific film recipe (e.g. Kodak Vision3 500T). Stock sets sensitivity (ISO), color balance (daylight vs tungsten), latitude (dynamic range), grain fineness, and color science.

Plus the **artifacts** — grain, halation, gate weave, dust, flicker — that distinguish photochemical capture from a clean digital sensor, and that are the single highest-leverage tokens for steering an AI model toward "film."

---

## Part 1 — Film gauges and what they convey

Gauge is measured by the film's physical width. **Larger gauge = larger negative area = finer apparent grain, more resolution, shallower depth-of-field feel, and a "bigger," more expensive image.** The dramatic meaning of a gauge comes largely from *who historically could afford it* and *what it was used for.*

| Gauge | Frame size (approx) | Native aspect | Grain / "size" | Dramatic connotation |
|---|---|---|---|---|
| **Regular / Super 8** | 5.46 × 4.01 mm (S8) | ~1.33–1.58 | Very heavy grain, soft | Home movies, memory, nostalgia, flashback, "found footage," 60s–70s amateur |
| **16mm (standard)** | 10.26 × 7.49 mm | 1.37 | Pronounced grain | Documentary, news, student/indie, gritty realism |
| **Super 16** | 12.52 × 7.41 mm | 1.69 (≈1.66/1.78) | Visible but refined grain | Indie features, prestige TV, "filmic but raw" |
| **35mm** | ~22 × 16 mm (Academy aperture) | 1.37 / 1.85 / 2.39 | Fine, "invisible" until pushed | **The cinematic default** — the baseline of "a movie" |
| **65mm (5-perf)** | 48.56 × 22.10 mm (projection) | 2.2:1 | Extremely fine | Epic scale, prestige, spectacle, awe |
| **IMAX 65mm (15-perf)** | huge horizontal frame | 1.43:1 | Near-grainless clarity | Maximum immersion, overwhelming scale |

### Super 8 / 8mm — memory and the amateur eye

Super 8's frame is just 5.46 × 4.01 mm, so the same physical grain occupies a huge fraction of the image — the result is **heavy, dancing grain, soft focus, gate flutter, and saturated, slightly-off color.** Because Super 8 cartridges defined late-1960s–1970s home moviemaking, the format is culturally welded to **memory, childhood, domesticity, and the past.** Filmmakers reach for it deliberately "to create alternative looks for flashback sequences and altered states of consciousness" ([Wikipedia: Super 8 film](https://en.wikipedia.org/wiki/Super_8_film)). Its modern resurgence began with MTV music videos in 1981. Dramatic use: flashbacks, dream/trauma fragments, faux-vintage home footage, nostalgic montages.

### 16mm & Super 16 — realism and the indie/documentary spine

Standard 16mm (1.37 frame) was the workhorse of "non-theatrical (e.g., industrial, educational, television) film-making, or for low-budget motion pictures" ([Wikipedia: 16mm film](https://en.wikipedia.org/wiki/16_mm_film)). Its visible grain and handheld practicality read as **immediacy, truth, low-budget grit** — the look of *Clerks*, *Leaving Las Vegas*, and early *Buffy*.

**Super 16** (developed by Rune Ericson, 1969) opens the frame into the sound-track area, yielding a 1.69 aspect ratio (≈1.66/1.78 widescreen) and more negative — finer grain than standard 16 while keeping the texture. With modern stocks and a **digital intermediate (DI)** scan, Super 16 can be enlarged convincingly toward 35mm; *The Hurt Locker* (Best Picture 2009), *Moonrise Kingdom*, and *First Man*'s ground sequences used it. Dramatic meaning: **filmic but raw, intimate, textured, human-scale** — prestige drama that wants tooth without slickness.

### 35mm — the cinematic default (see Part 4)

The standard. Fine grain, the full range of "movie" aspect ratios, and the format every audience has been trained on. Detailed below.

### 65mm / 70mm — epic and awe

65mm capture gives "a negative area nearly 3.5 times as large as the standard 35 mm motion picture format" ([Wikipedia: 65mm film](https://en.wikipedia.org/wiki/65_mm_film)), so it is **almost grain-free with extraordinary tonal smoothness and microdetail.** Note the convention: shot on **65mm**, projected on **70mm** (the extra 5mm historically carried magnetic sound tracks). Standard 5-perf 65mm runs ~2.2:1; **Ultra Panavision 70** uses a 1.25× anamorphic squeeze for a 2.76:1 frame (one of the widest ever — *The Hateful Eight*). Dramatic meaning: **spectacle, grandeur, landscape, history, prestige.** The format is "reserved for epics and spectacle films."

### IMAX (15-perf 70mm) — overwhelming immersion

The largest film frame in common use: 70mm film run horizontally with 15 perforations per frame, a roughly 1.43:1 nearly-square aspect, and effectively grainless resolution. Christopher Nolan combined 5-perf and 15-perf 65mm on *Dunkirk*, *Tenet*, and *Oppenheimer*. Dramatic meaning: **scale that engulfs the viewer** — the tall 1.43 frame fills peripheral vision in a way no other format does.

> **Cross-reference:** Aspect-ratio *meaning* (Academy 1.37 vs flat 1.85 vs scope 2.39 vs IMAX 1.43) is developed in the **aspect-ratio & framing** module; this module covers only how gauge *determines* the native ratio.

---

## Part 2 — Color negative stocks (the emulsion)

Where gauge sets the "size" of the image, **stock sets its color science, sensitivity, latitude, and grain fineness.** The naming convention encodes the two most important facts:

- **Number = ISO/EI** (film speed / sensitivity). Higher = more sensitive = grainier.
- **Letter = color balance.** **D = Daylight** (~5500K, for sun/HMI). **T = Tungsten** (~3200K, for incandescent/studio light).

So **500T** = ISO 500, tungsten-balanced. **50D** = ISO 50, daylight-balanced.

A second key trait is **latitude** — how many stops of over/under-exposure the stock tolerates while retaining recoverable detail. Color negative film is famously latitude-rich (especially in **highlights**, where digital tends to clip hard), which is a core part of the "film look": gentle, rolled-off highlights and graceful shadow falloff rather than abrupt clipping.

### Kodak Vision3 — the modern cinema standard

Vision3 is Kodak's current color-negative cinema line and the default film stock of 2010s–2020s photochemical production. Its headline technologies:

- **Dye Layering Technology (DLT)** → "noticeably reduced grain in shadows" and higher signal-to-noise, letting you "push the boundaries of underexposure and still get outstanding results in the extremes of exposure" ([Kodak: 250D 5207](https://www.kodak.com/en/motion/product/camera-films/250d-5207-7207/)).
- **Extended highlight latitude** → "greater flexibility to pull even more detail out of highlights" ([Kodak: 500T 5219](https://www.kodak.com/en/motion/product/camera-films/500t-5219-7219/)). This is the property that most defines the "filmic" highlight roll-off.

Catalog numbers: the **5xxx** prefix = 35mm; **7xxx** = 16mm (same emulsion, different gauge). So "5219" and "7219" are 35mm and 16mm 500T respectively.

| Stock | Code (35/16) | ISO | Balance | Grain | Best for / conveys |
|---|---|---|---|---|---|
| **Vision3 50D** | 5203 / 7203 | 50 | Daylight 5500K | **Finest grain Kodak makes** ("world's finest film grain") | High-contrast daylight exteriors, pristine clean image, rich saturated color; "unrivaled highlight latitude" ([Kodak: 50D](https://www.kodak.com/en/motion/product/camera-films/50d-5203-7203/)) |
| **Vision3 250D** | 5207 / 7207 | 250 | Daylight 5500K | Fine, slightly more tooth than 50D | Versatile daylight workhorse; tolerates ~2 stops overexposure without blown highlights; "amazing skin tones," deep blacks ([Tahusa review](https://tahusa.co/analog-film-review/kodak-vision-3-5207-250d/)) |
| **Vision3 200T** | 5213 / 7213 | 200 | Tungsten 3200K | Fine | Mixed/interior light, controlled grain in low light |
| **Vision3 500T** | 5219 / 7219 | 500 | Tungsten 3200K | Most prominent of the line, but very clean for its speed | **The go-to for low light, night, interiors** — the most-used cinema stock; that visible-but-refined grain in shadows is a signature "film at night" texture |

**Reading the trade-off:** 50D is the cleanest, most pristine, most saturated — but needs lots of light. 500T is grainier but shoots in near-darkness; its grain in the shadows is itself a desirable dramatic texture (the gritty-night look of, e.g., neo-noir). Choosing a stock is choosing *how much texture* the night carries. Faster film is grainier because larger silver-halide crystals catch light more easily: "Large crystals will therefore give more sensitive film, for the price of being visibly grainier. Fine grain better preserves details but requires more light" ([Wikipedia: Film grain](https://en.wikipedia.org/wiki/Film_grain)).

### Fujifilm Eterna (discontinued, but referenced for look)

Fuji exited motion-picture film in 2013, but **Eterna** stocks (e.g. Eterna 250D, 500T, **Eterna Vivid 160/500**) remain a named look people emulate. Eterna's reputation versus Kodak: **cooler, more muted, slightly greener/cyan-leaning color, gentle contrast, soft skin rendering** — a more restrained, naturalistic palette where Kodak skews warm and saturated. "Fuji look" is shorthand for cool, understated, slightly desaturated.

### Kodak Portra & Ektachrome (stills stocks, but culturally load-bearing)

These are **photographic (stills) stocks**, not cine stocks, but they are the dominant reference points for the "film photo" aesthetic and are worth knowing because users will name them:

- **Portra (160 / 400 / 800)** — color *negative*. Famous for **soft, flattering, slightly warm skin tones, low contrast, pastel highlights, wide latitude.** "Portra look" = creamy editorial/wedding/portrait warmth, forgiving and gentle. Tends warm and a touch desaturated-elegant.
- **Ektachrome (E100)** — color *reversal / slide (positive)*. The opposite character: **punchy saturation, cool-clean blues, high contrast, fine grain, narrow latitude** (slide film clips fast — you expose for highlights). "Ektachrome look" = vivid, crisp, slightly cold, National-Geographic-vintage, 60s–70s editorial.

> **Negative vs reversal in one line:** *Negative* = wide latitude, gentle roll-off, forgiving (cinema's default). *Reversal/slide* = vivid, contrasty, narrow latitude, unforgiving — used for projection and that saturated vintage-slide look.

---

## Part 3 — The artifacts: what makes film read as film

A clean digital sensor records light and stops. Film *and its mechanical transport* add a layer of physical artifacts. These artifacts — not resolution — are what the eye uses to tell "film" from "digital," and they are the highest-value AI-prompt tokens.

### Grain

Grain is the **random, three-dimensional clumping of developed silver-halide crystals** ([Wikipedia: Film grain](https://en.wikipedia.org/wiki/Film_grain)). Two properties make it read as organic and "filmic":

1. **It is random and varies in size**, unlike the uniform, gridded pixels of a sensor. This irregularity is why grain feels alive and digital noise feels mechanical.
2. **It moves frame-to-frame** — every frame has a fresh random grain pattern, adding "subtle flicker to the more sterile looking digital medium." This temporal dance is the single most film-defining motion cue.

Grain is *finer in larger gauges and slower stocks*, *coarser in small gauges and fast stocks*. It is a texture dial: more grain = grittier, rawer, more handmade; less grain = cleaner, more premium, more clinical.

### Halation — the red glow

When a bright light source (a bulb, the sun, a window, a specular highlight) overexposes the film, the strongest rays punch through the emulsion, hit the back of the film, and **reflect back into the red-sensitive layer**, creating a soft halo. The **anti-halation backing** absorbs most of this, but "the strongest rays are not completely absorbed, and bounce back into the red layer and create halation" ([Wikipedia: Halation](https://en.wikipedia.org/wiki/Halation)). The result is the signature **warm red/orange bloom that wraps around bright highlights** — neon signs, headlights, a candle flame, sun through a window.

Crucially: **"halation is one of the properties unique to analog film stock and isn't found in digital footage unless modified in post-production"** — digital sensors lack the reflective base layers. Halation is therefore one of the cleanest, most reliable "this is film" signals. Dramatic use: warmth, romance, dreaminess, the glow of practical lights, neon-noir.

### Gate weave

The film strip is mechanically pulled through the camera (and projector) gate one frame at a time. Tiny inconsistencies in registration mean the frame **drifts microscopically side-to-side and up-and-down** — a subtle, organic floating instability called **gate weave** (or "film weave"). It is barely conscious but profoundly "filmic"; perfectly locked-off digital footage feels eerily static by comparison. Worse weave reads as older/cheaper gear (16mm, vintage projection); minimal weave reads as a pristine 35mm camera.

### Dust, scratches, hair, and dirt

Physical film accumulates **dust specks (white or black flecks), emulsion scratches (vertical lines), hair in the gate, and dirt.** A clean modern production minimizes these; a deliberately distressed look adds them to signal **archival footage, old film, projector wear, found footage, or period authenticity.** Use sparingly — heavy dirt reads as "fake-vintage filter."

### Flicker and exposure pulsing

Older/hand-cranked or worn film exhibits **flicker** — slight frame-to-frame brightness variation from inconsistent shutter timing or development. Strong flicker = silent-era / very old / amateur; subtle flicker is part of the living quality of all film.

### Highlight roll-off & color crosstalk

Beyond discrete artifacts, film's *tonal behavior* is a tell: highlights **roll off gently into a soft shoulder** rather than clipping to hard white, shadows retain a colored "toe," and adjacent color layers bleed slightly into each other (color crosstalk), giving film its cohesive, "married" palette. Digital, untreated, clips highlights abruptly and keeps colors more independent and clinical.

---

## Part 4 — Why 35mm is the default cinematic baseline

A prompt tool needs a *default*, and the correct default is **35mm color negative (Kodak Vision3 family), ~2.39:1 or 1.85:1, fine grain, gentle halation, subtle gate weave.** The justification:

1. **It is the trained baseline of cinematic literacy.** 35mm was "accepted as the international standard gauge in 1909" and remained the dominant capture and projection format for over a century — "the only motion picture format that could be played in almost any cinema in the world, until digital projection largely superseded it" ([Wikipedia: 35mm movie film](https://en.wikipedia.org/wiki/35_mm_movie_film)). Essentially every film an audience absorbed before ~2010 was 35mm. The eye is *calibrated* to it.

2. **It is the "neutral" point on every texture dial.** Grain is present but refined (not the heavy tooth of 16/Super 8, not the clinical zero of IMAX). It is the reference against which "grainier" (16mm) and "cleaner" (65mm) are even defined.

3. **It owns the cinematic aspect ratios.** 35mm natively supports Academy 1.37, flat **1.85:1**, anamorphic **2.39:1** (formerly 2.35 until the 1970 SMPTE revision), and **Super 35** (full negative cropped to ~2.40 in post). "Scope" and "flat" — the two looks that say "theatrical movie" — both live here.

4. **Its latitude defines "filmic" tone.** The gentle highlight shoulder and forgiving shadows of 35mm negative are the tonal signature people mean by "cinematic," distinct from the hard clipping of consumer digital.

5. **It is achievable and recognizable.** Unlike 65mm/IMAX (rare, expensive, ratio-locked to 1.43), 35mm is the look most reference images, training data, and audience expectations cluster around — so it is what AI models render most convincingly when asked for "film."

**Default recommendation:** unless the brief calls for grit (→ 16mm), nostalgia/memory (→ Super 8), or epic scale (→ 65mm/IMAX), specify **35mm**.

---

## Part 5 — Digital-vs-film tells (the cheat sheet)

What distinguishes an untreated digital image from film, organized so the prompt tool can *add the film tells* or *avoid the digital tells*:

| Tell | Film | Untreated digital |
|---|---|---|
| **Grain / noise** | Random, 3D, organic, dances frame-to-frame | Uniform gridded noise, often static or "fixed-pattern," cleaner |
| **Highlights** | Soft shoulder, gentle roll-off, halation bloom | Hard clip to flat white, no bloom |
| **Around bright lights** | Warm red/orange halation halo | Clean edge, or cyan/magenta fringing |
| **Color** | Cohesive, "married," layer crosstalk, characterful | Clinical, independent channels, can look "video" |
| **Motion stability** | Subtle gate weave, alive | Perfectly locked, eerily static |
| **Texture over time** | Flicker, fresh grain each frame | Clean, sterile, sometimes "too smooth" |
| **Shadows** | Colored toe, graceful falloff, grain | Can crush to noisy/muddy black or stay too clean |
| **Overall** | Organic, imperfect, "alive" | Sharp, clean, "videoish" / "rendered" |

The "digital video" or "soap-opera" feeling also pulls in **high frame rate (60fps+)**, **deep focus / small sensor everything-sharp**, and **over-sharpening** — covered in the **frame rate & shutter** and **lenses & depth-of-field** modules. For a film look, you generally want **24fps, a 180° shutter, shallower focus, and the artifacts above.**

---

## Cross-references

- **Aspect ratio & framing** — how 1.37 / 1.85 / 2.39 / 1.43 ratios carry meaning (this module sets which gauge produces which ratio).
- **Lenses & depth of field** — anamorphic (the 2.39 squeeze, oval bokeh, horizontal flares) vs spherical; sensor/gauge size and DoF feel.
- **Lighting & color temperature** — why D vs T balance matters; matching stock to light source (daylight/HMI vs tungsten).
- **Color grading & LUTs** — emulating Vision3 / Portra / Eterna looks in the grade; digital film emulation.
- **Frame rate & shutter** — 24fps + 180° shutter as part of the film look; motion blur and the soap-opera effect.
- **`video-prompting` skill** — the formula fields that consume these tokens; this module supplies the "film stock / format / texture" vocabulary.

---

## AI-prompt tokens

Maps each concept to **exact phrasing that steers Seedance / Kling / Veo / Sora**, with a plain-language clause and reliability notes. General rule: image/video models respond strongly to **named stocks, gauges, and the word "grain,"** moderately to **artifact names**, and weakly/unreliably to **technical specs** (ISO numbers, perf counts, exact latitude). Lead with the *named* term and back it with a *plain-language* description of the visible effect — models render the description even when they don't "know" the name.

### Strong, reliable tokens

| Concept | Prompt token + plain-language clause |
|---|---|
| **35mm default** | `shot on 35mm film` — "fine film grain, soft highlight roll-off, cinematic color" |
| **16mm grit** | `shot on 16mm film` — "visible film grain, gritty documentary texture, slightly soft" |
| **Super 8 nostalgia** | `Super 8 film` — "heavy grain, soft focus, faded warm colors, vintage home-movie look, light flicker" |
| **65mm/IMAX epic** | `shot on 70mm film` / `IMAX film` — "ultra-clean, almost grainless, extreme detail, epic large-format clarity" |
| **Film grain (the master token)** | `film grain` / `35mm grain` / `heavy film grain` — "organic moving grain texture across the image" |
| **Halation** | `halation` — "soft warm red-orange glow blooming around bright lights and highlights" |
| **Kodak look (warm)** | `Kodak Vision3` / `Kodak film` — "warm saturated cinematic color, rich skin tones" |
| **Portra look (skin/warm soft)** | `shot on Kodak Portra 400` — "soft warm skin tones, low contrast, pastel highlights, creamy film look" |
| **Ektachrome look (vivid/cool)** | `Ektachrome slide film` — "punchy saturation, crisp contrast, cool clean blues, vintage slide look" |
| **Cinematic catch-all** | `cinematic film still`, `analog film`, `shot on film` — broad but effective nudge away from "video/CGI" |

### Moderately reliable (pair name + description)

| Concept | Prompt token + plain-language clause | Note |
|---|---|---|
| **500T / night film** | `Kodak 500T tungsten film, low light` — "grainy cinematic night look, deep blacks, warm practical lights" | Models honor "grainy night / deep blacks / warm tungsten" more than the exact stock code |
| **50D / clean daylight** | `Kodak 50D, bright daylight` — "pristine clean image, fine grain, rich saturated daylight color" | Render the *clean + saturated daylight* description; "50D" alone is weak |
| **Fuji Eterna (cool)** | `Fujifilm Eterna look` — "cool muted naturalistic color, gentle contrast, soft greens" | Lead with "cool muted naturalistic color"; the name alone is unreliable |
| **Gate weave** | `subtle film gate weave` — "image floats and drifts slightly like film through a projector" | Better described than named; some models add it as instability |
| **Vintage/distressed** | `old film footage` — "dust specks, fine scratches, slight flicker, faded color, archival look" | Strong, but easy to overdo into a cheesy "old filter" |
| **Anamorphic (often paired)** | `anamorphic 35mm, 2.39:1` — "widescreen, horizontal lens flares, oval bokeh" | Flares/bokeh land; see lenses module |

### Weak / ignored / distorted — do NOT rely on these

- **ISO/EI numbers, exposure latitude in stops, perforation counts, Kelvin values, frame dimensions** — models do not parse these as photographic spec; they're noise. Translate to a *visible* description instead ("low light, grainy, deep blacks" not "ISO 500, 13 stops latitude").
- **Catalog codes (5219, 7203, 5207)** — almost universally ignored. Use the human name ("500T," "Kodak Vision3") plus a look description.
- **"Daylight-balanced" / "tungsten-balanced"** as literal phrases — better expressed as the *resulting color* ("warm tungsten interior" / "cool daylight exterior").
- **Aspect ratio numbers** — partially honored (some models respect `2.39:1` / `16:9`), but framing intent is more reliably set with words ("widescreen cinematic frame," "tall IMAX frame") and the tool's actual output dimensions. Confirm in the aspect-ratio module.
- **Over-stacking artifacts** — "heavy grain + halation + scratches + flicker + light leaks" at once tends to produce a degraded, gimmicky "filter" rather than a believable film image. Pick 1–2 dominant tells (for 35mm: grain + halation) and keep the rest subtle.

> **Default token recipe for "cinematic" (35mm baseline):** `cinematic 35mm film still, fine film grain, soft halation around highlights, Kodak Vision3 color, shallow depth of field, 2.39:1 widescreen` — then layer the scene-specific stock (50D daylight / 500T night) and gauge override (16mm / Super 8 / 70mm) only when the brief calls for departure from baseline.
