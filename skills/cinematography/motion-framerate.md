# Frame Rate & Motion

> Module of the **cinematography** knowledge base for the cinematic AI-video prompt tool.
> Siblings: `shot-composition.md`, `camera-movement.md`, `lighting.md`, `lens-optics.md`, `color-grade.md`.
> Cross-feeds: `video-prompting` skill (prompt syntax), `storyboard` skill (shot-list "duration" + "camera move" columns).

## What this domain is, and why it owns the "look"

Frame rate and shutter are the two dials that govern *how motion is recorded across time*. Composition decides what is in the frame; lensing decides how it is rendered optically; **frame rate and shutter decide how that frame relates to the frame before and after it.** They are the single biggest reason footage reads as "cinematic," "video-y," "newsreel," "dreamy," or "hyper-real."

Two independent variables do all the work:

1. **Capture frame rate** — how many frames the camera records per second (fps).
2. **Shutter angle / shutter speed** — how long each individual frame is exposed, i.e. how much *motion blur* is baked into each frame.

A third variable — **playback / project frame rate** — closes the loop: the relationship between capture rate and playback rate is what produces normal speed, slow motion, or fast motion. The terms *overcrank* and *undercrank* describe that relationship, not the camera in isolation.

Everything in this module is a permutation of those three.

---

## 1. Frame rate (capture & playback cadence)

"Cadence" is the felt rhythm of motion that a frame rate produces. The number is not aesthetically neutral — audiences have learned to associate specific rates with specific media and emotional registers.

| Rate | Where it lives | Cadence / what it conveys |
|------|----------------|---------------------------|
| **24 fps** | Theatrical cinema standard since the late 1920s (sound era) | The "film look." Slight, intentional motion stutter on pans; reads as story, fiction, craft, distance from reality. The default for *anything that should feel like a movie*. |
| **25 fps** | PAL broadcast (Europe, Australia) | Functionally identical cadence to 24; chosen to match 50 Hz mains. Invisible difference on screen; matters for sync/flicker, not look. |
| **30 fps (29.97)** | NTSC broadcast (North America, Japan); US TV, web | Slightly smoother than 24; reads as "television," news, live, "shot on a phone." Less romantic, more immediate. |
| **48 fps** | High Frame Rate (HFR) cinema — *The Hobbit* (2012), Ang Lee's *Billy Lynn* / *Gemini Man* (120 fps) | Hyper-clear, "window onto reality." Famous for the divisive "soap-opera"/"behind-the-scenes" effect: too smooth, kills the dreamlike veil of 24. Conveys hyper-presence; risks looking *cheap or like a making-of*. |
| **50 / 60 fps** | Sports, broadcast, gaming, smooth web video; also the standard *capture* rate for 2x slow-mo to a 24/25/30 timeline | Crisp, fluid, "real-time HD." On a matching timeline it reads "video/live." As a slow-mo source it disappears into 24. |
| **120 fps** | High-speed capture for 5x slow motion at 24 fps; some HFR cinema | A capture rate, almost never a playback rate. Conformed to 24 → luxurious, controlled slow motion that still holds detail. |
| **240 fps** | Phone "slo-mo"; high-speed for 10x at 24 | Extreme slow motion — water droplets, impacts, glass. Beyond ~240 the *content* (the moment being stretched) is the point, not cadence. |

### Soap-opera effect (the cadence trap)
The visceral cheapness many viewers feel from 48/60 fps narrative footage, and from TV "motion smoothing" / frame interpolation, is a *cadence* problem, not a resolution problem. The brain reads ultra-smooth motion as "live broadcast" and therefore "not a movie." This is why **24 fps remains the dominant cinematic default** even when higher rates are technically available. See `color-grade.md` for the other half of "filmic" (highlight rolloff, grain).

