# Camera Movement & Transitions — Seedance 2.0 (field-tested)

Everything in this file was learned by burning generations and diagnosing the
footage frame by frame. The rules are not theory — they are what actually
worked and what actually broke.

---

## THE ONE LAW: one primary camera move per shot

Stacking two real moves in a single uninterrupted shot makes Seedance jitter.
Variety comes from CUTS, not from cramming moves into one shot. A shot may have
a primary move plus a tiny settle ("tracks, then settles"), but never two
competing big moves. If you want six camera energies, use six shots.

---

## CAMERA MOVE VOCABULARY (write these by name + what they do)

| Move | Write it as | Best for |
|---|---|---|
| **Whip-pan** | "the camera WHIPS right, the world smearing into streaks" | transitions between shots/worlds; fast energy |
| **Crash-zoom** | "the camera CRASH-ZOOMS in fast on the impact" | landing a single hit hard |
| **Snap zoom** | "abrupt snap zoom onto his face" | reaction beats, igniting a grin |
| **Low-angle tilt-up** | "LOW-ANGLE camera TILTS UP fast following the body skyward" | launches, rising kicks, hero scale |
| **Orbit** | "the camera ORBITS fast around the impact, embers streaking past" | clashes, showcase the 3D space |
| **Crash-in** | "the camera crashes forward toward the clash, shuddering on arrival" | arrivals, charges |
| **Ultra-low tracking** | "tracking shot inches above the grass, racing alongside him" | sprints, pursuits |
| **Boom-down** | "the camera BOOMS DOWN from a high wide to a low hero angle" | finales, hero reveals |
| **Push-in** | "slow push-in on his face" | tension before violence; intros |
| **Criss-cross** | see dedicated section below | hero reveals, settling beside a character |

Always pair the move with rhythm words (whip, crash, slow, gentle, violent),
never frame rates or lens math. Lens specs describe LOOK, not motion.

---

## CRISS-CROSS (the swooping under-and-around settle)

A specific named move. The camera starts behind and to one side of the subject,
**dips down low and curves UNDER and AROUND** the subject in a U-shaped arc,
then **rises up the far side to settle locked at the subject's shoulder**,
sharing their eyeline toward whatever they're looking at. It ends as a settle
beside the hero, looking where the hero looks.

Write it as:
```
the camera CRISS-CROSSES — sweeping in from behind [subject], dipping low and
curving under and around them, then rising to settle locked at their shoulder
sharing their eyeline toward [target]
```

Best uses: opening hero reveal (settle beside the hero as they act) and finale
(dip under the action, rise to rest beside the hero over the defeated enemy).
It's a SETTLING move — use it where the action lands and holds, not mid-chaos.
Bookending a piece with it (open + close) creates strong symmetry.

---

## TRANSITION GRAMMAR (how to join shots/worlds)

### 1. Hard cut (safest, default for montage)
Native, free, clean. Each cut can change angle, location, everything. This is
the reliable workhorse. For multi-location sequences (multiverse, montage),
hard cuts BEAT a continuous one-shot — see the hard lesson below.

### 2. Whip-pan transition (high energy, moderate risk)
The camera flings after a moving subject, the world smears into motion-blur
streaks, and resolves into the next shot already mid-action. Sells continuous
energy. Write the whip DIRECTION to match where the subject was thrown:
```
"...launches toward frame-right, the camera WHIPPING right after him, the
world smearing into streaks that resolve into —"
```
Risk: the whip-blur must land at the frame the world changes, or it lags. At
~3s per segment it's reliable; tighter than that it can slip.

### 3. Particle-dissolve transition (premium, replaces "glass shatter")
DO NOT write "shatters like glass" — Seedance renders a cheap stock window-pane
effect. Instead, the world detonates into ITS OWN natural particles, which
blast past camera and scatter to reveal the next location:
```
"the neon night detonates into a storm of suspended rain droplets that blast
past the camera and scatter to reveal —"
```
Each world dissolves into its own matter: rain→droplets, desert→sand,
arctic→snow, volcano→embers, jungle→mist. Photoreal, and it doubles as the
particle-per-world identity system. Ban glass explicitly: "no glass, no shards,
no digital transition — only real physical matter."

### 4. Match-on-action (what makes cuts feel like ONE scene)
The single most important continuity tool. The subject EXITS shot N and ENTERS
shot N+1 in the same motion, same screen direction. Each shot's entry verb
inherits the previous shot's exit:
```
Shot 1 ends: "...launches toward frame-right"
Shot 2 opens: "the body comes tumbling in from frame-left, and he meets it
with a flying knee..."
```
Chain the physics: launched → tumbling in → ricochets up → still falling →
rebounds into the grab. The subject's momentum is the through-line across all
cuts. Keep screen direction consistent (everything travels the same way) — no
axis breaks.

---

## COMBINING MOVES SAFELY (whip + criss-cross etc.)

You CAN use different transitions in one piece — just one dominant move per
shot. Proven pattern for a 5-world sequence:
- World 1: CRISS-CROSS reveal (settle beside hero as he strikes)
- World 2–4: WHIP-PAN transitions (direction matched to the throw)
- World 5: CRISS-CROSS finale (dip under, rise to hero silhouette)

