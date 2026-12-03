# Acoustics from Geometry — the spine, with the math

Reverb is **derived, not chosen.** Feed the room's dimensions and surface
materials into the Sabine equation and you get RT60; map RT60 + size + materials to
the character words that ship and to the local reverb params. Everything here is
what `templates/room-acoustics.py` computes — read this to verify the numbers or
hand-compute a room.

## 0. The variables (metric throughout)

| Symbol | Meaning | From |
|---|---|---|
| `V` | room volume (m^3) | dimensions: L * W * H |
| `S` | total interior surface area (m^2) | dimensions: sum of all faces |
| `S_n` | area of surface n (m^2) | per-face from dims |
| `alpha_n` | absorption coefficient of surface n's material (0-1) | the table below |
| `abar` | area-weighted mean absorption = sum(S_n*alpha_n)/S | computed |
| `A` | total absorption (metric sabins) = sum(S_n*alpha_n) = S*abar | computed |

## 1. The Sabine equation (+ when to use Eyring)

```
  RT60 = 0.161 * V / A  =  0.161 * V / (S * abar)        [Sabine]
```

The constant 0.161 = 55.3 / c at ~20 C air. Sum each surface's area times its
material absorption, divide into the volume. **Fully scriptable from dims + a
materials map.**

Sabine **overestimates** RT60 as `abar` rises (it predicts a nonzero tail even for
a 100%-absorptive room). For dead/treated rooms use the **Eyring** correction:

```
  RT60 = 0.161 * V / (-S * ln(1 - abar))                 [Eyring, abar >= 0.2]
```

Rule: pick **Eyring when `abar` >= 0.2** (carpeted bedrooms, padded studios), else
**Sabine** (stone, concrete, glass — live rooms where the two nearly agree). Same
`V`, `S`, `alpha` inputs feed both.

## 2. Frequency dependence (RT60 is a curve, not one number)

Absorption varies per octave band, so compute RT60 per band at
**125 / 250 / 500 / 1k / 2k / 4k Hz**. For a single headline "decay" value, report
the **500 Hz-1 kHz mid-band** RT60 (the perceptual reference). For **brightness**,
compare the 2k-4k band RT60 against the 125-250 band: highs ringing on = bright;
highs gone first = dark. Hard rooms keep highs (bright); soft rooms lose highs
fastest (dark).

## 3. Absorption-coefficient table (alpha per band [125,250,500,1k,2k,4k] Hz)

Read materials FROM `production-design` (the location plate); do not invent them
here. Realistic published ranges:

| Material | 125 | 250 | 500 | 1k | 2k | 4k | Note |
|---|---|---|---|---|---|---|---|
| stone (rough wall/floor) | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.05 | very reflective, bright, long |
| smooth concrete | 0.10 | 0.05 | 0.06 | 0.07 | 0.09 | 0.08 | reflective |
| rough/unpainted concrete block | 0.36 | 0.44 | 0.31 | 0.29 | 0.39 | 0.25 | porous, fairly absorptive |
| brick (unglazed) | 0.03 | 0.03 | 0.03 | 0.04 | 0.05 | 0.07 | reflective |
| marble / glazed tile / terrazzo | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | near-perfect reflector |
| plaster on lath | 0.14 | 0.10 | 0.06 | 0.05 | 0.04 | 0.04 | mostly reflective |
| gypsum board on studs | 0.29 | 0.10 | 0.06 | 0.05 | 0.04 | 0.04 | panel resonance eats bass |
| wood parquet on concrete | 0.04 | 0.04 | 0.07 | 0.06 | 0.06 | 0.07 | reflective |
| solid wood door | 0.10 | 0.07 | 0.05 | 0.04 | 0.04 | 0.04 | reflective |
| glass, small pane | 0.04 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | reflective |
| glass, large 6mm plate | 0.18 | 0.06 | 0.04 | 0.03 | 0.02 | 0.02 | bass loss from flex |
| heavy carpet on pad | 0.08 | 0.24 | 0.57 | 0.69 | 0.71 | 0.73 | broadband absorber |
| thin carpet on slab | 0.01 | 0.02 | 0.06 | 0.15 | 0.25 | 0.45 | kills highs -> dark |
| heavy draped velour curtains | 0.14 | 0.35 | 0.55 | 0.72 | 0.70 | 0.65 | mid/high heavy |
| bedding (mattress/duvet) | 0.10 | 0.30 | 0.50 | 0.62 | 0.66 | 0.62 | soft |
| water surface / pool | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 | near-total reflector |
| **open roof / missing wall (aperture)** | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | see Open-air below |
| people/audience | high (added as sabins per person) | | | | | | shortens RT60 directly |

