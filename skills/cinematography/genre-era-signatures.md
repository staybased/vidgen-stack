# Genre & Era Signatures

The reverse-engineering layer of cinematography. Every "iconic look" you can name
— film noir, the bleached coastal sun of *Heat*, the smear of a Wong Kar-wai
hallway, the teal-and-orange wall of a Michael Bay trailer — is a **specific,
reproducible stack of technical choices**: a lens family, a light contrast ratio,
a film stock or sensor + LUT, a color grade, and a movement vocabulary. This
module decomposes the canonical looks into recipes so you can *quote* them on
purpose instead of stumbling into a vague "cinematic" default.

Why it matters for the look: AI video models and human crews both respond to
**named, era-correct constraints**. "Cinematic" means nothing. "1940s low-key
noir, single hard key, deep shadow, 35mm black-and-white, venetian-blind shadow"
means something a model can actually render. A look is a *system* — change one
variable (e.g. swap hard light for soft) and the whole signature collapses.

Two governing ideas:

1. **A look is a stack, not a filter.** Lens character + light quality + capture
   medium + grade + movement. Color grade alone (the thing most people reach for)
   is the *last and weakest* lever. The shadow quality and lens are doing most of
   the work.
2. **Era is a technology fingerprint.** Films look like their decade because of
   what was *available*: spherical vs. anamorphic glass, film stock latitude and
   grain, the arrival of fast lenses, the digital intermediate (DI, ~2000), and
   ALEXA-class sensors (~2010). You date a look by its tech as much as its style.

Sibling modules: **`lighting.md`** (contrast ratios, hard vs. soft, motivation —
the load-bearing variable for most of these looks), **`lenses-optics.md`**
(anamorphic, focal length, flares, bokeh, the glass that defines an era),
**`camera-movement.md`** (the movement vocabulary each genre uses),
**`color-grade.md`** / **`composition.md`**, **`motion-framerate.md`** (shutter
angle and step-printing live here), and the generation layer in
**`../video-prompting/`** (`SKILL.md` formula, `models.md` per-model tokens,
`realism.md` for photochemical "weight", `genre-packs.md` for swappable looks).

---

## How to read a recipe

Each signature below is given as a fixed slot stack so they're directly
comparable. The slots:

| Slot | Question it answers |
|---|---|
| **Era / tech** | What capture medium and glass dates this look |
| **Lens** | Focal length bias, spherical/anamorphic, flare/bokeh character |
| **Light** | Hard vs. soft, key direction, contrast ratio, motivation |
| **Capture** | Film stock + ASA / sensor, exposure bias |
| **Grade** | Color palette, saturation, contrast curve, black/white point |
| **Movement** | The camera's motion vocabulary |
| **Conveys** | The dramatic/emotional payload — *why* this look means what it means |

Contrast ratio shorthand: **key:fill**. 2:1 is gentle (one stop), 8:1 is dramatic
(three stops), 16:1+ is severe (low-key, single-source). See `lighting.md`.

---

## Film noir (1940s–1958)

