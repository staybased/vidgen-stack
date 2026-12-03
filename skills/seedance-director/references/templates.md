# Prompt Templates — Fill-In Skeletons + Worked Example

Pick the format, copy the skeleton, fill brackets, run the SKILL.md checklist.
All skeletons default to this user's format: **9:16 vertical, 720p, 15s**.
Stay under 3200 characters total.

---

## Skeleton 1 — MONTAGE (multi-shot, hard cuts)

```
Montage, [N]-shot [anime action / cinematic action] sequence, do not use one
camera angle or a single cut. [STYLE BLOCK from the routed mode.]

[SUBJECT ANCHOR: who, locked appearance, @refs — "@video1, maintain exact
appearance"]. [WORLD: location, weather, light source, scale.] [One-line story
arc: calm → threat → clash → climax → aftermath.]

Shot 1: [framing + ONE camera move]. [Beat.] [Atmosphere detail.]
Shot 2: [framing + ONE camera move]. [Beat — escalate.]
Shot 3: [framing + ONE camera move]. [Beat — reversal or reveal.]
Shot 4: [framing + ONE camera move]. [Money moment — optional speed ramp here.]
Shot 5: [framing + ONE camera move]. [Aftermath / held pose / silhouette.]

SFX: [comma-separated, ordered along the timeline]. [Dialogue: "line" (emotion),
other characters: mouth closed, lips not moving.]
Total: 15s / [N] shots / 9:16
```

## Skeleton 2 — ONE-SHOT (continuous, for fights and chases)

```
Single continuous shot, 15 seconds, no cuts. [STYLE BLOCK.]

[SUBJECT ANCHOR + @refs.] [WORLD.] [Power mismatch in one line: who is
outmatched and why it doesn't matter.]

The camera [entry move — where it starts, how it arrives]. [Exchange 1 —
choreography beat by beat: strike, counter, environment damage.] [Exchange 2 —
escalate; the camera [ONE primary move, e.g., sweeps into a full 360-degree
orbit around both fighters].] The motion RAMPS TO SLOW MOTION as [the money
moment, one suspended detail described closely] — SNAPS BACK to full speed as
[follow-through]. [Resolution beat — fall, landing, held silhouette; the
camera settles.]

SFX: [timeline-ordered list] / or: NO MUSIC, only raw SFX.
Total: 15s / 1 shot / 9:16
```

## Skeleton 3 — TIMED SEGMENTS (complex action arcs)

```
@image is the first keyframe and style reference. [HYPERREAL BASE LINE from
references/anime-action.md + texture look + Snyder or Nolan overlay.]
[Physics line: particle behavior, debris, energy VFX with real consequences.]

Hero: [locked design]. Enemy: [locked design + scale]. Setting: [world].

0–3s: [Opening framing from @image. First beat + ONE camera move.]
3–6s: [Escalation. Sakuga move translated photoreal, e.g., motion-blur dash.]
6–9s: [Clash. Strobe impact flash on the hit, shockwave ring, held pose after.]
9–12s: [Climax. Optional ramp: RAMPS TO SLOW MOTION ... SNAPS BACK.]
12–15s: [Aftermath stillness. Dust settles. One small final motion.]

[Final paragraph: restate the photoreal style line + "matching @image" to
prevent drift.] SFX: [list].
Total: 15s / 1 shot / 9:16
```

## Skeleton 4 — POV (first-person action)

```
Single continuous shot, first-person POV, the camera IS [his/her] eyes,
hyper-chaotic handheld motion, no stabilization, no cuts, no zoom, natural
head movement, hands always visible in frame. [STYLE BLOCK.]

[WORLD.] [Power: what the hands can do, [VFX: ...] inline.] [Beat-by-beat:
grab, strike, dodge with over-rotation and harsh correction, traversal,
final takedown — optional single ramp at the kill shot.]

SFX: [breath, impacts, environment — no music].
Total: 15s / 1 shot / 9:16
```

## Skeleton 5 — PRODUCT / FOOD showcase (deconstruct & reassemble, DTC)

Non-action format for food/bev and product clients. Pair a product-locked frame
(generate on `nano_banana_pro` for strict label/shape preservation) with a
Seedance motion pass. Default 9:16 for social video; for feed statics export the
hero frame at 1:1 or 4:5. NEVER fake prices, discounts, or testimonials.

The deconstruct-reassemble formula is the highest-yield food beat:

