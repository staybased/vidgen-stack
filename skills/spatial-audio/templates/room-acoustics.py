#!/usr/bin/env python3
"""room-acoustics.py -- geometry -> acoustics, the spine of the `spatial-audio` skill.

Derives a room's reverb character from its DIMENSIONS + SURFACE MATERIALS, the same
geometry the `spatial-architect` Set Sheet and `spatial-engineer` greybox were built
from. One source of truth: the set you SEE and the set you HEAR are computed together.

What it does, with ONLY numpy + the Python standard library (no installs):
  1. Defines an editable ROOM SPEC (dims + a surfaces list of material + area),
     prefilled with the temple courtyard from the trilogy's worked example.
  2. Computes RT60 per octave band via the Sabine equation (Eyring when the room is
     dead), from a built-in per-band absorption-coefficient table.
  3. Prints RT60 + a reverb-CHARACTER summary (pre-delay, decay, brightness, slap)
     and the matching ffmpeg reverb recipe string (aecho early reflections + the bed).
  4. Synthesizes a dry click and convolves it with an early-reflection + exponential
     diffuse-tail impulse response tuned to the computed RT60.
  5. Writes dry.wav + wet.wav via the stdlib `wave` module so the decay tail is
     audible/verifiable.

FREE and LOCAL. Spends no credits. Stops at the spec + bed; the human fires any gen.

Usage:
    python3 room-acoustics.py                 # temple courtyard (default), writes ./dry.wav ./wet.wav
    python3 room-acoustics.py --room bedroom  # the carpeted-bedroom contrast case
    python3 room-acoustics.py --out-dir /tmp  # choose where the wavs land
    python3 room-acoustics.py --ffmpeg        # ALSO run the ffmpeg path if ffmpeg is on PATH
"""

from __future__ import annotations

import argparse
import math
import os
import shutil
import subprocess
import wave

import numpy as np

SR = 48000               # sample rate (Hz)
SPEED_OF_SOUND = 343.0   # m/s at ~20 C
SABINE_K = 0.161         # = 55.3 / c, metric Sabine constant
BANDS_HZ = (125, 250, 500, 1000, 2000, 4000)

# ---------------------------------------------------------------------------
# Absorption-coefficient table -- alpha per octave band [125,250,500,1k,2k,4k].
# Realistic published ranges. Hard/dense/smooth = low alpha (reflective, bright,
# long). Soft/porous = high alpha esp. at mid/high (dark, dead). "open" = energy
# leaves and never returns: an open roof / missing wall is treated as ~full
# absorption for that surface (a courtyard reads drier upward than a sealed hall).
ABSORPTION = {
    "stone":            (0.02, 0.02, 0.03, 0.03, 0.04, 0.05),  # rough stone wall/floor
    "smooth_concrete":  (0.10, 0.05, 0.06, 0.07, 0.09, 0.08),
    "rough_concrete":   (0.36, 0.44, 0.31, 0.29, 0.39, 0.25),
    "brick":            (0.03, 0.03, 0.03, 0.04, 0.05, 0.07),
    "marble":           (0.01, 0.01, 0.01, 0.01, 0.02, 0.02),  # near-perfect reflector
    "plaster":          (0.14, 0.10, 0.06, 0.05, 0.04, 0.04),  # plaster on lath
    "gypsum_board":     (0.29, 0.10, 0.06, 0.05, 0.04, 0.04),  # panel resonance eats bass
    "wood_floor":       (0.04, 0.04, 0.07, 0.06, 0.06, 0.07),  # parquet on concrete
    "wood_door":        (0.10, 0.07, 0.05, 0.04, 0.04, 0.04),
    "glass_window":     (0.04, 0.04, 0.03, 0.03, 0.02, 0.02),
    "glass_plate":      (0.18, 0.06, 0.04, 0.03, 0.02, 0.02),  # large pane flex eats bass
    "water":            (0.01, 0.01, 0.01, 0.02, 0.02, 0.03),  # pool surface, reflective
    "carpet":           (0.08, 0.24, 0.57, 0.69, 0.71, 0.73),  # heavy, on pad -- broadband
    "carpet_concrete":  (0.01, 0.02, 0.06, 0.15, 0.25, 0.45),  # thin, on slab -- kills highs
    "curtains":         (0.14, 0.35, 0.55, 0.72, 0.70, 0.65),  # heavy draped velour
    "bedding":          (0.10, 0.30, 0.50, 0.62, 0.66, 0.62),  # mattress/duvet, soft
    # Open roof / missing wall = an APERTURE, not a perfect absorber. Energy is
    # lost ONLY when it travels out the opening; most reflects off the enclosing
    # stone many times first, so a real open courtyard still rings 1.5-3 s+. We
    # model the aperture with an EFFECTIVE escape coefficient (~0.3), NOT 1.0 over
    # its full area -- counting a 320 m^2 sky as alpha=1.0 would wrongly predict a
    # near-dead room. Tall stone walls redirect grazing energy back down, so a real
    # stone courtyard still measures ~1.5-2.5 s; only the straight-up component
    # escapes. (Strictly the loss scales with the solid angle the opening subtends;
    # 0.3 is the practical value here and is noted in the docs. A SEALED stone hall
    # of the same size -- swap "open" for "stone" -- rings far longer, ~3-4 s: that
    # contrast IS the open-vs-roofed signature.)
    "open":             (0.30, 0.30, 0.30, 0.30, 0.30, 0.30),  # open roof / missing wall (aperture)
}

