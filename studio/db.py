"""SQLite store for generations — this is the 'capture previous sessions' layer.

Every build+generate is one row: the builder fields, the assembled prompt, the
model/params, the job id, and the output. History, gallery, re-run and fork all
read from here. One connection per call keeps it safe across the worker threads.
"""

from __future__ import annotations

import json
import sqlite3
from typing import Any

from config import DB_PATH

_SCHEMA = """
CREATE TABLE IF NOT EXISTS chats (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at         TEXT,
    updated_at         TEXT,
    title              TEXT,
    title_locked       INTEGER NOT NULL DEFAULT 0,
    summary            TEXT,
    summarized_through INTEGER NOT NULL DEFAULT 0,
    messages_json      TEXT NOT NULL DEFAULT '[]'
);
CREATE TABLE IF NOT EXISTS translations (
    src_hash    TEXT PRIMARY KEY,
    src         TEXT NOT NULL,
    dst         TEXT NOT NULL,
    created_at  TEXT
);
CREATE TABLE IF NOT EXISTS generations (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at   TEXT NOT NULL,
    title        TEXT,
    model        TEXT NOT NULL,
    pack         TEXT,
    realism      INTEGER NOT NULL DEFAULT 1,
    chips_json   TEXT,
    shots_json   TEXT,
    lang         TEXT NOT NULL DEFAULT 'en',
    fields_json  TEXT NOT NULL,
    prompt       TEXT NOT NULL,
    negatives    TEXT,
    params_json  TEXT NOT NULL,
    seed_image   TEXT,
    status       TEXT NOT NULL DEFAULT 'queued',
    job_id       TEXT,
    output_path  TEXT,
    output_url   TEXT,
    error        TEXT
);
"""


def _conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with _conn() as c:
        # WAL + busy timeout: tolerate the background generation threads writing
        # status concurrently without "database is locked" failures.
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("PRAGMA busy_timeout=30000")
        c.executescript(_SCHEMA)
        # Forward-migrate older chats tables (added incrementally).
        for table, col, ddl in (
            ("chats", "title_locked", "INTEGER NOT NULL DEFAULT 0"),
            ("chats", "summarized_through", "INTEGER NOT NULL DEFAULT 0"),
            ("generations", "shots_json", "TEXT"),
        ):
            try:
                c.execute(f"ALTER TABLE {table} ADD COLUMN {col} {ddl}")
            except sqlite3.OperationalError:
                pass  # column already exists


def _row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
    d = dict(row)
    d["fields"] = json.loads(d.pop("fields_json") or "{}")
    d["params"] = json.loads(d.pop("params_json") or "{}")
    d["chips"] = json.loads(d.pop("chips_json") or "{}")
    d["shots"] = json.loads(d.pop("shots_json", None) or "[]")
    d["realism"] = bool(d["realism"])
    return d


