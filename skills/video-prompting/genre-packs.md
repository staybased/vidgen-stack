# Genre / style packs

A pack is a **swappable token set** that bends the universal `realism.md` spine
toward a genre. The spine (real camera, motivated light, physics, imperfection)
stays constant; the pack supplies the *aesthetic* vocabulary — optics, light
mood, camera energy, world materials, grade, and reference look.

**How to use:** write the shot with the SKILL.md formula → append the pack's
**ready suffix** in the STYLE slot → merge the pack **negatives** into STABILITY.
For photoreal genres, the realism spine rides underneath. For **claymation**, the
pack *replaces* the human-skin part of the spine with clay-material realism (it's
still a real camera on a real miniature set).

Runnable mirror: `studio/pipeline/packs.py` (this repo)
(`pack_suffix(name)`, `pack_negatives(name)`, `list_packs()`), wired into
`prompt.py --pack <name>`. Keep this file and `packs.py` in sync.

---

## Fantasy / epic  · Seedance `genre=epic`

- **Capture/optics:** ARRI Alexa 65, 40mm anamorphic, deep focus, T2.8, Vision3 emulation
- **Light:** volumetric god-rays, motivated torch/firelight, soft misted backlight, warm key with deep cool shadows
- **Movement:** slow majestic crane, sweeping dolly, deliberate parallax, locked epic wides
- **World/materials:** weathered armor and layered cloth with real weight, drifting mist, embers and dust motes, vast scale, mossed stone
- **Grade:** rich painterly teal-and-amber, filmic contrast, gentle halation
- **Reference:** Deakins / WETA epic-fantasy cinema; *LOTR*, *Elden Ring* cinematics
- **Negatives:** no plastic armor, no floating cloth, no video-game CGI sheen, no flat lighting, no cartoon proportions

> **Suffix:** *Epic fantasy. Shot on ARRI Alexa 65, 40mm anamorphic, deep focus, Vision3 grade. Volumetric god-rays and motivated firelight, drifting mist, embers and dust motes. Weathered armor and heavy layered cloth with real weight. Slow majestic crane with deep parallax, vast scale. Rich painterly teal-and-amber, gentle halation.*

---

## Action / blockbuster  · Seedance `genre=action`

- **Capture/optics:** ARRI Alexa 35, 32mm anamorphic, fast shutter for crisp motion (or motion blur on whips), strong anamorphic flares
- **Light:** hard directional sun or harsh practicals, high-contrast, rim-lit silhouettes, sparks as light sources
- **Movement:** kinetic handheld, whip-pans, snap zooms, tracking run-and-gun, Dutch angles, fast push-ins
- **World/materials:** debris, dust hits, sparks, shattering glass, sweat and grime, practical squibs, shaking impacts
- **Grade:** teal-and-orange or bleach-bypass, crushed blacks, punchy contrast
- **Reference:** Stahelski (*John Wick*), Greengrass, George Miller (*Fury Road*)
- **Negatives:** no weightless motion, no clean untouched surfaces, no floaty slow-mo unless asked, no CGI debris sheen, no flat lighting

> **Suffix:** *Action blockbuster. Shot on ARRI Alexa 35, 32mm anamorphic, crisp fast shutter, strong anamorphic flares. Hard directional light, high contrast, rim-lit silhouettes. Kinetic handheld with whip-pans and real parallax; debris, sparks, dust hits, sweat and grime. Teal-and-orange bleach-bypass grade, crushed blacks.*

---

## Horror / thriller  · Seedance `genre=horror`

- **Capture/optics:** 35mm film, 40mm spherical, shallow focus, heavier grain, slight gate weave
- **Light:** low-key single motivated source, deep negative fill, pools of darkness, cold practicals, underexposed
- **Movement:** slow creeping dolly, locked-off held too long, subtle handheld unease, delayed reveals
- **World/materials:** damp surfaces, peeling decay, condensation, dust in light beams, desaturated palette
- **Grade:** desaturated, green-cyan shadow cast, lifted-then-crushed blacks, heavy grain
- **Reference:** Fincher, Robert Eggers, *Hereditary* / A24 dread
- **Negatives:** no bright even lighting, no high-key, no clean palette, no fast cuts, no comic energy

> **Suffix:** *Horror / thriller. 35mm film, 40mm spherical, shallow focus, heavy grain. Low-key single motivated source, deep negative fill, pools of darkness, cold underexposed practicals. Slow creeping dolly held too long, subtle unease. Damp decaying surfaces, dust drifting in the light beam. Desaturated green-cyan grade.*

