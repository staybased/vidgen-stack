---
name: reverse-prompt
description: >-
  Turn a reference video into a prompt that recreates its look, pacing and
  structure with original content. Samples frames into a contact sheet, reads
  the shots, camera, light and sound, and writes a shot list plus a
  ready-to-use prompt. Also compares a generated attempt against the reference
  to find what drifted. Use when the user says "recreate this video", "what
  prompt made this", "reverse this clip", "match this style", "make one like
  this", or shares a video file as a reference.
---

# reverse-prompt — from a reference clip to a prompt

Work from what is in the file. If you only have a link or a description, ask
for the file or screenshots before writing anything.

Recreate the **structure and craft**: shot sizes, moves, pacing, light, sound
design. Do not recreate a real person's likeness, a brand, or a copyrighted
character. Swap those for original ones.

## 1. Look at it

Get the facts first:

```bash
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 ref.mp4
```

Make a contact sheet, one frame per second, so the whole clip can be read at
once:

```bash
ffmpeg -i ref.mp4 -vf "fps=1,scale=320:-1,tile=6x5" -frames:v 1 sheet.png
```

Find the cuts:

```bash
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -an -f null - 2>&1 | grep pts_time
```

If there is speech, transcribe it with timestamps (any Whisper build works).
Listen for when sound starts: a clip that opens on a voice at 0.0 s needs a
prompt that says so, or the model opens in silence.

## 2. Write down what you see

| Layer | Note |
|---|---|
| Envelope | length, aspect, frame rate, platform style (ad, vlog, cinematic, UGC) |
| Shots | per shot: start and end time, size, angle, move, what happens |
| Subject | who or what, wardrobe, the details that sell it as real |
| Place and light | location, time of day, light direction and quality, clutter |
| Camera feel | handheld or locked, phone or cinema, lens look, grain |
| Sound | first sound and when, speech, room tone, action sounds, music |
| Hook | what the viewer understands in the first three seconds |
| Flaws | artifacts in the reference you do not want copied |

For a product clip, add: when the product first appears, how much of the frame
it takes, and what action proves the claim.

## 3. Write the prompt

Turn the shot notes into a `storyboard` table, then assemble with
`video-prompting` (or `seedance-director` for Seedance). Keep:

- the shot order and the rough timing,
- one move per shot, named in plain camera terms,
- the light and the camera feel as one style line,
- the sound layers, with the start time of the first sound,
- a short list of bans taken from the flaws you noted.

Change the subject, the place and any text to original ones.

If the reference video itself will be attached as a motion reference, the
prompt must say that it defines motion and timing only, and that its people,
clothes and background are not to be copied.

## 4. Compare a failed attempt

When a generated clip misses, make the same contact sheet for it and put the
two side by side. Ask what the model **enlarged, dropped, cleaned up or
smoothed over**:

- Too clean, too bright, too steady → the phone-camera or film texture was not locked.
- A step skipped → too many beats, or the step was never written as its own action.
- A tool or material changed into something similar → name it, and name what it must not become.
- Silent opening → the first sound has no start time.

Then hand the single biggest difference to `prompt-doctor` and change that one
thing.

When a retry works, write down which constraint made the difference, so it is
a rule next time and not luck.

## Cross-links

`storyboard` (the shot table) · `video-prompting` / `seedance-director`
(assembly) · `prompt-doctor` (fixing the miss) · `cinematography` (naming the
lens, light and move you are looking at).
