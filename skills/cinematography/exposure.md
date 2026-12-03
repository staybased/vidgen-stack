# Exposure & ND

The control layer that decides *how much light* reaches the sensor, *how* that light is metered and protected, and what the resulting tonal weight *says*. Exposure is not "make it bright enough" — it is a dramatic instrument. A face buried in shadow, a window blown to pure white, a sky held one stop under: these are authorial choices about mood, attention, realism, and genre. This module covers the exposure triangle and the creative trade each leg makes, exposure index vs. ISO, exposing for log/RAW (ETTR and highlight protection), ND filtration (why and which, plus IR pollution), on-set exposure tools (false color, zebras, waveform, histogram), and high-key vs. low-key intent.

Sibling modules:
- **lighting** — the *quality, direction, and ratio* of light (this module assumes the light exists and decides how much of it to admit).
- **lenses** — aperture is shared territory; depth-of-field and bokeh live there, the *light cost* of aperture lives here.
- **color** — log/RAW capture and white balance feed the grade; IR pollution is a color-contamination problem solved at the exposure stage.
- **camera-movement / framing** — shutter angle interacts with motion; ND exists partly to *preserve* the 180° shutter that motion depends on.

---

## 1. The Exposure Triangle

Three controls set the brightness of a frame. Each also carries a **second, creative variable** that is the real reason a cinematographer touches it. The craft is in trading deliberately.

| Control | Sets brightness via | The creative variable it *also* controls | The trade you are making |
|---|---|---|---|
| **Aperture (iris / f-stop / T-stop)** | Size of the lens opening | **Depth of field** + bokeh character | Open up (e.g. T1.4) for shallow focus & subject isolation, but you lose light control and DOF margin; stop down (T8) for deep focus & sharpness, but you need far more light |
| **Shutter (angle / speed)** | Duration of exposure per frame | **Motion blur** (the *texture* of movement) | Wider angle (180°+) = more light + natural blur; narrower (45–90°) = less light + crisp, staccato, "Saving Private Ryan" motion |
| **ISO / EI** | Amplification of the sensor signal | **Noise / grain** + effective dynamic-range distribution | Higher ISO = work in less light, but more noise and shifted highlight/shadow latitude; lower = cleaner, but demands more light |

These are not symmetric. In motion-picture work, **shutter is usually frozen at 180°** (see §4) and **frame rate is dictated by playback/slow-mo intent**, so the photographer's *live* exposure levers on set are really **aperture, ISO/EI, and ND**. That is why ND filtration (§5) is part of the triangle in practice: it is the fourth knob that lets you keep aperture and shutter where the *look* wants them.

### 1.1 Aperture — f-stop vs. T-stop

- **f-stop** is a geometric ratio (focal length ÷ entrance-pupil diameter). It ignores light lost to the glass.
- **T-stop** ("Transmission stop") is the *measured* light actually passing through the lens, accounting for absorption/reflection across the elements. A fast f1.4 lens might be a T1.5 or T1.6.
- **Cine lenses are marked in T-stops** precisely so two different lenses set to "T2.8" expose identically — critical for matching shots and intercutting. Still lenses are marked in f-stops.
- **One stop = a doubling or halving of light.** The full-stop series: 1, 1.4, 2, 2.8, 4, 5.6, 8, 11, 16, 22. (Each number ≈ previous × √2.)
- **Dramatic read:** a wide-open frame (T1.3–T2) feels intimate, subjective, dreamlike, isolating — the world dissolves around the subject. A deep-stopped frame (T8–T11) feels objective, observational, "everything matters" — used in epic landscapes (Deakins) and ensemble/staging-in-depth (Welles, *Citizen Kane*).

### 1.2 Shutter — angle and the duration of an instant

