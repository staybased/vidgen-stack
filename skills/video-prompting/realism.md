# Realism spine — the physical-capture stack

The single biggest lift in photoreal AI video is to stop describing a *picture*
and start describing a **physical camera capturing a physical world** — then add
back the **imperfection** real footage always has. The "AI tell" is the absence
of imperfection: too smooth, too symmetric, too clean, too floaty.

This spine is **genre-agnostic**. It applies under every `genre-packs.md` pack
(yes, even claymation — stop-motion is a *real* camera shooting *real* clay).
The packs change the aesthetic vocabulary; this spine stays constant.

## The nine axes (priority order)

Front-load the high-impact ones; you rarely need all nine in one prompt.

| # | Axis | What to specify | Token menu |
|---|---|---|---|
| 1 | **Capture** | a real camera + lens + optics | `shot on ARRI Alexa 35 / RED / 16mm film`, `35mm / 50mm / 85mm`, `anamorphic`, `T2.8`, `shallow depth of field`, `Kodak 2383 / Vision3 emulation`, `fine 35mm grain` |
| 2 | **Motivated light** | a *plausible source* + direction + quality + Kelvin + ratio | `single 5600K window source camera-left`, `soft falloff`, `deep negative fill`, `practical lamps in frame`, `hard noon`, `golden-hour backlight`, `low-key 4:1 contrast` |
| 3 | **Lens artifacts** | the "real glass" imperfections | `subtle lens flare`, `chromatic aberration`, `vignette`, `focus breathing`, `natural motion blur`, `shallow bokeh with cat-eye edges` |
| 4 | **Camera weight** | cameras have mass — never drone-perfect | `handheld micro-jitter`, `subtle gimbal float`, `dolly with real parallax`, `slow push-in`, `operator breathing` |
| 5 | **Micro-motion & physics** | secondary motion sells "alive" | `breath rising and falling`, `stray hairs lifting in the breeze`, `cloth settling with weight`, `contact and friction`, `weight transfer`, `fabric inertia` |
| 6 | **Skin & face** | the uncanny-valley killer | `visible pores`, `subsurface scattering`, `facial asymmetry`, `eye catchlights`, `micro-saccades and natural blinks`, `faint sweat sheen`, `peach-fuzz`, `skin redness at the nose/ears` |
| 7 | **Materials** | surfaces should show history | `wear and grime`, `scuffs`, `specular highlights`, `fingerprints`, `fabric pilling`, `oxidation`, `dust settled in seams` |
| 8 | **Atmosphere & depth** | air + layered space | `heat haze`, `fine airborne dust`, `volumetric light`, `distinct foreground / midground / background`, `background life (extras, movement)`, `depth fog` |
| 9 | **Restrained grade** | film color science, *not* oversaturated | `filmic contrast`, `gentle highlight roll-off`, `muted saturation`, `slight halation`, `film emulation` not `vibrant/HDR/punchy` |

## Named vocabulary banks (use real terms — models pattern-match them)