### Judder, strobing & flicker (cadence failure modes)
- **Judder / strobing** — when motion across the frame moves *too far between frames* for the eye to integrate it smoothly, you get a stuttering, stepped look. Classic cause: a **fast horizontal pan at 24 fps**, especially on detailed verticals (fence posts, tree trunks, crowds). The cure is to slow the pan, widen the shutter, or raise the frame rate. A small amount of judder is part of the 24 fps "film" signature; too much is a defect.
- **Wagon-wheel effect** — a spinning object (wheel, propeller) appears to slow, stop, or reverse because its rotation aliases against the frame rate. A temporal aliasing artifact.
- **Flicker** — lights pulsing at a frequency that beats against the shutter (HMI/fluorescent under wrong shutter speed; screens, LEDs). The historical reason for the **172.8° shutter** (below).

---

## 2. Shutter angle & the 180-degree rule

### The mechanism
On a film camera, a **rotary disc shutter** is a spinning disc with a pie-slice opening. The size of that opening, in degrees, is the **shutter angle** — it sets what fraction of each frame's time the sensor/film is actually exposed. The governing identity:

> **shutter angle ÷ 360° = exposure time ÷ frame interval**

So at 24 fps (frame interval = 1/24 s):

| Shutter angle | Fraction of frame exposed | Shutter speed @ 24 fps | Motion blur | Look / what it conveys |
|---------------|--------------------------|------------------------|-------------|------------------------|
| **45°** | 1/8 | ≈ **1/192 s** | Minimal, crisp | Staccato, jittery, harsh, kinetic. Each frame is nearly frozen, so motion *strobes*. **Saving Private Ryan** (Omaha Beach) and **Gladiator** battle scenes use narrow shutters for visceral, fractured violence. |
| **90°** | 1/4 | ≈ **1/96 s** | Reduced, sharp | Tense, alert, "every detail" — fast action that you want legible. Still strobes on fast moves. |
| **172.8°** | 0.48 | ≈ **1/50 s** | ~Natural | The PAL/50 Hz **anti-flicker** angle: lands on exactly 1/50 s to avoid beating with 50 Hz lighting. Effectively the 180° look. |
| **180°** | 1/2 | ≈ **1/48 s** (set as 1/50) | **Natural** | The reference standard. Motion blur matches human expectation of "real" filmed motion. The neutral, invisible, correct default. |
| **270°** | 3/4 | ≈ **1/32 s** | Increased | Smeary, dreamy, fluid, slightly intoxicated/woozy. Used for dream states, drug sequences, romantic softness. |
| **360°** | full (open) | ≈ **1/24 s** | Maximum smear | Heavy ghosting/trailing; motion melts. Disorientation, hallucination, fever. Only possible on digital/video (no mechanical close needed). |

### The 180-degree rule (the canonical guideline)
**Set shutter speed to roughly double your frame rate.** At 24 fps → 1/48 s (in practice 1/50). At 30 fps → 1/60. At 60 fps → 1/120. At 120 fps → 1/240. Following this keeps motion blur "natural" at whatever rate you shoot, which is why high-speed slow-mo shot at 120 fps / 1/240 still looks filmic once conformed. (Reddit r/videography; Wikipedia *Rotary disc shutter*.)

### What the choice *says* dramatically
- **Narrow (45–90°):** anxiety, brutality, hyper-vigilance, machine precision. The audience's eye can't smooth the motion, so it feels *wrong* in a deliberate way — ideal for combat, chases, panic.
- **180° (natural):** transparency. The viewer notices nothing, which is the point for normal narrative coverage.
- **Wide (270–360°):** loss of control, time dilation, the subjective inside of a feeling rather than the objective record of an event.

> Cross-ref: shutter interacts with **camera movement** (`camera-movement.md`). A whip-pan at 45° strobes violently; the same whip-pan at 360° becomes a liquid smear. Same move, opposite emotion — decided entirely by shutter.

---

## 3. Motion blur (the visible product of shutter)

Motion blur is the *streak* a moving subject leaves within a single frame, proportional to how far it traveled while the shutter was open. It is the single strongest cue for "how this was recorded."

