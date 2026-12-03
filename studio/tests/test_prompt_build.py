"""Unit + golden tests for the prompt assembler — the most regression-prone code
in the project (every QA-FINDINGS fix lands here). Each prior regression is a named
@pytest.mark.regression case so it can never silently come back."""

from __future__ import annotations

import re

import pytest

import prompt_build as pb
import structure


def _shots(prompt: str) -> int:
    return len(re.findall(r"Shot \d+:", prompt))


# --------------------------------------------------------------------------- #
# pure helpers
# --------------------------------------------------------------------------- #
@pytest.mark.unit
@pytest.mark.parametrize("raw,expected", [
    (5, "5"), ("5", "5"), ("5s", "5"), ("5 sec", "5"), ("15", "15"),
    (7, "8"), (12, "10"), (99, "30"), (3, "5"),          # snap to nearest supported
    ("5fps", ""), ("1m", ""), ("seconds", ""), ("0", ""), ("", ""), (None, ""),
])
def test_norm_duration(raw, expected):
    assert pb._norm_duration(raw) == expected


@pytest.mark.unit
def test_dedupe_drops_repeat_clause_no_dangling_delim():
    out = pb._dedupe("a face, soft light. a face, hard light")
    assert out.count("a face") == 1
    assert ". ." not in out and not out.endswith(", ")


@pytest.mark.unit
def test_dedupe_leaves_shot_blocks_intact():
    # identical phrasing across shots must survive (montage shots aren't deduped)
    out = pb._dedupe("Montage. Shot 1: push-in. Shot 2: push-in.")
    assert _shots(out) == 2


@pytest.mark.unit
def test_strip_slop_removes_filler_keeps_content():
    assert "cinematic" not in pb._strip_slop("cinematic a brave knight").lower()
    assert "4k" not in pb._strip_slop("a vista, 4k, masterpiece").lower()
    assert "knight" in pb._strip_slop("cinematic a brave knight")


@pytest.mark.unit
def test_strip_anatomy_drops_human_framing_clause():
    out = pb._strip_anatomy("medium shot, chest and head in frame, eye-level")
    assert "chest" not in out.lower() and "head" not in out.lower()
    assert "eye-level" in out


@pytest.mark.unit
def test_clean_beat_neutralizes_forged_shot_and_footer():
    assert "Shot 5:" not in pb._clean_beat("Shot 5: a door opens")
    assert "Total:" not in pb._clean_beat("a door opens. Total: 9s / 3 shots")


@pytest.mark.unit
def test_move_phrase_combines_or_falls_through():
    assert pb._move_phrase("push-in", "energetic") == "push-in, energetic"
    assert pb._move_phrase("push-in", "") == "push-in"
    assert pb._move_phrase("", "energetic") == "energetic"


# --------------------------------------------------------------------------- #
# assemble() — honesty + subject-aware invariants
# --------------------------------------------------------------------------- #
@pytest.mark.unit
def test_empty_in_empty_out():
    r = pb.assemble({}, None, True)
    assert r["prompt"] == "" and r["negatives"] == "" and r["ignored"] == []


@pytest.mark.unit
def test_empty_guard_ignores_all_empty_chip_dict():
    # a dict of empty/None values is NOT a real selection → still empty out
    assert pb.assemble({}, None, True, chips={"grade": "", "atmosphere": []})["prompt"] == ""


@pytest.mark.unit
@pytest.mark.parametrize("subject,present,absent", [
    ("a woman with freckles", "skin pores", None),
    ("a perfume bottle", "material", "skin pores"),
    ("a golden retriever", "fur", "skin pores"),
])
def test_subject_aware_realism_spine(subject, present, absent):
    p = pb.assemble({"subject": subject}, None, True)["prompt"].lower()
    assert present in p
    if absent:
        assert absent not in p


@pytest.mark.unit
def test_graphic_subject_no_film_opener_no_parallax():
    p = pb.assemble({"subject": "a neon logo", "subject_type": "graphic"}, None, True)["prompt"].lower()
    assert "35mm" not in p and "parallax" not in p


@pytest.mark.unit
def test_montage_footer_count_equals_rendered_and_drops_garbage_rows():
    shots = [{"move": "push_in", "beat": "a"}, {"move": "", "beat": ""}, {"move": "whip_pan", "beat": "b"}]
    p = pb.assemble({"subject": "x"}, None, True, shots=shots,
                    aspect="9:16", duration="8", model="seedance_2_0")["prompt"]
    assert _shots(p) == 2                       # empty row dropped, not counted
    assert "Total: 8s / 2 shots / 9:16" in p


