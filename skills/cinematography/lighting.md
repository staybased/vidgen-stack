# Lighting

The single most decisive variable in how a frame *feels*. Lens choice, blocking, and color
grading all matter — but light is what tells the eye where to look, sculpts a face into flesh or
a mask, and assigns a moral temperature to a room before a word is spoken. A scene is not "lit"
when it is bright enough to expose; it is lit when the placement, quality, ratio, and color of
every source has been chosen to *say something*. This module is the durable reference for those
choices: the named setups, the measurable ratios, the fixtures and their fingerprints, and —
critically for this knowledge base — **what each choice conveys** and **how to steer it through a
text-to-video model**.

Sibling modules: see [`composition.md`](composition.md) for how light interacts with framing and
negative space, [`camera-movement.md`](camera-movement.md) for how moving light/shadow reads in
motion, [`color.md`](color.md) for grading and palette (lighting sets the *source* color that
grading then pushes), and [`lens-optics.md`](lens-optics.md) for how aperture, bokeh, and flares
interact with practicals. The companion skill [`video-prompting`](../video-prompting) consumes the
token tables at the end of this file.

---

## 1. The grammar of a light source

Before any named setup, four independent properties describe *any* light. They are orthogonal —
change one without changing the others — and naming them precisely is the whole craft.

| Property | What it controls | The two poles | What it conveys |
|---|---|---|---|
| **Quality** (hard ↔ soft) | Shadow edge transition | Hard = crisp, sharp-edged shadows; Soft = gradual, feathered shadows | Hard = harsh, exposed, graphic, "truth"; Soft = flattering, gentle, intimate, idealized |
| **Direction** | Where shadows fall | Frontal, side (3/4), edge, back, top, under | Front = flat/safe; side = dimensional/dramatic; under = unnatural/menacing |
| **Intensity / ratio** | Contrast between lit and shadow side | Low ratio (flat) ↔ high ratio (contrasty) | Low = open, optimistic, "commercial"; high = tense, secretive, noir |
| **Color (CCT + tint)** | Warmth/coolness, hue cast | Warm (amber) ↔ cool (blue), plus green/magenta tint | Warm = safe, nostalgic, alive; cool = clinical, lonely, night |

### Hard vs soft — the physics that actually matters

Softness is governed by **the apparent size of the source relative to the subject**, *not* by the
fixture type or any diffusion brand. A bare bulb close to a face is soft; the sun (physically
enormous but 93 million miles away) is effectively a point source and therefore *hard*. Three
levers move a light toward soft:

1. **Make the source physically larger** (bigger softbox, bigger bounce, larger silk).
2. **Move it closer** to the subject (increases *apparent* size; also see inverse-square below).
3. **Diffuse it** (a frame of diffusion turns one small source into a larger glowing panel).

- **Hard light**: small, distant, or undiffused source. Sharp shadow edges, specular highlights,
  visible skin texture and pores, strong modeling. Reads as sun, a bare practical, an interrogation
  lamp, harsh reality. Used in noir, westerns, war, and any "unvarnished" register.
- **Soft light**: large/near/diffused source. Wrapping, gentle gradient shadows, suppressed
  texture. Reads as overcast sky, window light, glamour, tenderness. The default for beauty,
  romance, and most modern commercial and prestige-TV faces.

> **Falloff is separate from hardness.** A close source falls off *fast* (inverse-square law:
> double the distance → one-quarter the light) producing a dramatic light-to-dark gradient across
> the subject even when soft. A distant source is more even. "Short, fast falloff" is a key tool
> for moody, dimensional light without going hard.

### Direction (clock/altitude language)

Describe direction as a clock position around the subject plus a height:
- **Frontal (on-axis / "flat")** — light beside the lens. Minimizes shadow, hides texture and
  age, flattens form. Beauty, comedy, news. Can feel bland or interrogative if hard.
- **3/4 / 45°** — the workhorse. Light ~45° off-axis and ~45° up. Produces the classic portrait
  patterns below. Gives form and a "natural window" feel.
- **Side / cross / split** — 90° to the side. Maximal modeling and texture; half the face in
  shadow. Drama, conflict, duality.
- **Back / rim / kicker / edge** — behind the subject, separating them from the background with a
  bright outline. Conveys depth, glamour, the sacred or angelic; backlight + haze = atmosphere.
- **Top** — overhead. Eye sockets fall into shadow ("raccoon eyes"). Oppressive, institutional,
  divine-from-above, or noirish.