```
[9:16, 720p. STYLE: appetizing food-commercial grade — warm key light, soft
falloff, shallow depth of field, dew/steam/gloss highlights, clean seamless
backdrop or on-brand surface, photoreal, no cartoon, no added text.]

@image1 — the hero [dish/product], maintain exact appearance, label and
proportions locked. Static camera, OR one slow 180-degree orbit — pick ONE.

The [dish] is suspended and gently rotating mid-air. Its components separate
cleanly while holding their EXACT shape and proportion — [layers top to bottom,
e.g. toasted flatbread, char-grilled lamb, fresh salad, garlic sauce, base]
float apart into a neat exploded view, no mess, no morph. They hover for a beat,
then slowly descend and reassemble into the complete [dish], perfectly aligned.
Throughout: [appetite cues — sauce glistening, steam rising, cheese pulling,
crumb catching light, condensation beading].

SFX: soft sizzle, gentle whoosh on separation, a settling tap on reassembly.
Total: [4–8]s / 1 shot / 9:16
```

**Why it works / gotchas:**
- **Lock the product in the FRAME, not the video.** Generate `@image1` on
  `nano_banana_pro` first or the label/shape drifts during motion.
- **Keep it SHORT (4–8s).** Long holds give the food time to morph — the
  classic failure. The reassembly is the money beat; don't pad around it.
- **"Holding exact shape and proportion" + "no morph"** is the key anti-melt
  phrase. State it explicitly every time.
- **One camera choice only** — static or a single slow orbit, never both.
- **Voiceover / price / CTA card go in CapCut**, not the prompt — text baked
  into video smears; text on the still (or in post) stays crisp.

---

## Worked example — Snyder-anime hybrid ONE-SHOT, @hero (sample recurring character)

```
Single continuous shot, 15 seconds, no cuts, 9:16 vertical. Cinematic action
film, photorealistic, grounded live-action realism, 35mm film quality, ARRI
ALEXA aesthetic, anamorphic framing, desaturated high-contrast grade with
steel-teal shadows and golden highlights, embers and dust drifting through
every frame, dramatic backlight, shallow depth of field, film grain, operatic
slow-motion impacts, no 3D render, no cartoon, no anime art style, no VFX look.

A tall hooded figure in a dark olive tattered cloak, black gloves, a glowing
emblem on his chest, lips visible inside the hood — same face, consistent
appearance throughout — stands alone on a rain-slick rooftop at night, city
lights smeared gold below, storm clouds churning above. A colossal obsidian
titan, four stories tall with a burning core in its chest, hauls itself over
the rooftop edge, concrete cracking under its fingers. He is a fraction of
its size. It does not matter.

The camera starts low behind his shoulder, cloak whipping violently in the
wind, then glides forward as he sprints straight at the titan, the background
streaking into long horizontal motion blur, rain trails stretching past the
lens. The titan swings a wrecking-ball fist down; he slides under it, the
impact cratering the rooftop in a ring-shaped pressure wave of debris and
sparks. He runs up the titan's arm — boots cracking the obsidian plates loose
behind each step — the camera sweeping in one fluid arc alongside him, embers
streaming past. As he leaps at the burning core a blinding strobe flash whites
out the frame for a split second — then the motion RAMPS TO SLOW MOTION: his
fist drawn back mid-air, cloak fully unfurled against the storm light, rain
droplets hanging frozen around his glove, the titan's core flaring between
them — SNAPS BACK to full speed as the punch detonates the core in a column
of golden fire, windows blowing out across the street below. The titan
collapses backward off the rooftop. The camera settles into a low-angle held
shot: his silhouette against the burning skyline, cloak still moving, dust
settling, total stillness for the final second.

NO MUSIC, only raw SFX: rain hiss, fabric whip, sprinting footsteps on wet
concrete, massive stone fist impact, debris scatter, cracking plates, rising
core hum, slow-motion air stretch, snap impact CRACK, deep detonation boom,
glass shattering in the distance, collapsing rumble, ember crackle, wind.

Total: 15s / 1 shot / 9:16
```

**Why it works:** structure line first, subject anchored in the opening words,
power mismatch stated, one primary camera journey, exactly one ramp entered
through the strobe impact flash, anime physics with real consequences
(cracking plates, blown-out windows, crater ring), Snyder DNA (cloak wind,
embers, low-angle held silhouette, teal+gold), photoreal lock ("no 3D, no
cartoon, no anime art style"), plain-English negatives, SFX timeline, footer.

---

## 9:16 conversion notes

- Vertical favors: low-angle hero shots, falls/dives, towers, faces, top-down
  god shots. Avoid wide lateral choreography — restage fights vertically
  (rooftops, cliffs, shafts, stair wells).
- Put the subject in the upper two-thirds; the bottom third is motion space.
- For 16:9 client cuts, change only the structure line and footer — keep beats.

## Chaining into a sequence (multi-clip episodes)

1. Clip 1 from a photoreal keyframe still (`@image` locks character, wardrobe, grade).
2. Verify output. Upload the newest clip as `@video1` for Clip 2:
   "@video1, maintain exact appearance and color grade."
3. If the next scene changes location drastically, generate a new keyframe
   still in the same grade instead of forcing the old reference.
4. Restate the full style block in every clip — style memory does not carry.
