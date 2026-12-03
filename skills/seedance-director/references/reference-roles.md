# Reference Role Vocabulary — give every @ref a job (Higgsfield-flagged)

Adapted from ByteDance's native Seedance docs, then constrained to how
Higgsfield actually exposes the model. Core discipline: **never write a bare
"reference @video1." Always state WHAT to take from it.** The model reads the
role you assign, not the intent in your head.

## Higgsfield reality (read this first)

- **ONE reliable @video1 slot.** Native Jimeng accepts `@Video1–3`; Higgsfield
  does not. Assign the single slot exactly ONE job per clip — camera OR action
  OR rhythm OR effects, never all four (they fight and the output muddies).
- **Up to 9 @image slots are usable.** Rich image roles are fine — first frame,
  last frame, character, wardrobe, scene, and product can each be a separate
  image with its own stated job.
- **Real human faces work on Higgsfield.** The native-Jimeng "no real faces"
  upload block does NOT apply here — Soul-trained and photo-based characters
  generate normally. Ignore that restriction when porting a native-Jimeng prompt.
- **Multi-audio refs (`@Audio1–3`) don't apply.** Music, VO, and silence are
  handled in CapCut post, per house workflow — keep them out of the prompt.

## Role phrasings

**IMAGE roles** (assign freely across the up-to-9 slots):

| Job | Phrasing |
|---|---|
| First frame | `@image1 as the first frame / opening keyframe` |
| Last frame | `@image2 as the last frame` |
| Character | `@image1's character as the subject, maintain exact appearance` |
| Wardrobe | `wearing the outfit from @image2` |
| Scene / background | `scene references @image3` |
| Product | `product details and label reference @image4` |

**VIDEO role** — pick exactly ONE for the single `@video1` slot:

| Job | Phrasing |
|---|---|
| Camera only | `reference @video1's camera movement` |
| Action only | `reference @video1's action choreography` |
| Rhythm only | `video rhythm and tempo reference @video1` |
| Effects only | `completely reference @video1's effects and transitions` |

Combine an image role with the one video role freely, e.g.:
`@image1's character as the subject, maintain exact appearance; reference
@video1's camera movement; scene references @image2.`

## Worth testing on Higgsfield (native features — verify before building)

These exist in native Seedance but may or may not be surfaced by Higgsfield's
wrapper. Burn ONE cheap test clip before designing a piece around them:

- **Forward extension** — `extend @video1 by Ns` continues an existing clip.
  Current house method is last-frame / `@video1` chaining; native extension, if
  exposed, is a cleaner lead-out.
- **Reverse extension** — `extend backward Ns` PREPENDS a lead-in before an
  existing clip. Genuinely new if it works — ideal for a Snyder-grade cold open
  built TO an existing hero shot.
- **Plot-subvert edit** — modify one beat of a clip (emotional flip, action
  swap) while preserving the rest. Useful for a deadpan brand-twist turn.
  Distinct from the background-swap Video-Edit mode already in SKILL.md Step 4.