- **Under / uplight** — from below. Universally reads as *unnatural and threatening* (the
  "campfire ghost story" light) because nature lights from above. Horror, villainy, the uncanny.

---

## 2. Three-point lighting and beyond

The foundational interview/portrait scaffold. Learn it as a *starting grammar*, then break it.

| Light | Position | Job | What happens if you drop it |
|---|---|---|---|
| **Key** | Primary, usually 3/4 front, ~30–45° off-axis | Establishes form, exposure, the pattern, the mood | You have no scene — key *is* the lighting |
| **Fill** | Opposite the key, lower intensity, soft | Controls *ratio* (how dark the shadow side gets) | Shadows go to black → high-contrast / noir |
| **Back / rim** | Behind subject, high | Separation from background; depth; sheen on hair | Subject merges flatly into background |

**Add-ons beyond the three:**
- **Background light** — lights the set, not the subject; controls the *fourth dimension* of depth
  and the high-key/low-key character of the environment.
- **Kicker** — a back-3/4 edge light grazing the cheek/jaw for sculpted definition (glamour, hero
  shots).
- **Eye light / catchlight** — a small soft source (or reflector) that puts life in the eyes. A
  dead eye reads as a dead character; the *presence and shape* of the catchlight is an emotional
  tell.
- **Hair light** — dedicated top/back source for hair separation.
- **Practical-as-source** — when a lamp/window/screen in frame *is* the key (see §6).

> **Naturalistic / motivated lighting** rejects the rigid three-point look in favor of light that
> appears to come from sources the audience can believe (window, lamp, fire, screen). Modern
> prestige cinematography (Deakins, Khondji, Hoytema) leans here: often a single soft "natural"
> key plus negative fill, rather than key+fill+back. Three-point is the textbook; motivated single-
> source is the contemporary aesthetic.

---

## 3. Named portrait/key patterns — and what each one *says*