---

## Sci-fi / cyber  · Seedance `genre=auto` (use `action` for kinetic scifi)

- **Capture/optics:** Alexa 35, 35mm anamorphic, strong blue/purple lens flares, shallow DOF, clean or grimy per tone
- **Light:** hard neon practicals, volumetric haze, motivated screen-glow, color-separated key/fill (cyan vs magenta), wet reflective surfaces
- **Movement:** smooth controlled dolly + drone for scale, micro-jitter handheld for grit, slow reveals
- **World/materials:** brushed metal, holographic UI glow, rain-slick streets, steam, sterile lab whites or industrial grime
- **Grade:** cyan-magenta split-tone, deep blacks, neon bloom, slight chromatic aberration
- **Reference:** Villeneuve (*Blade Runner 2049*, *Dune*), *Ghost in the Shell*
- **Negatives:** no flat daylight, no warm cozy tones, no cluttered randomness, no plastic CGI, no over-bright UI

> **Suffix:** *Sci-fi. Shot on ARRI Alexa 35, 35mm anamorphic, blue-purple flares, shallow DOF. Hard neon practicals and volumetric haze, motivated screen-glow, cyan-vs-magenta color separation, rain-slick reflective surfaces. Controlled dolly with subtle drone scale. Cyan-magenta split-tone grade, deep blacks, neon bloom.*

---

## Claymation / stop-motion  · Seedance `genre=auto`

Realism here means **physical stop-motion**, not photoreal humans. The spine's
skin/subsurface tokens are *replaced* by clay-material realism; everything else
(real camera, motivated light, miniature set physics) still applies.

- **Capture/optics:** macro lens on a miniature set, tilt-shift shallow focus, slight handmade focus wobble, **12fps stop-motion stutter** (not smooth 24/60)
- **Light:** soft practical tabletop key, warm tungsten, gentle shadows, small-scale falloff
- **World/materials:** matte modeling-clay surfaces with **visible thumbprints, fingerprints, sculpt seams and tool marks**, slightly uneven shapes, felt/fabric textures, handmade props
- **Movement:** small incremental stop-motion moves, slight jitter between frames, deliberate slightly-stiff motion, miniature parallax
- **Grade:** warm, soft, storybook contrast, gentle film grain
- **Reference:** Aardman (*Wallace & Gromit*), Laika (*Coraline*), classic Rankin/Bass
- **Negatives:** no smooth 60fps motion, no photoreal skin, no glossy plastic, no CGI-clean surfaces, no perfect symmetry, no liquid morphing
- **Realism override (skin axis):** matte clay with thumbprints and sculpt seams — *not* pores/subsurface/sweat.

> **Suffix:** *Claymation stop-motion. Macro lens on a miniature handmade set, tilt-shift shallow focus, 12fps stop-motion stutter with slight frame-to-frame jitter. Soft warm tungsten tabletop key. Matte modeling-clay characters with visible thumbprints, sculpt seams and tool marks, slightly uneven handmade shapes, felt and fabric textures. Small incremental stop-motion moves. Warm storybook grade, gentle grain.*

---

## LEGO / brick-built  · Seedance `genre=comedy`

Material pack — realism flips from skin to **plastic brick**.

- **Capture/optics:** macro toy photography on a miniature brick set, tilt-shift shallow focus, slight brickfilm stop-motion stutter
- **Light:** bright even key, glossy specular highlights on plastic
- **Movement:** small stop-motion increments, snappy minifigure poses
- **World/materials:** ABS-plastic bricks, stud-and-tube connections, mold seams, modular studded architecture, minifigure cylindrical hands + printed faces
- **Grade:** saturated playful primary colors
- **Reference:** *The LEGO Movie*, brickfilm
- **Negatives:** no photoreal skin, no organic curves, no cloth physics, no melting

> **Suffix:** *LEGO brick-built world. Macro toy photography on a miniature brick set, tilt-shift shallow focus, slight brickfilm stop-motion stutter. Bright even key with glossy specular highlights on plastic. Minifigure characters with cylindrical hands and printed faces, modular studded brick architecture. Playful saturated primary colors. Glossy ABS-plastic with visible stud connections and mold seam lines, toy scale.*

## Paper-craft / cut-paper  · Seedance `genre=auto`

Material pack — realism flips to **folded paper**.

