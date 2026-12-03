---
name: prompt-doctor
description: >-
  Check a video prompt before it is generated, and diagnose a clip that came out
  wrong. Runs a pre-flight checklist (budget, references, camera, audio, locks),
  screens benign scenes for wording that content filters refuse, and maps a
  failed render's symptom to its likely cause and fix. Use when the user says
  "check this prompt", "why did this come out wrong", "the faces merged", "it
  keeps cutting", "the prompt got blocked", "fix this generation", or before
  spending credits on any locked prompt.
---

# prompt-doctor — check before you generate, diagnose after

Two jobs. **Pre-flight** catches the mistakes that waste a generation.
**Diagnosis** turns "it looks wrong" into one change to the prompt.

Change one thing per retry. If you change three, you learn nothing from the
result.

## 1. Pre-flight

Run this on every prompt before it goes to the credit gate.

| Check | Pass when |
|---|---|
| Subject and action | A named subject does one action with a start and an end. "Seals the letter and presses the stamp", not "works at a desk". |
| One move | One camera move per shot, or an ordered sequence ("starts wide, tracks left, ends on a push-in"). |
| Beat budget | The beats fit the length: about 3–5 in 8 s, 4–6 in 15 s, 6–9 in 30 s. |
| Dialogue budget | No more than about two spoken lines per 8 s. |
| References | Every reference has one role, and the prompt says what to ignore in it (usually its background). One file per subject. |
| Emotion | Every feeling is written as something visible: "her jaw tightens", not "she is sad". |
| Numbers | Counts are stated: "exactly four people", "three candles, all lit". |
| Audio | At least two concrete sound sources, or an explicit "no music, no dialogue". |
| Locks | The bans that matter most appear twice: once where they apply, once at the end. |
| Length | Inside the model's word budget (see `video-prompting`). Cut adjectives first. |
| Format | Aspect and length match the settings you will pick in the UI. |

## 2. Filter pre-screen

Content filters react to words, not intent. A cook holding a kitchen knife or a
boxer with a cut brow can be refused though nothing in the scene is prohibited.

**This step rewords allowed scenes. It is not a way around a filter.** If the
scene itself is prohibited, say so and stop. Never misspell a word, switch
language, or split a word to get it through.

| Wording that gets refused | Keep the scene by |
|---|---|
| A named weapon in a hand | carrying the threat in sound, stillness and light; keep the object out of frame |
| Blood, wounds, a body | showing the aftermath: a torn sleeve, a limp, a hand held to the ribs |
| A named crime | ambiguity: the wrong knock, a light that should not be on |
| A child near danger | making the character an adult, or removing the danger |
| Police, courts, hospitals, legal papers | unnamed papers, a plain office, a corridor with no signs |
| Smoking, drinking, gambling as action | the trace: an empty glass, a full ashtray |
| Real people, brands, logos, flags | original characters and unbranded objects |

Several mild hits in one prompt behave like one severe hit. After a block,
rewrite once from the rejection message. Do not try synonyms one by one.

## 3. Symptom to fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Two characters merge or swap features | their bodies overlap in frame | separate the silhouettes; shorten the overlap |
| Random cuts | the camera has no stated order | write the camera as a sequence, or state "one shot, no cuts" twice |
| Shots melt into each other | the cuts change too little | change angle and shot size at each cut, or split into separate generations |
| Events skipped or rushed | too many beats | merge beats or lengthen the clip |
| Extra or duplicate people | background people blend with the cast | state the exact head count |
| Face drifts from the reference | weak binding or a poor reference | "must strictly follow" for the face; use a clean, front-lit still |
| A reference's background shows up | no exclusion | add "do not use the background of" for that reference |
| Look changes mid-clip | no style line, vague place | one style line at the top; one concrete location |
| Music nobody asked for | silence stated once or not at all | say "no music" in the audio block and in the closing locks |
| Subject blurs at speed | speed has no other cue | ban subject blur; show speed with streaks, wind, dust |
| A broken object repairs itself | no state rule | state that what breaks stays broken; move it out of frame |
| Garbled on-screen text | exact text is hard | keep it very short, or add text in the edit |
| Plastic, CGI skin | studio references, "perfect" wording | name real flaws; ask for a phone-camera look |
| Mouth moves with no line | no speech lock | "lips move only for the scripted lines" |
| Signature move ignored (dolly zoom, whip pan) | it is buried in prose | pin it to an exact time |
| Clip freezes on a pose at the end | the action ends too early | end mid-motion; trim in the edit |

## 4. After the render

- Freeze-frame hands, faces, props and any lettering.
- Check wardrobe, props, light direction and screen direction against the
  shots on either side.
- Check each sound lands on the action that makes it.
- Log what you changed and what happened, so the fix is reusable.

## Cross-links

`video-prompting` (the formula and word budgets) · `seedance-director`
(Seedance assembly and reference roles) · `story-bible` (anchors a drifting
face should be checked against) · `storyboard` (shot-to-shot continuity).

Ideas in the tables draw on community field notes from
`Emily2040/seedance-2.0` and `jutsuhq/higgsfield-seedance-prompt-skill`
(both MIT). See `RESOURCES.md`.