These are defined by **where the key's shadow lands on the face**. The progression
*butterfly → loop → Rembrandt → split* is one continuous arc as the key swings from on-axis to the
side. ([SLR Lounge](https://www.slrlounge.com/common-key-light-patterns/),
[Fstoppers](https://fstoppers.com/lighting/getting-started-portrait-lighting-4-classic-patterns-explained-901256))

| Pattern | Key placement | Telltale shadow | Conveys |
|---|---|---|---|
| **Butterfly / Paramount** | High, directly **in front**, above the lens | Small symmetrical shadow *under the nose* (the "butterfly"); shadows under cheekbones and chin | Glamour, beauty, old-Hollywood star power, authority. Slims the face; flatters cheekbones. Named for 1930s Paramount glamour portraits. |
| **Loop** | ~30–45° off-axis, slightly above eye level | Small *loop* of nose shadow on the cheek, **not touching** the cheek shadow | The natural, friendly, "most flattering for most faces" default. Approachable, balanced, everyday-human. |
| **Rembrandt** | Further around (past ~45°) and higher | Nose shadow **connects** to cheek shadow, leaving a small **triangle of light** on the shadow-side cheek (under the eye) | Painterly, moody, dimensional, dignified, introspective. The triangle is the signature; if it closes up you've gone to split. |
| **Split** | 90° to the side | Light exactly **half** the face, the other half in shadow | Duality, conflict, secrecy, danger, a divided psyche. Strongest of the four. |

**Broad vs short** is an independent modifier — *which* side of the face the key illuminates
relative to how the head is turned:
- **Short lighting** — the key lights the side of the face turned *away* from camera; the near
  side falls into shadow. **Slimming, sculpting, dramatic.** The default for flattering, moody
  portraiture. Most film looks are short.
- **Broad lighting** — the key lights the side turned *toward* camera; the far side is shadowed.
  **Widens the face**, more open and exposed; useful for narrow faces or a deliberately frank,
  documentary feel.

> Any pattern (loop/Rembrandt/split) can be lit broad or short. "Short Rembrandt" is the quietly
> dramatic, slimming hero look you see on countless prestige posters.

**The catchlight clock**: a catchlight at 10–11 o'clock in the eye reads as natural high-side
light; centered/12 reads as butterfly; absent reads as cold/dead. Models can be steered toward
"catchlights in the eyes" for a living, premium look.

---

## 4. Contrast & lighting ratios

The lighting ratio is the measured difference between the **key+fill side** and the **fill-only
(shadow) side** of the subject. It is the primary dial for *mood* independent of overall
brightness.

**The math:** each photographic **stop** is a doubling/halving of light. Ratios are expressed as
key-side : shadow-side and map to stops as powers of two:

| Ratio | Stops difference | Look | Conveys | Typical use |
|---|---|---|---|---|
| **1:1** | 0 | Flat, shadowless | Open, safe, clinical, "no point of view" | Beauty, news, product, sitcom |
| **2:1** | 1 | Gentle modeling | Warm, friendly, soft drama | Corporate, interview, comedy, romance |
| **3:1 / 4:1** | ~1.5–2 | Clear dimensional contrast | Standard narrative "good drama"; depth without harshness | Most film & prestige TV |
| **8:1** | 3 | Strong shadows, deep blacks | Tension, secrecy, hard drama, thriller | Noir-adjacent, crime, conflict |
| **16:1 +** | 4+ | Shadow side near-black | Stark, dangerous, expressionist | Film noir, horror, interrogation |

(Stop/ratio mapping is standard exposure math: 2:1 ≈ 1 stop, 4:1 ≈ 2 stops, 8:1 ≈ 3 stops, etc.)

- **Low ratio (1:1–2:1)** = *low contrast*. Information is everywhere; nothing hides. Reads
  honest, commercial, comedic, or sterile.
- **High ratio (8:1+)** = *high contrast*. The shadow becomes a character — it withholds
  information and creates unease. The audience leans in.

> Ratio and key are how you build **chiaroscuro** (see §8). You can also raise contrast *without
> adding a fill* by using **negative fill** (a black flag/floppy on the shadow side that
> *subtracts* ambient bounce), deepening shadows naturally — the modern way to get rich contrast
> on soft-lit faces.

---

## 5. High-key vs low-key

These describe the **overall tonal scheme of the whole frame**, not just the face ratio. Do not
confuse "key" here (key = dominant tonal value of the image) with the key *light*.

- **High-key**: bright, low-contrast, shadow-suppressed, predominantly light tones. Lots of fill
  and bright backgrounds; ratios near 1:1–2:1. Conveys optimism, safety, cleanliness, comedy,
  fantasy, luxury, the clinical. (Sitcoms, beauty/tech commercials, musicals, *2001*'s white
  rooms.)
- **Low-key**: dark, high-contrast, shadow-dominant, predominantly dark tones with selective
  pools of light. Minimal fill, high ratios. Conveys mystery, dread, intimacy, danger, the
  morally grey. (Noir, horror, thriller, *Blade Runner*, *The Godfather*.)

High/low-key is a *deliberate authored register*, not a measure of correctness. A bright frame is
not "better lit" than a dark one.

---

## 6. Motivated light & practicals

**Motivated lighting** = every cinematic source is justified by an apparent in-world source the
audience can believe. **Practicals** = light fixtures *visible in the frame* (table lamps, neon
signs, candles, TVs, car headlights, monitors, fire). The contemporary aesthetic treats practicals
as the primary motivation, then hides film fixtures that *enhance* the practical's reach.

- A **practical as key** (a single warm table lamp lighting a face) reads as honest, lived-in, and
  intimate — but a real bulb rarely has the output or quality needed, so the gaffer "cheats" a
  soft film source from the same direction, matched in color to the practical.
- **Window light** is the most-used motivation: a big soft source through a window, often the
  scene's entire key, with negative fill opposite.
- **Firelight** flickers warm (~1800–2000K), lights from below, and is justified menace or
  warmth depending on context.
- **Screen light** (phone/TV/monitor) is cool, soft, and from below-front — the modern uplight,
  used for isolation, late-night unease, or the glow of obsession.
- **Neon / signage** justifies saturated colored pools (the *Blade Runner* / Refn palette).

What it conveys: motivated practical light reads as *real* and *unselfconscious*, which paradoxically
takes more craft than a clean three-point setup. It anchors the audience in place and time and lets
color come from the world rather than feeling imposed.

---

## 7. Color temperature, mixing & gels

**Correlated color temperature (CCT)**, measured in **kelvin (K)**, describes a source's warmth
on the black-body curve. Counter-intuitively, *lower K = warmer/redder*, *higher K = cooler/bluer*.

| Source | Approx CCT | Character |
|---|---|---|
| Candle / match | ~1800K | Deep amber, intimate, primal |
| Tungsten / incandescent practical | ~2700–3200K | Warm domestic; "3200K" is the studio tungsten standard |
| Sunrise / sunset (golden hour) | ~2500–3500K | Romantic warm, low directional |
| Early-AM / late-PM sun | ~4300K | Neutral-warm |
| Nominal "daylight" / HMI / midday | ~5600K | Clean white; the daylight studio standard |
| Overcast sky | ~6500–7500K | Cool, soft |
| Open shade / clear north sky | ~8000–10000K+ | Strongly blue |

### Color contrast (mixed-temperature lighting)

The most powerful modern color tool is **deliberately mixing temperatures within one frame** — a
warm practical key against a cool daylight/moonlight background, or warm skin against teal shadows
(the over-used "orange & teal" grade originates partly in this lighting practice). Warm advances
and reads as life/safety; cool recedes and reads as night/threat/isolation. Putting both in one
frame creates *color contrast* that adds depth and a subconscious push-pull. See [`color.md`](color.md)
for how the grade extends this.

### Gels — the gaffer's color toolkit

Sheets of colored/diffusion plastic placed over a fixture (or window) to change color or quality:

- **CTO (Color Temperature Orange)** — warms a daylight source (e.g. 5600K → 3200K). "Full CTO,"
  "1/2 CTO," "1/4 CTO" are graduated strengths.
- **CTB (Color Temperature Blue)** — cools a tungsten source toward daylight.
- **Plus/Minus Green** — corrects the green spike of fluorescents/cheap LEDs (minus-green a.k.a.
  "magenta" gel) or matches a source *to* a green ambient (plus-green).
- **Party/effect gels** — saturated colors (Congo blue, primary red, etc.) for stylized pools,
  neon emulation, dance/club, horror.
- **Diffusion** (216, 250, Opal, Hampshire frost, etc.) — not color but quality: softens and
  enlarges the apparent source.

Mixing temperatures is intentional; mixing them *carelessly* (uncorrected fluorescent green next
to clean tungsten) is the classic amateur mistake that grading can only partly rescue.

---

## 8. Chiaroscuro

From the Italian *chiaro* (light) + *scuro* (dark): the dramatic interplay of strong light and deep
shadow, inherited from Caravaggio and Rembrandt and foundational to film noir and German
Expressionism. Practically it means **high ratio + hard or directional key + minimal fill +
selective pools of light**, so that the frame is mostly dark with form *carved* out of shadow.

What it conveys: moral ambiguity, danger, interiority, the sacred-and-profane. Chiaroscuro doesn't
just look dramatic — it *withholds*, forcing the viewer to complete the image, which is why it reads
as psychologically charged. The Rembrandt pattern (§3) is portrait chiaroscuro in miniature; noir
is chiaroscuro for the whole frame.

---

## 9. Fixtures & their fingerprints

Each lamp technology has a native color, quality tendency, and a *spectral honesty* that the
camera sees even when the eye forgives it.

| Fixture | Native CCT | Quality | Strengths | Watch-outs |
|---|---|---|---|---|
| **Tungsten** (incandescent, e.g. Fresnels, open-face) | ~3200K | Hard (point filament), focusable | Beautiful continuous spectrum, dimmable, cheap, gorgeous skin; the reference for warm light | Hot, power-hungry, dims warmer (color shifts as you dim) |
| **HMI** (arc discharge) | ~5600K daylight | Hard, very high output | Daylight-matched, huge punch for day exterior fill / window blast | Flicker risk off-speed, needs ballast, expensive, slight green to correct |
| **Fluorescent** (Kino Flo etc.) | 3200K or 5500K tubes | Soft, broad, wrapping | Cool-running soft sources, great for skin fill | **Green spike** in cheap/old tubes (correct with minus-green); discontinuous spectrum |
| **LED** (panels, tubes, point-source, RGBWW) | Tunable, often 2700–6500K | Any (panel = soft, COB = hard) | Tunable CCT *and* hue, low power, cool, RGB color effects on the fly | Cheap LEDs have **poor color rendering / spectral gaps** despite a good CRI number; verify TLCI |

**Skin and the spectrum:** tungsten's full continuous spectrum is the historical gold standard for
flesh tones. Discontinuous sources (cheap fluorescent/LED) can post a flattering CCT yet render
skin sickly because the *spectrum has holes* the eye doesn't notice but the sensor does. This is
exactly what the next section measures.

---

## 10. Measuring color quality: CRI, TLCI, SSI

A source's CCT tells you its *warmth* but **nothing about whether it renders color accurately**.
That is what these indices are for — and why a "5600K, CRI 95" cheap panel can still look wrong on
camera.

- **CRI (Color Rendering Index), a.k.a. Ra** — the legacy general-lighting metric. Compares how a
  source renders **8 pastel test samples (R1–R8)** against a reference illuminant at the same CCT,
  scored 0–100. Widely quoted, but designed for *human vision in architecture*, uses few and
  unsaturated samples, and is **gameable** — a source can score high CRI yet render saturated
  colors and skin poorly. (CRI is for eyeballs, not cameras.)
  ([Luminxel](https://luminxel.com/lighting-information/cri-tlci-and-ssi-understanding-light-quality-and-accuracy/))

- **TLCI-2012 (Television Lighting Consistency Index)** — the EBU standard (**EBU Tech 3355**)
  built *for cameras*. Rather than model human vision, it **mimics a complete television camera and
  display** and computes a color-error score 0–100. It uses **24 color samples — including samples
  specifically for skin tones** — making it far more predictive of how a fixture will actually
  render on screen than CRI. A TLCI in the 90s means a colorist will barely need to correct it;
  low TLCI means baked-in color error. ([EBU](https://tech.ebu.ch/tlci-2012),
  [UPRtek](https://www.uprtek.com/en/blogs/what-is-tlci-ssi-and-tlmf))

- **SSI (Spectral Similarity Index)** — the newer ASC/Academy metric that compares a source's
  *full spectral power distribution* against a chosen reference (e.g. CIE D55 or a tungsten curve),
  0–100. The most rigorous of the three because it judges the *actual spectrum* (catching the
  "holes" that fool CRI/TLCI) and lets you check how well two fixtures *match each other* — vital
  when mixing LED + tungsten on one set.

**Practical takeaway for sourcing fixtures:** trust **TLCI/SSI over CRI** for film/video; demand
high values on the skin-relevant samples; and when mixing brands/technologies, match by SSI so
faces stay consistent across the cut.

---

## 11. Quick decision guide (look → recipe)

| Desired feeling | Recipe |
|---|---|
| Warm, intimate, lived-in | Single motivated warm practical key (~2700–3200K), short loop pattern, negative fill, 3:1, catchlight |
| Glamour / star power | Butterfly/Paramount soft key + kicker + hair light, 2:1, clean ~4300–5600K, strong catchlight |
| Tense / dangerous | Low-key, hard or hard-ish key, split or short Rembrandt, 8:1–16:1, cool background, deep blacks |
| Honest / documentary | Soft frontal-ish key, broad, 2:1, daylight balance, even fill |
| Clinical / sterile | High-key, ~5600–6500K, near-1:1, bright white background |
| Nostalgic / golden | Warm low side-light (golden-hour ~2800–3500K), gentle haze, backlight rim |
| Horror / uncanny | Under-light or top-light, hard, very high ratio, cold or sickly-green color, single source |
| Sci-fi / night-city | Mixed temp: warm practicals against cool/teal ambient, saturated neon pools, backlight + atmosphere |

---

## AI-prompt tokens

How to phrase lighting for **Seedance, Kling, Veo, Sora**. These models respond strongly to *named
cinematic terms* plus a plain-language clause; they are weaker at *quantitative* control. Each row:
the concept → the token to use → notes on reliability.

### Reliable — models render these well

| Concept | Prompt token + clause | Notes |
|---|---|---|
| Soft light | `soft diffused lighting, gentle wraparound shadows` | Very reliable; default-flattering, all models honor it |
| Hard light | `hard directional light, sharp-edged shadows, high contrast` | Reliable; pair with "harsh" for stronger effect |
| Backlight / rim | `backlit, glowing rim light around the subject, silhouette edge` | Strong; add `volumetric haze` for atmosphere |
| Golden hour | `golden hour, warm low sun, long shadows` | Extremely reliable — models have a deep golden-hour prior |
| Low-key / noir | `low-key lighting, deep shadows, chiaroscuro, single light source` | Reliable mood lever; `film noir lighting` also works |
| High-key | `high-key lighting, bright, soft, minimal shadows` | Reliable; good for clean/commercial looks |
| Rembrandt | `Rembrandt lighting, dramatic side light, triangle of light on the cheek` | Surprisingly recognized; spelling out the triangle helps |
| Butterfly/glamour | `butterfly lighting, glamour beauty light from above, soft` | Use "glamour beauty light" as backup phrasing |
| Practical motivation | `lit by a single warm table lamp` / `neon sign glow` / `firelight flicker` / `screen glow on the face` | Naming the *in-world source* is the most reliable way to steer mood + color together |
| Window light | `soft window light, large soft key from the side` | Reliable, premium-looking |
| Warm/cool color | `warm amber lighting` / `cool blue moonlight` / `teal and orange color contrast` | Color temperature words land well; "teal and orange" triggers the cinematic grade |
| Volumetric atmosphere | `volumetric light, god rays, atmospheric haze, light beams` | Strong, well-loved by all models |
| Catchlights | `catchlights in the eyes` | Improves "alive" faces; reliable on close-ups |
| Candlelight | `candlelit, flickering warm 1800K firelight from below` | Reliable warm/uplight combo |

### Use with caution — partially honored or drifts

| Concept | Token | Caveat |
|---|---|---|
| Loop / split (precise) | `loop lighting` / `split lighting, half face in shadow` | "split / half-face shadow" works; "loop" is often ignored — describe the shadow instead |
| Broad vs short | `short lighting, shadow side toward camera` | Models rarely track which side is toward camera; unreliable — control via head turn description instead |
| Uplight / horror | `lit from below, eerie underlight` | Works but models *resist* it (their prior wants top light); push with `horror lighting, unsettling underlight` |
| Specific fixture | `tungsten lamp` / `HMI daylight` / `fluorescent` | Models render the *implied color/quality* (tungsten=warm, fluorescent=greenish) but not the fixture itself; use as a color/quality shorthand |
| Gel colors | `red gel light` / `magenta and cyan gels` | Saturated color pools render, but exact gel names mean nothing — use plain color words |

### Numeric / technical — models largely ignore these

| Concept | What to do instead |
|---|---|
| Lighting ratio (e.g. "4:1", "8:1") | **Ignored as numbers.** Translate to words: low ratio → "soft even fill, low contrast"; high ratio → "deep shadows, high contrast, shadow side nearly black" |
| Exact kelvin ("3200K", "5600K") | Mostly ignored as a value. Use color words ("warm tungsten," "cool daylight"); kelvin *sometimes* nudges Veo/Sora but don't rely on it |
| CRI / TLCI / SSI | Meaningless to models — these are sourcing metrics, not visual prompts |
| Stops of contrast | Ignored; describe the *visible result* ("blown highlights," "crushed blacks," "deep shadow detail") |
| f-stop / exposure | Belongs to [`lens-optics.md`](lens-optics.md); use "shallow depth of field," "bright exposure," "underexposed moody" |

**General steering rules for these models:**
1. **Name the source, not the rig.** "Lit by a streetlamp / neon / window / candle" beats
   "three-point lighting" — it co-controls direction *and* color *and* mood in one believable token.
2. **Describe the shadow, not the ratio.** Models read "deep shadows / crushed blacks / glowing
   rim" far better than "8:1."
3. **Stack 2–3 lighting tokens, no more.** Quality + direction + color (e.g. *"soft window light,
   warm amber, deep shadows on the far side"*). Over-stacking causes the model to average/ignore.
4. **Mood words amplify.** Appending "cinematic, dramatic lighting, moody" reliably increases
   contrast and intentionality across Seedance/Kling/Veo/Sora.
5. **Color contrast is a power token.** "Warm key against cool background" / "teal and orange"
   gives instant cinematic depth that pure brightness words cannot.

---

### Sources
- EBU, *Television Lighting Consistency Index 2012* (EBU Tech 3355) — https://tech.ebu.ch/tlci-2012
- Luminxel, *CRI, TLCI, and SSI: Understanding Light Quality and Accuracy* — https://luminxel.com/lighting-information/cri-tlci-and-ssi-understanding-light-quality-and-accuracy/
- UPRtek, *What is TLCI, SSI and TLMF?* — https://www.uprtek.com/en/blogs/what-is-tlci-ssi-and-tlmf
- SLR Lounge, *5 Common Key Light Patterns* — https://www.slrlounge.com/common-key-light-patterns/
- Fstoppers, *4 Classic Portrait Lighting Patterns Explained* — https://fstoppers.com/lighting/getting-started-portrait-lighting-4-classic-patterns-explained-901256
- Studio Q Photography, *Portrait Lighting Patterns: The 6 Basics* — https://www.studioqphotography.com/blog/portrportrait-lighting-patterns-butterfly-loop-rembrandt-split-short-broad
