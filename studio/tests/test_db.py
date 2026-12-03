"""Integration tests for the SQLite store — chat CRUD, generation round-trips, and
the atomic concurrent append that prevents lost-update (the audit's named gap)."""

from __future__ import annotations

import threading

import pytest

NOW = "2026-06-21T00:00:00+00:00"


# --------------------------------------------------------------------------- #
# chat CRUD
# --------------------------------------------------------------------------- #
@pytest.mark.integration
def test_create_and_get_chat_roundtrip(tmp_db):
    cid = tmp_db.create_chat(NOW)
    chat = tmp_db.get_chat(cid)
    assert chat["id"] == cid and chat["messages"] == []


@pytest.mark.integration
def test_get_missing_chat_is_none(tmp_db):
    assert tmp_db.get_chat(99999) is None


@pytest.mark.integration
def test_append_turns_appends_autotitles_and_counts(tmp_db):
    cid = tmp_db.create_chat(NOW)
    res = tmp_db.append_turns(cid, [
        {"role": "user", "content": "make it more Snyder, ramp on the punch"},
        {"role": "assistant", "content": "done"},
    ], NOW)
    assert res["count"] == 2
    assert res["title"].startswith("make it more Snyder")     # auto-titled
    assert tmp_db.get_chat(cid)["messages"][0]["content"].startswith("make it more")


@pytest.mark.integration
def test_append_turns_missing_chat_is_none(tmp_db):
    assert tmp_db.append_turns(99999, [{"role": "user", "content": "x"}], NOW) is None


@pytest.mark.integration
def test_rename_locks_title_against_later_autotitle(tmp_db):
    cid = tmp_db.create_chat(NOW)
    tmp_db.rename_chat(cid, "My pinned name", NOW)
    tmp_db.append_turns(cid, [{"role": "user", "content": "first user message"}], NOW)
    assert tmp_db.get_chat(cid)["title"] == "My pinned name"   # not overwritten


@pytest.mark.integration
def test_summary_write_does_not_clobber_messages(tmp_db):
    cid = tmp_db.create_chat(NOW)
    tmp_db.append_turns(cid, [{"role": "user", "content": "hello"}], NOW)
    tmp_db.update_chat_summary(cid, "rolling summary", 1, NOW)
    chat = tmp_db.get_chat(cid)
    assert chat["summary"] == "rolling summary"
    assert len(chat["messages"]) == 1                          # messages intact


# --------------------------------------------------------------------------- #
# the key one: concurrent appends must not lose updates
# --------------------------------------------------------------------------- #
@pytest.mark.integration
def test_concurrent_append_turns_no_lost_update(tmp_db):
    cid = tmp_db.create_chat(NOW)
    n = 24
    barrier = threading.Barrier(n)
    errors: list[Exception] = []

    def worker(i: int) -> None:
        try:
            barrier.wait()                                     # maximize contention
            tmp_db.append_turns(cid, [{"role": "user", "content": f"msg-{i}"}], NOW)
        except Exception as e:                                 # noqa: BLE001
            errors.append(e)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert not errors, f"concurrent append raised: {errors}"
    msgs = tmp_db.get_chat(cid)["messages"]
    assert len(msgs) == n                                      # every append survived
    assert {m["content"] for m in msgs} == {f"msg-{i}" for i in range(n)}


# --------------------------------------------------------------------------- #
# generations
# --------------------------------------------------------------------------- #
@pytest.mark.integration
def test_generation_roundtrip_and_search(tmp_db):
    gid = tmp_db.insert_generation({
        "created_at": NOW, "title": "Noir test", "model": "seedance_2_0",
        "pack": "neonnoir", "realism": True, "fields": {"subject": "a detective"},
        "prompt": "a detective in the rain", "negatives": "no blur",
        "params": {"aspect_ratio": "9:16"}, "chips": {}, "shots": [],
    })
    rec = tmp_db.get_generation(gid)
    assert rec["prompt"] == "a detective in the rain"
    assert rec["realism"] is True and rec["fields"]["subject"] == "a detective"
    assert any(r["id"] == gid for r in tmp_db.list_generations(q="detective"))
    assert tmp_db.list_generations(q="zzz-no-match") == []
