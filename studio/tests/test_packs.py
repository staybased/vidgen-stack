"""Tests for the shared pack/realism vocabulary layer (bundled pipeline)."""

from __future__ import annotations

import pytest

import packs


# --------------------------------------------------------------------------- #
# negatives dedupe (the #1 round-2 cluster) + the review's prefix-words fix
# --------------------------------------------------------------------------- #
@pytest.mark.unit
def test_dedupe_negatives_drops_exact_dup():
    assert packs._dedupe_negatives("no blur, no warp, no blur") == "no blur, no warp"


@pytest.mark.unit
def test_dedupe_negatives_prefix_subset_collapses_in_place():
    # "no garbled text" ⊆ "no garbled text or logos" → keep the superset, in order
    out = packs._dedupe_negatives("no garbled text, no impossible reflections, no garbled text or logos")
    assert out == "no garbled text or logos, no impossible reflections"


@pytest.mark.regression
def test_dedupe_negatives_distinct_substring_survives():
    # "no clutter" is a raw substring of "no cluttered background" but a DIFFERENT
    # negative — the review fix (prefix-of-words) must keep both.
    out = packs._dedupe_negatives("no cluttered background, no clutter")
    assert out == "no cluttered background, no clutter"


@pytest.mark.unit
@pytest.mark.parametrize("a,b,expected", [
    ("no garbled text", "no garbled text or logos", True),
    ("no clutter", "no cluttered background", False),
    ("no warped text", "no warped horizon", False),
    ("", "anything", False),
])
def test_is_prefix_words(a, b, expected):
    assert packs._is_prefix_words(a, b) is expected


# --------------------------------------------------------------------------- #
# pack id resolution
# --------------------------------------------------------------------------- #
@pytest.mark.unit
@pytest.mark.parametrize("raw,canon", [
    ("neon_noir", "neonnoir"),     # separator-insensitive fallback
    ("neon-noir", "neonnoir"),
    ("sakuga", "anime"),           # explicit alias
    ("sci-fi", "scifi"),
    ("action", "action"),          # canonical passthrough
])
def test_resolve_pack_aliases(raw, canon):
    assert packs.resolve(raw) == canon


@pytest.mark.unit
def test_resolve_unknown_passthrough():
    assert packs.resolve("totally_made_up") == "totally_made_up"


@pytest.mark.unit
def test_seedance_genre_known_str_unknown_empty():
    assert isinstance(packs.seedance_genre("action"), str)
    assert packs.seedance_genre("action")  # non-empty for a real pack
    assert packs.seedance_genre("totally_made_up") == ""


# --------------------------------------------------------------------------- #
# subject detection + subject-aware spine
# --------------------------------------------------------------------------- #
@pytest.mark.unit
@pytest.mark.parametrize("subject,cls", [
    ("a woman with freckles and green eyes", "human"),
    ("a golden retriever on the beach", "animal"),   # 'the beach' must NOT → human
    ("a glass perfume bottle on marble", "product"),
    ("a sweeping mountain valley at dawn", "landscape"),
    ("a neon logo wordmark", "graphic"),
])
def test_detect_subject_class(subject, cls):
    assert packs.detect_subject_class(subject) == cls


@pytest.mark.unit
def test_realism_spine_per_class():
    assert "skin pores" in packs.realism_spine("human").lower()
    assert "material" in packs.realism_spine("product").lower()
    assert "skin pores" not in packs.realism_spine("product").lower()
    assert packs.realism_spine("graphic") == ""        # 2D gets no photoreal spine


@pytest.mark.unit
def test_realism_negatives_product_is_material_not_human():
    neg = packs.realism_negatives("product").lower()
    assert "warped" in neg or "garbled text" in neg   # material/text-distortion negatives
    assert "warped hands" not in neg and "extra fingers" not in neg


@pytest.mark.unit
def test_product_pack_blocks_human_skin_in_negatives():
    # the "no human skin texture" guard lives on the commercial pack itself
    assert "no human skin texture" in packs.pack_negatives(
        "product_hero", True, subject_class="product").lower()


# --------------------------------------------------------------------------- #
# pack_negatives / pack_suffix composition
# --------------------------------------------------------------------------- #
@pytest.mark.unit
def test_pack_negatives_ends_with_period_and_merges_realism():
    neg = packs.pack_negatives("action", True)
    assert neg.endswith(".") and len(neg) > 1


@pytest.mark.unit
def test_pack_suffix_inject_capture_toggle():
    # wesanderson carries no optics of its own, so inject_capture is observable
    # (a pack like 'action' already specifies ARRI optics → toggle is a no-op).
    with_cap = packs.pack_suffix("wesanderson", True, inject_capture=True)
    without = packs.pack_suffix("wesanderson", True, inject_capture=False)
    assert with_cap != without
    assert "mm" in with_cap.lower()


@pytest.mark.unit
def test_product_pack_has_no_skin_spine():
    assert "skin pores" not in packs.pack_suffix("product_hero", True, subject_class="product").lower()