# ---------------------------------------------------------------------------
# ROOM SPECS. dims = (length_m, width_m, height_m) for volume + the nearest-wall
# pre-delay distance. surfaces = list of (material, area_m2). Edit freely; this is
# the editable spec. The two prefilled rooms are the trilogy's contrast pair.

ROOMS = {
    # 20 m (E-W) x 16 m (N-S) stone courtyard, 4 m walls, OPEN roof (no ceiling).
    # Surfaces: floor 320, four stone walls (2*(20+16)*4 = 288), open sky 320.
    "courtyard": {
        "label": "temple courtyard (stone, open-roof)",
        "dims": (20.0, 16.0, 4.0),
        "surfaces": [
            ("stone", 320.0),   # flagstone floor 20x16
            ("stone", 288.0),   # four stone walls 2*(20+16)*4
            ("open",  320.0),   # open sky where a ceiling would be
        ],
        # pre-delay uses the distance to the nearest major REFLECTIVE wall the
        # listener stands off of (center of the courtyard -> a 16 m N-S wall ~8 m).
        "nearest_wall_m": 8.0,
    },
    # 4 m x 4 m x 2.5 m carpeted bedroom. Soft everywhere -> dead, dark, dry.
    "bedroom": {
        "label": "carpeted bedroom (soft, sealed)",
        "dims": (4.0, 4.0, 2.5),
        "surfaces": [
            ("carpet",       16.0),  # carpet on pad, floor 4x4
            ("gypsum_board", 56.0),  # walls 2*(4+4)*2.5 = 40 + plus closet doors, approx
            ("plaster",      16.0),  # ceiling
            ("curtains",      6.0),  # window drapes
            ("bedding",       8.0),  # bed
        ],
        "nearest_wall_m": 1.5,
    },
}


def avg_absorption_per_band(surfaces):
    """Area-weighted mean absorption alpha per band, plus total surface area S."""
    total_area = sum(area for _, area in surfaces)
    abar = []
    for b in range(len(BANDS_HZ)):
        weighted = sum(ABSORPTION[mat][b] * area for mat, area in surfaces)
        abar.append(weighted / total_area)
    return np.array(abar), total_area


def rt60_per_band(volume_m3, surfaces):
    """RT60 per octave band. Sabine for live rooms; Eyring when abar >= 0.2."""
    abar, S = avg_absorption_per_band(surfaces)
    rt = np.zeros(len(BANDS_HZ))
    method = []
    for b in range(len(BANDS_HZ)):
        a = float(abar[b])
        if a >= 0.2:
            # Eyring: Sabine overestimates as alpha climbs; ln-form corrects it.
            denom = -S * math.log(1.0 - min(a, 0.999))
            method.append("Eyring")
        else:
            denom = S * a
            method.append("Sabine")
        rt[b] = SABINE_K * volume_m3 / denom if denom > 0 else 0.0
    return rt, abar, S, method


def pre_delay_ms(nearest_wall_m):
    """Time for the dry sound to reach the nearest reflective wall and return."""
    return (2.0 * nearest_wall_m / SPEED_OF_SOUND) * 1000.0


