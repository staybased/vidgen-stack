# Sound Design — the craft, made actionable

The acoustics file tells you HOW the room rings. This file tells you WHAT to place
in it and how to mix it. Each rule pairs with a wrong/right.

## 1. Diegetic vs non-diegetic

- **Diegetic** = in the story world, characters can hear it: dialogue, footsteps,
  the brazier, wind, a radio in the room. It MUST obey the room's acoustics —
  reverb-matched to the computed RT60, panned, perspective-correct.
- **Non-diegetic** = outside the world: score, narration/VO, design stings. It
  IGNORES room acoustics: dry, centered, wide, ducked under dialogue.

> **Wrong:** reverb-match the music to the courtyard so the score "echoes."
> **Right:** reverb-match ONLY the diegetic layer (dialogue/Foley/diegetic SFX/
> ambience); leave the score dry and centered.

## 2. Sound perspective — mic distance MATCHES shot size

As the shot widens, sound gets distant and roomy; as it pushes in, dry and
intimate. Read the shot size / lens word straight from `shot-manifest.json`.

| Shot / lens | direct:reverb | Words to ship |
|---|---|---|
| close-up / tight | high | dry, present, intimate, breath audible, minimal reverb |
| medium / normal | balanced | natural room presence, moderate reverb |
| wide / establishing | low | distant, reverberant, roomy, ambience forward, timbre softened |

FG/MG/BG depth applies the same split per source: FG = loud + dry, BG = quiet +
reverberant.

> **Wrong:** the same dialogue wet/dry balance on the wide and the close-up.
> **Right:** the same line is drier + more present on the CU, more distant +
> reverberant on the WS — the mix changes per cut to match the picture.

**The move is two audio states.** A moving camera/subject has a START and an END
state, computed from `move.start_pos`/`end_pos`, mirroring the engineer's first/
last FRAME: a figure walking away = present -> more reverberant; a push-in that
closes on her = present -> a touch drier as she nears the wall.

## 3. Off-screen sound — implies space beyond the frame

A door slam, footsteps, a voice, traffic, birdsong from a source NOT visible tells
the audience the world continues past the edges — and which direction it extends.
Derive the sources from the Set Sheet's apertures and pan toward that off-frame
geography.

> **Wrong:** all sound originates from on-screen sources; the world stops at the
> frame edge.
> **Right:** road murmur leaks through the gate (south, behind camera); a bird
> calls from off-frame left where the floor plan shows open sky — panned to that
> side.

## 4. The audio 180 / screen-direction panning

Sound position tracks the picture. A source visible screen-LEFT pans left;
screen-RIGHT pans right; a mover crossing L->R sweeps the field L->R. Respect the
SAME 180-line/axis the picture uses so left/right never flips on a cut.

> **Wrong:** a character's voice is panned left in one shot, right in the next,
> with the camera on the same side of the axis.
> **Right:** lock each source's side and restate the pan every shot. **Dialogue
> stays anchored CENTER** for intelligibility even when the speaker is off-center;
> hard panning is for SFX and ambience, not lead dialogue.

This is the audio twin of the architect's light-direction lock: lock where each
diegetic source sits (key-sound) and restate it every shot.

## 5. Room tone / ambience bed (the continuity lock)

Every location needs one continuous low-level ambient bed — the "silence" of that
room (wind, distant traffic, crowd murmur, insect drone, HVAC hum) — running under
everything, carrying the room's reverb. It fills cuts, hides edits, sells the
place. Pin it across the set's shots; only the named mover moves.

> **Wrong:** ambience changes character shot to shot, or drops out between cuts.
> **Right:** one verbatim bed phrase pasted into every shot; the set-defining
> acoustic phrase pastes identically — paraphrase = drift.

## 6. Foley

Footsteps, cloth, prop handling, doors — performed/placed per shot, and they MUST
carry the room's reverb and perspective. Footsteps on stone flagstones in the
courtyard are bright and ring; on bedroom carpet they are dull and dead.

## 7. Dialogue reverb matching

Production/AI dialogue is dry. Convolve it with the room's impulse response (or
apply reverb tuned to the computed RT60 + pre-delay) so the voice has the same tail
+ brightness the geometry implies.

> **Wrong:** a dry close-mic voice dropped into a stone courtyard — reads as ADR
> recorded in a booth.
> **Right:** the voice carries the ~1.8 s bright courtyard tail; it belongs.

## 8. Mix-level hierarchy (targets, not vibes)

Dialogue is the anchor and must stay clearly above everything.

| Layer | Relative level | Reference |
|---|---|---|
| dialogue | reference 0 (the anchor) | film ~ -24 LUFS integrated; dialogue-only premix ~ -27 LUFS |
| SFX | at / just under dialogue (peaks may exceed for impact) | — |
| ambience / room tone | -18 to -30 dB under dialogue | — |
| score | quietest during speech (ducked well under) | — |

Broadcast (~ -23 LUFS) compresses dynamics; cinematic mixes keep wide range. The
free local mux normalizes with `loudnorm=I=-16:TP=-1.5` for streaming delivery.

> **Wrong:** ambience and score sit at dialogue level; the line gets buried.
> **Right:** dialogue anchored, SFX at/just-under, ambience -18 to -30 dB down,
> score ducked during speech.

## 9. Silence / quiet beats are a POST instruction

Seedance's crowd/ambient bed overrides any in-prompt "absolute silence," so quiet
beats are realized in CapCut/ffmpeg post (duck the bed), NOT in the prompt. Author
them as post instructions in the sound bible's mix spec.
