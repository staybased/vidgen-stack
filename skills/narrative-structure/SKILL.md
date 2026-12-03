---
name: narrative-structure
description: >-
  The story-craft brain. Give ANY product, video, ad, deck, or piece of content
  a real arc instead of a flat list of points. Carries the working frameworks
  (three-act, Save the Cat, Story Circle, Pixar spine, ABT, PAS/BAB, StoryBrand
  SB7, Hook-Context-Mechanism-Twist-Outro), a format-to-framework picker,
  emotional/value-shift beat mapping, and the failure tests (episodic vs causal,
  no-stakes, no-change). Use when the user asks "how should this be structured",
  "give this a story", "what's the arc", "why does this feel flat", before
  writing a script/explainer/pitch, or as step 1 of `storyboard`. Frameworks
  here; visual planning lives in `storyboard`, consistency in `story-bible`.
---

# Narrative Structure

Structure is not decoration — it is the machine that delivers **emotion and
clarity in a controlled order**. Pick the frame that fits the format and runtime,
then dramatize it. A list of true facts is not a story; a story is *causal*.

## The one test that catches most flat content

**The "And / But / Therefore" rule (the South Park rule).** Read your beats aloud
with the connective word between each:

- Beats joined by **"and then… and then…"** → episodic, dead. The audience can
  leave at any cut and miss nothing.
- Beats joined by **"but…" / "therefore…"** → causal, alive. Each beat *forces*
  the next.

If you can't put a *but* or *therefore* between two beats, one of them is filler.

## The universal spine (every framework is a variation of this)

1. **A protagonist** — a who the audience can root for. In product content the
   protagonist is the **customer**, not the product.
2. **A want + stakes** — what they're after and what it costs to fail. No stakes,
   no tension, no attention.
