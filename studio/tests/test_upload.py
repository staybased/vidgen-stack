"""Tests for the hardened seed-image upload boundary (audit gap #2)."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 64
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 64


@pytest.fixture()
def client(tmp_path, monkeypatch):
    import app
    monkeypatch.setattr(app, "UPLOADS_DIR", tmp_path)  # isolate writes
    return TestClient(app.app)


# --------------------------------------------------------------------------- #
# pure magic-byte validator
# --------------------------------------------------------------------------- #
@pytest.mark.unit
@pytest.mark.parametrize("head,ok", [
    (b"\xff\xd8\xff\xe0jfif", True),               # jpeg
    (b"\x89PNG\r\n\x1a\n....", True),              # png
    (b"GIF89a......", True),                        # gif
    (b"RIFF\x00\x00\x00\x00WEBP", True),           # webp
    (b"BM..........", True),                        # bmp
    (b"\x00\x00\x00\x20ftypavif", True),           # avif
    (b"\x00\x00\x00\x18ftypheic", True),           # heic
    (b"%PDF-1.7....", False),                       # pdf
    (b"MZ\x90\x00....", False),                     # windows exe
    (b"<html>......", False),                       # html
    (b"just text!!!", False),                       # plain text
    (b"", False),                                   # empty
])
def test_is_allowed_image(head, ok):
    import app
    assert app._is_allowed_image(head) is ok


# --------------------------------------------------------------------------- #
# endpoint behavior
# --------------------------------------------------------------------------- #
@pytest.mark.integration
def test_upload_valid_png_ok(client, tmp_path):
    r = client.post("/api/upload", files={"file": ("seed.png", PNG, "image/png")})
    assert r.status_code == 200
    assert r.json()["path"]
    assert len(list(tmp_path.iterdir())) == 1          # written to disk


@pytest.mark.regression
def test_upload_rejects_text_disguised_as_png(client, tmp_path):
    # the magic-byte gate beats a spoofed extension + content-type
    r = client.post("/api/upload",
                    files={"file": ("evil.png", b"not really an image, just text", "image/png")})
    assert r.status_code == 415
    assert list(tmp_path.iterdir()) == []              # partial write cleaned up


@pytest.mark.integration
def test_upload_rejects_non_image_content_type(client):
    r = client.post("/api/upload",
                    files={"file": ("doc.pdf", b"%PDF-1.7 ...", "application/pdf")})
    assert r.status_code == 415


@pytest.mark.regression
def test_upload_enforces_size_cap(client, tmp_path, monkeypatch):
    import app
    monkeypatch.setattr(app, "MAX_UPLOAD_BYTES", 1024)   # 1 KB cap for the test
    big = JPEG + b"\x00" * 4096
    r = client.post("/api/upload", files={"file": ("big.jpg", big, "image/jpeg")})
    assert r.status_code == 413
    assert list(tmp_path.iterdir()) == []                # oversize partial removed


@pytest.mark.integration
def test_upload_rejects_empty_file(client):
    r = client.post("/api/upload", files={"file": ("empty.png", b"", "image/png")})
    assert r.status_code in (400, 415)                   # empty → no valid magic / empty guard