def insert_generation(rec: dict[str, Any]) -> int:
    with _conn() as c:
        cur = c.execute(
            """INSERT INTO generations
               (created_at, title, model, pack, realism, chips_json, shots_json,
                lang, fields_json, prompt, negatives, params_json, seed_image,
                status)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                rec["created_at"],
                rec.get("title"),
                rec["model"],
                rec.get("pack"),
                1 if rec.get("realism", True) else 0,
                json.dumps(rec.get("chips", {})),
                json.dumps(rec.get("shots", [])),
                rec.get("lang", "en"),
                json.dumps(rec.get("fields", {})),
                rec["prompt"],
                rec.get("negatives"),
                json.dumps(rec.get("params", {})),
                rec.get("seed_image"),
                rec.get("status", "queued"),
            ),
        )
        return int(cur.lastrowid)


def update_generation(gen_id: int, **fields: Any) -> None:
    if not fields:
        return
    cols = ", ".join(f"{k} = ?" for k in fields)
    with _conn() as c:
        c.execute(
            f"UPDATE generations SET {cols} WHERE id = ?",
            (*fields.values(), gen_id),
        )


def get_generation(gen_id: int) -> dict[str, Any] | None:
    with _conn() as c:
        row = c.execute(
            "SELECT * FROM generations WHERE id = ?", (gen_id,)
        ).fetchone()
    return _row_to_dict(row) if row else None


def delete_generation(gen_id: int) -> None:
    with _conn() as c:
        c.execute("DELETE FROM generations WHERE id = ?", (gen_id,))


def get_translation(src_hash: str) -> str | None:
    with _conn() as c:
        row = c.execute(
            "SELECT dst FROM translations WHERE src_hash = ?", (src_hash,)
        ).fetchone()
    return row["dst"] if row else None


def put_translation(src_hash: str, src: str, dst: str) -> None:
    with _conn() as c:
        c.execute(
            "INSERT OR REPLACE INTO translations (src_hash, src, dst) VALUES (?,?,?)",
            (src_hash, src, dst),
        )


# ---------- Director conversations (ChatGPT-style saved chats) ----------

def create_chat(created_at: str, title: str = "New conversation") -> int:
    with _conn() as c:
        cur = c.execute(
            "INSERT INTO chats (created_at, updated_at, title, summary, messages_json)"
            " VALUES (?,?,?,?,?)",
            (created_at, created_at, title, "", "[]"),
        )
        return int(cur.lastrowid)


def get_chat(chat_id: int) -> dict[str, Any] | None:
    with _conn() as c:
        row = c.execute("SELECT * FROM chats WHERE id = ?", (chat_id,)).fetchone()
    if not row:
        return None
    d = dict(row)
    d["messages"] = json.loads(d.pop("messages_json") or "[]")
    return d


def list_chats(limit: int = 100) -> list[dict[str, Any]]:
    with _conn() as c:
        rows = c.execute(
            "SELECT id, created_at, updated_at, title FROM chats"
            " ORDER BY updated_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


def save_chat(chat_id: int, messages: list, updated_at: str,
              title: str | None = None, summary: str | None = None) -> None:
    sets = ["messages_json = ?", "updated_at = ?"]
    args: list[Any] = [json.dumps(messages, ensure_ascii=False), updated_at]
    if title is not None:
        sets.append("title = ?")
        args.append(title)
    if summary is not None:
        sets.append("summary = ?")
        args.append(summary)
    args.append(chat_id)
    with _conn() as c:
        c.execute(f"UPDATE chats SET {', '.join(sets)} WHERE id = ?", args)


def append_turns(chat_id: int, new_msgs: list, updated_at: str) -> dict | None:
    """Atomically append turns: re-reads the row under a write lock, appends, and
    writes in one transaction so concurrent /api/chat turns can't lost-update each
    other. Auto-titles from the first user message unless the title is locked."""
    conn = _conn()
    conn.isolation_level = None  # manual transaction control
    try:
        cur = conn.cursor()
        cur.execute("BEGIN IMMEDIATE")
        row = cur.execute(
            "SELECT title, title_locked, messages_json FROM chats WHERE id = ?",
            (chat_id,),
        ).fetchone()
        if not row:
            cur.execute("ROLLBACK")
            return None
        msgs = json.loads(row["messages_json"] or "[]")
        msgs.extend(new_msgs)
        title, locked = row["title"], row["title_locked"]
        if not locked:
            first_user = next(
                (m.get("content", "") for m in msgs if m.get("role") == "user"), ""
            ).strip()
            if first_user:
                title = first_user[:48]
                locked = 1
        cur.execute(
            "UPDATE chats SET messages_json = ?, updated_at = ?, title = ?,"
            " title_locked = ? WHERE id = ?",
            (json.dumps(msgs, ensure_ascii=False), updated_at, title, locked, chat_id),
        )
        cur.execute("COMMIT")
        return {"title": title, "count": len(msgs), "messages": msgs}
    finally:
        conn.close()


def update_chat_summary(chat_id: int, summary: str, summarized_through: int,
                        updated_at: str) -> None:
    """Targeted summary write — only touches summary/summarized_through, so it can
    never clobber a concurrent append_turns messages write."""
    with _conn() as c:
        c.execute(
            "UPDATE chats SET summary = ?, summarized_through = ?, updated_at = ?"
            " WHERE id = ?",
            (summary, summarized_through, updated_at, chat_id),
        )


def rename_chat(chat_id: int, title: str, updated_at: str) -> None:
    # title_locked = 1 so a later auto-title never overwrites a manual rename
    # (even renaming to the literal "New conversation").
    with _conn() as c:
        c.execute(
            "UPDATE chats SET title = ?, title_locked = 1, updated_at = ? WHERE id = ?",
            (title, updated_at, chat_id),
        )


def delete_chat(chat_id: int) -> None:
    with _conn() as c:
        c.execute("DELETE FROM chats WHERE id = ?", (chat_id,))


def list_generations(q: str | None = None, limit: int = 200) -> list[dict[str, Any]]:
    sql = "SELECT * FROM generations"
    args: list[Any] = []
    if q:
        sql += " WHERE prompt LIKE ? OR title LIKE ? OR pack LIKE ?"
        like = f"%{q}%"
        args += [like, like, like]
    sql += " ORDER BY id DESC LIMIT ?"
    args.append(limit)
    with _conn() as c:
        rows = c.execute(sql, args).fetchall()
    return [_row_to_dict(r) for r in rows]
