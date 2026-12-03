# Crew Roles & On-Set Workflow

A module of the **cinematography** knowledge base. This file covers *who does what on a film crew and the vocabulary they use*, plus the production pipeline that carries an image from capture to a finished, color-graded master. It exists so the AI-video tool can speak the authentic production register — using "the DP wants a low-key key with a hard backlight," "shot's a clean single, slate it MOS," or "grade it warm in the DI" — instead of vague, amateur phrasing.

Knowing the crew vocabulary matters for the *look* because in real production, look decisions are owned by specific people (the DP owns the image; the gaffer owns the light; the colorist owns the grade), and the named terms they use map precisely onto controllable visual variables. Prompts written in that register tend to be more specific, more physically grounded, and more likely to produce a coherent cinematic frame.

> Sibling modules: **lighting** (lighting design, ratios, quality, motivation), **camera-movement** (operating, rigs, moves), **lenses-optics** (focal length, focus, depth of field), **color-grading** (the colorist's craft in detail), **composition-framing** (shot sizes, coverage geometry). This module is the connective tissue: it names the people and the pipeline; the siblings go deep on each craft.

---

## 1. The chain of command (above-the-line vs below-the-line)

Production splits roughly into **above-the-line** (creative leadership negotiated individually: director, producers, writers, principal cast) and **below-the-line** (the crewed departments paid against the budget schedule). The look of the image is owned almost entirely below the line, by the camera, grip, electric, and post departments — but it is *directed* from above by the director and the DP.

The creative authority over the **image** flows like this:

**Director → DP (Director of Photography) → Camera Operator + Gaffer + Key Grip → their crews.**

The director decides *what the scene means and what we feel*; the DP decides *how light, lens, and frame deliver that*; the operator, gaffer, and key grip execute it physically.

---

## 2. The director

The **director** is the creative author of the film. On set they own performance, blocking (where actors move), tone, pacing, and the final say on whether a take is good ("that's the one," "go again," "moving on"). They do **not** usually touch the camera or lights directly — they describe intent and trust the heads of department to deliver.

Director vocabulary the tool should recognize:

- **"Blocking"** — staging actor movement in the space. Blocking dictates where the camera must be and how it must move.
- **"Coverage"** — the set of shots needed to cut a scene together (see §11). "Do we have our coverage?" means "can the editor build this scene?"
- **"Action / Cut"** — start and stop. **"Reset"** — return to top for another take.
- **"That's a wrap"** — done with this actor / scene / day / show (wrap on the talent, company wrap, picture wrap).
- **Director's vision / tone / register** — the felt quality (intimate, operatic, kinetic, observational) that drives every other choice.

Related role: the **1st AD (First Assistant Director)** runs the floor — calls the roll, manages the schedule, keeps the day on time. The AD is logistics, not look, but the AD's calls ("rolling," "settle," "lock it up," "background action") are the on-set soundtrack and belong in the register.

---

## 3. DP / Cinematographer (Director of Photography)

The **DP** (also **DoP**, or **cinematographer**) is the head of the camera and lighting departments and the single person most responsible for the *look*. They translate the director's intent into concrete choices: lens, exposure, contrast ratio, color temperature, camera height, movement, and the overall lighting design. The DP **lights and exposes**; they typically do **not** operate the camera on larger productions (a dedicated operator does) and never physically rig lights (the gaffer's crew does).

What the DP's choices *convey* dramatically (this is the heart of the look):

| DP choice | Dramatic meaning it conveys |
|---|---|
| **Low-key, high-contrast lighting** (deep shadow, hard key) | Tension, threat, moral ambiguity, noir, isolation |
| **High-key, low-contrast** (bright, soft, even) | Safety, comedy, optimism, clinical/corporate flatness |
| **Hard light** (sharp shadows) | Harshness, exposure, scrutiny, heat |
| **Soft light** (wraparound, gentle falloff) | Tenderness, beauty, romance, memory |
| **Long lens, shallow focus** | Subjective isolation, compression, voyeurism |
| **Wide lens, deep focus** | Context, environment as character, vulnerability in space |
| **Warm palette** | Nostalgia, intimacy, comfort, decay |
| **Cool / desaturated palette** | Alienation, dread, sterility, modernity |
| **Motivated light** (justified by a visible/implied source) | Realism, immersion; the audience believes the world |

