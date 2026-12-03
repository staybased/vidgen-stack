---
name: casting-director
description: >-
  Cast and generate attention-economy reality-TV / dating-show talent — Hollywood-
  beautiful, fit, magnetic, scroll-stopping — while staying PHOTOREAL (never
  airbrushed AI-influencer slop). Use when generating or improving cast portraits,
  character sheets, or avatars; when the user says "make them sexier / more
  attractive / hotter / more Hollywood / more viral", asks about casting, casting
  diversity, or the look of a reality-show cast. Drives recast.py / casting.json /
  charsheet.py. Pairs with reality-tv-show, video-prompting, frontend-design.
---

# Casting Director

Reality dating shows live or die on the cast. This is an attention economy: the
faces have to **stop the scroll**. The job is to generate talent that reads as
**Hollywood-hot, fit, and magnetic** — *and* as a believable real person. Those
two goals fight; this skill keeps both.

## The bar
Cast to the level of **Love Island / Too Hot to Handle / FBoy Island / Perfect
Match** promo photography. Every cast member should be:
- **Exceptionally attractive** — model-tier bone structure, striking, photogenic.
- **Fit / sexy** — toned, athletic, sun-kissed; physique is part of the casting.
- **Magnetic** — confident, a little sultry, camera-aware presence.
- **Real** — photoreal skin with pores and texture; a person, not a CGI doll.

## The casting prompt formula
```
[FRAMING: waist-up or 3/4 body — show physique + styling, not just a headshot]
[SUBJECT: age + heritage + face-shape] + [HOLLYWOOD-HOT descriptors]
[PHYSIQUE: fit/toned/athletic, gendered]
[STYLING: Tulum reality-show — swimwear / resortwear / glam]
[SETTING + LIGHT: golden-hour Tulum, sun-kissed, villa/beach bokeh]
[EXPRESSION: confident, magnetic, lightly sultry]
[REALISM ANCHORS] + [negatives]
```

**Hot descriptors that work:** *Hollywood-beautiful, exceptionally attractive,
model-tier features, magnetic sex appeal, scroll-stopping, reality-dating-show
bombshell caliber.* Use real-world references (a model/athlete look), not "perfect."

**Tulum context (this is what gives the vibe):** golden-hour warm light, sun-kissed
skin, luxury villa + palms softly blurred, resortwear/swimwear. This beats a flat
neutral-studio headshot every time.

## Realism guardrails (the #1 failure mode)
Pushing "sexy/beautiful" tips into **airbrushed AI-influencer slop** — plastic skin,
fake symmetry, waxy highlights, dead eyes. Beat it with:
- *Editorial fashion photography, shot on 85mm; photoreal skin with visible pores,
  fine lines, natural texture; a real human being; NOT airbrushed, NOT plastic,
  NOT CGI, NOT an AI influencer.*
- Slightly **imperfect** beats flawless: a freckle, a real skin sheen, candid micro-
  expression. Flawless = fake.

## Diversity stays (don't collapse into 24 identical hotties)
Hot **across** heritages, body types, and face shapes. Rotate face shapes
(angular/square/round/oval/heart/long), span heritages (~half non-white), vary the
age band and body type — all confident and attractive. Rule: no two same-gender cast
share face-shape + skin-tone + hair. Keep each person's marks (freckles, tattoos,
piercings, scars) as identity tags. Per-archetype, not generic-hot: the brooding
one, the bombshell, the boy-next-door-with-abs, the glam diva — all hot, all distinct.

## Gendered styling defaults (Tulum)
- **Women:** fit toned figure; stylish bikini or chic resort dress; glam-but-natural
  makeup; styled hair; gold jewelry.
- **Men:** athletic/muscular defined physique; open linen shirt, fitted tee, or swim
  shorts; groomed; sun-kissed.
Override per character where their archetype demands (CEO-glam, brooding-dark, etc.).

## Casting is SELECTION, not one-shot
Real casting auditions many and picks few. Always:
1. Generate **3–5 variants** per character (cheap images).
2. **QC** — drop blurry/failed (sharpness check) and any that read airbrushed/CGI.
3. **Pick the strongest** (hottest + most real + on-character).
4. Promote the winner to the canonical avatar / seed.

## Production hooks
- `pipeline/casting.json` — per-character heritage + face_shape + age + casting note.
- `pipeline/recast.py` — builds this prompt; `--variants N <slugs>` for the audition.
- `pipeline/charsheet.py` — 4-view turnaround once a face is chosen.
- Avatars are the i2v seeds, so the casting bar propagates to every shot downstream.

## Polish checklist (before locking a cast member)
- [ ] Scroll-stopping attractive at a glance
- [ ] Fit/physique reads (waist-up framing earns this)
- [ ] Photoreal skin — no plastic/airbrush/CGI tell
- [ ] On-character + on-heritage; distinct from castmates
- [ ] Tulum golden-hour vibe, not flat studio
- [ ] Would believably be cast on Love Island