- **Correct (180°) blur** = invisible correctness.
- **Too little blur** (narrow shutter, or AI/CGI with none) = the "video game" / "strobey" / "cheap interpolation" look. Sterile, hyper-clear, slightly inhuman. Note: AI-generated and 3D-rendered footage often *lacks* baked motion blur, which is a leading tell of synthetic origin.
- **Too much blur** (wide shutter or long handheld exposure) = dreamy, drunk, or simply "shot wrong."

Motion blur and frame rate are linked but separate: frame rate sets *how many* time-samples per second; shutter sets *how smeared* each sample is. You can have a high frame rate with crisp frames (sports) or a low frame rate with heavy blur (180° at 24). Getting the look right means setting both.

---

## 4. Overcranking, undercranking & conform

These are **relationships between capture rate and playback rate**, inherited from hand-cranked cameras (normal silent-era crank ≈ 16–18 fps).

| Term | What the camera does | Result on a normal timeline | Use / feeling |
|------|----------------------|-----------------------------|---------------|
| **Overcrank** | Records **faster** than playback (e.g. 60/120/240 fps → played at 24) | **Slow motion** | Beauty, weight, spectacle, emphasis; "let the audience savor this." Record 120, play 24 = **0.2x** (1/5 speed). (StudioBinder; TV Tropes *Overcrank*.) |
| **Undercrank** | Records **slower** than playback (e.g. 12 fps → played at 24) | **Fast / sped-up motion** | Frantic comedy, urgency, mania, time-passing. Classic Benny Hill / 1960s *Batman* chases; record 12, play 24 = **2x**. (TV Tropes *Undercrank*; FilmDaft.) |

**Conform** is the act of interpreting footage shot at one rate onto a timeline of another rate *frame-for-frame*, with no frames added or dropped. "Shoot 120, conform to 24" means: every recorded frame is laid down at 24 fps, so the 120 frames that covered 1 second of real time now occupy 5 seconds of screen time — smooth, true slow motion with real motion blur in every frame. This is the gold-standard way to get slow-mo because no frames are invented.

> **Overcrank/undercrank ≠ slow/fast in post.** In-camera overcranking *captures* extra real frames (smooth, organic). Slowing 24 fps footage in post must *invent* frames (frame blending or optical-flow interpolation) — cheaper, but prone to artifacts and a tell-tale "wobble." Always prefer capturing the frames. (Tools for Film.)

### Slow motion vs. speed ramp vs. conform — distinguish them
- **Slow motion** = the *result* (action slower than real time), achieved best by overcrank+conform.
- **Conform** = the *workflow* that produces clean slow-mo (or speed change) by reinterpreting capture rate against timeline rate.
- **Speed ramp** = a *dynamic, animated* change of speed **within a single shot** — e.g. real-time → sudden slow-mo → back to real-time. The Wachowski/Snyder signature ("bullet time" lineage, *300*). A ramp accelerates and decelerates time itself, drawing a line under a beat (the punch lands → time crawls → snaps back). To ramp cleanly you must shoot at the *highest* rate you'll need (e.g. 120 fps) so the slow portion has real frames and the fast portion just drops them.

> Cross-ref: speed ramps are tightly bound to **camera movement** and **editing rhythm**; a ramp usually rides a dolly/whip or a hit on the soundtrack.

---

## 5. Time-lapse & hyperlapse (extreme undercranking)

| Technique | Capture | Look / use |
|-----------|---------|------------|
| **Time-lapse** | One frame every N seconds/minutes, from a **locked-off** camera, played at 24/30 | Compresses hours/days into seconds — clouds racing, flowers opening, cities pulsing, sun arcing. Conveys scale, the passage of time, indifference of nature/cosmos to the human moment. |
| **Hyperlapse** | Time-lapse **with the camera physically moving** between frames (each frame from a new position, often stabilized in post) | A flying, hyper-kinetic glide through space *and* time. Aggressive, modern, "the world is a blur and we are unstoppable." |
| **Motion-control time-lapse** | Programmed slider/head moves the rig in tiny increments per frame | Smooth, controlled drift — high-end "living photograph." |

