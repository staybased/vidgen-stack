# Composition & Framing

> Module of the **cinematography** knowledge base. Composition is the deliberate arrangement of subject, space, and frame edges to direct the eye, establish hierarchy, and load each shot with meaning *before a single word is spoken*. Where lighting sets mood and lensing sets perspective, composition decides **what the audience looks at, in what order, and how they feel about the spatial relationships** between people and their world. It is the grammar layer of the image: shot size and framing are the "vocabulary," the 180-degree system is the "syntax," and aspect ratio is the "page size" everything is written on.

This file is a permanent reference. It covers: shot sizes, aspect ratios, the classical compositional rules (thirds, headroom/noseroom/leadroom, balance, negative space), the continuity/spatial system (180-degree line, screen direction, eyelines), depth and layering, the Dutch angle, and the practical differences between framing for cinemascope vs. vertical. The final section maps every concept to prompt tokens that actually steer Seedance, Kling, Veo, and Sora.

**Sibling modules** (cross-referenced throughout):
- `lensing` / lens choice — focal length, compression, depth of field, anamorphic. Shot size and lens are coupled: a given framing can be achieved at many focal lengths with very different feel.
- `camera-movement` — pans/tilts/dollies/cranes; movement *re-composes* the frame over time and can break or re-establish the 180 line.
- `lighting` — direction, quality, contrast; chiaroscuro and negative fill interact with negative space and depth.
- `color` — palette, contrast, separation; color is a primary tool of figure/ground separation and depth.
- `editing` / continuity — the 180-degree rule and eyelines are enforced (or broken) in the cut.
- `blocking-staging` — actor/camera choreography that produces two-shots, OTS, depth staging.

---

## 1. Shot Sizes (the shot-size scale)

Shot size = how much of the subject (and how much surrounding world) fills the frame. It is the single most legible compositional decision because it directly controls **psychological distance**: wider = more context, more isolation, more objectivity; tighter = more intimacy, more emotion, more subjectivity. The scale is conventionally keyed to the **human figure**.

| Abbrev | Name | What's in frame | Primary dramatic function |
|---|---|---|---|
| **EWS / XLS** | Extreme Wide / Extreme Long Shot | Subject tiny or absent; landscape/environment dominates | Scale, isolation, "you are here," god's-eye objectivity; the human dwarfed by world |
| **WS / LS** | Wide / Long Shot | Full body head-to-toe + substantial environment | **Establishing** geography & relationships; body language reads, face does not |
| **FS** | Full Shot | Whole body roughly fills frame height, minimal margin | Action, costume, full physical performance; transitional intimacy |
| **MLS / MFS** | Medium Long / Medium Full ("cowboy"/"American") | Knees-to-head (the "cowboy shot" cuts mid-thigh to show the holster) | Movement + some intimacy; classic Western/action staging |
| **MS** | Medium Shot | Roughly waist-up | The workhorse conversational shot; balances face + gesture |
| **MCU** | Medium Close-Up | Chest/shoulders-up | Dialogue intimacy; standard "interview" framing; face dominant, some body language |
| **CU** | Close-Up | Face fills frame (roughly top of head to chin/collar) | Emotion, interiority, reaction; the audience reads thought |
| **ECU / XCU** | Extreme Close-Up | A single feature — eyes, mouth, hands, an object detail | Maximum tension/intimacy or fetishized detail; abstracts the subject |

### Specialized & relational framings