Key DP terms: **exposure** and **stop** (one f-stop = double/half the light), **key light**, **fill**, **backlight/rim**, **contrast ratio** (key-to-fill, e.g. 2:1 soft vs 8:1 dramatic — see **lighting** module), **color temperature** (warm ~3200K tungsten vs cool ~5600K daylight), **practical** (a light that appears in frame, like a lamp), **motivation** (the in-world reason a light exists). The DP also chooses **camera, format, and lenses** with the 1st AC's input (see **lenses-optics**).

---

## 4. Camera Operator

The **camera operator** physically runs the camera during the take — they own **framing in motion**: holding the composition, executing the pan/tilt, keeping the headroom and lead room, and "finding" the frame as actors move. On a big show the DP designs the shot and the operator executes it; on smaller jobs (and most documentary/indie work) the DP operates themselves (an **operating DP**).

Operator vocabulary:
- **"Frame up / frame off"**, **headroom**, **lead room / nose room**, **the line** (the 180° axis — see **composition-framing**).
- **"Soft / hot / on the nose"** — the operator's read of whether composition and timing landed.
- Operating styles convey feeling: **locked-off** (formal, controlled, observational), **handheld** (immediacy, urgency, documentary truth), **smooth float** (Steadicam/gimbal — dreamlike, gliding, premeditated). See **camera-movement**.

---

## 5. 1st AC / Focus Puller (First Assistant Camera)

The **1st AC**, also called the **focus puller**, is responsible for **focus** — keeping the intended subject sharp through a take, often with no monitor of the focus plane and no ability to see through the lens. This is one of the most respected technical crafts on set; a blown focus kills an otherwise perfect take. They also build the camera, change lenses, and maintain it.

- **"Pulling focus"** — riding the focus by hand (or via wireless follow-focus) as subject or camera distance changes.
- **Marks** — physical reference points (tape on the floor, marked positions on the lens barrel) for repeatable focus pulls; **"hitting the marks"** = both actor and focus land where rehearsed.
- **Rack focus** — a deliberate, visible shift of focus from one subject/plane to another within a shot. Dramatically it **redirects the audience's attention** and links or contrasts two elements (foreground to background, one face to another). A signature expressive tool.
- **Stop / T-stop**, **depth of field**, **focus distance** — the 1st AC's daily math (see **lenses-optics**).

---

## 6. 2nd AC / Clapper Loader (Second Assistant Camera)

The **2nd AC** (in film, the **clapper loader**) supports the 1st AC and owns the **paperwork and the slate**:

- Operates the **slate / clapperboard** — the hinged board clapped at the head of each take. It carries production, scene, and take info and the **clap** gives editorial a single-frame **sync point** to align picture and sound (see §10).
- Maintains the **camera report** (a log of every take: scene/shot/take, lens, stop, filters, comments, circled takes) — the metadata bridge to post.
- Marks actors (lays the focus marks), changes/labels media or film magazines, manages slates and labeling.

The 2nd AC's documentation is *why post can find anything*. Garbage logs = lost selects.

---

## 7. Gaffer (Chief Lighting Technician) + electric department

The **gaffer** is the head of the **electrical/lighting department** and the DP's right hand for light. The DP says *what the light should look like*; the gaffer figures out *how to make it* — which fixtures, where, how powered, how shaped (diffusion, flags, gels). The gaffer owns power distribution and crew safety around electricity.

- **Best boy electric** — the gaffer's second-in-command; runs the electric crew, gear, and logistics.
- **Electricians / "sparks"** — set the lamps, run cable, rig fixtures.
- Tools/terms: **diffusion** (softens), **flag / cutter** (blocks/shapes), **gel** (colors/corrects), **bounce** (soft fill off a surface), **practical** (in-frame source the gaffer dims and balances). The gaffer's craft is the physical realization of everything in the **lighting** module.