def reverb_character(rt, abar):
    """Map the numbers to the prompt-facing words the skill ships."""
    mid = float((rt[2] + rt[3]) / 2.0)          # 500 Hz + 1 kHz = headline decay
    high = float((rt[4] + rt[5]) / 2.0)         # 2k + 4k = brightness band
    low = float((rt[0] + rt[1]) / 2.0)          # 125 + 250 = body/bass
    dryness = float(np.mean(abar))

    if mid >= 2.5:
        size = "large, cathedral-scale"
    elif mid >= 1.2:
        size = "large room / hall"
    elif mid >= 0.6:
        size = "medium room"
    elif mid >= 0.35:
        size = "small room"
    else:
        size = "tiny / treated / dead"

    bright = "bright (highs ring on)" if high >= mid * 0.8 else "dark (highs absorbed first)"
    dry_word = "dry, dead, intimate" if dryness >= 0.3 else (
        "moderately live" if dryness >= 0.12 else "very live, reflective")
    slap = mid >= 1.2  # a discrete far-wall slap-back is a large-hard-room signature
    return {
        "rt_mid": mid, "rt_high": high, "rt_low": low, "dryness": dryness,
        "size": size, "bright": bright, "dry_word": dry_word, "slap": slap,
    }


def ffmpeg_recipe(predelay_ms, rt_mid, slap, nearest_wall_m):
    """A copy-pasteable ffmpeg chain for the FREE/LOCAL bed.

    aecho gives discrete early reflections (the size/shape cue + optional slap);
    the long decay is the diffuse tail. delays come from the geometry, not feel.
    """
    er1 = round(predelay_ms)
    er2 = round(predelay_ms * 1.9)
    decay_main = round(min(0.6, 0.2 + rt_mid * 0.12), 2)
    taps = f"{er1}|{er2}"
    decays = f"{decay_main}|{round(decay_main*0.7,2)}"
    if slap:
        slap_ms = round((2.0 * nearest_wall_m / SPEED_OF_SOUND) * 1000.0 * 2.2)
        taps += f"|{slap_ms}"
        decays += f"|{round(decay_main*0.55,2)}"
    return (f"ffmpeg -i dry.wav -af "
            f"\"aecho=0.8:0.88:{taps}:{decays}\" wet_ffmpeg.wav")


# ---------------------------------------------------------------------------
# Numpy DSP: build an impulse response from the computed RT60, convolve a dry
# click with it, write dry.wav + wet.wav via stdlib wave.

def synth_dry_click(seconds=1.6):
    """A short percussive click + a little body, so the decay tail is obvious."""
    n = int(seconds * SR)
    sig = np.zeros(n, dtype=np.float64)
    # an exponentially-damped tone burst = a clean transient with audible pitch
    burst_len = int(0.02 * SR)
    t = np.arange(burst_len) / SR
    env = np.exp(-t * 220.0)
    sig[:burst_len] = np.sin(2 * math.pi * 900 * t) * env
    sig[0] += 0.6  # a hard click on top for sharp early reflections
    return sig


def build_ir(rt_mid, predelay_ms, char, nearest_wall_m):
    """Impulse response = direct + discrete early reflections + exponential diffuse
    tail decaying to -60 dB over RT60. Brightness shapes the tail (dark rooms lose
    highs faster) via a one-pole low-pass on the noise tail."""
    rt = max(0.05, rt_mid)
    ir_len = int(min(6.0, rt * 1.4 + 0.2) * SR)
    ir = np.zeros(ir_len, dtype=np.float64)
    ir[0] = 1.0  # direct sound

    # early reflections from geometry (pre-delay + a couple of taps)
    pd = int(predelay_ms / 1000.0 * SR)
    taps = [(pd, 0.6), (int(pd * 1.9), 0.42), (int(pd * 2.7), 0.3)]
    if char["slap"]:
        slap_s = int((2.0 * nearest_wall_m / SPEED_OF_SOUND) * 2.2 * SR)
        taps.append((slap_s, 0.5))
    for d, g in taps:
        if 0 < d < ir_len:
            ir[d] += g

    # diffuse tail: decorrelated noise * exponential decay to -60 dB over rt
    tail_start = max(pd, 1)
    t = np.arange(ir_len - tail_start) / SR
    decay = np.exp(-6.908 * t / rt)  # ln(1000) = 6.908 -> -60 dB at t = rt
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(ir_len - tail_start)
    tail = noise * decay * 0.5

    # brightness: dark rooms low-pass the tail (one-pole)
    if "dark" in char["bright"]:
        a = 0.45  # heavier smoothing = duller tail
        sm = np.empty_like(tail)
        acc = 0.0
        for i in range(tail.size):
            acc = a * tail[i] + (1 - a) * acc
            sm[i] = acc
        tail = sm
    ir[tail_start:] += tail
    # normalize so the direct sound stays unity-ish, tail sits under it
    peak = np.max(np.abs(ir))
    if peak > 0:
        ir = ir / peak
    return ir


