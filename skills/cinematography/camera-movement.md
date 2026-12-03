# Camera Movement & Support

The grammar of *how the camera moves through space* — and the rigs that make
those moves possible. Movement is the single most expressive variable a
cinematographer controls after framing: a shot's *meaning* often lives in its
motion, not its content. A static lock-off and a slow push-in on the same actor
saying the same line are two different scenes. This module catalogs every move,
what it **conveys dramatically**, the rig that produces it, and the exact
phrasing that makes an AI video model execute it.

Two ideas govern this entire domain:

1. **Motivation.** Professional movement is *motivated* — by a subject's action,
   by an emotional beat, by a reveal. Unmotivated movement reads as restless or
   amateur. When you choose a move, you are answering "why does the camera move
   here, now?"
2. **Axis vs. translation.** Every move is either the camera **rotating on a
   fixed point** (pan, tilt, roll) or the camera **physically traveling through
   space** (dolly, truck, pedestal, crane, drone). This distinction is the whole
   technical backbone — and the #1 thing AI models confuse (see *AI-prompt
   tokens*).

Sibling modules: **`shot-types.md`** (size + angle that the move starts/ends on),
**`lenses-optics.md`** (focal length, which interacts with movement — see
dolly-zoom), **`lighting.md`** and **`composition.md`** (what a reveal move
uncovers), and the generation layer in **`../video-prompting/`** (`SKILL.md`
formula, `models.md` per-model camera tokens, `realism.md` for the "camera
weight" that sells a move as real).

---

## The three rotational moves (camera fixed, head pivots)

The camera body stays in one place; only the head rotates. These are the
cheapest moves (a tripod head does them) and the most often misused.

| Move | Axis | What it is | Conveys |
|---|---|---|---|
| **Pan** | Vertical (yaw) | Head swivels left/right | Surveying space, following lateral action, connecting two subjects, a reveal at the end of the sweep |
| **Tilt** | Horizontal (pitch) | Head swivels up/down | Scale (tilt up a skyscraper = awe/dominance), revealing a figure head-to-toe, submission/power dynamics |
| **Roll / Dutch / canted** | Lens (longitudinal) | Horizon rotates off-level | Unease, intoxication, derangement, a world out of balance |

**Pan** — "panorama." Reads as the *audience's own head turning*. A slow pan is
contemplative; a fast pan is urgent. End a pan on a new piece of information and
it becomes a **reveal**. Note: a pan does **not** change the camera's
relationship to the subject in depth — parallax stays flat, which is exactly why
it feels like looking *around* rather than moving *into* a space.

**Tilt** — vertical pan. The classic **tilt-up reveal** (feet → face) withholds
identity for a beat. Tilt up a tall object to make the viewer feel small; tilt
down to put them in a position of power over what's below.

**Dutch tilt (canted angle)** — strictly a *static framing* choice in
`shot-types.md`, but when **animated** (rolling into or out of level) it becomes
a movement that injects or resolves tension. Horror, psychological thrillers,
and disorientation beats live here.

> Craft note: rotational moves on a long lens *amplify* apparent speed (the
> background streaks); on a wide lens they feel slower and more grounded.

---

## The translational moves (camera travels through space)

The camera body physically moves. This is where parallax — near objects sliding
past far objects — creates the visceral sense of *being there* and *moving with*
or *toward* the subject. These require track, wheels, a stabilizer, an arm, or
an operator's body.

### Dolly in / out (push-in / pull-out)

The camera moves **toward** or **away from** the subject along the lens axis.

- **Dolly in / push-in** — the workhorse emotional move. Compresses the world
  onto the subject, draws the audience *into* their inner state. A **slow
  push-in** during a realization is one of the most-used and most-effective
  shots in cinema (it builds pressure invisibly). A **fast push** is a punch — a
  shock or a dawning horror.
- **Dolly out / pull-out** — the opposite. Reveals context, isolates the subject
  in a suddenly larger/emptier space, signals abandonment, loss, the end of a
  scene or film ("pulling away" emotionally). The classic ending move.

> Push-in ≠ zoom-in. A dolly changes the camera's *physical position*, so
> perspective and parallax shift — the background relationship changes. A zoom
> only crops/magnifies the same perspective. The dolly feels like *moving*; the
> zoom feels like *looking closer*. Audiences read them very differently. See
> **dolly-zoom** for what happens when you do both.

### Truck / track (lateral) — also "crab"

The camera moves **sideways**, parallel to the subject or scene.

- **Tracking shot / following shot** — camera trucks alongside a moving subject
  keeping them in frame; the world flows past. Conveys momentum, accompaniment,
  "we are traveling with this person." The lateral *traveling shot* is the
  backbone of walk-and-talks.
- A pure sideways move past a static scene (a **crab**) reveals a space
  laterally and creates strong parallax — foreground objects rake across frame.

> Terminology: "dolly" is sometimes used loosely for any wheeled move. Precisely:
> **dolly = in/out**, **truck/track/crab = side-to-side**. "Tracking shot"
> colloquially means *any* shot that travels with a subject regardless of rig.

### Pedestal (ped up / ped down) — also "boom" on a fluid head

The whole camera rises or lowers **vertically**, lens staying level (unlike a
tilt, which pivots). Think of an elevator for the camera.

- **Ped up** — rise to a more commanding/overview position, or to follow a
  subject standing.
- **Ped down** — descend to a child's or animal's eye level, or to a more
  intimate/vulnerable vantage. Often the unsung move that keeps eyelines correct
  as a subject changes height.

### Crane / jib / boom

A counterweighted arm swings the camera through **3D space** — up, down, out,
over, around. A **jib** is a small crane (arm on a tripod); a full **crane**
carries the camera (and sometimes an operator) on a long boom.

- Conveys *scope and grandeur*. The signature **crane-up-and-out** at a scene's
  end lifts the audience above the action — a "god's-eye" exhale that closes a
  beat. The reverse, a **crane down** into a scene, ushers us in.
- Cranes also do **reveals across a large set** (sweep over a crowd, descend to
  find the protagonist) that no ground rig can match.

### Techno-crane (telescoping crane)

A crane whose arm **extends and retracts (telescopes)** mid-shot, with a
**remote head** (the operator isn't on the arm). This decouples the boom's swing
from the camera's reach, enabling moves impossible with a fixed-length arm: rush
in through a window, retract up and over a wall, combine a fast travel with a
simultaneous rise and a pan/tilt on the remote head. The tool behind most
"how did they *do* that" continuous moves. Brands: Technocrane, SuperTechno.

---

## Stabilized & body-borne moves (camera travels with a human)

These rigs let the camera *walk, run, climb stairs, and weave* through space
with the operator — the foundation of immersive, continuous, "you are here"
cinematography.

### Steadicam

A body-worn stabilizer (vest + iso-elastic spring arm + gimbal sled) that
isolates the camera from the operator's footsteps, yielding **gliding, floating
movement on foot over any terrain** — stairs, through doorways, off-road —
where a dolly can't go. Invented by cinematographer **Garrett Brown**; its
feature debut was Hal Ashby's *Bound for Glory* (1976), which won the Academy
Award for Cinematography, and it was famously used for Rocky's training runs in
*Rocky* (1976) and Danny's tricycle through the Overlook in *The Shining* (1980).
[Garrett Brown — Wikipedia](https://en.wikipedia.org/wiki/Garrett_Brown);
[History of Steadicam — Tiffen](https://tiffen.com/pages/history-of-steadicam)

- Conveys: *seamless, dreamlike presence* — gliding through a space as a
  disembodied observer. The long unbroken Steadicam "oner" is a virtuoso move
  (the Copacabana entrance in *Goodfellas*).
- Distinct from handheld: Steadicam removes the jitter but keeps the *travel* and
  a faint, organic float. It feels *smooth but alive*, not locked-down like a
  dolly.

### Gimbal (3-axis motorized stabilizer)

The modern, electronic descendant: brushless motors actively cancel shake on
roll/pitch/yaw. Lighter and cheaper than a Steadicam; lets a single operator get
near-Steadicam smoothness handheld, on a vehicle, or on a drone. Enables
**aggressive moving-camera choreography** (run-and-gun, fast orbits, vehicle
follows) that stays clean. Reads as *contemporary, kinetic, polished*.

> Steadicam vs. gimbal feel: Steadicam carries a small amount of pendular
> *inertia/float* that many DPs prize as "organic"; a gimbal can feel almost
> *too* smooth — eerily floaty — unless motion is added deliberately.

### Handheld

Camera held on the body/shoulder, no stabilizer. Retains the operator's micro-
movements, breath, and reaction.

- Conveys: **immediacy, urgency, documentary truth, chaos, intimacy.** The shake
  *is* the point — it puts a human (and their nerves) behind the lens. War,
  vérité drama, found-footage, fight scenes.
- Degrees matter: *subtle handheld* (a living, breathing frame) vs. *aggressive
  handheld* (combat, panic). Specify which.

### SnorriCam (bodycam / chestcam)

A rig **rigidly mounted to the actor's body** facing back at them, so the
**actor stays fixed and locked in frame while the entire world reels and lurches
behind them**. Built in the 1990s by Icelandic photographers **Einar and Eiður
Snorri**; popularized by Darren Aronofsky in *π* (1998) and *Requiem for a
Dream* (2000).
[SnorriCam — Wikipedia](https://en.wikipedia.org/wiki/SnorriCam)

- Conveys: disorientation, dissociation, intoxication, tunnel-vision panic,
  altered states. The opposite of a Steadicam — it *adds* the chaos that a
  stabilizer removes, but anchors it to the face. Use sparingly; it's a
  statement.

---

## Compound & specialty moves

### Dolly-zoom (Vertigo effect / trombone / zolly / contra-zoom)

Dolly the camera one way while **zooming the lens the opposite way**, so the
subject **stays the same size** while the **background appears to expand or
collapse** — a queasy spatial warp. Created by Paramount cameraman **Irmin
Roberts** for Alfred Hitchcock's *Vertigo* (1958); aka the "trombone shot" or
"contra-zoom," and colloquially the "zolly."
[Dolly zoom — Wikipedia](https://en.wikipedia.org/wiki/Dolly_zoom);
[What is a Dolly Zoom — StudioBinder](https://www.studiobinder.com/blog/best-dolly-zoom-vertigo-effect/)

- **Dolly out + zoom in** → background rushes *toward/around* the subject
  (claustrophobic, the floor drops away — *Jaws* beach realization).
- **Dolly in + zoom out** → background pulls *away* (vertiginous opening up).
- Conveys: dread, vertigo, a sudden realization, the ground shifting under a
  character. Pure psychological punctuation — never use it casually.

### Orbit / arc (360° or partial)

The camera **circles around** a stationary (or slowly moving) subject. A partial
arc adds dimension and energy; a full **360° orbit** dramatizes a turning point,
a moment of awe, a couple's connection, or a hero "powering up."

- Conveys: significance, centering, "the world revolves around this." Overused in
  music video / commercial work, so motivate it. A slow arc is romantic/epic; a
  fast orbit is energetic/disorienting.

### Whip pan / swish pan

An extremely fast pan that **blurs into streaks**, used as an in-camera transition
(whip from subject A, cut, whip onto subject B → feels like one continuous
swing) or to convey sudden attention/violence/speed. Conveys: energy, surprise,
comedic snap, kinetic stitching between spaces.

### Crash zoom

A *very fast zoom* (lens, not camera) snapping in or out. Aggressive, punchy,
often comedic or grindhouse/genre-flavored. Cheap shock. (Zoom is an *optical*
move — strictly `lenses-optics.md` — but it lives in the movement vocabulary
because it changes the frame over time.)

### Slider move

A short, controlled travel (in/out or sideways) on a **slider** — a mini-track,
typically 0.5–1m. Produces a subtle, elegant parallax on interviews, product
shots, and B-roll: just enough motion to feel alive and three-dimensional
without "going anywhere." The bread-and-butter of polished short-form.

### Drone / aerial

A camera on a multirotor. Two distinct dialects:

- **Cinematic drone** — smooth, high, gliding establishing moves; reveals
  landscape, scale, and a subject's place in a vast space. The modern crane-
  beyond-the-crane. Conveys: epic scope, freedom, geography, an opening
  "where-are-we."
- **FPV drone** — first-person-view racing-style rig flown aggressively:
  diving, weaving through tight gaps, chasing, one continuous breathless plunge
  through a whole location. Conveys: visceral speed, immersion, adrenaline,
  "impossible" single-take energy. The defining "wow" move of late-2010s/2020s
  commercial and music-video work.

### Static / locked-off

No movement at all — camera fixed on sticks or a high-hat. Not a default; a
**choice**. Conveys: stillness, control, observation, formal rigor, tension held
(the calm before), or a tableau. Within a locked frame, let the *subject* and
*light* move. Lock-offs also read as classical, composed, Kubrickian, or as a
deadpan comedic stage. For AI generation, the static frame is also the
**safest** (least morph/drift — see below).

---

## Choosing a move: a dramatic cheat-sheet

| You want to convey… | Reach for… |
|---|---|
| Drawing into an inner state / building pressure | Slow **dolly in / push-in** |
| Isolation, loss, ending, pulling away | **Dolly out / pull-out** |
| Traveling *with* a character | **Tracking / Steadicam / gimbal follow** |
| Scale, awe, dominance vs. smallness | **Tilt up/down**, **crane** |
| Grandeur, scope, "god's-eye" exhale | **Crane up-and-out**, **cinematic drone** |
| Chaos, urgency, documentary truth | **Handheld** (subtle → aggressive) |
| Disorientation, intoxication, dissociation | **Dutch roll**, **SnorriCam**, fast **orbit** |
| Dread / realization / ground shifting | **Dolly-zoom** |
| Significance, a turning point, romance/awe | **Orbit / arc** |
| Energy, kinetic transition | **Whip pan**, **crash zoom** |
| Visceral speed, immersive single-take | **FPV drone**, fast **gimbal** |
| Subtle life on a static-ish subject | **Slider**, gentle push |
| Stillness, control, formal observation | **Static / locked-off** |

**Layering moves.** Real shots often combine: a crane-down *into* a Steadicam
follow; a push-in *with* a slow tilt-up; a tracking shot that *arcs* as the
subject turns. Combos read as ambitious craft — but for AI generation, **one
move per clip** (stack combos across separate clips). See `../storyboard/`.

---

## Support gear → move map (quick reference)

| Rig | Native moves | Feel it imparts |
|---|---|---|
| Tripod / fluid head | pan, tilt, locked-off | Composed, classical, stable |
| Dolly + track | dolly in/out, truck, crab | Smooth, deliberate, "designed" |
| Slider | short in/out + lateral | Subtle parallax, polish |
| Pedestal column | ped up/down | Level vertical reframing |
| Jib / crane | up/down/over arcs, reveals | Scope, grandeur |
| Techno-crane | telescoping compound moves | Virtuosic continuous travel |
| Steadicam | gliding walking oners | Floating, organic presence |
| Gimbal | smooth run-and-gun, orbits | Modern, kinetic, clean |
| Handheld | reactive travel + shake | Immediacy, truth, chaos |
| SnorriCam | subject-locked, world reels | Dissociation, altered state |
| Drone (cine) | aerial glides, reveals | Epic, geographic |
| FPV drone | dives, gap-runs, chases | Adrenaline, immersion |

---

## AI-prompt tokens

Models are trained on real film vocabulary — **use the proper named term**, then
back it with a **plain-language clause** describing the *physical motion of the
camera*, because the model translates the clause more reliably than the jargon.
Order in the prompt: put the move inside the camera layer of the formula in
`../video-prompting/SKILL.md`
(`…[CAMERA: size + move + angle + lens]…`). **One move per clip.** Targets:
Seedance 2.0, Kling 3.0, Veo, Sora.

| Move | Named token | Plain-language clause that actually steers the model |
|---|---|---|
| Static | `static / locked-off shot` | "the camera does not move; only the subject and light move" |
| Push-in | `slow dolly in / push in` | "the camera moves slowly straight toward the subject, the framing tightening" |
| Pull-out | `dolly out / pull back` | "the camera moves slowly straight backward, revealing more of the surroundings" |
| Pan | `pan left / pan right` | "the camera rotates horizontally to the left, sweeping across the scene" |
| Tilt | `tilt up / tilt down` | "the camera pivots upward from the subject's feet to their face" |
| Truck/track | `tracking shot, camera trucks left` | "the camera glides sideways alongside the walking subject, keeping them in frame" |
| Following | `tracking / following shot` | "the camera follows behind the subject as they move forward" |
| Pedestal | `pedestal up / boom up` | "the camera rises straight up while staying level" |
| Crane | `crane up and out` | "the camera lifts up and away, pulling back to a high wide view" |
| Steadicam | `Steadicam shot` | "smooth gliding handheld camera floating with the subject, no shake" |
| Gimbal | `gimbal shot, smooth motion` | "fluid stabilized moving camera following the action" |
| Handheld | `handheld camera` | "subtle handheld shake, the frame breathing slightly" (or "aggressive handheld" for chaos) |
| Orbit/arc | `camera orbits the subject` / `arc shot` | "the camera circles slowly around the subject, who stays centered" |
| Whip pan | `whip pan` | "an extremely fast horizontal camera swing that blurs into motion streaks" |
| Dolly-zoom | `dolly zoom / vertigo effect` | "the camera pushes in while the background stretches and warps, subject staying the same size" |
| Drone (cine) | `aerial drone shot` | "a high sweeping aerial view gliding over the landscape" |
| FPV drone | `FPV drone shot` | "a fast first-person drone diving and weaving through the space" |
| Slider | `slider move` | "a subtle smooth lateral camera glide, gentle parallax" |
| Dutch roll | `dutch angle, camera rolls` | "the horizon tilts off-level and slowly rotates, creating unease" |
| SnorriCam | (rarely understood — describe it) | "the subject stays fixed and centered while the entire background spins and reels around them" |

### What models get wrong / ignore — flag list

- **"Cinematic" is not a move.** It biases grade and DOF, not camera path.
  Always name the actual move. (Carried over from `../video-prompting/SKILL.md`.)
- **Dolly-in vs. zoom-in confusion.** Many models conflate them — a prompted
  "dolly in" often comes back as a crop/zoom with no perspective shift. If you
  need true parallax, say "the camera physically moves toward the subject,
  background perspective shifting." Conversely, true optical zoom is unreliable;
  most models fake it as a push.
- **Dolly-zoom is hit-or-miss.** Veo/Sora attempt it; Seedance/Kling often
  return a plain push-in. Spell out "background warps/stretches while the subject
  stays the same size" and accept variance. Verify the generation.
- **SnorriCam / body-locked rigs:** almost never recognized by name. Drop the
  jargon entirely and describe the *result* (subject locked, world spins).
- **Two moves at once usually yields neither.** "Crane down into a tracking
  Steadicam" collapses to mush. One move per clip; chain across clips.
- **Whip pan often dissolves into a generic blur or a hard cut.** Works best as
  the *out* of one clip matched to the *in* of the next, not as a within-clip
  transition the model invents.
- **Orbit drift:** a "360° orbit" frequently returns a half-arc plus subject
  warping. Specify "the camera circles slowly" and keep the subject simple/still
  to limit morphing.
- **FPV / fast moves trade stability for melt.** High camera velocity =
  more face/hand distortion. For a clean hero subject, prefer
  `static / locked-off` or a `slow push-in` and add the realism/stability suffix
  from `../video-prompting/realism.md` ("stable face, no morphing").
- **Motion amount is a dial.** Phrases like "subtle," "slow," "gentle" reduce
  artifacts; "fast," "aggressive," "rapid" increase both energy *and* drift.
  Match the move's speed words to the subject's tolerance for distortion.
- **Add weight to sell realism.** A perfectly smooth move can read as CGI. For
  photoreal output, borrow `realism.md`'s "camera weight" idea: "slight handheld
  imperfection," "subtle camera sway" — a touch of human imperfection makes the
  move believable.

---

### Cross-references

- **`shot-types.md`** — the size/angle the move begins and ends on.
- **`lenses-optics.md`** — focal length; the optical half of the dolly-zoom and
  crash-zoom; how lens choice changes apparent move speed and parallax.
- **`composition.md`** — what a reveal move uncovers; eyeline through a move.
- **`lighting.md`** — motivated light a move travels through.
- **`../video-prompting/SKILL.md`** — the prompt formula this slots into;
  **`models.md`** — per-model camera-token quirks; **`realism.md`** — camera-
  weight/stability suffix; **`../storyboard/`** — chaining one-move-per-clip into
  a sequence.

### Sources

- [Dolly zoom — Wikipedia](https://en.wikipedia.org/wiki/Dolly_zoom)
- [What is a Dolly Zoom — StudioBinder](https://www.studiobinder.com/blog/best-dolly-zoom-vertigo-effect/)
- [Garrett Brown (Steadicam) — Wikipedia](https://en.wikipedia.org/wiki/Garrett_Brown)
- [History of Steadicam — Tiffen](https://tiffen.com/pages/history-of-steadicam)
- [SnorriCam — Wikipedia](https://en.wikipedia.org/wiki/SnorriCam)
