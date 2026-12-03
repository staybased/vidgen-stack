# Color-grade layer

A **composable color overlay** — tint, palette relationship, contrast, saturation
— that folds onto a genre/director pack's STYLE suffix WITHOUT re-stating
camera/lens/light. **One color overlay per prompt** (stacking two grades averages
to mush). Front-load it; keep it ~6–10 words. This is a separate axis from the
genre pack and the director-signature pack — it *composes* with them.

Sourced from a colorist research sweep (2026-06-19).

| Name | Promptable token string (color/grade only) | Reference | Pairs with |
|---|---|---|---|
| **Teal & orange** | `teal-pushed shadows, warm amber skin, complementary contrast, glossy highlights` | Sonnenfeld / blockbuster | action, scifi, hero |
| **Bleach bypass** | `bleach bypass, desaturated, crushed inky blacks, harsh silver highlights, heavy contrast, slight cyan` | Se7en, Saving Private Ryan | war, horror, thriller |
| **Three-strip Technicolor** | `three-strip Technicolor, ultra-saturated primary reds greens golds, high contrast, glossy surreal vibrance` | Wizard of Oz | fantasy, musical, retro |
| **Two-strip Technicolor** | `two-strip Technicolor, red-orange and teal-green only, no true blue, soft vintage saturation` | early-30s color | retro, period, dreamy |
| **Wes Anderson pastel** | `flat pastel palette, cotton-candy pink, butter yellow, regal purple, low contrast, storybook tones` | Grand Budapest | whimsy, comedy, editorial |
| **Blade Runner 2049** | `amber-orange haze exteriors, blue-green slate city tones, neon magenta accents, off-white desaturated midtones, deep contrast` | Deakins | scifi, dystopian, noir |
| **Sicario earth** | `desaturated earth tones, dusty tan and olive, muted naturalism, sunbaked neutral grade` | Deakins | thriller, war, desert |
| **Wong Kar-wai** | `lush saturated reds, warm tungsten golds, deep greens, moody blacks, painterly nostalgic warmth` | Doyle | romance, drama, neo-noir |
| **Fincher cold** | `desaturated, cold sickly green-yellow tint, muted amber, crushed blacks, controlled high contrast` | Se7en, Gone Girl | thriller, crime, corporate |
| **Drive neon** | `neon pink and electric blue, magenta and cyan glow, deep blacks, single-color saturation, high-contrast nocturne` | Refn | neon-noir, synthwave |
| **Matrix green** | `monochromatic green tint, green-shifted spectrum, desaturated non-green hues, cool contrast` | The Matrix | scifi, cyber, hacker |
| **Fury Road day** | `hyper-saturated orange desert sand, vivid stylized teal sky, extreme complementary contrast` | Mad Max | action, post-apoc, chase |
| **Fury Road night** | `near-monochrome deep blue night, 95% blue grade, tiny color accents, cold moonlit cast` | Mad Max | night action, horror |
| **Moonlight skin** | `rich blue and neon magenta, luminous dark skin tones, blue-lifted blacks, bright highlight glint, tropical accents` | Laxton | drama, intimate |
| **Amélie** | `saturated warm grade, vivid red and amber gold, pushed green, teal-shifted blues, painterly storybook glow` | Delbonnel | romance, whimsy, fairytale |
| **Traffic tobacco** | `tobacco-yellow tint, sun-baked amber, blown highlights, warm overexposed grade, grainy heat haze` | Soderbergh | crime, desert, gritty |
| **Traffic cool-blue** | `cold steel-blue tint, desaturated, clinical cool cast, muted bureaucratic palette` | Soderbergh | drama, procedural |
| **O Brother sepia** | `sepia-golden grade, drained greens, faded sun-beaten yellows, dusty antique warmth, low saturation` | Deakins | period, western, Americana |
| **Joker sickly** | `sickly green-yellow cast, sodium-vapor green-orange streetlight, muted grimy palette, low-key` | Joker | psych-thriller, urban noir |
| **Euphoria neon gel** | `expressionist neon gels, magenta purple and blue wash, warm-cool contrast, saturated party glow, colored-light pools` | Rév | music video, youth drama |
| **Day-for-night** | `day-for-night grade, cool blue moonlight cast, underexposed midtones, added contrast` | convention | night, horror, thriller |
| **Golden-hour split-tone** | `split-toned golden hour, warm amber highlights, cool blue shadows, soft glow, gentle filmic contrast` | generic | romance, nature, ads |
| **Duotone** | `duotone grade, two-color tint on shadows and highlights, flattened monochrome-plus-accent, graphic poster look` | design | titles, music video, stylized |

## How AI video models handle color tokens
- **Concrete relational hues land; vague mood words get ignored.** `teal shadows,
  warm amber skin, crushed blacks, desaturated` map to pixel statistics; abstract
  jargon (`bleach bypass`, `three-strip Technicolor`) is weak ALONE — always pair
  the named look with its literal description.
- **One overlay, front-loaded, short.** Don't stack two grades (they cancel).
  Saturation/contrast direction words (`saturated / desaturated / high contrast /
  muted`) are the highest-signal and survive truncation.
- **Skin-tone + blacks cues are stickiest** (`warm amber skin`, `blue-lifted
  blacks`). Models largely ignore hex codes, stock names, and DP names — translate
  those into plain hue + saturation + contrast language.

---
*Composes with `genre-packs.md` (the look) and the director-signature packs (the
eye). Spine: `realism.md`. Finish/FX: `post-fx.md`.*