def convolve_fft(dry, ir):
    """Linear convolution via numpy FFT (no scipy needed)."""
    n = len(dry) + len(ir) - 1
    nfft = 1 << (n - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(dry, nfft) * np.fft.rfft(ir, nfft), nfft)[:n]
    return wet


def normalize(x, peak=0.89):
    m = float(np.max(np.abs(x)))
    return x * (peak / m) if m > 0 else x


def write_wav(path, mono, sr=SR):
    """Write 16-bit PCM mono via the stdlib wave module."""
    pcm = np.clip(mono, -1.0, 1.0)
    ints = (pcm * 32767.0).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(ints.tobytes())


def main():
    ap = argparse.ArgumentParser(description="geometry -> acoustics (numpy + stdlib)")
    ap.add_argument("--room", default="courtyard", choices=sorted(ROOMS),
                    help="which prefilled room spec to compute")
    ap.add_argument("--out-dir", default=".", help="where to write dry.wav / wet.wav")
    ap.add_argument("--ffmpeg", action="store_true",
                    help="ALSO run the ffmpeg recipe if ffmpeg is on PATH")
    args = ap.parse_args()

    spec = ROOMS[args.room]
    L, W, H = spec["dims"]
    volume = L * W * H
    rt, abar, S, method = rt60_per_band(volume, spec["surfaces"])
    pd_ms = pre_delay_ms(spec["nearest_wall_m"])
    char = reverb_character(rt, abar)
    recipe = ffmpeg_recipe(pd_ms, char["rt_mid"], char["slap"], spec["nearest_wall_m"])

    print(f"=== ROOM: {spec['label']} ===")
    print(f"dims {L} x {W} x {H} m   V = {volume:.0f} m^3   S = {S:.0f} m^2   "
          f"mean alpha = {char['dryness']:.3f}")
    print("RT60 per band (s):")
    for b, hz in enumerate(BANDS_HZ):
        print(f"  {hz:>4} Hz : {rt[b]:5.2f}  [{method[b]}]  (alpha {abar[b]:.3f})")
    print(f"\nHEADLINE RT60 (500 Hz-1 kHz mid): {char['rt_mid']:.2f} s")
    print(f"pre-delay (first reflection)    : {pd_ms:.0f} ms")
    print("\nREVERB CHARACTER (the words that ship):")
    print(f"  size        : {char['size']}")
    print(f"  decay       : {char['rt_mid']:.2f} s reverb tail")
    print(f"  brightness  : {char['bright']}")
    print(f"  liveness    : {char['dry_word']}")
    print(f"  slap-back   : {'yes (distinct far-wall echo)' if char['slap'] else 'no'}")
    print(f"\nffmpeg recipe (FREE/LOCAL bed):\n  {recipe}")

    # build IR, convolve, write wavs
    dry = synth_dry_click()
    ir = build_ir(char["rt_mid"], pd_ms, char, spec["nearest_wall_m"])
    wet = convolve_fft(dry, ir)
    dry_out = normalize(dry)
    wet_out = normalize(wet)

    os.makedirs(args.out_dir, exist_ok=True)
    dry_path = os.path.join(args.out_dir, "dry.wav")
    wet_path = os.path.join(args.out_dir, "wet.wav")
    write_wav(dry_path, dry_out)
    write_wav(wet_path, wet_out)
    dry_dur = len(dry_out) / SR
    wet_dur = len(wet_out) / SR
    print(f"\nwrote {dry_path}  ({dry_dur:.2f} s)")
    print(f"wrote {wet_path}  ({wet_dur:.2f} s, includes the {char['rt_mid']:.2f} s decay tail)")
    print("  -> wet.wav should be audibly LONGER than dry.wav: that gap IS the room.")

    if args.ffmpeg:
        ff = shutil.which("ffmpeg")
        if not ff:
            print("\n[--ffmpeg] ffmpeg not on PATH; skipping (numpy path already wrote wet.wav).")
        else:
            cmd = recipe.replace("dry.wav", dry_path).replace(
                "wet_ffmpeg.wav", os.path.join(args.out_dir, "wet_ffmpeg.wav"))
            print(f"\n[--ffmpeg] running: {cmd}")
            subprocess.run(cmd, shell=True, check=False)


if __name__ == "__main__":
    main()