The foundational high-contrast look. Born from **German Expressionism** (whose
émigré directors and DPs — fleeing Europe — brought *Caligari*/*Nosferatu*
chiaroscuro to Hollywood) crossed with hard-boiled crime and the practical
economy of cheap black-and-white production.

| Slot | Spec |
|---|---|
| **Era / tech** | Black-and-white 35mm nitrate/safety stock, slow orthochromatic-leaning emulsions, Mitchell cameras |
| **Lens** | Spherical, normal-to-wide (28–50mm), deep focus when possible (*Citizen Kane* / Toland school) |
| **Light** | **Low-key**, hard light, single dominant source, very high ratio (8:1–16:1+), key often low/side |
| **Capture** | B&W, exposed for shadow detail to drop to true black |
| **Grade** | N/A (photochemical) — defined by the print's gamma; crushed blacks, specular whites |
| **Movement** | Largely static or slow; the frame is a *trap*. Occasional crane/dolly into a face |
| **Conveys** | Moral ambiguity, fatalism, paranoia, a world where half of everything is hidden |

**Load-bearing signatures:**
- **Chiaroscuro** — extreme light/dark interplay; faces half in shadow. The single
  most identifiable noir trait.
- **Venetian-blind / cage shadows** — hard light through slats striping a face or
  wall. A cliché *by the neo-noir era*, but the defining motif.
  ([Wikipedia: Film noir](https://en.wikipedia.org/wiki/Film_noir))
- **Low-key, single hard source** — one bare hard light, minimal fill, deep
  blacks. ([Film noir lighting — Filmmakers Academy](https://www.filmmakersacademy.com/blog-film-noir-lighting/))
- **Dutch angles** for derangement; **wet streets** (rain machines) for specular
  reflections that read graphically in B&W.
- **Smoke/atmosphere** to make light beams visible (volumetric) and soften depth.

> Recipe in one line: *black-and-white, single hard key from the side, no fill,
> venetian-blind shadow across the face, wet street reflections, low angle.*

---

## 1970s New Hollywood (~1967–1980)

The reaction against studio gloss: **available-light naturalism**, longer lenses,
muted earthy color, and a documentary-influenced looseness. Enabled by faster
film stocks and faster lenses that finally let DPs shoot interiors near practical
light levels.

| Slot | Spec |
|---|---|
| **Era / tech** | Kodak 5247/5254 color neg, push-processing, faster Zeiss/Cooke glass, zooms in vogue |
| **Lens** | **Long lenses** (telephoto compression, esp. Gordon Willis / Conrad Hall); zooms used expressively |
| **Light** | **Soft, naturalistic, low-key**; toplight + practicals; Willis's "Prince of Darkness" underexposure |
| **Capture** | Color neg, often *underexposed* and pushed; warm tungsten interiors |
| **Grade** | Photochemical timing — desaturated, amber/sepia warmth, milky low contrast or deep shadow |
| **Movement** | Looser, handheld-influenced, slow zooms, observational dolly |
| **Conveys** | Disillusionment, moral grey, intimacy, the post-Watergate loss of certainty |

**Signatures:**
- **Gordon Willis (*Godfather*, *Annie Hall*)** — radical underexposure, deep
  amber, faces with shadowed eye sockets (toplight), "let the audience strain a
  little." Print warmth + low key define the *Godfather* look.
- **Conrad Hall** — naturalistic high-contrast, smoke and backlight, shafted
  light (*Butch Cassidy*, later *Road to Perdition*).
- **Telephoto compression** + grain + zooms = the era's restless, surveilling feel
  (*The Conversation*, *Klute*).
- Warm, earthy, *desaturated* palette — browns, olives, ambers; no clean
  primaries.

> Recipe: *long lens, soft warm tungsten practicals, underexposed faces with
> shadowed eyes, fine grain, muted earth tones, slow zoom.*

---

## 1980s commercial / blockbuster (~1980–1992)

The high-gloss inverse of the 70s: **strong backlight, hard rim/edge light, smoke,
saturated practicals, and the rise of the steadicam.** Music-video and ad
aesthetics bleed into features.

| Slot | Spec |
|---|---|
| **Era / tech** | Faster color stocks (5293/5294), HMIs, smoke, anamorphic revival, Steadicam mature |
| **Lens** | Anamorphic widescreen common; clean primes; strong **blue/amber** flares |
| **Light** | **Hard backlight + rim**, heavy smoke for beams, saturated colored practicals (neon, sodium) |
| **Capture** | Color neg, well-exposed, punchy |
| **Grade** | Saturated, high contrast, blue-night / amber-warm split, glossy |
| **Movement** | Steadicam float, crane reveals, energetic |
| **Conveys** | Spectacle, optimism-meets-edge, aspirational sheen, synthetic "future" |

**Signatures:**
- **Atmospheric backlight + smoke** — every light source becomes a visible shaft;
  rim-lit hair and shoulders separate subject from a dark, hazy background.
- **Blue moonlight vs. warm interior** — the cool/warm split that *predates* and
  underlies teal-and-orange.
- **Saturated practical neon / sodium-vapor** color (proto-neon-noir).
- **Hard speculars, lens flares as a feature** (Scott, Adrian Lyne, Tony Scott).

> Recipe: *anamorphic, heavy atmospheric haze, hard backlight rim, cool blue
> moonlight against warm tungsten, saturated, glossy, steadicam.*

---

## Neon-noir (1980s revival → *Drive* era → present)

Classic noir's *contrast and fatalism* re-skinned in **saturated chromatic light**
— neon, mercury-vapor, sodium-vapor — instead of hard white. Color does the work
the venetian blind used to do.

| Slot | Spec |
|---|---|
| **Era / tech** | Color (often digital now); practical gas-discharge sources + gels |
| **Lens** | Anamorphic or wide spherical; embraces flare and bloom from point sources |
| **Light** | **Practical neon/sodium/mercury-vapor** + gels; high contrast, deep shadow, color-as-key |
| **Capture** | Pushed for shadow; lets sources clip and bloom |
| **Grade** | Saturated magenta/cyan/amber, crushed blacks, often **complementary split** |
| **Movement** | Slow, cool, deliberate (*Drive*); or kinetic (later neon action) |
| **Conveys** | Romantic alienation, urban loneliness, danger lacquered in beauty |

**Signatures (the *Drive* recipe, DP Newton Thomas Sigel + dir. Refn):**
- **Mercury-vapor + sodium-vapor practicals with gels** as the actual key light —
  the cyan/magenta cast is *practical*, not just a grade.
  ([StudioBinder — Drive cinematography](https://www.studiobinder.com/blog/newton-thomas-sigel-drive-movie-cinematography/))
- **Naturalistic daylight vs. neon-drenched night** — the stark day/night split is
  half the look. ([No Film School — neon films](https://nofilmschool.com/films-where-neon-lights-are-a-character))
- Magenta/cyan **complementary** color contrast; crushed blacks so neon pops.
- Reflections (wet streets, car glass) multiply the neon — same wet-street logic
  as 1940s noir, now in color.

> Recipe: *night city, magenta and cyan neon practicals as the key light, crushed
> blacks, wet reflective streets, slow deliberate camera, anamorphic flare.*

---

## Modern teal-and-orange blockbuster (~2000s DI → present)

The default Hollywood "trailer" grade, born with the **digital intermediate** (the
all-digital color pipeline, ~2000). Pushes **skin warm-orange** and **everything
else cool-teal**.

| Slot | Spec |
|---|---|
| **Era / tech** | DI / fully digital color grade; ALEXA-class sensors |
| **Lens** | Anamorphic for "premium" feel; clean modern glass |
| **Light** | Often conventional; the look is mostly a *grade*, not a lighting design |
| **Capture** | Wide-latitude digital, graded heavily |
| **Grade** | **Skin → orange; shadows/midtones/sky → teal**; push saturation in those two hues only |
| **Movement** | Whatever the genre wants; the grade is genre-agnostic |
| **Conveys** | "Expensive," high-energy, broadly legible; can read as soulless/templated |

**Why it works (and why it's a cliché):**
- Skin tones sit in the **orange/red** range; their complementary is **teal**.
  Placing skin against a teal field gives maximum complementary contrast and pops
  the human subject. ([Quora colorist explanation](https://www.quora.com/Color-Grading-Is-the-trend-for-orange-and-teal-digital-colouring-in-films-likely-to-change-any-time-soon))
- Teal and orange have **the highest exposure-value contrast of any complementary
  pair** on the wheel, so the image stays punchy.
  ([PetaPixel — orange & teal look](https://petapixel.com/2017/02/23/orange-teal-look-popular-hollywood/))
- It's "less suited to drama" and reads generic precisely *because* it's a one-
  size grade laid over any footage. ([Morphic — teal & orange](https://morphic.com/ai-glossary/Teal-and-Orange))

> Recipe: *digital, push skin tones warm orange, push shadows and backgrounds to
> teal/cyan, high saturation in just those two hues, clean high contrast.*
> Use deliberately or it screams "stock trailer."

---

## Documentary / cinéma vérité

The "captured, not staged" look. Naturalism is the *point*: imperfection signals
authenticity.

| Slot | Spec |
|---|---|
| **Era / tech** | Originally 16mm handheld (Bolex/Aaton/Éclair), grainy reversal; now small digital |
| **Lens** | Zoom (run-and-gun reframing), wider end; some breathing/imperfection |
| **Light** | **Available light**, on-camera/bounce fill, no designed key; mixed color temps |
| **Capture** | Higher grain/noise tolerated; sometimes blown windows, crushed corners |
| **Grade** | Minimal, naturalistic; "untouched" feel |
| **Movement** | **Handheld**, reactive, searching; whip-pans to find action; rack focus on the fly |
| **Conveys** | Truth, immediacy, presence, "you are there," the unrehearsed |

**Signatures:** handheld with organic micro-shake, the **reactive zoom/reframe**,
searching rack-focus, lens flare and grain left in, mixed/uncorrected white
balance, on-the-shoulder eyeline. Narrative films "borrow" this for realism
(*Bourne*, *Children of Men* combat, mockumentary comedy). See
`camera-movement.md` for handheld grammar.

> Recipe: *handheld, available light, slightly grainy, reactive reframing and
> zoom, imperfect focus, naturalistic color.*

---

## Music video

Style-forward, rule-breaking, **rhythm-driven**. Anything goes if it cuts to the
beat. Historically the R&D lab for looks that later invade features (the 80s gloss
and 2000s digital grades both incubated here).

| Slot | Spec |
|---|---|
| **Era / tech** | Whatever's newest/flashiest; high-speed (slow-mo), strobe, LED walls now |
| **Lens** | Extreme wides, fisheye, macro, anamorphic flare — character over realism |
| **Light** | **Saturated, theatrical, hard**; colored gels, strobes, practical LED, smoke |
| **Capture** | High frame rate for slow-mo; sometimes step-printed/strobe |
| **Grade** | Bold, stylized, often non-naturalistic; high saturation or hard monochrome |
| **Movement** | Hyperkinetic — snorricam, whip-pans, ramping speed, locked-to-beat cuts |
| **Conveys** | Energy, persona, fashion, mood-over-narrative |

**Signatures:** **speed ramping** (Twixtor-style accel/decel), **strobe and step-
print** smear, **performance-to-camera** direct address, **gel-saturated** color,
**snorricam** body-mount, beat-synced cutting. See `motion-framerate.md` for
ramping/step-print mechanics.

---

# Signature DPs & directors

Auteur looks are *personal* recipes. These are the most-quoted, given as
reproducible stacks. Where a claim is non-obvious it's sourced.

## Roger Deakins

Master of **controlled, motivated, often single-source naturalism** — clean,
unfussy, deeply intentional. Long collaboration with the Coens, Villeneuve,
Mendes. Shoots digital (ALEXA) since ~2011; favors clean spherical primes (ARRI
Master Primes) and disciplined, soft-but-directional light.

- **Single dominant motivated source**, minimal fill — but *soft* and beautiful,
  not noir-hard. Big negative fill for shape.
- **Silhouette and graphic shape** (the *Sicario* tunnel/skyline, the orange
  *Blade Runner 2049* Vegas interiors, the *1917* flare-lit night battlefield).
- **Toplight and ambient over hot keys**; faces modeled by environment.
- Camera is **precise and still or smoothly motivated** — never showy.
- **Conveys:** clarity, gravity, a composed eye; beauty that serves story.

> Recipe: *one motivated soft source, deep negative fill, strong graphic
> silhouette, restrained precise camera, clean lens, naturalistic but sculpted.*

## Denis Villeneuve

Scale + dread + **monolithic minimalism**. Often with Deakins or Greig Fraser.
Huge negative space, monochromatic single-hue environments (the amber Vegas, the
ochre Arrakis, the grey monoliths), slow ominous pushes, low horizons dwarfing
figures.

- **Single-hue, fog/haze-filled environments**; atmosphere as a character.
- **Tiny figures in vast frames** (scale = awe and human smallness).
- Slow, heavy, **inexorable** camera moves; long lenses for compression on scale.
- **Conveys:** the sublime, dread, insignificance against the immense.

> Recipe: *vast monochromatic hazy environment, single dominant hue, tiny figure
> in negative space, low horizon, slow heavy push, deep atmosphere.*

## Wong Kar-wai + Christopher Doyle

Saturated, romantic, **time-distorting** intimacy. The signature is **step-
printing**: shoot **undercranked at ~6–8 fps with a high shutter angle**, then
print each frame multiple times to restore real-time duration — yielding a
staccato, smeared, dreamlike motion where a still figure floats in a blurred
crowd.
([Tony McKibbin on Wong's step-printing](https://tonymckibbin.com/article/wong-kar-wai.html),
[Cinema Archives — Chungking Express](https://thecinemaarchives.com/2021/07/26/chungking-express-1994-kar-wai-wong/))

- **Step-printed smear motion** (the #1 fingerprint).
- **Saturated warm/jewel tones**, neon and tungsten, lush greens and reds.
- **Tight, cramped framing** through doorways, mirrors, foreground obstruction.
- Handheld intimacy, slow-mo isolation of a character amid speed.
- **Conveys:** longing, nostalgia, missed connection, time as unreliable.

> Recipe: *step-printed blurred motion (undercrank + step print), saturated neon
> and tungsten jewel tones, framing through foreground obstructions, intimate
> handheld, a still figure amid a blurred crowd.*

## David Fincher

Surgical **digital precision**: clinical, controlled, low-warmth, locked-down.
Shoots RED digital with DP Jeff Cronenweth; meticulous lighting and grade.

- **Controlled, low-contrast-but-legible** image — Fincher "compresses the whites
  and keeps clean, legible blacks"; even night exteriors stay perfectly readable
  thanks to RED's latitude and the grade.
  ([VashiVisuals — Fincher](https://vashivisuals.com/david-fincher-into-the-darkness-2/))
- **Desaturated, often green/amber-leaning** palette; sodium-vapor amber nights.
- **Locked-off or motion-control-smooth** camera; obsessive, near-invisible moves.
- Soft, **wraparound, sourcey** lighting; no accidental light, ever.
- **Conveys:** menace under order, detachment, dread inside the meticulous.

> Recipe: *digital, desaturated green-amber, low contrast but crisp legible blacks,
> perfectly controlled soft sourcey light, locked-off or imperceptibly smooth
> camera, clinical precision.*

## Stanley Kubrick

Symmetry, scale, and **technical extremism**. Each film a different look, unified
by formal rigor.

- **One-point-perspective symmetry**, center-framed corridors; the **Kubrick
  stare** (low angle, head down, eyes up).
- **Available-light extremism**: *Barry Lyndon* shot interiors **by candlelight
  alone** using **Zeiss Planar 50mm f/0.7 lenses** (originally built for NASA),
  on Kodak **5254** stock rated 100 ASA pushed to 200.
  ([Neil Oseman — the f/0.7 lenses](https://neiloseman.com/barry-lyndon-the-full-story-of-the-famous-f0-7-lenses/),
  [DPReview](https://www.dpreview.com/news/8390711699/stanley-kubricks-rare-zeiss-planar-50mm-f0-7-barry-lyndon-lens-now-in-zeiss-museum-of-optics))
- Wide lenses, slow deliberate **zooms and dolly**; Steadicam invention for *The
  Shining* corridor tracks.
- Cold, controlled palette; high-key clinical whites (*2001*, *Clockwork*) or
  warm painterly light (*Barry Lyndon*).
- **Conveys:** unease beneath order, the sublime, dehumanizing perfection.

> Recipe: *one-point-perspective symmetry, center-framed corridor, low-angle
> Kubrick stare, naturalistic/available light, slow zoom or smooth Steadicam
> track, formal and cold.*

## Terrence Malick + Emmanuel Lubezki ("Chivo")

**Natural-light, wide-lens, roaming-camera** transcendentalism. Their joint look
(*Tree of Life*, *The New World*) is one of the most imitated of the 2010s.

- **Natural light only**, especially **magic hour** (the brief golden window at
  dawn/dusk); reflectors and bounce, no movie lights.
- **Wide-angle lenses up close** — Lubezki walks the wide lens *into* the
  close-up, creating immersive depth; on *The Revenant* he shot the ALEXA 65 with
  12–21mm glass, often a 24mm equating to a ~12mm on Super-35.
  ([Variety — Revenant natural light](https://variety.com/2015/artisans/production/the-revenant-cinematography-emmanuel-lubezki-1201661435/),
  [Screen Daily](https://www.screendaily.com/awards/emmanuel-lubezki-on-the-gruelling-shoot-of-the-revenant/5098541.article))
- **Continuous roaming Steadicam / handheld** long takes that "breathe"; no
  conventional coverage.
- Low/upward angles into sky and treetops; **lens flares** from the real sun.
- **Conveys:** wonder, grace, immanence, the human dwarfed by nature.

> Recipe: *natural light at magic hour, wide lens close to the subject, roaming
> continuous handheld/Steadicam, low angle into sky, real sun flares, no movie
> lights.*

## Zack Snyder

**Stylized comic-book maximalism**: desaturated, crushed, high-contrast, slow-mo
spectacle. Key collaborator DP Larry Fong on the formative films.

- **"The Crush"** — desaturate the **midtones** while **crushing the blacks** and
  clipping highlights, for a metallic/bronze, ink-wash comic look (*300*,
  *Watchmen*). ([No Film School — iconic grades](https://nofilmschool.com/iconic-film-color-grades),
  [Grokipedia — Larry Fong](https://grokipedia.com/page/Larry_Fong))
- **Bleach-bypass-style** high contrast + desaturation (often digital emulation of
  the photochemical process).
- **Speed-ramping slow-motion** action as a signature beat.
- Hard backlight, smoke, **sepia/teal/bronze** monochromatic tints per film.
- **Conveys:** mythic weight, operatic violence, graphic-novel unreality.

> Recipe: *desaturated crushed-black high-contrast bronze/sepia tint, speed-ramped
> slow motion, hard backlight and smoke, comic-book stylization.*

---

## Quick cross-reference matrix

| Look | Lens bias | Light | Color | Movement | One-word feel |
|---|---|---|---|---|---|
| Film noir | wide/deep, spherical | hard, single, 16:1 | B&W crushed | static | fatalism |
| 70s New Hollywood | long lens | soft, underexposed | warm desat earth | slow zoom | disillusion |
| 80s blockbuster | anamorphic | hard backlight + smoke | saturated, cool/warm split | steadicam | spectacle |
| Neon-noir | anamorphic/wide | neon practical key | magenta/cyan, crushed | slow/cool | alienation |
| Teal-orange | anamorphic | conventional | orange skin / teal rest | any | "expensive" |
| Doc/vérité | zoom, wide | available | naturalistic | handheld reactive | truth |
| Music video | extreme wide/fisheye | gel/strobe | bold/non-natural | hyperkinetic, ramped | energy |
| Deakins | clean prime | single soft motivated | naturalistic sculpted | precise still | gravity |
| Villeneuve | long, compression | single-hue haze | monochromatic | slow heavy push | dread |
| Wong/Doyle | varies | neon/tungsten | saturated jewel | step-print smear | longing |
| Fincher | clean | controlled soft sourcey | desat green-amber | locked/MoCo | menace |
| Kubrick | wide, symmetry | available/candle | cold or painterly | slow zoom/track | unease |
| Malick/Lubezki | wide up-close | natural magic hour | warm natural | roaming long take | wonder |
| Snyder | varies | hard backlight+smoke | crushed bronze desat | ramped slow-mo | myth |

---

## AI-prompt tokens

How to steer Seedance / Kling / Veo / Sora toward each signature. Pair the
**named term** (models are trained on film-discourse text, so named looks land
better than descriptions) with a **plain-language clause** (the mechanism, in case
the name is ignored). Flags note what current models distort or drop.

**General rule:** name the *era + medium + light quality + palette + movement*
together. A bare style name ("film noir") gives a weak, generic result; the stack
gives a strong one. Color grades are the most reliably honored; **specialized
motion looks (step-printing, speed-ramping) and exotic optics (f/0.7 candlelight)
are the least reliable.**

### Whole-look tokens

| Look | Prompt phrasing |
|---|---|
| Film noir | `1940s film noir, black-and-white, single hard key light from the side, deep crushed shadows, venetian-blind shadow across the face, wet reflective street, low angle` |
| 70s New Hollywood | `1970s New Hollywood, telephoto lens, soft warm tungsten light, underexposed shadowed eyes, fine 35mm grain, muted earthy desaturated color, slow zoom` |
| 80s blockbuster | `1980s anamorphic, heavy atmospheric haze, hard backlight rim light, cool blue moonlight against warm tungsten interior, saturated, glossy` |
| Neon-noir | `neon-noir, night city, magenta and cyan neon practical lighting as the key, crushed blacks, wet reflective streets, slow camera, anamorphic flare` |
| Teal-and-orange | `teal and orange color grade, warm orange skin tones, teal cyan shadows and background, high contrast, blockbuster look` |
| Doc / vérité | `cinéma vérité documentary, handheld, available natural light, slight grain, reactive reframing, imperfect focus, naturalistic color` |
| Music video | `music video style, saturated gel lighting, speed-ramped slow motion, bold stylized color, kinetic camera` |

### DP / director tokens

| Auteur | Prompt phrasing |
|---|---|
| Deakins | `Roger Deakins style, single motivated soft light source, deep negative fill, strong graphic silhouette, restrained precise camera, naturalistic but sculpted` |
| Villeneuve | `Denis Villeneuve style, vast hazy monochromatic environment, single dominant hue, tiny figure in negative space, low horizon, slow heavy push-in` |
| Wong Kar-wai / Doyle | `Wong Kar-wai style, step-printed blurred smear motion, saturated neon and tungsten jewel tones, framing through foreground obstructions, intimate handheld` |
| Fincher | `David Fincher style, desaturated green-amber digital, low contrast with clean legible blacks, controlled soft sourcey light, locked-off camera, clinical` |
| Kubrick | `Stanley Kubrick style, one-point perspective symmetry, center-framed corridor, low-angle stare, candlelit natural light, slow zoom` |
| Malick / Lubezki | `Terrence Malick and Emmanuel Lubezki style, natural light at magic hour, wide lens close to subject, roaming continuous handheld, low angle into the sky, sun flares` |
| Snyder | `Zack Snyder style, desaturated crushed-black high-contrast bronze tint, speed-ramped slow motion, hard backlight and smoke, comic-book stylization` |

### Tokens models reliably honor

- **Color-grade names**: `teal and orange`, `desaturated`, `crushed blacks`,
  `sepia`, `bronze tint`, `black-and-white` — graded looks render well.
- **Light quality**: `hard light`, `soft light`, `single source`, `low-key`,
  `high contrast`, `backlight rim`, `neon practical lighting`, `magic hour`,
  `golden hour` — generally respected.
- **Atmosphere**: `haze`, `smoke`, `volumetric light`, `fog`, `wet street
  reflections` — strong, reliable.
- **Palette/era keywords**: `1940s`, `1970s`, `anamorphic`, `35mm grain`,
  `neon-noir`, `film noir` — bias the image correctly.
- **Composition**: `low angle`, `silhouette`, `one-point perspective`,
  `symmetry`, `tiny figure in vast frame` — usually honored.

### Tokens models distort, dilute, or ignore — flag these

- **`step-printing` / Wong Kar-wai smear**: models do **not** reproduce true
  step-printed staccato-blur motion. Approximate with `blurred motion smear, a
  still figure surrounded by a fast-moving blurred crowd, slow shutter` and accept
  it won't be the real thing. (See `motion-framerate.md`.)
- **`speed ramping`**: models render uniform slow-mo or normal speed, not in-shot
  accel/decel. Ask for `slow motion` and ramp in the edit instead.
- **Anamorphic flare / bokeh**: `anamorphic` biases aspect ratio and *sometimes*
  horizontal flare, but oval bokeh and the precise flare streak are unreliable.
- **`f/0.7 candlelight` / extreme shallow DOF by single candle**: models fake
  shallow DOF but won't honor the *physics* (single-candle exposure look). Use
  `lit only by candlelight, very shallow depth of field, warm` and expect
  approximation.
- **Director names alone**: `David Fincher style` etc. give weak/inconsistent
  results — **the mechanism clause does the real steering.** Always pair the name
  with the technical stack.
- **`venetian-blind shadow`**: often rendered as literal blinds in frame rather
  than as a *shadow pattern on the face/wall*. Specify `striped hard shadow cast
  across the face` to force the pattern.
- **Contrast-ratio numbers** (`16:1`): meaningless to models — translate to
  `very high contrast, deep shadows, minimal fill`.
- **Grain/film-stock names** (`Kodak 5254`): the stock number is ignored; use
  `35mm film grain, photochemical texture` instead.

---

### Sources

- [Wikipedia — Film noir](https://en.wikipedia.org/wiki/Film_noir)
- [Filmmakers Academy — Film noir lighting](https://www.filmmakersacademy.com/blog-film-noir-lighting/)
- [No Film School — What is film noir](https://nofilmschool.com/2014/10/peek-through-venetian-blinds-what-film-noir)
- [Tony McKibbin — Wong Kar-wai (step-printing)](https://tonymckibbin.com/article/wong-kar-wai.html)
- [The Cinema Archives — Chungking Express step printing](https://thecinemaarchives.com/2021/07/26/chungking-express-1994-kar-wai-wong/)
- [StudioBinder — Newton Thomas Sigel / Drive](https://www.studiobinder.com/blog/newton-thomas-sigel-drive-movie-cinematography/)
- [No Film School — neon as a character](https://nofilmschool.com/films-where-neon-lights-are-a-character)
- [PetaPixel — orange & teal look](https://petapixel.com/2017/02/23/orange-teal-look-popular-hollywood/)
- [Morphic — teal and orange](https://morphic.com/ai-glossary/Teal-and-Orange)
- [Quora — colorist on teal/orange and skin](https://www.quora.com/Color-Grading-Is-the-trend-for-orange-and-teal-digital-colouring-in-films-likely-to-change-any-time-soon)
- [VashiVisuals — David Fincher into the darkness](https://vashivisuals.com/david-fincher-into-the-darkness-2/)
- [Variety — Revenant natural light (Lubezki)](https://variety.com/2015/artisans/production/the-revenant-cinematography-emmanuel-lubezki-1201661435/)
- [Screen Daily — Lubezki on The Revenant](https://www.screendaily.com/awards/emmanuel-lubezki-on-the-gruelling-shoot-of-the-revenant/5098541.article)
- [Neil Oseman — Barry Lyndon f/0.7 lenses](https://neiloseman.com/barry-lyndon-the-full-story-of-the-famous-f0-7-lenses/)
- [DPReview — Kubrick's Zeiss Planar 50mm f/0.7](https://www.dpreview.com/news/8390711699/stanley-kubricks-rare-zeiss-planar-50mm-f0-7-barry-lyndon-lens-now-in-zeiss-museum-of-optics)
- [No Film School — 8 iconic film color grades (Snyder "the Crush")](https://nofilmschool.com/iconic-film-color-grades)
- [Grokipedia — Larry Fong](https://grokipedia.com/page/Larry_Fong)
