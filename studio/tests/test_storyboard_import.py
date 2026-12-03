"""Tests for the storyboard-.md → native shots bridge (de-island gap)."""

from __future__ import annotations

import re

import pytest

import prompt_build as pb
import storyboard_import as si

BOARD = """\
project: demo-opening · platform: TikTok · runtime: 8s · aspect: 9:16

## Shot list
| # | Beat | Size | Angle | Move | Subject + action (anchor + ONE verb) | Setting | Light/color | Dur | Audio / VO | Transition | Consistency |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hook | MCU | eye | slow push-in | Aries in fiery red armor, steps forward | the zodiac arena | hard rim light, embers | 2s | "Let the games begin" | cut | seed: aries.png |
| 2 | turn | WIDE | low | whip pan | the twelve archetypes assemble in a circle | the zodiac arena | torchlight, deep shadows | 3s | drums swell | whip | frame-chain |
| 3 | button | ECU | dutch | static | Aries, eyes narrow | the zodiac arena | single torch, high contrast | 3s | silence | cut | seed: aries.png |
| … | | | | | | | | | | | |
"""


@pytest.fixture()
def parsed():
    return si.parse(BOARD)


@pytest.mark.unit
def test_parses_each_real_row_skips_placeholder(parsed):
    assert len(parsed["shots"]) == 3            # the "…" template row is dropped


@pytest.mark.unit
def test_pulls_aspect_and_sums_duration(parsed):
    assert parsed["aspect"] == "9:16"
    assert parsed["duration"] == "8"            # 2 + 3 + 3
    assert parsed["title"].startswith("demo-opening")


@pytest.mark.unit
def test_resolves_move_column_to_chip_ids(parsed):
    assert [s["move"] for s in parsed["shots"]] == ["push_in", "whip_pan", "static"]
    assert not parsed["warnings"]               # all three moves resolved


@pytest.mark.unit
def test_beat_carries_subject_setting_light_audio(parsed):
    beat0 = parsed["shots"][0]["beat"].lower()
    for token in ("aries", "zodiac arena", "rim light", "audio: let the games begin"):
        assert token in beat0


@pytest.mark.unit
def test_unmapped_move_is_warned_not_swallowed():
    md = BOARD.replace("slow push-in", "teleport blink")
    out = si.parse(md)
    assert any("teleport blink" in w for w in out["warnings"])
    assert out["shots"][0]["move"] == ""        # unresolved → empty, beat still kept
    assert "aries" in out["shots"][0]["beat"].lower()


@pytest.mark.unit
def test_no_table_warns():
    out = si.parse("project: x · aspect: 16:9\n\njust prose, no table here.")
    assert out["shots"] == []
    assert any("no shot-list table" in w for w in out["warnings"])


@pytest.mark.regression
def test_imported_shots_assemble_into_a_montage(parsed):
    # the whole point: parsed shots ride the existing montage path unchanged
    out = pb.assemble({"subject": "Aries"}, None, True, shots=parsed["shots"],
                      aspect=parsed["aspect"], duration=parsed["duration"],
                      model="seedance_2_0")
    assert len(re.findall(r"Shot \d+:", out["prompt"])) == 3
    assert "Total: 8s / 3 shots / 9:16" in out["prompt"]