3. **An obstacle / conflict** — the thing in the way. Conflict *is* the story.
4. **A turn** — a midpoint that changes the terms.
5. **A transformation** — they (or the viewer's understanding) end *changed*.
   If nothing changed, nothing happened.

Miss any of these and the piece feels flat no matter how polished the visuals.

## The frameworks (pick by format + runtime)

### ABT — And, But, Therefore (the atom)
> `[Setup] AND [context], BUT [conflict/tension], THEREFORE [resolution].`

The smallest complete story. Use to pressure-test any idea in one sentence, or as
the spine of a 6–15s hook. If the ABT doesn't land, the long version won't either.

### Pixar spine (short narrative, 30–90s)
> Once upon a time **___**. Every day **___**. Until one day **___**. Because of
> that **___**. Because of that **___**. Until finally **___**. *(And ever since,
> **___**.)*

The fastest way to give a short film or brand story a real arc. The two "because
of that" lines are the causal engine — don't skip them.

### Story Circle — Dan Harmon's 8 (any runtime, character-driven)
1. **You** — a character in their comfort zone
2. **Need** — they want something
3. **Go** — they enter an unfamiliar situation
4. **Search** — they adapt, struggle
5. **Find** — they get what they wanted
6. **Take** — they pay a price for it
7. **Return** — back to the familiar
8. **Change** — but they're transformed

Compresses cleanly (an 8-shot short = one beat per shot) or expands to a series.

### Three-act (film, long-form explainer, keynote)
- **Act 1 — Setup (~25%):** ordinary world → **inciting incident** (~10–15%) →
  **plot point 1** (~25%) launches the journey.
- **Act 2 — Confrontation (~50%):** rising obstacles → **midpoint** (~50%, a
  reversal or revelation that raises stakes) → **plot point 2** (~75%, the low
  point).
- **Act 3 — Resolution (~25%):** **climax** → denouement / new normal.

### Save the Cat — 15 beats (film, narrative ad, longer-form)
Opening Image → Theme Stated → Set-Up → Catalyst → Debate → Break into Two →
B Story → Fun and Games (*the "promise of the premise" — the trailer moments*) →
Midpoint → Bad Guys Close In → All Is Lost → Dark Night of the Soul →
Break into Three → Finale → Final Image (mirrors the opening, shows the change).
Use when you need a tight, proven beat sheet and have the runtime to fill it.

### StoryBrand SB7 (product / marketing / explainer)
The customer is the hero; **your product is the guide, not the hero.**
1. A **Character** (customer) who wants something
2. has a **Problem** (external, internal, philosophical)
3. meets a **Guide** (your brand) who shows
4. empathy + authority and gives them a **Plan**
5. and **Calls them to Action**
6. that helps them avoid **Failure**
7. and ends in **Success / transformation**.

The default spine for any product film, landing hero, or pitch where someone must
*buy* the outcome.

### PAS / BAB (ads, hooks, cold open, short copy)
- **PAS:** Problem → Agitate (twist the knife, make it vivid) → Solve.
- **BAB:** Before (pain world) → After (dream world) → Bridge (how to cross).

### Hook → Context → Mechanism → Twist → Outro (faceless / edutainment short)
The retention spine for auto-narrated, fast-cut shorts. 8–9 beats, ~40–50s.
Already encoded in the `faceless-shorts` pipeline — reuse it verbatim there.

## Format → framework picker

| Format / runtime | Reach for |
|---|---|
| 6–15s hook / ad open | ABT, PAS |
| 30–60s brand or product short | Pixar spine, StoryBrand SB7 |
| 40–50s edutainment / faceless | Hook→Context→Mechanism→Twist→Outro |
| 60–90s narrative spot | Story Circle (8 beats) |
| 2–5min explainer / product film | Three-act + SB7 overlay |
| Film / episodic / narrative ad | Save the Cat, Story Circle (expanded) |
| Pitch deck / keynote | Three-act (problem → journey → new world) |
| Landing page hero → CTA | StoryBrand SB7 top to bottom |

## Emotional beat mapping (the layer most people skip)

A structure is a skeleton; **the value shift is the muscle**. For each scene/beat,
mark the emotional charge it leaves the viewer on:

- Every scene should **turn a value** — hope→fear, safe→threatened, doubt→belief.
  A scene where the charge doesn't move is a scene to cut.
- **Never run two beats at the same charge** back-to-back. Flat-flat = boring;
  alternate and *escalate*.
- Plot the **tension curve**: it should ramp, dip at false hope, then spike at the
  climax — not flatline. Sketch it as `+ / − / +` per beat before you write a word.
- The **open and close should rhyme** (Final Image mirrors Opening Image) so the
  change is legible at a glance.

## Failure tests (run before you commit a structure)

| Symptom | Diagnosis | Fix |
|---|---|---|
| Feels like a list | Episodic — beats joined by "and then" | Re-join with but/therefore; cut filler |
| No tension | No stakes — nothing is lost if they fail | Name the cost of failure, raise it |
| "Nice but forgettable" | No transformation — ends where it began | Make someone/something *change* |
| Premise never pays off | Stated, not dramatized | Show the promise of the premise (Fun & Games) |
| Saggy middle | Flat midpoint | Add a reversal/revelation at 50% |
| Product feels braggy | Brand cast as hero | Recast customer as hero, brand as guide (SB7) |
| Ending lands soft | Climax wasn't set up | Plant it early; pay it off late |

## How to apply (workflow)

1. **State the ABT in one sentence.** If it doesn't land, stop and fix the idea —
   not the visuals.
2. **Pick the framework** from the table by format + runtime.
3. **Fill the beats**, then run the **And/But/Therefore** test — rewrite any "and
   then" seam.
4. **Map the value shift** per beat; flatten nothing, escalate the curve.
5. **Run the failure tests.**
6. **Hand the beat sheet to `storyboard`** to turn beats into scenes → shots →
   generation prompts. For series/recurring characters, lock the world first in
   `story-bible`.

## Related skills

- `storyboard` — turns these beats into a shot list + per-shot generation prompts.
- `story-bible` — keeps character/world/tone consistent across shots and episodes.
- `copywriting` / `brand-voice` — the line-level words once the arc is set.
- `faceless-shorts` — already carries the short-form retention spine end-to-end.
- `scroll-stopping-creative`, `ad-angle-multiplier` — hook variants for paid.