> **Suffix:** *Paper-craft animation. Layered cut-paper and folded origami forms, visible paper grain, fold creases and torn edges, soft drop-shadows between stacked layers, tabletop macro with shallow focus, gentle stop-motion stutter. Soft warm key, storybook palette.*
> Reference: cut-paper stop-motion. Negatives: no photoreal skin, no smooth 3D, no glossy plastic.

## Anime / cel  · Seedance `genre=auto`

Animation pack — realism flips to **2D cel**.

> **Suffix:** *Japanese anime, hand-drawn cel animation. Clean ink linework, flat cel shading with crisp light/shadow boundaries, painterly background art, expressive large eyes, dramatic speed-lines on motion, limited-frame timing. Vivid harmonious palette, soft highlight bloom.*
> Reference: Ghibli, Makoto Shinkai, Ufotable. Negatives: no photorealism, no 3D render, no skin pores, no live-action.

## Pixar-style 3D  · Seedance `genre=comedy`

Animation pack — realism flips to **stylized CG**.

> **Suffix:** *Stylized 3D animated feature, Pixar/DreamWorks look. Appealing exaggerated character proportions, soft rounded forms, warm cinematic key with soft global illumination and gentle subsurface, polished but tactile surfaces, shallow depth of field, expressive performance.*
> Reference: Pixar, DreamWorks, Illumination. Negatives: no photoreal humans, no live-action, no flat 2D, no uncanny valley.

## Pixel-art / 16-bit  · Seedance `genre=auto`

Animation pack — realism flips to **sprite grid**.

> **Suffix:** *16-bit pixel-art animation. Limited retro palette, chunky visible pixels, ordered dithering, crisp sprite silhouettes, parallax-scrolling backgrounds, low-framerate sprite motion, glowing CRT-style highlights.*
> Reference: SNES/Genesis era, modern pixel indies. Negatives: no photorealism, no anti-aliasing, no 3D render, no high-res detail.

## Film noir (B&W)  · Seedance `genre=noir`

Photoreal — keeps the realism spine.

> **Suffix:** *Classic 1940s film noir, high-contrast black and white. Hard low-key light, deep shadows, venetian-blind shadow patterns, cigarette-smoke haze, wet city streets, dramatic chiaroscuro. 35mm film grain, vignette.*
> Reference: Welles, Wilder. Negatives: no color, no high-key, no modern look, no clean digital sheen.

## Wes Anderson  · Seedance `genre=comedy`

Photoreal — keeps the realism spine.

> **Suffix:** *Wes Anderson style. Perfectly symmetrical centered composition, flat head-on framing, deliberate snap-zoom and whip-pan, pastel storybook palette, meticulous production design, deadpan staging, even soft light.*
> Reference: *Grand Budapest Hotel*. Negatives: no off-center chaos, no handheld shake, no dark grime, no muddy color.

## Spaghetti western  · Seedance `genre=drama`

Photoreal — keeps the realism spine.

> **Suffix:** *Spaghetti western. Sun-baked desert vistas, dusty haze, extreme wide landscapes cut against tight squinting close-ups, anamorphic, hard noon sun, warm amber-and-dust grade, 35mm grain, slow deliberate tension.*
> Reference: Sergio Leone. Negatives: no modern elements, no cool blue grade, no clean air, no neon.

## 80s synthwave / VHS  · Seedance `genre=auto`

Photoreal base + analog artifacts — keeps the spine under the VHS look.

> **Suffix:** *1980s retro-futurism, synthwave. Neon magenta-and-cyan glow, VHS scanlines and chromatic aberration, analog grain and tracking artifacts, hazy backlit smoke, chrome and sunset gradients, soft anamorphic flares.*
> Reference: *Drive*, *Stranger Things*, *Miami Vice*. Negatives: no modern clean digital, no neutral daylight, no 4K crispness.

## Nature documentary  · Seedance `genre=drama`

Photoreal — keeps the realism spine.

> **Suffix:** *BBC-style nature documentary. Epic wildlife cinematography, long telephoto lens with compressed depth, pristine golden-hour natural light, slow-motion animal motion, vast establishing drone vistas, crisp detail, rich naturalistic grade.*
> Reference: *Planet Earth*, Attenborough. Negatives: no stylization, no artificial light, no cartoon, no oversaturation.

## Batch 2 packs (research-sourced, 2026-06-19)

Condensed — each is a swappable suffix on the spine. `M` = material/animation
(carries a `realism` override replacing human-skin tokens); `P` = photoreal
(inherits the spine); `S` = director signature (photoreal). All carry per-pack
**anti-style negatives** (negate the look you bend away from). Full token strings
live in `packs.py`.