- Cinema expresses exposure time as a **shutter angle** (a rotary-shutter legacy). **180°** at 24 fps = a 1/48 s exposure. The relationship: `exposure time = (1/fps) × (angle/360)`.
- The **180° shutter rule** (§4) produces the motion blur audiences read as "filmic."
- **Dramatic read:** narrow angles (90°, 45°, even 11°) strip blur → jittery, hyper-real, anxious, violent (Spielberg's *Saving Private Ryan*, *Gladiator*). Wide angles (270°–360°) smear motion → dreamy, drugged, hallucinatory.

### 1.3 ISO/EI — sensitivity and its cost

Covered in depth in §2–3. Short version: it amplifies signal; the trade is noise and a shift in where your latitude sits.

---

## 2. ISO vs. Exposure Index (EI), and Base / Dual-Base ISO

This distinction is widely muddled and worth getting exactly right, because it changes how you protect an image.

### 2.1 Base ISO (native sensitivity)
A digital sensor has a **base (native) ISO** — the sensitivity at which it is engineered to deliver its **full rated dynamic range** with the cleanest signal and the manufacturer-intended split of latitude above and below middle grey. Rating the camera at base ISO is the "free lunch" exposure.

### 2.2 Exposure Index (EI)
**EI is a rating you assign** that tells the meter/monitoring how to *place* middle grey, while the sensor's underlying analog sensitivity (and often the captured RAW data) does not actually change. Pulling EI **up** from base tells the system "treat this as more sensitive" → the image is metered brighter for a given light level, which **protects shadows but sacrifices highlight headroom** (you are effectively underexposing the sensor and lifting in the pipeline). Pulling EI **down** does the reverse: **more highlight protection, less shadow latitude**, cleaner.

- **Mental model:** base ISO sets *how much* total dynamic range you have; EI **slides that fixed range up or down** relative to middle grey. Precisely: **higher EI = the system exposes darker for the same light = more highlight headroom protected, but noisier shadows; lower EI = exposes brighter = shadows protected and cleaner, but less highlight headroom.** Many DPs deliberately *rate down* (e.g. shoot an 800-base camera at EI 640 or 500) to "expose to the right" and bury noise.

### 2.3 Dual base ISO (dual native ISO)
Modern cine sensors expose **two separate base sensitivities**, each with its own optimized analog gain circuitry, so *both* deliver near-full dynamic range and low noise — not one clean base and a noisy push.

| Camera | Dual base ISO | Notes |
|---|---|---|
| **ARRI ALEXA 35** | **800** native EI; rated **17 stops** of dynamic range (ARRI's "Reveal" sensor); recommended EI range 160–6400 | Single highly-optimized base with very wide latitude rather than a marketed "dual" number |
| **ARRI ALEXA Mini LF / LF / 65** | **800** native EI | The classic ARRI base; ~14.5+ stops |
| **Sony VENICE / VENICE 2** | **800 / 3200** (dual base) | 3200 base is genuinely clean — enables low-light night work without a noise penalty |
| **Sony FX6 / FX9 / FX3** | **800 / 12800** (S-Cinetone/S-Log3) | High base is the night mode |
| **RED V-Raptor / Komodo** | dual native ISO (e.g. 800 / 3200-class depending on model) | |
| **Blackmagic URSA / Pocket 6K/12K** | dual native (e.g. **400 / 3200** on several Pocket models) | |
| **Canon C300 III / C70** | dual gain output (DGO) — a related but distinct tech that *combines* two reads per pixel | Not the same as EI switching; it fuses a high- and low-gain read for extended DR |

**Practical implication:** shooting *at or just below* a base ISO is how you get the manufacturer's promised dynamic range. Pushing far between the two bases (e.g. EI 1600 on an 800/3200 camera) lands you in the noisy "no man's land" *between* native points.

Sources: ARRI ALEXA 35 specs (arri.com); Sony CineAlta VENICE documentation; manufacturer DR claims as published by ARRI/Sony/RED.

---

## 3. Exposing for Log and RAW — ETTR and Highlight Protection

Log and RAW change the *goal* of exposure. You are no longer baking a finished image; you are **capturing the most recoverable data for the grade**.

### 3.1 Why log exists
A **log (logarithmic) curve** (ARRI **LogC / LogC4**, Sony **S-Log3**, RED **Log3G10 / REDLog**, Canon **C-Log2/3**, Panasonic **V-Log**, Blackmagic **Film/Gen5**) redistributes the sensor's linear data so that the limited code values of the file are spent where the eye and the grade need them. It **flattens contrast and desaturates** the monitored image to pack 12–17 stops into a recordable, gradeable container. Log footage is *meant* to look flat and milky — that is correct, not broken.

- A **LUT** (look-up table) is applied to monitoring (and later to the grade) to translate log → a viewable, contrasty image. Shoot log, monitor through a show LUT, grade from the log original.

### 3.2 Linear-light, the histogram, and "stops are not equal"
A digital sensor is **linear**: each photographic stop *doubles* the photons, so the brightest stop holds **half** of all the captured tonal information, the next stop a quarter, and so on. This is the engine behind ETTR.

### 3.3 ETTR — Expose To The Right
**Expose To The Right** = push exposure as high as you safely can (the histogram data shifted toward the right/bright side) **without clipping the highlights you care about**, then bring it back down in the grade.

- **Why it works:** because the top stops hold the most data and the bottom stops hold the least, a brighter capture records *more total information and far less noise* in the shadows. Lifting a too-dark image amplifies shadow noise; pulling down a properly-bright-but-unclipped image yields clean midtones and shadows.
- **The danger:** clipped (blown) highlights are **unrecoverable** — once a channel hits maximum code value, that information is gone forever. Crushed shadows retain *some* recoverable data (especially in RAW); blown highlights retain *none*.
- **The discipline:** ETTR is "as bright as possible **up to** the clip point," not "bright." You watch the brightest important element (a face, a practical, a cloud) and ride it just under clipping.
- **RAW caveat — ETTR per channel:** in RAW, watch the *individual color channels*. Skies and tungsten can clip the blue or red channel while luma still looks safe. False color and RGB parade (§6) catch this.

### 3.4 Highlight protection vs. shadow protection — the core decision
Every exposure choice is really a question of **which end you can afford to lose**:

- **Protect highlights** (rate higher EI / expose darker / pull down) when the scene has irreplaceable bright detail — windows, skies, neon, skin in sun. Skies are the classic "never blow it unless you mean to."
- **Protect shadows** (rate lower EI / ETTR / expose brighter) when the scene is shadow-dominant and you fear noise in the darks — a dim interior, a night exterior, dark skin tones you want clean.

**Skin priority:** the most common professional placement is to **expose for the key side of the face** and let the rest fall where the look dictates. Caucasian skin in key light commonly sits around **1 stop over middle grey**; the meter reads middle grey at 18%. Use false color (§6) to place skin precisely and consistently shot-to-shot.

Sources: ARRI LogC/EI white papers; Sony S-Log3 exposure guides; general RAW/linear-light exposure theory.

---

## 4. The 180-Degree Shutter Rule (and why it constrains exposure)

- **The rule:** set the shutter angle to **180°**, which at any frame rate yields an exposure time of **1 / (2 × fps)**. At 24 fps → 1/48 s; at 60 fps → 1/120 s.
- **Why:** this produces the **amount of motion blur audiences have been trained for a century to read as natural cinematic motion.** Too little blur (narrow angle) = strobey, video-ish, anxious. Too much (wide angle) = smeary, dreamy.
- **The exposure consequence:** because the shutter is *locked* for the look, you **cannot use shutter to control exposure** the way a stills photographer can. In bright daylight at, say, EI 800 / T2.8 / 1/48 s, you are *massively* overexposed — many stops over clipping. You cannot stop down to T16 without destroying your shallow DOF look (and inviting diffraction). **The only remaining tool is to physically remove light before it reaches the sensor: ND filtration.** This is the central reason ND exists in cinematography.

---

## 5. ND (Neutral Density) Filters

A **neutral density** filter is a grey filter that **reduces the intensity of all visible wavelengths equally** (ideally), darkening the image **without shifting color**. It is, in effect, sunglasses for the lens.

### 5.1 Why ND — the two creative reasons
1. **Shallow depth of field in daylight.** To shoot wide open (T1.4–T2.8) for subject isolation in sun, you must dump 4–7 stops of light. ND lets you keep the iris open and the bokeh creamy. *This is the #1 reason.*
2. **Preserving the 180° shutter** (§4). ND keeps shutter at 180° and frame rate where you want it while still landing correct exposure — protecting natural motion blur instead of resorting to a narrow, strobey shutter.
3. **(Secondary) Slowing water/clouds, controlling practicals, balancing iris to a chosen T-stop for lens matching.**

### 5.2 ND density ↔ stops (the table every AC memorizes)
ND is labeled by **optical density** (each **0.3 ≈ 1 stop**) or sometimes by a **fraction/ND number** (ND8 = 1/8 transmission = 3 stops).

| ND density | Stops reduced | Transmission | Fraction label |
|---|---|---|---|
| ND 0.3 | 1 | 50% | ND2 |
| ND 0.6 | 2 | 25% | ND4 |
| ND 0.9 | 3 | 12.5% | ND8 |
| ND 1.2 | 4 | 6.25% | ND16 |
| ND 1.5 | 5 | 3.125% | ND32 |
| ND 1.8 | 6 | 1.5625% | ND64 |
| ND 2.1 | 7 | 0.78% | ND128 |
| ND 2.4 | 8 | 0.39% | ND256 |

Many cine cameras have **internal motorized/wheel ND** (ARRI's internal NDs, Sony VENICE's 8-stage glass ND turret); otherwise NDs are square glass (4×5.65" / 6.6×6.6") in a **mattebox** or screw-on round filters.

### 5.3 Variable ND
Two stacked polarizers giving continuously adjustable density. Convenient (run-and-gun, documentary) but risks: an **X-pattern / cross artifact** at the extreme dense end on wide lenses, uneven density, and color shift. Pro cine work prefers discrete-value true NDs.

### 5.4 Grad ND (graduated ND)
ND that transitions to clear across the frame — **hard, soft, or attenuator grad** — used to **hold a bright sky down** to within the sensor's range while leaving the foreground unaffected, instead of choosing between a blown sky and a black landscape. Placed and tilted in the mattebox to the horizon.

### 5.5 IR pollution (infrared contamination) — the critical ND gotcha
**The problem:** plain ND filters block *visible* light but are **transparent to near-infrared (IR)** light. Digital sensors are sensitive into the near-IR. When you stack heavy ND, you cut the visible light the sensor should see while letting IR pass **unattenuated** — the IR-to-visible ratio skews, and the IR registers as a **color cast**.

**The symptoms:**
- **Blacks and dark synthetic fabrics turn red / magenta / brown** (black suits, black drapes go warm/muddy).
- **Greens and dark tones shift** (greens → brown).
- **Synthetic fabrics and rayon are far worse than cotton** — and most wardrobe is synthetic, so this bites constantly on darkly-dressed talent.
- It is **localized to specific materials/areas**, not a uniform tint, so it is **very hard to fix in the grade.**

**When it appears:** it becomes visible roughly **from ~4 stops of ND (ND 1.2) upward under sunlight or tungsten** (anything radiating heat/IR), and worsens sharply by 6–8 stops. RED sensors are historically notable for IR sensitivity; many sensors show it.

**The fix:**
- **IRND filters** — ND with a built-in IR-absorbing dye that attenuates from ~680–700 nm onward, cutting visible *and* IR proportionally. Use IRND (not plain ND) for any heavy daytime ND.
- **Hot mirror** — a filter that *reflects* IR back; can be combined with ND.
- Many internal camera NDs and premium glass (e.g. quality IRND sets) are engineered to suppress this.

Sources: wolfcrow.com IR filtration tests (IR pollution becomes noticeable from ~4 stops / ND 1.2, synthetics worst, IRND/hot-mirror as the fix); Gaddis Visuals "What is IR Pollution"; Filmmakers Academy RED Dragon IR filtration.

---

## 6. On-Set Exposure Tools (metering & monitoring)

You do not eyeball a monitor's brightness (it lies — ambient light, monitor gain, viewing conditions). You read **objective signal tools**.

### 6.1 False color
Maps every luminance value to a **color overlay** so you can read exact exposure at a glance. The mapping is camera/monitor-specific but the universal idea:

- **Purple/blue = underexposed / clipped black.**
- **Green ≈ middle grey (18%)** — a key tool: put a face's lit side where you want it relative to green.
- **Pink ≈ correct skin tone** for typical Caucasian skin (just above grey).
- **Yellow = approaching overexposure; red = clipped white** (blown, unrecoverable).

**The single most powerful exposure tool on set** for consistency: you can place skin in the same false-color band shot after shot.

### 6.2 Zebras
Diagonal stripes overlaid on areas **above a set IRE threshold**. Two common thresholds:
- **~70 IRE zebra** → lands on correctly-exposed skin (a metering aid).
- **~100 IRE zebra** → warns of clipping. Run-and-gun shooters set 100% zebras and simply "keep zebras off the highlights you care about."
- Cruder than false color (only flags one or two thresholds) but fast and built into most cameras.

### 6.3 Waveform monitor
A graph of **luminance (IRE / %, 0 = black, 100 = white) across the horizontal position of the frame.** The gold-standard objective exposure tool:
- Read **where highlights sit** (are they slamming into 100/clipping?) and **where shadows sit** (crushing to 0?).
- See the **overall contrast spread** of the scene at once.
- **RGB Parade** = three waveforms (R, G, B) side by side — essential for catching a **single channel clipping** (sky blowing blue, tungsten blowing red) that luma alone hides; the per-channel ETTR check (§3.3).

### 6.4 Histogram
A distribution of tonal values, dark (left) → bright (right). Quick "am I clipping either end" gauge; less spatially informative than a waveform (it tells you *how much* of each tone, not *where*). The ETTR mantra "expose to the right" literally refers to pushing this distribution rightward without piling up against the right wall.

### 6.5 Light meters (incident & spot)
- **Incident meter** — held at the subject, dome toward the lens, reads light *falling on* the subject; gives a clean exposure independent of subject reflectance. The traditional DP's primary tool for setting key.
- **Spot (reflective) meter** — reads light *reflected from* a small area; used to read a specific highlight or shadow and **map the scene's contrast range** (Zone-System-style) to the sensor's latitude.

---

## 7. High-Key vs. Low-Key — Exposure as Mood

Exposure intent isn't just "correct"; the *overall tonal weight* is a genre and emotion signal. (Lighting ratio is a sibling-module concern, but the **exposure placement** of the whole scene is decided here.)

| | **High-key** | **Low-key** |
|---|---|---|
| Tonal weight | Bright, low contrast, few/soft shadows; values cluster high | Dark, high contrast, deep shadows; values cluster low with isolated highlights |
| Ratio | Low key-to-fill ratio (≈1:1–2:1) | High ratio (≈8:1 and beyond) |
| Feeling | Optimistic, safe, clean, comedic, commercial, clinical, romantic | Tense, mysterious, dangerous, dramatic, melancholic |
| Genres | Sitcoms, musicals, comedy, beauty/product, corporate | Film noir, horror, thriller, prestige drama, neo-noir |
| Exposure approach | Expose generously, lift shadows, protect from going *too* bright (no blown skin); ETTR-friendly | Expose for the highlight/key, let shadows fall to near-black on purpose; protect highlights, accept (intend) crushed blacks |
| References | *Singin' in the Rain*, *La La Land* (day), Apple ads | *The Godfather* (Willis), *Blade Runner 2049*, *Se7en* |

- **Chiaroscuro** — the painterly low-key technique of strong light/dark contrast for sculptural drama (Caravaggio → Gordon Willis).
- **Notan / flat high-key** — even, shadowless brightness for cleanliness or unease (the over-lit interrogation room).
- A frame's **black point and white point placement** is the exposure expression of this intent: low-key footage deliberately sits its black point at true black; high-key lifts it into the greys.

---

## 8. Quick Decision Checklist

1. **What's the look?** Shallow DOF? → wide T-stop → likely needs ND in daylight.
2. **Frame rate & shutter:** lock 180° (or chosen angle) → shutter is *not* an exposure lever.
3. **Pick base/EI:** rate at/near base ISO for max DR; rate down slightly to ETTR for clean shadows; rate up only when you need the second native base for night.
4. **Which end can't you lose?** Protect highlights (skies/skin in sun) → expose darker. Protect shadows (night/dark skin) → ETTR.
5. **Daylight + wide iris?** ND to taste — and use **IRND** above ~3–4 stops to avoid IR pollution on dark wardrobe.
6. **Verify with tools:** false color to place skin (pink) and middle grey (green); waveform + RGB parade to confirm no channel clips.
7. **Tonal intent:** high-key (lift, low ratio) vs. low-key (protect highlight, crush blacks).

---

## AI-prompt tokens

How these concepts translate to text-to-video models (Seedance, Kling, Veo, Sora). For each: the **named term** plus a **plain-language clause** (models respond better to the clause than the jargon alone), with notes on what current models honor vs. ignore/distort.

**Reliable — models honor these well:**
- **Shallow depth of field** → `"shallow depth of field, subject in sharp focus, soft blurred background, creamy bokeh"`. Strong, reliable steer toward the wide-aperture isolation look.
- **Deep focus** → `"deep focus, everything sharp from foreground to background, large depth of field"`. Honored, though models drift back to shallow defaults; restate it.
- **High-key lighting** → `"high-key lighting, bright and evenly lit, soft shadows, low contrast, airy"`. Reliable mood control.
- **Low-key lighting** → `"low-key lighting, deep shadows, high contrast, moody chiaroscuro, single light source"`. Very reliable; one of the strongest atmosphere levers.
- **Backlit / silhouette / blown highlights as intent** → `"strong backlight, glowing rim, blown-out bright window behind subject"`. Models render this attractively.
- **Golden hour / overexposed warm look** → `"warm golden-hour light, gentle lens flare, slightly overexposed highlights"`. Honored.
- **Crushed blacks / noir** → `"crushed blacks, inky shadows, film-noir contrast"`. Honored.
- **Motion blur (creative)** → `"natural motion blur, 180-degree shutter, cinematic motion"`. Models read "motion blur" and "cinematic" well; the *amount* is approximate.

**Partially reliable — describe the result, not the mechanism:**
- **Exposure index / ISO / EI** → models do **not** simulate sensor sensitivity. Don't write "shot at EI 800" or "ISO 1600." Instead describe the *visible outcome*: `"clean low-noise image"` or `"fine film grain, slight low-light noise"`.
- **ETTR / expose-to-the-right** → meaningless to a model. Translate to the *visible result*: `"bright, well-exposed, rich shadow detail, no blown highlights"`.
- **T-stop / f-stop number** → models loosely associate `"f1.4"` / `"f2.8"` with shallow DOF and `"f8"` / `"f16"` with deep focus, but unreliably. Pair the number with the plain DOF clause for best odds.
- **Shutter angle (narrow)** → `"45-degree shutter, crisp staccato motion, minimal motion blur, gritty"` sometimes lands the strobey war-film texture; often ignored. Reinforce with `"sharp, jittery, hyper-real movement."`
- **Film stock / grain** → `"35mm film grain"`, `"16mm grainy texture"` are honored as *texture* but won't replicate true exposure latitude.

**Unreliable / ignored — don't waste tokens, or expect distortion:**
- **ND filter / IRND / neutral density** → models have **no concept of filtration**; "ND filter" does nothing. Specify the *creative goal* instead (shallow DOF, motion blur). Never prompt "ND 0.9."
- **IR pollution / hot mirror / infrared** → ignored (and "infrared" may trigger an actual false-color IR aesthetic, which is the opposite of what you want). Avoid unless you *want* an IR-photography look (then say `"infrared photography, white foliage, surreal color"`).
- **Log / RAW / LogC / S-Log3 / waveform / false color / zebras** → pipeline/monitoring terms with no visual meaning to a model; some may *flatten and desaturate* the image if "log" leaks through. Specify the **graded final look** you want (`"cinematic color grade, teal-and-orange, rich contrast"`), not the capture format.
- **Specific stop counts of ND / dynamic-range figures ("17 stops")** → ignored.

**Rule of thumb:** prompt the **visible photographic result** (depth of field, contrast, brightness weight, shadow/highlight character, grain, color grade), never the **technical means** (ISO/EI numbers, ND densities, log curves, metering tools). The means are how a cinematographer *achieves* the look on set; the model only understands the look.
