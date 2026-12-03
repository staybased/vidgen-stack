"""Tests for the Scene Runner project parser + per-scene folder builder."""

from __future__ import annotations

import pytest

import scenes

PROMPTS = """# DEMO — locked prompts

## Shot 1 — Split / Eli  · seed `@image1 = eli_portrait.png`
Single continuous shot, 4 seconds, 9:16 vertical. Eli does a thing. No 3D render. Total: 4s / 1 shot / 9:16.

## Shot 2 — Arrival / two-shot  · seeds `@image1 = eli_portrait.png` · `@image2 = maya_portrait.png`
Single continuous shot, 5 seconds, 9:16 vertical. They embrace. No 3D render. Total: 5s / 1 shot / 9:16.
"""


@pytest.fixture()
def project(tmp_path):
    (tmp_path / "prompts-demo.md").write_text(PROMPTS)
    refs = tmp_path / "refs"
    refs.mkdir()
    (refs / "eli_portrait.png").write_bytes(b"\x89PNG\r\n\x1a\n")  # eli exists
    # maya_portrait.png intentionally MISSING → exists:false
    return tmp_path


@pytest.mark.unit
def test_parse_project_maps_shots_and_refs(project):
    p = scenes.parse_project(str(project))
    assert p["slug"] == "demo"
    assert [s["n"] for s in p["scenes"]] == [1, 2]
    assert p["scenes"][0]["title"] == "Split / Eli"
    assert [r["name"] for r in p["scenes"][0]["refs"]] == ["eli_portrait.png"]
    assert [r["name"] for r in p["scenes"][1]["refs"]] == ["eli_portrait.png", "maya_portrait.png"]
    assert p["scenes"][0]["prompt"].startswith("Single continuous shot, 4 seconds")
    assert p["scenes"][0]["prompt"].endswith("Total: 4s / 1 shot / 9:16.")


@pytest.mark.unit
def test_parse_flags_missing_ref(project):
    p = scenes.parse_project(str(project))
    refs2 = {r["name"]: r["exists"] for r in p["scenes"][1]["refs"]}
    assert refs2["eli_portrait.png"] is True
    assert refs2["maya_portrait.png"] is False


@pytest.mark.unit
def test_parse_no_prompts_file_errors(tmp_path):
    p = scenes.parse_project(str(tmp_path))
    assert p["scenes"] == [] and "error" in p


@pytest.mark.integration
def test_save_prompt_override_wins_over_md(project):
    r = scenes.save_prompt(str(project), 1, "EDITED prompt for shot one.")
    assert r["ok"] and r["edited"]
    assert (project / "prompt-overrides.json").exists()
    # parse now returns the override + flags edited; the source .md is untouched
    p = scenes.parse_project(str(project))
    s1 = next(s for s in p["scenes"] if s["n"] == 1)
    assert s1["prompt"] == "EDITED prompt for shot one." and s1["edited"] is True
    s2 = next(s for s in p["scenes"] if s["n"] == 2)
    assert s2["edited"] is False  # untouched shot keeps the .md prompt
    assert "Single continuous shot, 4 seconds" in (project / "prompts-demo.md").read_text()


@pytest.mark.integration
def test_add_attachment_persists_as_added_ref(project):
    src = project / "refs" / "eli_portrait.png"
    r = scenes.add_attachment(str(project), 1, str(src))
    assert r["ok"] and r["ref"]["added"] is True
    assert (project / "dropped" / "eli_portrait.png").exists()       # copied into the project
    assert (project / "ref-attachments.json").exists()               # recorded in the sidecar
    p = scenes.parse_project(str(project))                           # rides reload, flagged added
    s1 = next(s for s in p["scenes"] if s["n"] == 1)
    added = [x for x in s1["refs"] if x.get("added")]
    assert added and added[0]["name"] == "eli_portrait.png"


@pytest.mark.unit
def test_scene_context_includes_bible_and_shot(project):
    (project / "BIBLE.md").write_text("ELI ANCHOR: late-20s, charcoal hoodie. Palette: blue→amber.")
    ctx = scenes.scene_context(str(project), 1)
    assert ctx is not None
    assert "ELI ANCHOR" in ctx["context"] and "Shot 1" in ctx["context"]
    assert ctx["prompt"].startswith("Single continuous")


@pytest.mark.integration
def test_build_scene_folders_writes_prompt_and_copies_existing_refs(project):
    r = scenes.build_scene_folders(str(project))
    assert r["built"] == 2
    d1 = project / "scenes" / "01-split-eli"
    assert (d1 / "prompt.txt").read_text().startswith("Single continuous shot, 4 seconds")
    assert (d1 / "eli_portrait.png").exists()
    # shot 2: only the existing ref is copied, the missing one is skipped (no crash)
    d2 = project / "scenes" / "02-arrival-two-shot"
    assert (d2 / "eli_portrait.png").exists()
    assert not (d2 / "maya_portrait.png").exists()
