"""Tests for the previz still-prompt adapter (video prompt → first-frame still)."""

from __future__ import annotations

import pytest

import previz

VIDEO = ("Single continuous shot, 4 seconds, 9:16 vertical. Intimate naturalistic cinema. "
         "Eli — late-20s, charcoal hoodie; @image1, maintain exact appearance. A dark apartment, "
         "cold blue monitor glow. Extreme close-up; ONE slow push-in. "
         "Audio: keyboard taps, fan hum; NO MUSIC. No 3D render. Total: 4s / 1 shot / 9:16.")


@pytest.mark.unit
def test_still_prompt_drops_video_structure_keeps_look():
    p = previz.previz_still_prompt(VIDEO)
    assert p.startswith("Photoreal cinematic still, first frame")
    assert "Single continuous shot" not in p   # opener stripped
    assert "Total:" not in p                    # footer stripped
    assert "Audio:" not in p                    # audio line stripped
    assert "@image1" not in p                   # i2v ref token stripped (no @image in a still)
    assert "No 3D render" not in p              # negatives list stripped
    # subject anchor + look survive (so the still stays on-model)
    assert "Eli — late-20s, charcoal hoodie" in p
    assert "cold blue monitor glow" in p


@pytest.mark.regression
def test_still_prompt_one_move_strip_does_not_eat_phone():
    # re.I once made the ONE-move stripper match the 'one' inside 'phone'
    p = previz.previz_still_prompt("Foo. A phone rings on the stone table. ONE slow push-in. Bar.")
    assert "phone" in p and "stone" in p


@pytest.mark.unit
def test_still_prompt_handles_empty():
    assert previz.previz_still_prompt("").startswith("Photoreal cinematic still")