The split to remember: **electric makes light; grip controls and blocks light (and rigs the camera).**

---

## 8. Key Grip + grip department

The **key grip** heads the **grip department**, which handles two things: (1) everything the camera physically rides on or is rigged to (dollies, cranes, car rigs, mounts) and (2) the *control* of light — the flags, nets, silks, frames, and overheads that shape, cut, and diffuse what the electric department creates.

- **Best boy grip** — the key grip's second.
- **Dolly grip** — pushes/pulls the dolly and operates the crane; executes the physical move the operator frames (see **camera-movement**). A great dolly grip is an unsung performer — their timing *is* the move.
- Tools: **dolly**, **crane / jib**, **slider**, **C-stand**, **flag/silk/net/floppy**, **apple box**, **overhead frame / butterfly**.

The grip/electric distinction is the most common amateur confusion: if it **creates** light, it's electric; if it **shapes, blocks, or supports** (camera or light), it's grip.

---

## 9. DIT (Digital Imaging Technician)

The **DIT** is the bridge between the camera and post in digital production. On set they manage the **image data** and the **on-set look**:

- **Data wrangling / offload** — copying camera media to redundant drives with verified checksums (you don't lose a day's footage). Sometimes a separate **data wrangler** / **loader** does pure offload while the DIT focuses on image.
- **Live look / monitoring** — building and applying a **LUT** (Look-Up Table) or **CDL** so the director and DP see an approximate final look on the monitor, not flat raw/log footage.
- **ASC-CDL (Color Decision List)** — the industry-standard, portable color-metadata format that carries a basic grade from set into dailies and final color. It is exactly **ten numbers**: **Slope, Offset, Power** (the "SOP") for each of R, G, B (nine values), plus one **Saturation** value applied to all channels in combination. This is *how the DP's on-set intent survives into the colorist's suite.* [ref: https://en.wikipedia.org/wiki/ASC_CDL , https://pomfort.com/article/an-in-depth-look-at-asc-cdl-based-color-controls/]
- **Log vs LUT** — cameras record flat, wide-gamut **log** to preserve dynamic range; a **LUT** is the math that maps log into a viewable/graded image. The DIT manages this so "what we see on set" is meaningful.

The DIT protects both the *data* (nothing lost) and the *look* (intent preserved), without committing to the final grade.

---

## 10. The slate, takes, and sync

- **Slate / clapperboard** — identifies the take and provides the **sync clap**. A **smart slate** also displays running **timecode** for automatic sync.
- **"Marker!" / the clap** — the moment that gives editorial a frame-accurate picture-to-sound sync point.
- **MOS** — a shot recorded **without sound** (apocryphally "mit out sound"). The slate is shown without clapping, hands flat, often marked "MOS."
- **Tail slate / end sticks** — slating at the *end* of a take (board upside-down) when slating the head would disrupt the actor or action.
- **Take** — one recorded attempt. **"Take 3, circle it"** — the DP/script supervisor flags a take as a keeper (a **circle take** / **selected take**).
- **Pickup** — re-shooting only part of a shot (e.g. just the end), not the whole thing.
- **Script supervisor ("scripty")** — tracks **continuity** (eyelines, screen direction, props, wardrobe, dialogue accuracy) and logs which takes are circled. Their notes are a second metadata spine into the edit.

---

## 11. Coverage, shot sizes, and selects

**Coverage** is the menu of shots that lets an editor assemble a scene with freedom. Classic dramatic coverage of a two-person dialogue:

- **Master / wide** — the whole scene staged, establishing geography and blocking.
- **Singles / OTS (over-the-shoulder)** — each character covered separately so the editor can choose who to be on.
- **Two-shot**, **inserts** (a hand, a phone, a clock), **cutaways** (reactions, environment).

Why it matters dramatically: *coverage is the editor's vocabulary.* A scene shot only as a locked master feels theatrical and detached; rich coverage with tight singles lets the cut control emphasis, rhythm, and emotional proximity. Choosing **not** to cover (a sustained single take, a "oner") is itself a strong stylistic statement of immersion or unease.

- **Shot size language**: ECU (extreme close-up), CU (close-up), MCU, MS (medium), MLS, WS/LS (wide/long), EWS/establishing. (Full geometry in **composition-framing**.) Tighter = more intimate/intense; wider = more context/isolation.
- **Selects / selected takes** — the curated good takes pulled for the editor; the first filter between everything shot and what gets cut.

---

## 12. Pre-production: how a shot is planned

Before anything rolls, the look is designed on paper:

- **Lookbook / mood board** — a curated reference of images (film stills, photography, paintings, palettes) that fixes the visual target. This is the single most useful artifact to *describe* in an AI prompt because it is, literally, a reference look. The DP, director, and production designer build it together.
- **Storyboard** — drawn frames of key shots: composition, lens feel, camera position, movement (arrows). It locks visual intent before the day.
- **Shot list** — the ordered, textual plan of every shot: shot number, size, lens, movement, subject/action, and notes. The shot list is the production's to-do list and maps almost 1:1 onto the prompt fields a video tool needs (size + angle + lens + move + subject + light + duration). See the **storyboard** skill for the canonical shot-list columns.
- **Floor plan / overhead diagram** — top-down map of set, actor blocking, camera positions, and lighting setups. The crystallization of blocking + lighting design.
- **Previz** — animated rough versions of complex sequences (VFX/action) to plan camera, timing, and staging.

---

## 13. The on-set-to-post pipeline (capture → finish)

The canonical path an image takes:

1. **Capture** — camera records (log/raw); 2nd AC/DIT log it; DIT offloads + applies on-set CDL/LUT.
2. **Dailies** — the day's footage, synced (picture+sound via the clap/timecode), with the on-set look applied, distributed for the director/producers/editor to review next morning. Dailies = the first viewable, color-approximate version.
3. **Editorial / the cut** — the editor assembles selects into scenes; **assembly → rough cut → fine cut → picture lock**. Once **locked**, picture no longer changes (so sound, VFX, and color can finalize against a stable timeline).
4. **Conform / online** — relinking the locked edit back to the full-resolution camera originals (the offline edit often runs on lightweight proxies).
5. **DI (Digital Intermediate) / grade** — the **colorist** does the final color grade in a suite (DaVinci Resolve, Baselight) — balancing shots, shaping contrast and palette, building the final look, often starting from the DP's on-set CDL and the lookbook. The DP supervises; this is where the *look* is finally authored. (Deep detail in **color-grading**.)
6. **Finish / master / deliverables** — VFX, titles, final sound mix married to graded picture; output to delivery masters (theatrical, streaming, broadcast) in the required formats and color spaces.

The throughline of the **look**: lookbook → DP's lighting/exposure on set → DIT's CDL → dailies → colorist's DI grade. The on-set CDL is the same intent the colorist refines — which is why "shot it warm, graded it warmer in the DI" is a coherent, real sentence.

### Key post roles
- **Editor** — story rhythm, performance selection, pacing; the second author of the film.
- **Colorist** — final color and contrast; balances and beautifies, builds the signature look in the DI.
- **VFX supervisor**, **sound designer / re-recording mixer** — round out finish; outside this module's scope but part of the pipeline.

---

## 14. AI-prompt tokens

Mapping the production register to phrasing that steers **Seedance, Kling, Veo, and Sora**. Use the **named term + a plain-language clause** — current video models respond far better to the *visible consequence* of a crew choice than to the crew title itself. The pattern: name the look, then describe what it physically does to the frame.

### Tokens that steer well
| Concept (named term) | Prompt phrasing that works | What it does |
|---|---|---|
| **Low-key lighting** | "low-key lighting, deep shadows, single hard key light, most of the frame in darkness" | Strong, reliable mood control toward tension/noir |
| **High-key lighting** | "high-key lighting, bright and evenly lit, soft shadows" | Reliable; pushes clean/safe/comedic |
| **Soft light** | "soft diffused light, gentle shadow falloff, wraparound illumination" | Works well; flattering, romantic |
| **Hard light** | "hard directional light, sharp-edged shadows, high contrast" | Works; harsh/dramatic |
| **Backlight / rim** | "strong backlight rimming the subject, separating them from the background" | Usually renders; adds depth/glamour |
| **Practical light** | "lit only by a practical lamp in frame, warm glow" | Often works; reads as motivated/cinematic |
| **Shallow depth of field** | "shallow depth of field, subject sharp, background soft and blurred (bokeh)" | Strong, reliable — a top cinematic cue |
| **Deep focus** | "deep focus, everything from foreground to background sharp" | Works, but models drift back to shallow; restate it |
| **Master / wide shot** | "wide establishing shot, full scene visible" | Reliable framing control |
| **Close-up / ECU** | "close-up on the face" / "extreme close-up on the eyes" | Reliable |
| **Over-the-shoulder** | "over-the-shoulder shot, foreground shoulder soft, subject facing camera" | Usually works |
| **Handheld** | "handheld camera, subtle natural shake, documentary feel" | Reliable movement/energy cue |
| **Locked-off / static** | "static locked-off camera, no movement" | Reliable — and useful to *suppress* unwanted drift |
| **Steadicam / gimbal float** | "smooth gliding gimbal movement, floating Steadicam" | Generally works for smooth motion |
| **Warm palette / cool palette** | "warm amber color grade" / "cool desaturated teal grade" | Strong, reliable color steering |
| **Motivated / cinematic lighting** | "cinematic motivated lighting" | Helpful general nudge toward film-like light |
| **Color temperature** | "warm tungsten 3200K interior" / "cool daylight 5600K" | The descriptive words work; the Kelvin number is mostly decorative |

### Tokens models ignore, distort, or misread — avoid or translate
| Term | Problem | Use instead |
|---|---|---|
| **Rack focus** | Models rarely execute a *focus change within the shot*; they freeze one focus state | Describe the start and end emphasis, or accept it won't render mid-shot |
| **Pull focus / focus puller** | Crew title; no visual meaning to the model | "shallow depth of field, sharp on the subject" |
| **Coverage / single / two-shot (as jargon)** | "Coverage" means nothing to a model; "single" is ambiguous | Use explicit shot size + subject count: "medium shot of two people" |
| **Slate / take / MOS / circle take** | Pure production paperwork; will be ignored or, worse, *render a clapperboard in frame* | Omit entirely from the visual prompt |
| **Gaffer / key grip / DIT / DP (as roles)** | Crew titles carry no pixels | Translate to the look: lighting quality, contrast, movement, grade |
| **f-stop / T-stop numbers** | Inconsistent; "f/1.4" sometimes nudges shallow DoF, often ignored | "shallow depth of field" / "deep focus" in words |
| **Specific lens mm (e.g. "85mm")** | Loosely honored at best; results vary by model | Pair with effect: "long lens compression, shallow focus" or "wide-angle, expansive" |
| **CDL / LUT / log / DI / grade (pipeline terms)** | Workflow terms, not image descriptions | Describe the final color: "warm filmic grade, lifted blacks, soft contrast" |
| **Dailies / picture lock / conform / dolly grip** | Pipeline/crew vocabulary with zero visual mapping | Omit |

**Rule of thumb for the tool:** convert any crew/pipeline term into the *visible result on the frame* before sending it to a video model. The crew register is for talking to the user and structuring intent; the model only understands light, lens effect, framing, motion, and color.

---

### Sources
- ASC-CDL math and the ten-value SOP+Saturation structure: https://en.wikipedia.org/wiki/ASC_CDL ; https://pomfort.com/article/an-in-depth-look-at-asc-cdl-based-color-controls/ ; https://www.niwa.nu/2013/05/color-decision-list-introduction/
- Remaining role definitions, slate/coverage/pipeline terminology, and dramatic-meaning mappings reflect standard professional production practice.
