<!--
STORYBOARD — fill in and save as <project>/storyboard-<slug>.md
This shot list is the source of truth. video-prompting + generation read FROM it.
Anchor (from story-bible) and look tokens get pasted into EVERY row, verbatim.
-->

# <Title> — Storyboard
project: <…> · platform: <TikTok/YT/landing/film> · runtime: <Ns> · aspect: <9:16 / 16:9 / 2.39>
bible: <path/to/BIBLE.md or "inline look-lock below"> · date: <YYYY-MM-DD>

## Story (from narrative-structure)
- **Framework:** <three-act / Pixar spine / Story Circle / SB7 / Hook-Context-Mechanism-Twist-Outro>
- **ABT logline:** <Setup> AND <context>, BUT <conflict>, THEREFORE <resolution>.
- **Beats (value charge):** 1 <beat> (+) · 2 <beat> (−) · 3 <beat> (+) · …

## Look-lock (inline if no full bible)
palette `<…>` · lens `<…>` · lighting `<…>` · grade `<…>` · motion default `<…>`

## Character anchors (paste verbatim into Subject column)
- **<NAME>:** "<anchor string from bible>"  · seed: `<ref.png>`

## Shot list
| # | Beat | Size | Angle | Move | Subject + action (anchor + ONE verb) | Setting | Light/color | Dur | Audio / VO | Transition | Consistency |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hook | MCU | eye | slow push-in | <anchor>, <verb> | <loc> | <tokens> | 2s | "<line>" | cut | seed: ref.png |
| 2 | | | | | | | | | | | |
| 3 | | | | | | | | | | | |
| … | | | | | | | | | | | |

<!-- pacing check: shots × avg dur ≈ runtime. Vary shot SIZE between adjacent rows.
     Open on strongest 1–2s. Final shot should rhyme with shot 1 (show the change). -->

## Generation plan
- **Model per shot:** dialogue → Seedance/Kling · quality+audio → Veo · physics → Sora · stills/board → grok CLI
- **Previz:** [ ] thumbnail per shot generated + approved (contact sheet: <path>)
- **Backend:** higgsfield_gen.py / grok / fal / remotion
- **Assembly:** faceless-shorts / video-editing / remotion  → ship: crosspost / social-engine

## Notes / continuity
- <append facts established, deviations from look-lock, reshoot list>