Precise named gear/stock/technique beats generic adjectives. Lens/aperture
terms work as *style cues* (the model isn't computing real optics) but reliably
bias toward a cinematic look. Pull and mix per shot.

**Cameras (look implied):** `ARRI Alexa 35` (feature default, gentle highlight
roll-off) · `ARRI Alexa 65` (large-format, epic scale, shallow planes) · `Sony
Venice 2` (full-frame, clean, cooler science) · `RED V-Raptor` (crisp modern
digital) · `65mm / IMAX` (Nolan grandeur) · `Super-16` (grainy organic indie) ·
`Super-8` (heavy grain, gate weave, nostalgic) · `35mm film` (classic
photochemical).

**Lenses (character implied):** `Cooke anamorphic` (warm, flattering skin) ·
`Panavision C-series anamorphic` (vintage oval bokeh, blue horizontal flare) ·
`Zeiss/ARRI Master Primes` (clinically sharp, neutral — Deakins/Villeneuve) ·
`Zeiss Super Speeds` (vintage, gentle glow) · `Helios 44-2` (swirly bokeh) ·
`Angénieux Optimo zoom` (smooth neutral).

**Film stocks / grades (what they give):** `Kodak Vision3 500T` (~10.8-stop
latitude, near-invisible grain) · `Vision3 250D` (clean daylight, great skin) ·
`Kodak Portra 400` (warm, spectacular skin) · `Ektachrome` (punchy cool
saturated) · `Fuji Eterna 250D` (warm, smooth night/tungsten skin) · `Kodak 2383
print emulation` (standard filmic print) · `bleach bypass / silver retention`
(desaturated, raised contrast, metallic — war/noir/thriller) · `Technicolor
3-strip` (hyper-saturated primaries, retro) · `teal-and-orange` (warm skin vs
cool shadow, modern blockbuster).

**Lighting setups (named):** `Rembrandt key` (triangle on shadow cheek) ·
`chiaroscuro` (low-key high-contrast) · `butterfly/Paramount` · `soft top-light`
· `kicker/rim` · `motivated practicals` (lamps/neon/windows/firelight in frame).
**Kelvin:** 1800K candle · 3200K tungsten · 4300K mixed/street · 5600K daylight ·
6500K overcast · 10000K+ blue hour. **Contrast ratios:** 2:1 soft (comedy/
romance) · 4:1 medium · 8:1 dramatic · 16:1 hard low-key (noir/horror).

## The realism suffix (drop-in)

Append after your shot's STYLE layer, before STABILITY:

> *…shot on ARRI Alexa 35, 35mm anamorphic, T2.8, shallow depth of field, Kodak
> 2383 grade, fine grain. Visible skin pores and subsurface scattering, natural
> facial asymmetry, eye catchlights, peach-fuzz, faint sweat sheen. Handheld with
> subtle float, real parallax, natural motion blur. Heat haze and fine airborne
> dust, layered depth. Restrained filmic contrast, gentle halation.*

## Anti-AI negative block

> *no waxy or plastic skin, no airbrushed smoothness, no over-symmetry, no
> mannequin stare, no morphing, no warped hands, no extra fingers, no flicker, no
> oversaturation, no floating/weightless motion, no CGI sheen.*

## Match the detail to the subject

The skin-and-face detail above is for people. On a dog, a jar or a valley it
produces human anatomy where none belongs. Keep the shared base and swap the
detail line by what is on screen.

**Base, every subject:** *Real parallax, natural motion blur. Restrained filmic
contrast, gentle halation.*
**Base negatives:** *no airbrushed smoothness, no morphing, no flicker, no
oversaturation, no floating weightless motion, no CGI sheen.*

| Subject | Detail line | Negatives to add |
|---|---|---|
| Person | Visible skin pores and subsurface scattering, natural facial asymmetry, eye catchlights, peach-fuzz, faint sweat sheen | no waxy or plastic skin, no over-symmetry, no mannequin stare, no warped hands, no extra fingers |
| Animal | Detailed coat and fur texture, wet nose and natural eye moisture, true-to-species anatomy and movement | no human hands, no anthropomorphic features, no warped limbs, no extra legs |
| Product | True material reflectance and microtexture, crisp accurate labels and edges, realistic specular highlights and contact shadows | no warped or melted edges, no garbled text or logos, no impossible reflections, no distorted geometry |
| Landscape | Natural atmospheric depth and haze, realistic light falloff, true-to-life scale and weathering | no warped horizon, no blown-out windows, no impossible architecture, no bent straight lines |
| Graphic or logo | none; skip the realism layer | no warped text, no jpeg artifacts |
| Anything else | Lifelike surface texture and material detail, true-to-life light response | no warped geometry, no garbled text |

For a product, landscape or graphic, also drop framing words that assume a
body ("chest and head", "waist up").

## Dial it per axis — don't max everything

Realism is *believable*, not *maximal*. Push the axes that match the shot:

- **Talking-head / confessional** → axes 2, 6, 4 (light + skin + camera weight). Skip atmosphere.
- **B-roll / landscape** → axes 1, 8, 9 (capture + atmosphere + grade). Skip skin.
- **Product macro** → axes 1, 3, 7 (capture + optics + materials).
- **Action** → axes 4, 5, 8 (camera weight + physics + atmosphere/debris).

Over-stuffing every axis bloats the prompt and the model drops tokens (see
SKILL.md "ignores half the prompt"). 4–6 strong tokens per relevant axis beats
20 weak ones.

## Worked before/after

> ❌ *"Beautiful woman arriving at a villa, sunset, cinematic."*

> ✅ *"Shot on ARRI Alexa 35, 40mm anamorphic, T2.8 — a woman in a wet-silk slip
> dress steps from a vintage jeep onto a crushed-shell driveway, golden-hour
> backlight rimming her hair, soft bounce fill on her face. Visible skin pores
> and subsurface scattering, faint sweat sheen, stray hairs lifting in the
> breeze. Handheld with subtle float, slow push-in, real parallax. Palm fronds
> drift in foreground bokeh; heat haze and fine dust hang in the air. Kodak 2383
> grade, gentle anamorphic flare. No plastic skin, no over-symmetry, no morphing."*

Same subject — the second reads as *footage* because it has a camera, motivated
light, physics, and imperfection.

---
*This spine is the universal layer. For genre look on top of it, see
`genre-packs.md`. For per-model token quirks, see `models.md`.*