## 4. Open-air / missing-wall handling (a real signature)

An open roof or missing wall is an **APERTURE, not a perfect absorber.** If you
modeled the sky as a full surface with alpha = 1.0, the open footprint would
dominate the absorption budget and wrongly predict a near-dead room. In reality,
most energy reflects off the tall enclosing stone many times before the straight-up
component escapes — so a roofless stone courtyard still rings ~1.5-2.5 s, but
**drier-upward** than a sealed hall of the same size (~3-4 s). Model the aperture
with an **effective escape coefficient ~0.3** (strictly the loss scales with the
solid angle the opening subtends; 0.3 is the practical value). The contrast
between the open courtyard and a hypothetical roofed version of it IS the
open-vs-roofed acoustic signature — name it.

## 5. Size -> pre-delay + decay (scriptable)

Bigger room (walls farther apart) = LONGER pre-delay AND longer RT60 tail:

```
  pre-delay_ms ~= (2 * d / 343) * 1000     d = source-to-nearest-reflective-wall (m)
```

A 1.5 m bedroom wall -> ~9 ms; an 8 m courtyard wall -> ~47 ms; a 30 m wall ->
~175 ms. Smaller room = shorter pre-delay + shorter tail. The pre-delay is the gap
before the first reflection — the ear's primary size cue.

## 6. Materials -> brightness / dryness (scriptable)

- **Brightness** = high-band (2k/4k) reflectivity. Hard/smooth surfaces preserve
  highs -> bright reverb. Soft/porous lose highs first -> dark.
- **Dryness / absorption** = overall `abar`. High `abar` -> short, dead, dry; low
  `abar` -> live, reflective. Two scalar descriptors, both from the same map.

## 7. Early reflections + slap-back

Early reflections (the first discrete echoes off near surfaces, ~5-50 ms after the
dry sound, before the diffuse tail) let the ear sense room size and shape. QUIETER
early reflections -> the room reads LARGER. A distinct single **slap-back** (one
strong reflection ~70+ ms off a far parallel hard wall — courtyard, canyon,
hallway) is the signature of a large hard room; render it as a discrete delay tap,
not just diffuse reverb. In ffmpeg: early reflections / slap = `aecho` taps; the
diffuse tail = `afir` convolution (or `aecho` with a long decay).

## 8. Two contrasting worked rooms (reproduce these)

### Stone temple courtyard — 20 m (E-W) x 16 m (N-S) x 4 m, open roof

- `V` = 20*16*4 = **1280 m^3**
- Surfaces: stone floor 320 m^2, four stone walls 2*(20+16)*4 = 288 m^2, open sky
  320 m^2 (aperture). `S` = **928 m^2**.
- `abar` (mid) = (320*0.03 + 288*0.03 + 320*0.30) / 928 ~= **0.123** -> Sabine.
- RT60 mid = 0.161 * 1280 / (928 * 0.123) ~= **1.80 s.**
- Character: large room / hall, **bright** (highs ring on), moderately live,
  pre-delay ~47 ms, **slap-back yes** (~distinct far-wall echo). A SEALED stone
  hall of the same dims (swap the aperture for stone, abar ~0.03) computes ~7 s —
  far longer: that is the roof's worth of reverb.

### Carpeted bedroom — 4 m x 4 m x 2.5 m, sealed

- `V` = 4*4*2.5 = **40 m^3**
- Surfaces: carpet-on-pad floor 16, gypsum walls ~56, plaster ceiling 16, curtains
  6, bedding 8. `S` ~= **102 m^2**.
- `abar` (mid) ~= **0.20** -> Eyring.
- RT60 mid = 0.161 * 40 / (-102 * ln(1 - 0.20)) ~= **0.26 s.**
- Character: tiny / dead, dark (highs absorbed first), pre-delay ~9 ms, no slap.

**The contrast:** ~1.8 s bright + slap vs ~0.26 s dark + dead — a ~7x decay swing
and opposite brightness. That numerical gap is exactly what makes the two sets
sound like different worlds, and it falls straight out of dims + materials.

## 9. The payoff — match dialogue to the computed RT60

AI/recorded dialogue is generated/recorded **dry**. To make it belong in the set,
convolve it with the room's impulse response (or apply reverb tuned to the computed
RT60 + pre-delay) so the voice carries the SAME tail + brightness the geometry
implies. A dry voice in a 1.8 s bright courtyard reads as fake; matching it makes
it real. Reverb-match ONLY the diegetic layer; leave score/VO dry + centered.
