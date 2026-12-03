"""Observability: /api/health endpoint + externalized config + logging factory."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client():
    import app
    return TestClient(app.app)


@pytest.mark.integration
def test_health_reports_dependency_state(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    body = r.json()
    for key in ("ok", "claude_cli", "grok_cli", "ollama", "pipeline_dir", "models"):
        assert key in body, f"/api/health missing '{key}'"
    assert body["ok"] is True
    assert body["models"]  # the model menu is surfaced


@pytest.mark.unit
def test_config_externalizes_external_deps():
    import config
    assert isinstance(config.BRIDGE_URL, str) and config.BRIDGE_URL.startswith("http")
    assert isinstance(config.CLAUDE_CLI, str) and config.CLAUDE_CLI
    assert isinstance(config.GROK_CLI, str) and config.GROK_CLI


@pytest.mark.unit
def test_get_logger_is_namespaced():
    import config
    assert config.get_logger("gen_runner").name == "vidgen.gen_runner"
