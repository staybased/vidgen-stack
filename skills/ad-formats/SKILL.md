---
name: ad-formats
description: >-
  Beat-by-beat templates for short commercial video: hook-first product spot,
  UGC testimonial, before/after, problem-solution, unboxing, founder story,
  launch teaser, listicle, and faceless explainer. Gives each format's beats,
  timing, shot types and what must be on screen, ready to hand to storyboard.
  Use when the user says "make an ad", "product video", "UGC ad", "testimonial",
  "before and after", "launch video", "hook", "TikTok ad", "Reels ad", "promo",
  or wants a short commercial piece from a product or offer.
---

# ad-formats — the shape of a short commercial video

Pick a format, fill its beats, then hand the result to `storyboard`. The format
decides the order of information. The look comes later, from `video-prompting`.

## Rules for every format

- **The first second decides the rest.** Open on motion, a face, or the result.
  Never open on a logo or an empty establishing shot.
- **Show the product by second three**, large enough to recognize with the
  sound off.
- **One claim per video.** Prove that claim with something visible.
- **Write for sound off, mix for sound on.** Captions carry the words.
- **End on the product and one clear next step.**
- **Honesty.** Show what the product does. A synthetic person giving a
  testimonial is an actor, not a customer: label AI-generated people where the
  platform or the law requires it, and never present an invented review as a
  real one.

## Pick a format

| You have | Use |
|---|---|
| A product that looks good | Hook-first product spot |
| A product people doubt | Problem-solution, or Before/after |
| A visible change | Before/after |
| A real customer story | UGC testimonial |
| Good packaging | Unboxing |
| A maker with a reason | Founder story |
| Something not out yet | Launch teaser |
| Several reasons or tips | Listicle |
| An idea, no product shots | Faceless explainer |

## The formats

Timings are for a 15-second cut. For 30 seconds, double the proof beats, not
the hook.

### Hook-first product spot

| Time | Beat | On screen |
|---|---|---|
| 0–2 s | Hook | the product doing its most striking thing, in close-up |
| 2–6 s | What it is | product clear and whole; one line naming it |
| 6–11 s | Proof | one action that shows the claim |
| 11–15 s | Close | product hero frame, name, next step |

### UGC testimonial

Phone camera, one person, one take or a few jump cuts.

| Time | Beat | On screen |
|---|---|---|
| 0–2 s | Hook line | the person mid-sentence, product already in hand |
| 2–6 s | The problem | them, plainly, where they would really use it |
| 6–11 s | Using it | hands and product; the real step, not a pose |
| 11–15 s | The result | their reaction; product held to camera |

Ask for handheld framing, uneven room light and room sound. A clip that is too
clean reads as an ad and loses the point of the format.

### Before/after

| Time | Beat | On screen |
|---|---|---|
| 0–2 s | The after | the finished result first; that is the hook |
| 2–5 s | The before | same angle, same framing, the starting state |
| 5–11 s | The change | the product at work, in order |
| 11–15 s | After, again | the result, held; product beside it |

Lock the camera position across before and after. The match is the proof.

### Problem-solution

| Time | Beat | On screen |
|---|---|---|
| 0–3 s | The problem | the annoyance happening, no product |
| 3–5 s | The turn | the product enters frame |
| 5–11 s | The fix | the same task, now easy |
| 11–15 s | Close | relief on a face; product and next step |

### Unboxing

| Time | Beat | On screen |
|---|---|---|
| 0–2 s | The box | hands already opening it |
| 2–7 s | The reveal | lift-out, close on material and detail |
| 7–12 s | First use | switched on, poured, worn |
| 12–15 s | Close | the full set laid out |

Sound matters most here: the tear, the lift, the click.

### Founder story

| Time | Beat | On screen |
|---|---|---|
| 0–3 s | Why | the founder, a plain line about what bothered them |
| 3–8 s | Making | hands at work, the real place |
| 8–12 s | The thing | the product, finished |
| 12–15 s | Invitation | founder and product together; next step |

### Launch teaser

| Time | Beat | On screen |
|---|---|---|
| 0–4 s | A detail | one fragment of the product, light moving over it |
| 4–9 s | More | two or three more fragments, quickening |
| 9–12 s | The reveal | the whole product, or stop just short |
| 12–15 s | The date | name and date; nothing else |

### Listicle

| Time | Beat | On screen |
|---|---|---|
| 0–2 s | The promise | "three reasons…" on screen and spoken |
| 2–12 s | The items | one shot each, numbered, equal length |
| 12–15 s | Close | product and next step |

### Faceless explainer

Voice-over and b-roll, no presenter.

| Time | Beat | On screen |
|---|---|---|
| 0–3 s | The question | a striking image that poses it |
| 3–11 s | The answer | three or four shots, each showing one sentence |
| 11–15 s | The point | one image to remember; next step |

## Handing off

Give `storyboard` the filled table plus: the product's exact look (for the
`story-bible` anchor), the one claim, the next step, and the platform.
For the look, start from the commercial packs in
`video-prompting/genre-packs.md` (product hero, food and tabletop, logo
reveal). Run `prompt-doctor` before generating, and finish with
`post-production`.
