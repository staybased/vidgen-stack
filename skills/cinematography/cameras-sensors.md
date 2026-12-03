# Cameras & Sensors

The body and its sensor are the *substrate* of the image — they set the baseline grammar of light, depth, and texture before a single lens, light, or grade is applied. Two crews can shoot the same blocking, the same lens, the same lighting plan and produce films that *feel* categorically different because one shot Super-16 and one shot 65mm, or because one captured ARRIRAW at native ISO and one baked 8-bit ProRes pushed two stops in low light.

This module is about what the *capture medium* conveys dramatically: the **sensor format** governs field of view and depth-of-field character (intimacy vs. spectacle); **dynamic range / latitude** governs how the image holds onto highlight and shadow detail (clinical vs. forgiving vs. blown); **native/dual ISO** governs how the image behaves at the dark end (clean night vs. noise-as-texture); **shutter type** governs motion integrity (skew/wobble vs. locked); and the **recording format** (RAW vs. log vs. baked) governs how malleable the picture is afterward. Finally, specific **camera bodies** carry cultural and tonal connotations — "Alexa skin," "RED edge," "the look of film" — that an audience reads subconsciously.

> Cross-references: lenses and focal length live in **`lenses-optics`**; aperture's effect on depth of field and bokeh in **`lenses-optics`** and **`exposure-and-lighting`**; LUTs, log-to-display, and grade in **`color-and-grade`**; frame rate, shutter angle, and motion cadence in **`frame-rate-and-motion`**; aspect ratio and framing in **`composition-and-framing`**. For how to phrase any of this to a generative model, jump to **[AI-prompt tokens](#ai-prompt-tokens)**.

---

## 1. Sensor formats — the size of the window

Sensor size is the single most consequential look decision a body makes. It is *not* about resolution (a 4K Super-16-area sensor and a 4K full-frame sensor have wildly different looks). Size determines, for a given framing, **how wide a lens you must use**, and therefore the **perspective, depth-of-field character, and "presence" of the subject in space.**

### The formats

| Format | Approx. active area (mm) | Crop vs. FF (diagonal) | Era / typical use |
|---|---|---|---|
| **Super-16 / 16mm** | ~12.5 × 7.4 | ~2.6–3.0× | Indie, documentary, grain-forward stylization |
| **Micro Four Thirds (MFT)** | 17.3 × 13.0 | ~2.0× | Compact/run-and-gun, BMPCC 4K, gimbal work |
| **APS-C / "Super-35 stills"** | ~23.6 × 15.6 | ~1.5× | Hybrid mirrorless, lower-cost cine |
| **Super-35 (cine)** | ~24.9 × 18.7 (4-perf) / 27.99 × 19.22 (Alexa 35 open gate) | ~1.4–1.5× | The classic cinema standard; most movies ever shot |
| **Full-frame / VistaVision** | 36 × 24 | 1.0× (reference) | Modern premium digital (Venice, V-Raptor 8K VV) |
| **Large format (LF)** | ~36–44 mm wide (e.g. Alexa LF 36.7 × 25.5) | ~0.9× | Contemporary "big" digital cinema |
| **65mm / Alexa 65** | ~54.12 × 25.59 (A3X) | ~0.6× | Epic spectacle, IMAX-tier digital |
| **65mm film (5-perf) / IMAX 15-perf** | 52.5 × 23.0 / ~70.4 × 52.6 | — | Reserved for the largest-canvas filmmaking |