- **Insert** — a CU/ECU of an object or detail (a watch, a note, a trigger finger) cut into a scene to deliver plot information or emphasis. Usually shot separately. Distinct from an ECU of a *performance* feature.
- **Cutaway** — a shot *away* from the main action (a reaction, an environmental detail) used to cover edits or add context. Compositionally it's any size; functionally it's a continuity tool (see `editing`).
- **Two-shot** — two subjects in one frame. The composition *encodes the relationship*: facing each other = connection/confrontation; both facing out = alliance/shared gaze; one large foreground + one small background = power imbalance (see depth, §6).
- **Three-shot / group shot** — three+ subjects; staging and depth keep hierarchy readable.
- **OTS (over-the-shoulder)** — frame one subject *over the shoulder/back of the head* of another. The foreground shoulder anchors POV, establishes who is "listening," and locks screen direction for the conversation. The shoulder occupies a lower-third or side mass; the speaking subject sits on a third-line. Reverse OTS = the matching shot from the other side (must respect the 180 line, §5).
- **POV (point-of-view)** — the frame *is* a character's eyeline; what they see, often bracketed by a "looking" shot (their face) before/after to bind subject to view. Handheld micro-motion or specific eye-height sells subjectivity.
- **Reaction shot** — a CU/MCU on a listener/observer; the meaning is in *what they're reacting to* off-screen.
- **Master / establishing** — typically a WS/EWS that holds the whole scene's geography; later coverage (MS/CU) is cut into it. The master "teaches" the audience the space so tighter shots stay oriented.

### The size-as-emotion principle
A scene's **shot-size progression** is itself dramaturgy: pushing *wider → tighter* over a sequence intensifies; cutting from a CU to a sudden EWS isolates or deflates. Withholding the close-up (staying wide through an emotional beat) reads as restraint/coldness; an unmotivated ECU reads as alarm. Shot size is coupled to lens (`lensing`): a CU on a long lens compresses and flatters/isolates; a CU on a wide lens distorts and confronts.

---

## 2. Aspect Ratios

Aspect ratio = width : height of the frame. It is the *shape of the stage* and sets the baseline "feel" before content. Wider ratios spread relationships horizontally and emphasize landscape/environment; taller/squarer ratios concentrate on the figure and the face.

| Ratio | Names / use | History & technical note | Dramatic feel |
|---|---|---|---|
| **1.33:1 (4:3)** | Academy silent / TV / "full frame" | 35mm silent standard; analog TV standard | Boxy, intimate, retro, "archival"; isolates a single figure; claustrophobic or formal. Used deliberately for period/memory (e.g. nostalgia, found-footage) |
| **1.375:1 ("Academy")** | 35mm sound standard | Adopted 1932 after optical soundtrack ate into the silent frame (22×16mm aperture) | Near-square; classical Hollywood; tight on faces |
| **1.85:1 ("Flat")** | US theatrical standard; one of two DCI digital-cinema formats | Debuted May 1953 as a widescreen answer to television | "Normal cinema"; grounded, drama-forward; enough width for two-shots without epic sprawl |
| **1.66:1** | European widescreen / some animation | 35mm European flat | Slightly taller than 1.85; gentle, often European arthouse |
| **1.90:1** | "Digital IMAX" / full-sensor (e.g. ARRI Alexa open gate); phone capture often near 19.5:9 | IMAX digital expanded ratio | Immersive, tall + wide; modern blockbuster "event" feel |
| **2.00:1 / 18:9** | "Univisium" (Storaro); common streaming compromise | Promoted by Vittorio Storaro; popular on premium TV | Cinematic but TV-safe; wide enough to feel filmic, tall enough for faces on small screens |
| **2.39:1 ("Scope" / "CinemaScope" / anamorphic widescreen)** | The widescreen DCI scope standard | Originally **2.35:1** (standardized ~1957); **changed to 2.39:1 by SMPTE in 1970** to make film **splices less visible** (often loosely called "2.40"); 2.35/2.39/2.40 are colloquially interchangeable but 2.39 is the modern spec | Epic, romantic, landscape; isolates a face in a sea of negative space; encodes scale and grandeur. The "movie movie" look |
| **1.43:1** | IMAX film (15/70) | Tall, near-square large-format | Total immersion; vertically engulfing |
| **9:16 (0.5625:1)** | Vertical / mobile / Reels / Shorts / TikTok | Phone-native | Body-and-face vertical; great for single-subject talking, poor for landscape & relationships; demands re-thinking of all horizontal rules (§7) |