**Photoreal genres/moods (P):**
- **neonnoir** (`noir`) — color noir: rain-slick neon streets, magenta-cyan practicals, Wong Kar-wai × Blade Runner. *Complements desaturated B&W `noir`.*
- **steampunk** (`epic`) — brass-and-copper Victorian machinery, gears/rivets, gaslamp glow, steam.
- **gothic** (`horror`) — cathedral chiaroscuro, candle+moonlight, 16:1 low-key dread.
- **analoghorror** (`horror`) — degraded VHS found-footage, tracking errors, liminal realism. *Broadcast-degraded, not cinematic horror.*
- **tiltshift** (`auto`) — miniature/diorama selective-focus, toy-world high angle.
- **dronefpv** (`action`) — sweeping FPV dive/orbit, ground-rush, epic reveal.
- **fashionfilm** (`epic`) — haute-couture editorial, slow-mo fabric, sculptural hard light.

**Animation / illustrated (M):**
- **watercolor** (`drama`) — wet-on-wet washes, paper grain, hand-painted.
- **comic** (`action`) — ink outlines, Ben-Day halftone, pop-print, motion lines.
- **ukiyoe** (`drama`) — Japanese woodblock, flat color planes, carved grain, washi.
- **ghibli** (`drama`) — hand-drawn 2D film, watercolor backgrounds, pastel, quiet wonder. *Distinct from flat `anime`.*

**Material / toy (M):**
- **feltcraft** (`comedy`) — needle-felt wool puppets, fiber+thread texture, 12fps stutter.

**Director / DP signature (S):**
- **deakins** (`drama`) — Alexa + Master Primes, single motivated key, vanta-black shadows, restrained naturalism. *(Blade Runner 2049, 1917)*
- **fincher** (`noir`) — clinical locked-off, desaturated green-amber, deep focus, cold unease. *(Se7en, Gone Girl)*
- **villeneuve** (`epic`) — Alexa 65 large-format, cold earth tones vs incandescent, monumental scale, haze. *(Dune, Sicario)*
- **kubrick** (`epic`) — one-point symmetry, wide deep focus, candlelit practicals, slow zoom. *(2001, The Shining)*
- **nolan** (`action`) — 65mm/IMAX, practical effects, documentary handheld, grounded, minimal CGI. *(Dunkirk, Oppenheimer)*
- **snyder** (`action`) — desaturated-vivid, blue-vs-orange, speed-ramp slow-mo, hard rim, backlit haze. *(300, Man of Steel)*

## Commercial packs  · Seedance `genre=commercial`

For products, food and brand graphics. These replace the human-skin realism
detail; do not add skin or face wording to them.

### Product hero
**Suffix:** *Clean studio product commercial. Seamless sweep backdrop, soft
boxlight key with controlled speculars and gentle gradient falloff, crisp macro
detail, shallow depth of field, premium glossy finish, accurate label and true
material color, tasteful contact shadow.*
**Negatives:** *no warped or melted edges, no garbled text or logos, no
impossible reflections, no cluttered background, no human skin texture.*

### Food / tabletop
**Suffix:** *Appetizing food commercial, warm directional key with soft fill,
glossy fresh highlights, rising steam and condensation beads, shallow macro
focus, clean styled tabletop, rich saturated natural food color.*
**Negatives:** *no plastic or fake food, no garbled text, no messy spills, no
human skin texture, no unappetizing grey tones.*

### Logo / motion-graphic
**Suffix:** *Sleek motion-graphic brand reveal, clean negative space, controlled
gradient lighting, crisp geometric forms, smooth premium animation, minimal
high-end finish.*
**Negatives:** *no warped text, no jpeg artifacts, no clutter, no photoreal
skin, no busy background.*
No realism spine and no 35mm capture line on this one: it is a graphic, not a
photograph.

## Choosing & combining

- **One pack per shot.** Mixing two genres usually gets neither (same rule as one
  action per clip).
- Packs set the *look*; the SKILL.md formula still owns subject, action, and
  consistency (i2v seed + anchor work identically under any pack).
- For a recurring character in a genre, lock the i2v seed *in that genre's style*
  first, then reuse it across shots.
- Seedance's `genre` param reinforces the pack but doesn't replace the tokens —
  set both. Veo/Sora/Kling have no genre param; the suffix carries the whole look.

---
*Spine: `realism.md`. Per-model quirks: `models.md`. Craft formula: `SKILL.md`.*