> Sources: Alexa 35 open-gate Super-35 sensor is **27.99 × 19.22 mm**, 4608 × 3164 ([ARRI](https://www.arri.com/en/camera-systems/cameras/alexa-35)). Alexa 65 uses the **A3X** sensor — three ALEV III sensors stitched — native **6.5K (6560 × 3102)** ([CineD](https://www.cined.com/arri-alexa-65-6k-giant-65mm-sensor/), [No Film School](https://nofilmschool.com/2014/09/arri-reveals-6k-65mm-cinema-camera-alexa-65)). Sony VENICE 2 8.6K sensor is **full-frame 36 × 24 mm, 8640 × 5760** ([CBM Cine](https://www.cbm-cine.com/blog/sony-venice-2-camera-choose-between-8k-and-6k-sensors)).

### What format CONVEYS dramatically

The mechanism: to keep a subject the same size in frame on a bigger sensor, you must either **move closer** or **use a longer focal length**. Both change the *relationship* between subject and background.

- **Super-16 / 16mm — intimacy, immediacy, grit, memory.** Small window, deep-ish DOF at a given equivalent framing, and (on film) pronounced grain. Reads as personal, raw, "filmed not produced." Used to signal documentary truth, the past, the handmade. *The grain is the message.*
- **Super-35 — the neutral cinematic default.** The format the audience's eye is trained on. Balanced depth, classic focal-length-to-look mapping (a 50mm "feels like" a 50mm cine shot). Doesn't editorialize; it just reads as "a movie." Choosing S35 is choosing not to make the format itself the statement.
- **Full-frame / large format — presence, scale, and shallow separation.** A wider lens covers the same framing, so you get a slightly wider angle of view *with* the shallow depth and gentle background fall-off of a longer lens. The result is the modern "subject floats off the background" look — luxurious, immersive, intimate-yet-grand. Conveys importance, interiority, contemporary high-end sheen.
- **65mm / IMAX — awe, monumentality, the sublime.** Enormous window, extraordinary detail, three-dimensional "looking through a portal" depth. Reserved for landscapes, spectacle, and faces meant to be overwhelming on a giant screen. The format itself signals *event cinema*.
- **MFT — utility and reach.** The 2× crop turns lenses into longer-equivalent optics (good for distance/wildlife/gimbal) but yields deeper DOF and less separation. Reads as nimble, run-and-gun, less "cinematic-creamy" unless deliberately worked around.

**Common confusion to avoid:** "full-frame is shallower depth of field" is a *consequence of the framing workflow*, not magic. At the *same aperture and same actual focal length*, DOF is similar; the FF look comes from using wider lenses (or getting closer) to match framing. See **`lenses-optics`** for the optics. The reliable creative takeaway: **bigger sensor → easier shallow-DOF, gentler background, wider field for a given subject size.**

---

## 2. Dynamic range & exposure latitude

**Dynamic range (DR)** = the span from the brightest highlight to the darkest shadow the sensor can record with usable detail, measured in **stops** (each stop = 2× the light). **Latitude** = the *practical* room you have to over- or under-expose and still recover a clean image. They are related but not identical: a marketing "stops" number is the theoretical engineering DR; latitude is what survives in a real grade.

| Body | Claimed/measured DR | Notes |
|---|---|---|
| ARRI Alexa 35 | **17 stops** (to 330 fps); 11 stops in Sensor Overdrive | ([ARRI](https://www.arri.com/en/camera-systems/cameras/alexa-35)) Independent lab tests put *usable* DR lower (~14–15 stops at SNR thresholds) — see note below |
| Sony VENICE 2 (8.6K) | **16 stops** (Sony) | 6 stops above middle grey, 10 below ([Newsshooter](https://www.newsshooter.com/2021/11/16/sony-venice-2-with-8-6k-internal-raw-recording/)) |
| RED V-Raptor 8K VV | **"17 stops"** (RED) | Lab-measured usable DR is lower ([ProVideo Coalition](https://www.provideocoalition.com/red-v-raptor-8k-review/)) |
| Alexa 65 (A3X) | **14+ stops** | Based on ALEV III photosite tech ([No Film School](https://nofilmschool.com/2014/09/arri-reveals-6k-65mm-cinema-camera-alexa-65)) |
| Kodak Vision3 color neg (film) | ~13–14 stops practical | Famous *highlight* latitude / graceful roll-off |

> **Marketing stops vs. measured stops:** Manufacturers quote DR at a generous noise floor. Independent labs (e.g. CineD's IMATEST workflow) report *usable* DR at defined signal-to-noise ratios, which is typically a few stops lower than the headline number. For the Alexa 35, one analysis found ~14–15 usable stops at ISO 800 (≈9 above 18% grey, ≈5 below) ([REDUSER analysis citing Alfonso Parra](https://reduser.net/threads/red-v-raptor-x-8k-vv-dynamic-range-analysis-plus.3828818/)). Treat headline numbers as *relative ranking*, not absolute truth.

### What DR/latitude CONVEYS dramatically

- **High DR + shadow-weighted latitude → forgiving, naturalistic, "filmic."** Skin holds highlight detail instead of clipping to white; a bright window behind a face doesn't blow out; deep shadows keep texture. This is the "expensive, organic, ARRI" feel — the image never feels brittle. Dramatically it supports *high-contrast lighting that still feels gentle on the eye* (a candle-lit face against a black room).
- **Where the stops sit matters more than the count.** "6 above / 10 below middle grey" (Venice) is a *shadow-protecting* distribution — good for night work, practicals, moody interiors. A highlight-protecting distribution favors bright exteriors and skin in sun. Knowing the split tells you what the camera is *built to flatter.*
- **Low DR (consumer sensors, old digital, baked codecs) → brittle, "video," unforgiving.** Highlights clip hard to electronic white, shadows crush to noisy mud. Conveys cheapness, immediacy, or — used intentionally — harsh realism, surveillance, the documentary-of-now.
- **Film's highlight latitude** is its signature: negative film *rolls off* highlights smoothly into a shoulder rather than clipping, which is a large part of why film "feels kind" to faces and skies. (Film's shadows, conversely, get grainy fast — the inverse of most digital.)

> Practical link: latitude is what lets a DP *expose to the right* (ETTR) for cleaner shadows, then pull back in the grade. See **`exposure-and-lighting`** and **`color-and-grade`**.

---

## 3. ISO, native ISO, and dual-native ISO

**ISO / EI (Exposure Index)** = the camera's rated sensitivity. **Native (base) ISO** = the sensitivity at which the sensor delivers its *full, intended dynamic range and cleanest signal* — it's the sensor's "home" gain, not just any arbitrary number. Pushing far above base trades DR and adds noise; pulling below can clip highlights.

**Dual-native ISO** = two distinct analog gain circuits on the sensor, each with its own clean base. The camera switches signal paths so you get a *second, higher* clean base for low light — not a digital push, but genuinely lower-noise high-ISO capture.

| Body | Native / base ISO | Type |
|---|---|---|
| ARRI Alexa 35 | **EI 800** base; rated EI **160–6400** | Single native (ARRI uses a clean signal-processing pipeline rather than marketing a dual base) |
| Sony VENICE 2 (8.6K) | **500 / 2500** dual base | Dual-native |
| Sony VENICE 2 (6K) | **800 / 3200** dual base | Dual-native |
| Sony VENICE 1 | **500 / 2500** dual base | Dual-native |
| RED V-Raptor 8K VV | **ISO 800** base | Single native (RED preserves raw sensor data; EI shifts code values, doesn't change analog gain) |
| Blackmagic Pocket 6K/Ursa | **400 / 3200** (typical) | Dual-native |
| Panasonic VariCam / S1H | **800 / 5000** (VariCam) | Dual-native (the originator of the marketed concept) |

> Sources: Venice 2 dual bases ([CBM Cine](https://www.cbm-cine.com/blog/sony-venice-2-camera-choose-between-8k-and-6k-sensors), [B&H](https://www.bhphotovideo.com/explora/video/hands-on-review/understanding-the-sony-venice-2)); RED EI behavior ([CineD](https://www.cined.com/red-v-raptor-x-8k-vv-lab-test-dynamic-range-and-exposure-latitude/)); Alexa 35 EI range ([ARRI](https://www.arri.com/en/camera-systems/cameras/alexa-35)).

### What ISO choices CONVEY dramatically

- **Shooting at native ISO → the camera's "true" image.** Cleanest, full DR, the look the manufacturer designed. This is the safe, premium baseline.
- **Using the high base (dual-native) → clean night without lighting the world.** A 2500/3200 second base lets you shoot candle-lit, neon-lit, or moonlit scenes that stay *clean and rich* rather than noisy. Dramatically this enables **naturalistic low-key** — darkness that feels intentional and luxurious (the Venice "night look"), not a degraded compromise.
- **Pushing well above base → noise as texture.** Grain/noise reads as grit, danger, documentary truth, the unstable, the cheap, or the nostalgic. A deliberately noisy high-ISO image conveys *we were really there, in the dark, with no time to light.*
- **Low base + bright light → clinical clarity.** Forces big lighting or strong ND; yields the cleanest possible image. Reads as controlled, designed, glossy.

---

## 4. Shutter type — rolling vs. global

This is *not* shutter speed/angle (that's motion blur — see **`frame-rate-and-motion`**). This is *how the sensor reads out pixels.*

- **Rolling shutter:** the sensor reads top-to-bottom sequentially. Fast horizontal motion, whip pans, and bright flashes can produce **skew** (vertical lines lean), **wobble/jello**, **partial flash banding**, and **propeller-blade distortion**. Most cinema and mirrorless sensors are rolling shutter; modern cine bodies have *fast* readout that minimizes it.
- **Global shutter:** every pixel is exposed and read **simultaneously**. No skew, no jello, clean flash capture. Historically traded some DR/ISO performance for this; modern global-shutter cine sensors (e.g. Sony BURANO/some cine bodies, RED Komodo-class designs) have closed much of that gap.

### What shutter type CONVEYS

- **Global shutter → integrity under chaos.** Strobes, fast action, fast camera moves, LED walls with scan lines, and high-speed subjects render *clean and solid*. The image feels locked, reliable, "no artifacts." Essential for VFX plates, motion-control, and LED-volume work.
- **Rolling shutter artifacts → instability, energy, found-footage edge.** Pronounced skew/jello can read as raw, handheld, urgent, or amateur. Usually unwanted in premium work, but the wobble is a *signifier* — it says "real camera, real chaos."

---

## 5. Bit depth & color sampling

**Bit depth** = how many discrete tonal steps per channel the file stores. **Chroma subsampling** = how much color resolution is retained relative to luma.

| Bit depth | Levels/channel | Typical use | Conveys |
|---|---|---|---|
| **8-bit** | 256 | Consumer, old codecs, 4:2:0 H.264 | Bands easily, fragile in grade — "video" |
| **10-bit** | 1,024 | ProRes 422, broadcast, most prosumer | Solid for delivery, modest grading room |
| **12-bit** | 4,096 | ProRes 4444, many RAW | Smooth gradients, strong grading latitude |
| **16-bit (scene-linear)** | 65,536 | VENICE X-OCN, high-end RAW | Maximum tonal smoothness; holds full DR ([Sony pro](https://pro.sony/ue_US/products/digital-cinema-cameras/venice2)) |

Chroma: **4:4:4** (full color) > **4:2:2** (half horizontal color, fine for most) > **4:2:0** (quarter color — keying and saturated-edge artifacts).

**What it conveys:** Higher bit depth = **smooth skies, gradients, and skin without banding**, plus heavy-grade survivability. Low bit depth shows its seams the moment you push contrast or color — the classic "banded sunset / blotchy skin" tell of cheap capture. Bit depth doesn't change the "look" on its own; it changes **how far the look can be pushed in post** before breaking.

---

## 6. RAW vs. log vs. baked

This is the most consequential *post-production* decision the camera makes — it sets how much of the look is *locked at capture* vs. *decided later*.

### The three tiers

- **RAW (e.g. ARRIRAW, REDCODE RAW / R3D, Sony X-OCN, Blackmagic RAW):** Stores the *unprocessed (or lightly compressed) sensor data* — debayering, white balance, and ISO are *metadata* applied in post, not baked in. Maximum latitude, maximum file size, maximum flexibility. White balance and (for RED) even ISO/EI are non-destructive — "capturing at 2800K and warming to 5600K in post is identical to having set 5600K on set" ([CineD on RED](https://www.cined.com/red-v-raptor-x-8k-vv-lab-test-dynamic-range-and-exposure-latitude/)).
- **Log (e.g. ARRI LogC4, Sony S-Log3, RED Log3G10, Canon C-Log, Panasonic V-Log):** A *baked* but *flat, low-contrast* gamma curve that packs the sensor's full DR into a standard codec (usually 10/12-bit ProRes). You commit to a debayer and a sensitivity, but retain broad grading room. The on-set monitor needs a LUT to look "normal." The workhorse of modern production — most of what looks "cinematic" is log-captured then graded.
- **Baked / display-referred (Rec.709 ProRes/H.264/H.265):** The look is *committed at capture* — contrast and color are applied, little grading room. Fast, small, ready to cut. The look you see is the look you get.

> ProRes (Apple) and the various log curves are *codec/transfer-function* choices, not RAW. ProRes 422/4444 are widely used as the *recording codec for log footage*; ProRes is also used baked Rec.709.

### What each tier CONVEYS (about the production, and to the eye)

- **RAW → "we are protecting the image at all costs."** Signals a VFX-heavy, color-critical, or high-budget pipeline. The *eye* doesn't see "RAW," but it sees the *results*: deep recoverable shadows, unclipped highlights, surgical color. Dramatically it enables the most refined, intentional final grade.
- **Log → the modern cinematic default.** Flat on set, sculpted in the grade. The "real movie" workflow without the data weight of RAW.
- **Baked Rec.709 → immediacy, news, live, or low-stakes.** Reads as *now*, *true*, *unmanipulated* — or as *cheap/rushed*. Run-and-gun, broadcast, and a deliberate "raw reality" aesthetic all live here.

> The grade itself — LUTs, film emulation, split-tone — is **`color-and-grade`**. This section is only about *how much latitude the capture format hands to that grade.*

---

## 7. Notable bodies and the look each implies

The audience can't name the camera, but the *associations are real* and crews choose bodies for exactly these connotations.

### ARRI ALEXA family (Alexa 35, Alexa Mini LF, Alexa 65)
- **The look:** Gold-standard "filmic" digital — gentle highlight roll-off, the famous **"Alexa skin"** (flattering, natural skin tone), forgiving latitude, organic texture (Alexa 35 adds **ARRI Textures** — in-camera grain/character presets). Color science is **REVEAL** with **LogC4** ([ARRI](https://www.arri.com/en/camera-systems/cameras/alexa-35)).
- **Conveys:** Prestige, naturalism, "this is a real film." The default for premium narrative and a huge share of theatrical features. The Alexa 65 specifically conveys *epic scale* (Dune, The Revenant, 1917-tier spectacle).

### Sony VENICE / VENICE 2
- **The look:** Full-frame, **dual-native ISO** for exceptional **clean low-light** (the "Venice night look"), 16-bit X-OCN, smooth color (S-Gamut3 / S-Log3). Slightly more neutral/clinical than ARRI out of the box, extremely malleable.
- **Conveys:** Modern premium with a *low-light superpower* — neon, candlelight, naturalistic dark interiors that stay rich and clean. Favored for moody, nocturnal, large-format contemporary work.

### RED (V-Raptor 8K VV, Komodo, Monstro/Helium legacy)
- **The look:** Razor **resolution and detail**, a slightly crisper/edgier rendering, REDCODE RAW flexibility, strong color. Historically the "sharp, high-res, sometimes clinical" counterpoint to ARRI's softness.
- **Conveys:** Sharpness, modernity, technical muscle, big-resolution VFX and stills-from-motion workflows. Komodo specifically reads as compact/action/gimbal-friendly cinema.

### Blackmagic (Pocket 6K, URSA Cine)
- **The look:** Surprisingly cinematic for the price, Blackmagic RAW, dual-native ISO, slightly less highlight grace than ARRI.
- **Conveys:** Indie/accessible cinema, the "democratized film look," scrappy ambition.

### Film cameras (ARRIFLEX, Panavision Millennium XL2/DXL crossover, Aaton, Bolex)
- **The look:** *Actual photochemical film* — organic **grain**, highlight **shoulder roll-off**, halation (glow around highlights), and a color rendition no digital perfectly replicates. Stock choice is part of the look: **Kodak Vision3 500T (5219)** for low light with controlled grain; **50D (5203)** for fine-grain daylight clarity; **CineStill 800T** for halation-heavy tungsten night.
- **Conveys:** Authenticity, nostalgia, warmth, "the real thing." Directors shoot film to signal craft, period, and a tactile organic quality. **16mm** = grit/intimacy; **35mm** = classic cinema; **65mm/IMAX** = grandeur.

### Format-look summary

| Body / format | One-word read | Reaches for |
|---|---|---|
| Alexa 35 (S35) | Filmic | Prestige narrative, flattering skin |
| Alexa 65 | Epic | Spectacle, faces on a giant screen |
| VENICE 2 (FF) | Nocturnal-premium | Clean low light, moody large format |
| RED V-Raptor (FF/VV) | Sharp-modern | Detail, resolution, VFX |
| Blackmagic | Accessible-cinematic | Indie film look on a budget |
| 35mm film | Classic | Authentic, timeless |
| 16mm film | Gritty-intimate | Documentary, memory, raw |
| 65mm/IMAX film | Sublime | Awe, monumentality |
| MFT (BMPCC) | Nimble | Run-and-gun, gimbal, reach |

---

## 8. Putting it together — a quick decision spine

1. **How big should the world feel?** → pick **format** (intimate=S16/S35, immersive/luxe=FF/LF, awe=65mm).
2. **How forgiving and "kind" must the image be?** → prioritize **dynamic range / latitude** (ARRI-class for skin and highlights).
3. **Will you shoot in the dark?** → prioritize **dual-native ISO / a clean high base** (Venice-class).
4. **Fast action, strobes, or LED walls?** → consider **global shutter** or a fast-readout sensor.
5. **How much do you want to decide in post?** → **RAW** (max), **log** (default), **baked** (committed).
6. **Then** layer the *connotation* of a specific body that matches the story's tone.

---

## AI-prompt tokens

How to steer Seedance / Kling / Veo / Sora with this module. These models do **not** simulate a physical sensor — they map *phrases* to *learned visual statistics* from training footage. So prompt the **visible consequence** plus the **named shorthand** the training data associates with it. Pair a named token with a plain-language clause for reliability.

### Tokens that work well (named term → plain-language clause)

| Token / phrase | Plain-language clause that reinforces it | What it steers |
|---|---|---|
| **"shot on ARRI Alexa"** / "Alexa look" | "natural skin tones, soft highlight roll-off, filmic latitude" | Pulls toward warm, organic, flattering, cinematic rendering — one of the most *reliable* look anchors |
| **"shot on 35mm film"** / "35mm film grain" | "fine organic grain, gentle highlight bloom, slight halation" | Adds grain/texture and a photochemical feel; very effective |
| **"shot on 16mm" / "Super 16 grain"** | "heavy grain, gritty handheld documentary texture" | Stronger grain, rawer, vintage/indie feel |
| **"large format" / "full-frame cinematic"** | "shallow depth of field, subject separated from a soft background" | Pushes shallow DOF + subject pop; reinforce with "blurred background / bokeh" |
| **"65mm / IMAX"** | "epic wide vista, immense scale, extreme clarity and depth" | Grand scale, sweeping landscapes, "event" framing |
| **"shallow depth of field"** / "f/1.4 bokeh" | "creamy out-of-focus background, sharp eyes" | The most direct DOF lever — models respond to the *effect* word more than to the format |
| **"deep focus"** | "everything from foreground to background sharp" | Opposite of above; useful for tableau/landscape |
| **"low-key lighting, clean shadows"** | "rich dark scene, minimal noise, candlelit/neon" | The way to evoke the dual-native "clean night" look — name the *result*, not the ISO |
| **"high dynamic range, detailed highlights and shadows"** | "bright window not blown out, detail in dark corners" | Nudges toward balanced exposure; weaker than look tokens but helps |
| **"anamorphic"** | "widescreen, horizontal flares, oval bokeh" | A lens token but bundled into "look" — strong, reliable (see `lenses-optics`) |
| **"cinematic color grade" / "teal and orange"** | "film-emulation color, contrasty filmic tone" | Color, not sensor — but commonly paired (see `color-and-grade`) |
| **"global shutter / no rolling shutter"** | "fast motion stays clean, no skew" | Weak/unreliable as a sensor token; better to just prompt clean motion and avoid extreme whip pans |

### Tokens models tend to **ignore, fake, or distort** — flag these

- **Exact stop counts, ISO numbers, bit depth, codec names** ("17 stops," "ISO 2500," "12-bit," "ARRIRAW," "X-OCN," "LogC4"): models do not model these and largely *ignore* them. Worse, **"log" or "flat log profile" can produce a literally washed-out, low-contrast image** instead of a gradeable-but-normal one — avoid unless you actually want flat. Prompt the *graded result* you want instead.
- **"RAW"**: ambiguous — often pulls toward *flat/desaturated* or even "raw/unpolished," not "high latitude." Don't use it to mean "high quality."
- **Specific body model numbers** ("V-Raptor 8K VV," "Venice 2," "Komodo"): hit-or-miss. Brand-family anchors ("ARRI Alexa," "RED," "shot on film") are far more reliable than precise model strings.
- **"Rolling shutter" as a positive**: usually does nothing or, if anything, won't reproduce real skew physics. Don't rely on it for an effect.
- **"Dual-native ISO," "native ISO 800"**: ignored. Use **"clean low-light, minimal noise"** for the intent.
- **"Crop factor / sensor size in mm"**: ignored. Use the *look words* (shallow DOF, wide vista, intimate) instead.
- **Resolution claims ("8K")**: may increase apparent detail/sharpness but won't change format *look*; don't expect "8K" to deliver large-format depth character.

**Rule of thumb for these models:** prompt the **visible outcome** (grain, shallow background, clean shadows, wide epic scale, flattering skin) and attach the **strongest cultural anchor** ("shot on 35mm film," "ARRI Alexa look," "anamorphic," "large-format cinematic"). Reserve engineering terminology for human-facing notes, not the generation prompt.

> See **`lenses-optics`** for focal-length/aperture/anamorphic tokens, **`color-and-grade`** for grade/LUT/film-emulation tokens, and **`frame-rate-and-motion`** for shutter-angle/slow-motion tokens — those modules carry the prompt vocabulary that pairs with this one.