Time-lapse is undercranking taken to the limit: each frame may represent minutes of real time. Long *exposure* per frame (slow shutter on each capture) is often used to streak car lights and soften water.

---

## 6. Stop-motion cadence (12 fps "on twos")

Stop-motion (and traditional 2D animation) is built one frame at a time. The defining cadence:

- **"On ones"** = a new drawing/pose every frame → 24 distinct images per second → smooth.
- **"On twos"** = a new pose every **2 frames** → **12 distinct images per second**, each held twice → the slightly stepped, hand-crafted "stop-motion look" (Aardman/*Wallace & Gromit*, *Coraline*, *Fantastic Mr. Fox*).

12 fps "on twos" is a *deliberate* cadence choice: it reads as tactile, handmade, charming, uncanny. It is, in effect, a designed, rhythmic version of the judder that 24 fps tries to avoid — the stutter is the *point*. Animators move expensive/fast action "on ones" and slower action "on twos" to balance smoothness against labor and charm. Note this means stop-motion frames each have **no motion blur** unless deliberately added ("go-motion"), part of why it looks crisp-yet-jittery.

---

## 7. Quick-reference: rate × shutter → look

| You want… | Capture | Shutter | Playback |
|-----------|---------|---------|----------|
| Standard cinematic | 24 fps | 180° (1/48–1/50) | 24 fps |
| Brutal, strobey action | 24 fps | 45–90° | 24 fps |
| Dreamy / woozy | 24 fps | 270–360° | 24 fps |
| Clean 5x slow motion | 120 fps | 1/240 | 24 fps (conform) |
| Extreme impact slow-mo | 240 fps | 1/500 | 24 fps |
| Speed ramp within shot | 120 fps | 1/240 | 24 fps, ramped |
| Sped-up frenzy | 12 fps | ~1/24 | 24 fps |
| Time passing (locked) | 1 frame / N sec | long | 24 fps |
| Stop-motion charm | n/a | n/a | 12 fps on twos |
| "Live / TV / phone" feel | 30 or 60 fps | 1/60–1/120 | matching |

---

## AI-prompt tokens

How to steer Seedance, Kling, Veo, and Sora on motion. Each entry: **named term → plain-language clause that actually moves the model**, plus reliability notes. As of mid-2026, **Veo 3.1 outputs native ~24 fps with film-like motion blur** (closest to true cinema); **Kling 3.0 generates native 4K/60 fps**, which is the only one that gives real frames for post speed-ramping/slow-mo extraction; **Seedance 2.0** responds best to motion *reference/style* inputs; **Sora 2** has the most physically plausible motion. (Sources: Atlas Cloud, Genra, WaveSpeed comparisons 2026.)

### Tokens that work well
- **Cinematic 24fps / "filmic motion"** → *"cinematic 24fps film look with natural motion blur."* Reliably nudges away from the smooth video/soap-opera feel. Veo honors this most directly.
- **Slow motion** → *"slow motion, time stretched, fluid graceful movement."* All four understand "slow motion" as a concept and slow the *content*; they generally **do not** conform a real high-speed capture — they synthesize the slowed look, so expect interpolation-style smoothness, not true 120-fps detail.
- **Speed ramp** → *"speed ramp from real-time to dramatic slow motion."* Partially honored; results are inconsistent. More reliable to generate the slow beat and the fast beat as separate clips and ramp in an editor. Flag: models often ignore the *transition* and just pick one speed.
- **Motion blur (presence)** → *"strong natural motion blur on fast movement"* / *"long-exposure light trails."* Adding blur language is the most effective single fix for the synthetic, blur-free "AI tell." Works across all four.
- **Crisp / no blur** → *"crisp staccato motion, minimal motion blur, sharp every frame, 45-degree shutter look."* Use for action; "staccato" and "45-degree shutter" both register stylistically even though the model isn't simulating a real shutter.
- **Time-lapse** → *"time-lapse, clouds racing, fast-moving light, locked-off camera."* Strong and reliable — all models have abundant training data for it.
- **Hyperlapse** → *"hyperlapse, camera flying through the scene, motion-blurred streaks."* Works but easily collapses into generic fast-dolly; reinforce with explicit path ("hyperlapse moving forward down the street").
- **Stop-motion** → *"stop-motion animation, 12fps on twos, handcrafted, slight stepped/jittery movement, claymation."* Very effective; "stop-motion" and "claymation" are strong style anchors. "On twos" alone is weak — pair it with "stop-motion."
- **Whip pan / fast motion smear** → *"fast whip pan with heavy motion blur."* Honored; combine with shutter language for control.

### Tokens models ignore or distort
- **Exact frame-rate numbers (48fps, 120fps, 240fps, 60fps)** → mostly **ignored as literal output specs.** The model's native output cadence is fixed per model (e.g. Veo ~24, Kling up to 60); writing "shot at 120fps" steers *style* ("slow-motion-ish, detailed") but does **not** change the file's true frame rate. Set frame rate via the API/export setting, not the prompt.
- **Shutter angle in degrees** → understood only as **vague style flavor**, not a physical simulation. "180-degree shutter" yields roughly natural blur; "45-degree shutter" yields crisper motion — but don't expect precise blur control. Back it with plain-language blur words.
- **Conform / overcrank / undercrank** → **not understood** as workflow terms. Use the *effect* word ("slow motion," "sped up") instead.
- **Judder / strobing / wagon-wheel** → unreliable; models won't deliberately reproduce these temporal artifacts. If you need them, do it in post.
- **"No motion blur" for synthetic clarity** → often the *default* anyway; if you want the clean look just don't add blur tokens rather than fighting the model.
- **Precise slow-mo ratios ("0.2x", "5x slower")** → ignored as numbers; say "extreme slow motion" / "very slow."

> Workflow note for the tool: because prompt frame-rate numbers are unreliable, surface a **frame-rate / speed control as an export setting**, and reserve the prompt for *style* tokens (blur amount, "cinematic 24fps," "slow motion," "stop-motion"). For genuine slow-mo with real detail, prefer **Kling's native 60 fps** capture and slow it in an editor, rather than asking any model to "shoot 120fps."

---

## Sources
- Wikipedia, *Rotary disc shutter* (shutter-angle formula, 180°/narrow/wide effects, Saving Private Ryan): https://en.wikipedia.org/wiki/Rotary_disc_shutter
- StudioBinder, *What is Overcranking in Film*: https://www.studiobinder.com/blog/what-is-overcranking-in-film-definition/
- FilmDaft, *What Is Overcranking in Film* (60→24 = 0.4x; 12→24 = 2x): https://filmdaft.com/what-is-overcranking-in-film-definition-slow-motion-workflow/
- TV Tropes, *Overcrank* (120fps → 1/5 speed) & *Undercrank*: https://tvtropes.org/pmwiki/pmwiki.php/Main/Overcrank , https://tvtropes.org/pmwiki/pmwiki.php/Main/Undercrank
- Tools for Film, *Undercranking* (in-camera vs post speed ramp): https://www.toolsforfilm.com/glossary/undercranking
- digitalfilms, *The Nuances of Overcranking* (historical hand-crank rates): https://digitalfilms.wordpress.com/2019/03/03/the-nuances-of-overcranking/
- r/videography, *shoot 120fps with 1/240 shutter to keep the 180 rule*: https://www.reddit.com/r/videography/comments/zmvn4b/
- AI model cadence (2026): Atlas Cloud (Veo 24fps film-like blur) https://www.atlascloud.ai/blog/guides/seedance-vs-kling-vs-sora-vs-veo ; Genra (Kling native 4K/60fps for speed ramping) https://genra.ai/blog/kling-3-vs-seedance-2-vs-veo-3-vs-sora-2 ; WaveSpeed (Seedance reference system; Veo cinema-standard 24fps) https://wavespeed.ai/blog/posts/seedance-2-0-review-issues-and-alternatives/