The whips carry the middle, the criss-cross bookends open and close. Each shot
still has ONE primary move, so no jitter. Do NOT put a whip AND a criss-cross
inside the same shot.

---

## HARD LESSONS (the failures, so they're never repeated)

1. **Continuous one-shot vs montage for multi-location.** A single continuous
   shot across many worlds forces Seedance to animate the *connective tissue*
   (travel, falling, catch-up) between key beats — and that in-between motion is
   exactly what it floats/jogs/dead-times. The thing it nails every time is the
   single strong beat at the start of each segment. So for multi-world action,
   use HARD CUTS or whip-pans and let each shot be one clean beat. Cut away the
   connective tissue rather than asking the model to animate it.

2. **"Floating body" = an instruction error, not a model limit.** Writing
   "airborne at all times / never lands" makes Seedance levitate the subject.
   Fix: GRAVITY IS VIOLENT — "never floats, never hovers; every airborne moment
   is a fast heavy ballistic arc — launched, falling hard, crashing into the
   ground in a debris burst, or ricocheting off it." Pair every superhuman beat
   with a real physical consequence (crater, debris, recoil, sliding).

3. **Slide+kick / two-verb actions stumble.** "Sliding kick" renders as a
   stumble. Use a clean single action with a defined follow-through: "plants his
   left foot firmly and drives his right boot through it... follow-through
   carrying him two strides past, fully in control." Anchor leg + defined
   after-motion = no stumble.

4. **Transitions firing on the wrong beat.** If you give timestamps
   ("0–2.5s..."), Seedance fires transitions on the CLOCK, decoupled from the
   action. Fix: DELETE timestamps; sequence by event order. And fuse the trigger
   into ONE sentence: "the moment his punch connects flush — WORD — the world
   detonates in the same instant." Punch + word + transition = one simultaneous
   event, never separate sentences.

5. **Monotony.** Six identical punches = a metronome. Give each beat a DIFFERENT
   strike (cross, flying knee, rising kick, downward elbow, grab-and-throw,
   hammer slam) and pair each with a matched camera move. Variety of strike +
   variety of camera = the anime sakuga feel.

6. **Cheap glass shatter.** Covered above — never "shatter like glass," always
   particle-dissolve into the world's own matter.

7. **Characters teleport between cuts.** Across hard cuts Seedance re-places
   bodies arbitrarily, so a chase or a pass "jumps." Fix: a GEOGRAPHY LOCK in the
   anchor block — pin every element's position and screen side, and state that
   only ONE named object travels: "the goal stays downfield at frame-right; the
   hero and the ball always travel toward frame-right; only the ball ultimately
   leaves for the net; no axis breaks." Everything not named as moving is pinned.

8. **Doors / thresholds swing wrong or stutter.** Hard mechanical motions
   (a door opening, a latch, a gate) render unreliably. Mask the mechanic with a
   flash: "the door BLASTS open with a strobe flash" — the white frame hides the
   bad in-between, same one-two as the strobe-into-slow-mo entry. Don't ask the
   model to animate the precise swing.

### Multi-shot syntax note
Inside one generation, hard cuts come from `Shot 1:`…`Shot N:` blocks or
timestamp/`0–3s:` segments. To force a clean angle/lens change mid-sequence you
can also write "Lens switch to [new framing]" between beats — Seedance reads it
as a cut, not a zoom.

---

## START FRAME RULES (learned the hard way)

- **Open at the START of an action, not the peak.** A start frame frozen
  mid-impact (fist already buried) gives the model no punch left to animate
  before it must launch the body. A wind-up frame (fist cocked, about to fire)
  lets it animate the full punch → connect → launch. Wind-up beats peak.
- **The start frame sets the GRADE for the whole clip.** A flat/broadcast frame
  caps the whole video's look. If the target is epic/warm-anamorphic, the start
  frame must already be epic/warm — or the clip inherits the dull grade from
  frame one.
- **Don't spoil reveals in the start frame.** If a character/element appears
  only at the climax, keep it OUT of frame one.
- **Complex opening composition → use a start frame.** Forgiving/simple opening
  → text-to-video is fine.

---

## DUAL-RATIO RULE (9:16 + 16:9 from one generation)

Master in **16:9 at the highest resolution**, frame **center-safe** (keep all
key action in the middle vertical third), then **crop to 9:16 and upscale** the
crop. Every pixel in both deliverables is real generated footage.

Avoid the reverse (9:16 → outpaint to 16:9): the side panels become AI-invented
fill that can shimmer and mismatch at cut boundaries, and a 9:16 crop from a
720p 16:9 master is too soft (~405px). The only time to shoot 9:16 native is
when vertical is 90%+ of distribution AND the composition is built vertically
(sky-to-ground stacks, falls, towers).

A center-locked subject (e.g. a match-cut fight where the subject is always
centered) is the ideal dual-ratio candidate — nothing important lives at the
edges, so the vertical crop loses only background.
