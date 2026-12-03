---
name: post-production
description: >-
  Finish generated clips into a deliverable: review takes, join them, level the
  sound, add captions, reframe for another platform, and upscale. Ships
  `scripts/finish.py`, a small FFmpeg wrapper for join, captions, loudness,
  reframe and contact sheets. Use when the user says "stitch these clips", "join
  the shots", "assemble the video", "add captions", "make a vertical version",
  "fix the audio level", "upscale this", "export for TikTok/Reels/Shorts", or
  has rendered clips and wants a finished file.
---

# post-production — from rendered clips to a finished file

The prompt skills stop when the clip renders. This one picks up there.

Needs FFmpeg on PATH. `scripts/finish.py` wraps the commands below; run it with
`python3 <this skill's folder>/scripts/finish.py`.

## Order of work

Do the steps in this order. Each one is cheaper to redo than the one before it.

1. **Pick takes.** Review before you build anything.
2. **Upscale**, if needed, on the raw clips.
3. **Smooth motion** (frame interpolation), if needed. Judge it on its own.
4. **Join** the clips.
5. **Grade** for one look across shots.
6. **Sound**: level, then music and effects.
7. **Captions and text.**
8. **Reframe and export** per platform.

## 1. Pick takes

```bash
finish.py sheet take-03.mp4 take-03.png --every 1
```

One image, one frame per second. Look at hands, faces, props and lettering,
and at the last frame, since that is where the next shot has to pick up.
Reject a take for a continuity break before you reject it for looks.

## 2 and 3. Upscale and smooth

Generated clips are often 720p or 1080p at 24 fps.

| Need | Tool | Note |
|---|---|---|
| Sharper, larger | SeedVR2, or Video2X for a lighter local run | Upscaling a clip that is already clean can make it look over-sharpened. Test one shot first. |
| Smoother motion | RIFE | Makes new in-between frames. Fast action and hands can smear. |

Upscale before you interpolate, and never judge both at once: if motion looks
wrong you will not know which step caused it. Links are in `RESOURCES.md`.

## 4. Join

```bash
finish.py join cut.mp4 shot-01.mp4 shot-02.mp4 shot-03.mp4
finish.py join cut.mp4 shot-01.mp4 shot-02.mp4 --fade 0.4 --size 1080x1920
```

Clips from different models differ in size, frame rate and audio. `join` brings
them all to one size and frame rate first (letterboxing, never stretching) and
gives silent clips a silent track so the sound stays in sync.

Hard cuts are the default and usually right. A generated clip often ends on a
soft or frozen frame, so trim the last few frames before joining:

```bash
ffmpeg -i shot-01.mp4 -t 4.6 -c copy shot-01-trim.mp4
```

Cut on motion. A cut that lands while something is moving hides the seam
between two generations.

## 5. Grade

Different generations of the same scene rarely match. Bring every shot to the
least-graded one, then apply the look once on top. A single film-print style
adjustment across the whole cut does more for "one film" than fixing shots
one by one.

## 6. Sound

```bash
finish.py loudness cut.mp4 cut-leveled.mp4            # -14 LUFS, for social
finish.py loudness cut.mp4 cut-leveled.mp4 --lufs -16 # quieter, for dialogue pieces
```

Generated audio jumps in level from shot to shot. Level first, then add music.
Keep room tone running under the cuts so the sound does not drop to digital
silence between shots. If the model's audio is poor, replace it: mute the clip,
then lay in voice, effects and music from your `sound-bible`.

## 7. Captions

```bash
finish.py captions cut.mp4 subs.srt cut-captioned.mp4            # burned in
finish.py captions cut.mp4 subs.srt cut-subs.mp4 --soft          # switchable track
```

Burned-in captions need an FFmpeg build with libass; the script says so if
yours lacks it. Any Whisper build can make the `.srt` from the audio. Keep
captions inside the middle 80% of a vertical frame: apps cover the top and
bottom with their own buttons.

On-screen text that the model garbled is quicker to redo here than to
regenerate.

## 8. Reframe and export

```bash
finish.py reframe cut.mp4 cut-vertical.mp4 --aspect 9:16
```

This is a center crop. If the subject is off-center, generate the vertical
version separately; do not crop into it.

| Platform | Aspect | Size | Note |
|---|---|---|---|
| TikTok, Reels, Shorts | 9:16 | 1080x1920 | hook in the first second; captions on |
| YouTube | 16:9 | 1920x1080 or 3840x2160 | |
| Feed posts | 1:1 or 4:5 | 1080x1080 / 1080x1350 | |

## Cross-links

`storyboard` (the shot order and intended cuts) · `spatial-audio` (the sound
bible the mix follows) · `prompt-doctor` (when a take should be regenerated,
not fixed in the edit) · `reverse-prompt` (uses the same contact sheet).
