"""Shared pytest fixtures + import-path setup for the vidgen-studio suite.

vidgen-studio is run as a flat module set (no package), and config.py injects the
bundled pipeline onto sys.path. So we just put the project root on the
path; importing `config`/`prompt_build` then makes `packs`/`chips`/`structure`
importable too.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# Importing config runs its side effect of injecting the bundled pipeline
# dir onto sys.path — so `import packs/chips/structure` works in every test module.
import config  # noqa: E402,F401


@pytest.fixture()
def tmp_db(tmp_path, monkeypatch):
    """Point the db layer at an isolated temp SQLite file (WAL-initialized).

    db.py does `from config import DB_PATH`, binding the value into db's namespace
    at import, and _conn() looks it up as a module global — so patching db.DB_PATH
    redirects every connection."""
    import db

    dbfile = tmp_path / "studio_test.db"
    monkeypatch.setattr(db, "DB_PATH", str(dbfile))
    db.init_db()
    return db
