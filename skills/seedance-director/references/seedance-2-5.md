# Seedance 2.5 — what changes from 2.0

The rest of this skill was written against Seedance 2.0. Seedance 2.5 (mid-2026)
keeps the same reference grammar and adds length, timing control and more
reference slots. Read this file when the target is 2.5.

Checked December 2026. Limits differ by platform and change often. When a
number matters, check the UI you are generating in.

## What changed

| | Seedance 2.0 | Seedance 2.5 |
|---|---|---|
| Length per pass | up to 15 s, fixed steps | any whole number of seconds, 4–30 |
| Timing | shot numbers only; timestamps are ignored | whole-second timestamps work (`0–6s`, `at 20 seconds`) |
| Aspect ratio | six fixed ratios | any ratio from 0.4 to 2.5 on the API; apps still show presets |
| References | about 9–12 images, one reliable video | reported as about 50 in total (30 images, 10 videos, 10 audio clips) |
| Audio | generated with the picture | same, with dialogue, effects and music in one pass |
| Modes | text, image, reference | adds video edit (patch one element) and video extension (forward or backward) |

The first three rows come from ByteDance's own guide. The reference counts come
from platform guides and are not confirmed there.

Subject, motion, audio and style references are addressed the same way as in
2.0, so the binding rules in `reference-roles.md` still hold.

## Prompt shape

Short clips keep the 2.0 shape: subject and action, scene, style, camera, audio.

Long or multi-shot prompts do better as labeled blocks than as one paragraph.
A workable order:

```
[STYLE]      one look rule for the whole clip
[CAST]       who is who, and which reference defines each
[LOCATION]   one concrete place
[SHOTS]      0–6s … / 6–14s … / 14–22s … / 22–30s …
[CAMERA]     one through-line, written as an ordered sequence
[AUDIO]      at least two concrete sound sources, plus the music arc
[LOCKS]      the bans that matter most, repeated from above
```

## Timing

- A range such as `0–6s` is a budget, not a cut point. Events can land a little
  early or late.
- Use one exact time (`at 20 seconds`) for the single beat that must land.
- Ranges run in order and do not overlap.
- Rough beat budget: 3–5 beats in 8 s, 4–6 in 15 s, 6–9 in 30 s. Over budget,
  the model drops or rushes events. Split into two generations instead.

## Thirty seconds is a story

Write a 30-second take as stages, each with one main change and a stated end
state, and give the camera one path across all of them. Ask for a hard cut
inside one generation only when both the angle and the shot size change;
small changes come out as a short dissolve.

For an extension, open with what the first frame inherits from the last one:
positions, palette, weather, direction of motion. End the clip you plan to
extend in mid-motion, not on a held pose.

## Dialogue and sound

- Lines sound best when the prompt gives language, accent and delivery before
  the line. The default spoken language leans Chinese, so name the language for
  every non-Chinese line.
- Keep to about two lines per 8 seconds.
- Add "only these lines are spoken" to stop ad-libs.
- Silence has to be asked for. If you want no music, say so in the audio block
  and again in the closing locks.
- Some platform guides use brackets to separate sound layers: `( )` music,
  `< >` one sound effect tied to a visible action, `{ }` a spoken line, `【 】`
  on-screen text. Check that your platform honors them before relying on it.

## Sources

- ByteDance / BytePlus ModelArk, *Dreamina Seedance 2.5 series prompt guide*: https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide
- Higgsfield, *Seedance 2.5 prompting guide*: https://higgsfield.ai/blog/seedance-2-5-prompting-guide
- Runway, *Seedance 2.5 prompt guide*: https://runway.com/articles/seedance-2-5-prompt-guide
- `jutsuhq/higgsfield-seedance-prompt-skill` (MIT), a condensed community reference: https://github.com/jutsuhq/higgsfield-seedance-prompt-skill
