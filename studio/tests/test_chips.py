"""Tests for the chip vocabulary + the Batch-4 alias/honesty layer."""

from __future__ import annotations

import pytest

import chips


# --------------------------------------------------------------------------- #
# group-aware aliasing (natural ids must resolve, not silently drop)
# --------------------------------------------------------------------------- #
@pytest.mark.unit
@pytest.mark.parametrize("group,raw", [
    ("camera_move", "slow-push-in"),
    ("camera_move", "dolly_in"),
    ("camera_move", "tracking-shot"),
    ("lens", "85mm"),
    ("lens", "wide-angle"),
    ("shot_size", "close-up"),
    ("shot_size", "extreme_close_up"),
    ("motion_look", "slow-motion"),
    ("movement_energy", "fast"),
])
def test_alias_resolves_to_a_token(group, raw):
    assert chips.token(group, raw), f"{group}:{raw} should resolve via alias"


@pytest.mark.regression
def test_lens_85mm_maps_to_tele85():
    assert chips.token("lens", "85mm") == chips.token("lens", "tele85")


@pytest.mark.unit
def test_norm_is_case_and_separator_insensitive():
    assert chips._norm("SLOW-PUSH IN", "camera_move") == "push_in"
    assert chips._norm("Close-Up", "shot_size") == "cu"


@pytest.mark.unit
def test_alias_targets_are_all_valid_canonical_ids():
    # a wrong alias is worse than none — every target must resolve to a real token
    for group, amap in chips.CHIP_ALIASES.items():
        toks = chips._TOKENS[group]
        for src, target in amap.items():
            assert toks.get(target), f"alias {group}:{src}->{target} targets a non-existent id"


# --------------------------------------------------------------------------- #
# unresolved() — surfaces dropped ids, no false positives
# --------------------------------------------------------------------------- #
@pytest.mark.unit
def test_unresolved_flags_bad_id_only():
    out = chips.unresolved({"camera_move": "banana", "lens": "85mm"})
    assert "camera_move:banana" in out
    assert not any("lens" in x for x in out)   # 85mm is a valid alias → not flagged


@pytest.mark.unit
def test_unresolved_handles_multiselect_and_empty():
    assert chips.unresolved({}) == []
    assert chips.unresolved({"atmosphere": []}) == []
    out = chips.unresolved({"atmosphere": ["rain", "definitely_not_real"]})
    assert out == ["atmosphere:definitely_not_real"]


# --------------------------------------------------------------------------- #
# token plumbing
# --------------------------------------------------------------------------- #
@pytest.mark.unit
def test_token_bad_id_returns_empty():
    assert chips.token("camera_move", "nope") == ""
    assert chips.token("camera_move", "") == ""


@pytest.mark.unit
def test_structural_token_handles_str_list_none():
    assert chips.structural_token("lens", {"lens": "85mm"})        # str
    assert chips.structural_token("lens", {"lens": ["85mm"]})      # 1-elem list
    assert chips.structural_token("lens", {"lens": None}) == ""
    assert chips.structural_token("lens", {}) == ""


@pytest.mark.regression
def test_chip_tokens_dedupes_repeated_id():
    out = chips.chip_tokens({"atmosphere": ["rain", "rain"]})
    assert len(out) == len(set(out))