@pytest.mark.unit
def test_single_shot_footer_carries_aspect_and_duration():
    p = pb.assemble({"subject": "a runner"}, None, False, aspect="9:16", duration="15")["prompt"]
    assert "9:16" in p and "15s" in p


@pytest.mark.unit
def test_kling_overbudget_drops_verbose_spine():
    fields = {"subject": "a knight in a storm", "action": "charges",
              "setting": "a burning castle", "lighting": "firelight"}
    p = pb.assemble(fields, "fantasy", True, chips={"atmosphere": ["rain", "embers"]},
                    model="kling3_0_turbo")["prompt"].lower()
    assert "subsurface scattering" not in p


@pytest.mark.unit
@pytest.mark.parametrize("stype,marker", [
    ("human", "lips matched"),
    ("product", "On-screen text"),
    ("landscape", "Voiceover"),
])
def test_dialogue_gated_by_subject(stype, marker):
    p = pb.assemble({"subject": "x", "subject_type": stype, "dialogue": "Hello"}, None, False)["prompt"]
    assert marker in p


@pytest.mark.unit
def test_ignored_surfaces_and_dedupes_bad_ids():
    r = pb.assemble({"subject": "x"}, None, False,
                    shots=[{"move": "zoomy", "beat": "a"}, {"move": "zoomy", "beat": "b"}])
    assert r["ignored"].count("shot.move:zoomy") == 1   # deduped


@pytest.mark.unit
def test_structure_bank_loads_six_shot_montage():
    p = pb.assemble({"subject": "a caretaker"}, "kubrick", True,
                    shots=structure.bank_to_shots("stc_horror"),
                    aspect="9:16", duration="15", model="seedance_2_0")["prompt"]
    assert _shots(p) == 6


# --------------------------------------------------------------------------- #
# named regressions (QA-FINDINGS.md) — must never reappear
# --------------------------------------------------------------------------- #
@pytest.mark.regression
def test_b1_no_dangling_period_tail():
    p = pb.assemble({"subject": "a face", "lighting": "soft overcast, even and flat"},
                    None, False, chips={"lighting": "overcast"})["prompt"]
    assert ". ." not in p


@pytest.mark.regression
def test_b1_camera_dedupe_requires_distinctive_word():
    # free-text camera naming the move drops the chip move...
    drop = pb.assemble({"subject": "x", "camera": "a slow push-in across the room"},
                       None, False, chips={"camera_move": "push_in"})["prompt"]
    assert drop.lower().count("push-in") == 1
    # ...but a short noun ('orbit', <8 chars) in prose must NOT silently drop it
    keep = pb.assemble({"subject": "x", "camera": "lights in orbit overhead"},
                       None, False, chips={"camera_move": "orbit"})["prompt"].lower()
    assert "orbit" in keep


@pytest.mark.regression
def test_b1_montage_does_not_duplicate_restated_action():
    p = pb.assemble({"subject": "a runner", "action": "sprints down the alley"},
                    None, True, shots=[{"move": "low_tracking", "beat": "sprints down the alley"}],
                    model="seedance_2_0")["prompt"]
    assert p.lower().count("sprints down the alley") == 1


@pytest.mark.regression
def test_b4_negatives_deduped_no_doubled_clause():
    neg = pb.assemble({"subject": "a sneaker", "subject_type": "product"},
                      "product_hero", True)["negatives"].lower()
    assert neg.count("garbled text") <= 1


@pytest.mark.regression
def test_b4_commercial_pack_gates_auto_subject_to_product():
    r = pb.assemble({"subject": "a golden retriever puppy"}, "product_hero", True)
    assert "fur" not in r["prompt"].lower()
    assert not any("conflict" in x for x in r["ignored"])  # auto-detect, no conflict


@pytest.mark.regression
def test_review_explicit_subject_not_silently_overridden():
    # explicit human + a product pack: keep the human spine, SURFACE the conflict
    r = pb.assemble({"subject": "a woman holding a perfume bottle",
                     "subject_type": "human", "dialogue": "Try it"}, "product_hero", True)
    assert "skin pores" in r["prompt"].lower()
    assert "lips matched" in r["prompt"]
    assert any("conflict" in x for x in r["ignored"])


@pytest.mark.regression
def test_b4_lens_alias_resolves_and_replaces_forced_35mm():
    p = pb.assemble({"subject": "a face"}, None, False, chips={"lens": "85mm"})["prompt"]
    assert "85mm" in p and " 35mm lens" not in p