### Why ratio matters compositionally
- **Wide (2.39)**: a single face occupies a small portion of width → vast lateral negative space → solitude, scale, "the world is bigger than this person." Two characters can sit at opposite edges with a chasm of empty frame between them — the gap *is* the subtext.
- **Tall/square (1.33, 9:16)**: pushes the eye onto the figure; harder to express relationship through horizontal distance, easier to stack foreground/background and use headroom/vertical layering.
- Letterboxing/pillarboxing inside a fixed delivery frame is itself an expressive choice (ratio shifts mid-film to mark timelines, dreams, or scope changes).

Sources: SMPTE 2.35→2.39 change (1970, splice visibility) and Academy 1.375 (1932), 1.85 (1953) per [Wikipedia: Aspect ratio (image)](https://en.wikipedia.org/wiki/Aspect_ratio_(image)).

---

## 3. The Classical Rules of Composition

### Rule of Thirds
Divide the frame into a 3×3 grid with two horizontal and two vertical lines. Place subjects and key edges on the **lines** and points of interest at the four **intersections** (the "power points"). The eye is naturally drawn to these off-center positions; centering can feel static, confrontational, or formal (deliberately so — see §4 symmetry). For faces, the **eyes** sit on or near the upper third line. Horizons go on the upper or lower third, *not* the middle, to bias toward sky (openness) or ground (weight).

> Note: the rule of thirds is a *default*, not a law. The deeper principle is intentional placement and dynamic tension; great composition often violates thirds for symmetry, golden-ratio spiraling, or center-frame "Wes Anderson"/Kubrick formality.

### Headroom
The space between the top of the subject's head and the top of the frame. **Correct headroom** keeps the subject grounded without "floating" or feeling decapitated. Conventions:
- Tighter shots → *less* headroom (in a CU the top of the head can crop off; the **eyes ride the upper third**).
- Too much headroom = subject sinks, looks small/weak, dead space dominates.
- Too little/negative headroom = tension, entrapment, claustrophobia (used intentionally).

### Noseroom / "looking room"
Extra space in the direction the subject is **facing/looking**. A profile or 3/4 subject should have more room in front of their gaze than behind. Correct noseroom feels natural and lets the gaze "breathe"; reversing it (space *behind* the head, subject crammed against the frame edge they face) creates unease, claustrophobia, or a sense of something pressing in — a deliberate tension device.

### Leadroom / "lead space"
Extra space in the direction a **moving** subject travels (a walker, a car). The subject is placed *behind center* so they move *into* open frame. Removing leadroom (subject pinned to the leading edge) makes motion feel blocked, doomed, or claustrophobic.

### Balance & Visual Weight
Every element has visual "weight" (size, contrast, color saturation, sharpness, faces, motion, implied gaze direction). Composition balances these across the frame:
- **Symmetrical balance** — equal weight either side; formal, ordered, stable, sometimes oppressive or ironic (Kubrick one-point perspective, Anderson dollhouse symmetry).
- **Asymmetrical balance** — a large subject on one side counterweighted by a small bright element or by *negative space* + gaze direction on the other; dynamic, naturalistic, "alive."
- **Unbalanced (intentional)** — heavy mass crammed to one edge; instability, anxiety, a frame "about to tip."

### Negative Space
The empty (or low-detail) area around the subject. Generous negative space = isolation, loneliness, contemplation, scale, or "room to think." Compressed/eliminated negative space = pressure, intimacy, claustrophobia. Negative space is *active*: an empty half-frame next to a person can carry as much meaning as the person. Strongly tied to aspect ratio (2.39 yields lateral negative space cheaply) and to lighting (`lighting`: negative fill / shadow can *create* negative space out of a lit area).

### Other framing devices
- **Framing within the frame** — using doorways, windows, mirrors, arches, foreground objects to box the subject. Adds depth, focuses attention, and can imply surveillance, entrapment, or voyeurism.
- **Leading lines** — roads, rails, architecture, light shafts that route the eye to the subject.
- **Frame edges as content** — what you crop *out* (and let the audience imagine) is a compositional statement.

---

## 4. Centering & Formal Composition (the anti-thirds tradition)

Deliberate dead-center framing reads as: control, ritual, confrontation (subject stares down the lens/audience), or a manufactured, dollhouse unreality. Symmetrical one-point-perspective corridors (hallways receding to a center vanishing point) feel ominous and inexorable. This is a valid, opinionated alternative to the rule of thirds — not a mistake. Flag it explicitly when you want it, because AI models default to centered subjects anyway (see §8).

---

## 5. The 180-Degree System (spatial continuity)

This is the **syntax** that keeps multi-shot scenes spatially coherent. It governs where the camera may go relative to the subjects so the audience never gets disoriented across a cut.

### The 180-degree line (axis of action)
Imagine a straight line through the two main subjects (or along a subject's direction of action/movement). The camera must stay on **one side** of that line. As long as all shots are taken from that 180° half-circle, **screen direction is preserved**: a character on screen-left stays on screen-left, and two people facing each other keep consistent left/right positions across all the coverage.

### Crossing the line / "jumping the axis"
Cutting to a shot from the *other* side flips everyone's screen position — character A jumps from left to right between cuts. The audience momentarily can't tell who is where or who is facing whom. This is the classic **continuity error**, but it is also a deliberate tool: crossing the line can signal a power shift, a psychological break, disorientation, or the start of a new spatial relationship. To legally change sides, use a **neutral/cross-the-axis device**: a camera move (dolly/arc) that *shows* the cross, a cutaway, a shot directly *on* the line, or a character who reorients the staging.

### Screen direction
The consistent left/right (and into/out-of-frame) orientation of movement and gaze. Key rules:
- A subject exiting frame-right should **enter the next shot frame-left** to read as continuing the same journey (continuity of direction).
- **Eyeline match** — when character A (looking screen-right) cuts to what they see, the looked-at subject should be framed as if at that screen position; the *return* shot of B looks screen-left. Mismatched eyelines (both looking the same way, or wrong heights) destroy the sense that they share a space or are even talking to each other.
- **Eyeline height** encodes power: looking *down* (camera high, subject below the eyeline) diminishes; looking *up* (camera low) elevates. In an OTS pair, matching the two eyelines keeps the conversation level; deliberately mismatching them stages dominance.
- **Neutral shots** (subject walking straight toward or away from camera) carry *no* screen direction and can be used to reset it.

### The 30-degree rule (companion)
Successive shots of the same subject should differ by **at least ~30° of camera angle** (and ideally a shot-size change) or the cut looks like a **jump cut** — a jarring "pop." This is a composition/continuity coupling: change angle *and* size between coverage shots. (See `editing`.)

The whole 180 system is enforced *in the cut*, so it lives at the boundary of composition and `editing`. For AI single-shot generation it matters mainly when you generate **a sequence meant to cut together** — keep the implied subject positions and gaze directions consistent shot to shot.

---

## 6. Depth & Layering

A frame is 2D pretending to be 3D. **Layering** — placing distinct visual planes at different distances — is the primary way to make an image feel deep, dimensional, and "cinematic" rather than flat.

### The three planes
- **Foreground (FG)** — nearest the camera; often out-of-focus framing elements (a shoulder, leaves, a railing, smoke). Adds depth instantly, creates the sense the camera is *embedded in* the world, and can frame/obscure (voyeurism, intimacy).
- **Midground (MG)** — usually where the subject lives; the focal plane.
- **Background (BG)** — the world behind; establishes place, scale, and (via focus) separation.

A shot with clear, occupied FG/MG/BG layers reads as deep and intentional; a shot with the subject pasted on an undifferentiated backdrop reads flat and "video-ish."

### Depth cues (how to build it)
- **Selective focus / shallow DOF** — sharp subject against soft FG/BG isolates and separates (figure/ground). Deep focus keeps all planes sharp for democratic, information-rich frames (Welles/Toland). Coupled tightly to `lensing` (aperture, focal length, sensor).
- **Overlap / occlusion** — nearer objects partly cover farther ones; the strongest, most reliable depth cue.
- **Atmospheric perspective** — haze/fog/smoke fading distant planes (also a `lighting` tool).
- **Linear perspective & converging lines** — receding parallels (roads, hallways) imply depth.
- **Relative size & vertical position** — known objects smaller/higher in frame read as farther.
- **Lighting separation** — a rim/back light or a brighter/darker BG separates subject from ground (see `lighting`); color contrast does the same (`color`).
- **Camera movement parallax** — lateral movement makes FG/MG/BG slide at different rates, the most powerful *dynamic* depth cue (see `camera-movement`).

### Depth as drama
- **Deep staging / staging in depth** — placing actors at different distances (one near, one far) so blocking happens *toward and away* from camera, not just left/right. Encodes hierarchy (foreground figure dominates), eavesdropping, and tension within a single unbroken shot.
- A large FG subject + small BG subject = power/threat imbalance without a word.

---

## 7. The Dutch Angle (canted frame)

Tilting the camera so the horizon is **not level** (the frame rotates on the lens axis). Also "Dutch tilt," "canted angle," "oblique angle." Dramatically it signals: psychological unease, disorientation, instability, intoxication, danger, madness, or a world "off its axis." Mild tilts (5–15°) create subtle disquiet; extreme tilts (30–45°) shout expressionism (German Expressionism origin; comic-book villains; thrillers/horror).

Caveats: it is a high-salience, easily-overused device — a little goes a long way, and an unmotivated Dutch reads as amateurish. It also breaks the horizon-on-thirds convention by design. Often paired with low/high angles and wide lenses for maximum dislocation.

---

## 8. Framing for Cinemascope vs. Vertical

The same scene must be **composed differently** for 2.39 (wide) and 9:16 (vertical). This is not cropping — it is recomposition.

### Cinemascope / wide (2.39, 2.00, 1.85)
- Exploit the **horizontal axis**: stage relationships left↔right; use lateral negative space for isolation; let landscape breathe.
- Faces in CU sit with large empty width beside them → loneliness/scale; or balance two faces at opposite thirds.
- Headroom is small relative to width; the frame is "all about the horizon and the lateral spread."
- Symmetry and one-point perspective read epic.
- Risk: empty/dead center; you must *fill or intentionally void* the wide flanks.

### Vertical (9:16) — re-think everything
- The frame is **tall and narrow**: horizontal staging dies (two people side-by-side don't fit comfortably; relationships must stack or be shot singly).
- **Vertical layering wins**: foreground-to-background depth, top-to-bottom stacking, headroom and "footroom" carry weight.
- A single subject head-to-waist is the native unit; faces dominate.
- Rule-of-thirds still applies but the *vertical* third lines matter most; keep the subject on a vertical third or centered, eyes on the upper third.
- Negative space goes *above/below*, not beside.
- Text/UI safe zones (platform chrome top & bottom) crop the extreme top and bottom — keep critical content in the central ~80% vertically.
- Movement reads better toward/away (Z-axis) than left/right (which exits the narrow frame instantly).
- It is unforgiving of wide establishing shots; favor mediums/CUs and use a quick wide only for orientation.

### Mid-ratios (2.00 / 16:9)
Compromise frames: cinematic spread without abandoning the face on small screens. 16:9 is the safe "TV-cinematic" default; 2.00 (Univisium) is the streaming-era "filmic but face-friendly" choice.

---

## 9. Quick reference: what each choice *conveys*

| Choice | Reads as |
|---|---|
| EWS / vast negative space | isolation, scale, objectivity, "small human, big world" |
| CU / ECU | intimacy, emotion, interiority, tension |
| Low angle (camera below eyeline) | power, dominance, heroism, threat |
| High angle (camera above) | weakness, vulnerability, surveillance, smallness |
| Eye-level | neutral, equal, naturalistic |
| Centered / symmetrical | control, ritual, formality, unreality, confrontation |
| Rule-of-thirds / off-center | natural, dynamic, alive |
| Generous noseroom/leadroom | comfort, freedom, natural motion |
| Reversed/short noseroom | unease, entrapment, something off-frame pressing in |
| Shallow DOF | isolation, focus, "cinematic" separation |
| Deep focus | information, democracy of detail, realism |
| Strong FG/MG/BG layering | depth, immersion, production value |
| Dutch angle | instability, danger, madness, disorientation |
| OTS | conversation POV, who's listening, locked screen direction |
| 2.39 scope | epic, romantic, grand, lonely |
| 1.33 / Academy | retro, intimate, formal, claustrophobic, memory |
| 9:16 vertical | mobile-native, single-subject, face-forward |

---

## AI-prompt tokens

How to phrase composition for text-to-video / image models. **Left column = the exact named term to include; middle = a plain-language clause that reinforces it (models respond better to the term *plus* a description); right = reliability.** General truth across Seedance, Kling, Veo 3, Sora: these models were trained on captioned film/photo data, so **named shot-size and angle terms work well**, **precise geometric/continuity rules (180°, exact thirds, eyeline matching) are weak or ignored**, and **aspect ratio is usually a parameter, not a prompt word.**

### Shot size — reliable
| Token | Reinforcing clause | Reliability |
|---|---|---|
| `extreme wide shot` / `establishing shot` | "tiny figure dwarfed by vast landscape" | Strong — well understood |
| `wide shot` / `full shot` | "full body visible head to toe, environment around them" | Strong |
| `medium shot` | "framed from the waist up" | Strong |
| `medium close-up` | "framed from the chest up" | Good |
| `close-up` | "face fills the frame" | Strong |
| `extreme close-up` | "just the eyes" / "just the hands" | Good (can over-zoom) |
| `cowboy shot` / `American shot` | "framed from mid-thigh up" | Medium — "cowboy shot" often missed; use "from the thighs up" |
| `over-the-shoulder shot` | "viewed over a person's shoulder toward the other speaker" | Good — but the FG shoulder may be malformed/morph |
| `two-shot` | "two people sharing the frame" | Medium — describe their placement instead |
| `POV shot` / `first-person view` | "as seen through the character's eyes" | Medium — inconsistent; reinforce with "hands visible at bottom of frame" if needed |
| `insert shot` / `close-up of [object]` | "detailed close-up of the [watch/note]" | Use object CU phrasing; "insert" as a term is ignored |

### Angle & tilt — reliable
| Token | Reinforcing clause | Reliability |
|---|---|---|
| `low-angle shot` | "camera looking up at the subject" | Strong |
| `high-angle shot` | "camera looking down at the subject" | Strong |
| `eye-level shot` | "camera at the subject's eye height" | Strong |
| `Dutch angle` / `canted angle` | "tilted horizon, frame rotated for unease" | Good — "Dutch angle" recognized; "tilted horizon" reinforces. Can be too subtle; specify "strongly tilted" |
| `bird's-eye view` / `top-down` / `overhead` | "directly above looking straight down" | Strong |
| `worm's-eye view` | "from the ground looking steeply up" | Medium |

### Composition rules — partial / weak
| Token | Reinforcing clause | Reliability |
|---|---|---|
| `rule of thirds` | "subject positioned off-center on the left/right third" | Weak as a phrase — instead say "subject on the right side of the frame" |
| `centered composition` / `symmetrical framing` | "perfectly centered, symmetrical, one-point perspective" | Good — models *default* to centered, so this is easy; great for Kubrick/Anderson look |
| `negative space` | "lots of empty space around the small subject" | Medium — "empty space" / "minimalist composition" reinforces |
| `headroom` / `noseroom` / `leadroom` | describe directly: "space above the head," "looking toward open space on the left" | Weak as jargon — **always** translate to spatial description |
| `framed through a doorway/window` | "shot through a doorway framing the subject" | Good — concrete framing devices land well |
| `leading lines` | "a road leading toward the subject" | Medium — describe the line concretely |

### Depth & layering — medium, very prompt-able if described
| Token | Reinforcing clause | Reliability |
|---|---|---|
| `shallow depth of field` / `bokeh` | "sharp subject, blurred background" | Strong — one of the most reliable cinematic cues |
| `deep focus` | "everything sharp foreground to background" | Medium |
| `foreground / midground / background` | "out-of-focus leaves in the foreground, subject in the midground, city in the background" | Good when you name the actual layer contents |
| `atmospheric / volumetric / haze` | "hazy depth, light rays, foggy background" | Strong — models love atmosphere |
| `staging in depth` | "one person close to camera, another far behind" | Medium — describe the two distances |

### Aspect ratio — usually a setting, not a prompt
| Token | How to apply | Reliability |
|---|---|---|
| `2.39:1` / `cinemascope` / `anamorphic widescreen` / `widescreen 2.39` | Use the platform's aspect-ratio **parameter** (e.g. 16:9 vs 9:16 selectors); add "anamorphic widescreen, cinematic black bars" in prompt as a hint | Mixed — **prompt words rarely force exact ratio**; set the parameter. "Anamorphic" *does* nudge lens-flare/oval-bokeh look |
| `9:16` / `vertical` | Set the vertical output parameter; phrase composition for a tall frame ("vertical composition, subject centered, full-height figure") | Set parameter; prompt alone unreliable |
| `1.33:1` / `4:3` / `Academy ratio` / `boxy` | Set parameter if available; "vintage 4:3 framing" as a stylistic nudge | Weak via prompt; prefer parameter or post-crop |
| `letterboxed` / `black bars` | "cinematic letterbox black bars top and bottom" | Medium — models may paint *fake* bars onto a 16:9 image rather than truly change ratio (a distortion to watch for) |

### Continuity system — mostly NOT controllable in single-shot gen
- **180-degree rule, screen direction, eyeline match, 30-degree rule**: these are *editing/continuity* concepts across multiple shots. A single generation has no "cut," so the terms are effectively **ignored**. When generating a **sequence intended to cut together**, enforce them yourself by writing consistent subject placement and gaze direction into each shot's prompt (e.g. "she looks toward screen-right" in shot A, "he looks toward screen-left" in the reverse). Do not expect the model to maintain the axis automatically. See `editing` and `storyboard` siblings for sequence-level control.

### Known model distortions to flag
- **Centering bias**: all four models gravitate to centered subjects; off-center/thirds framing needs explicit spatial instruction and may still drift.
- **Over-the-shoulder & hands**: FG shoulders, hands, and ECUs of hands frequently morph/warp; verify and reroll.
- **Fake letterbox**: requesting "cinematic" or "2.39" can yield a 16:9 image with *painted-on* black bars rather than a true reframe — set the ratio parameter instead.
- **Dutch angle drift**: mild tilts often self-correct to level; specify "strongly tilted / 30 degrees" for a visible cant.
- **Aspect-ratio words ≠ aspect ratio**: ratio is almost always a UI/parameter choice; treat prompt ratio words as weak stylistic hints only.
- **POV inconsistency**: "POV" yields anything from a true first-person frame to a third-person shot of someone; reinforce with concrete cues (visible hands, headset, gun sights).

---

### See also
`lensing` (focal length ↔ shot size ↔ depth of field), `camera-movement` (re-framing over time, parallax, crossing the axis on a move), `lighting` (separation, negative fill, atmosphere), `color` (figure/ground separation), `editing` (180/30 rules, eyeline & screen-direction continuity), `storyboard` & `video-prompting` (sequence-level shot planning and prompt syntax).
