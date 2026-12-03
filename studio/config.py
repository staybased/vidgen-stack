"""Local config + the bridge to the bundled prompt engine (./pipeline).

vidgen-studio is a thin front-end. The actual prompt-pack vocabulary and the
Higgsfield CLI wrapper live in ./pipeline; the app imports them rather than
duplicating them, so there is a single source of truth.
"""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
UPLOADS_DIR = BASE_DIR / "uploads"
DB_PATH = BASE_DIR / "studio.db"

# Reuse the engine that already exists (packs.py + higgsfield_gen.py).
PIPELINE_DIR = Path(
    os.environ.get("VIDGEN_PIPELINE_DIR", BASE_DIR / "pipeline")
)

for d in (OUTPUTS_DIR, UPLOADS_DIR):
    d.mkdir(parents=True, exist_ok=True)

if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))

# Fail fast with an actionable message if the shared pipeline isn't where we expect,
# instead of an opaque ModuleNotFoundError on the first `import packs`.
_REQUIRED_PIPELINE = ("packs.py", "chips.py", "structure.py")
_missing = [f for f in _REQUIRED_PIPELINE if not (PIPELINE_DIR / f).exists()]
if _missing:
    raise RuntimeError(
        f"vidgen-studio: shared pipeline not found in {PIPELINE_DIR} "
        f"(missing: {', '.join(_missing)}). Set VIDGEN_PIPELINE_DIR to the directory "
        f"holding packs.py/chips.py/structure.py (default ./pipeline)."
    )

# Where vidgen project folders (script/storyboard/prompts/refs per piece) live —
# the Scene Runner reads + reveals files only under this root (path-traversal guard).
PROJECTS_ROOT = Path(
    os.environ.get("VIDGEN_PROJECTS_ROOT", Path.home() / "vidgen-projects")
)

# External dependencies — overridable via env so the app runs on another machine.
BRIDGE_URL = os.environ.get("VIDGEN_BRIDGE_URL", "http://127.0.0.1:8777")
CLAUDE_CLI = os.environ.get("VIDGEN_CLAUDE_CLI", os.path.expanduser("~/.local/bin/claude"))
GROK_CLI = os.environ.get("VIDGEN_GROK_CLI", os.path.expanduser("~/.local/bin/grok"))

# Logging — one stderr handler on the 'vidgen' logger, independent of uvicorn's.
_log_root = logging.getLogger("vidgen")
if not _log_root.handlers:
    _h = logging.StreamHandler(sys.stderr)
    _h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    _log_root.addHandler(_h)
    _log_root.setLevel(os.environ.get("VIDGEN_LOG_LEVEL", "INFO").upper())
    _log_root.propagate = False


def get_logger(name: str) -> logging.Logger:
    """A namespaced child of the 'vidgen' logger (e.g. vidgen.gen_runner)."""
    return _log_root.getChild(name)

# Curated model menu (Higgsfield CLI positional names — see pipeline/models.md).
IMAGE_MODELS = {"nano_banana_2"}
MODELS = [
    # tier = relative cost ($ cheap → $$$ premium); per-second rough order from
    # models.md (Seedance ~$0.022/s, Kling ~$0.10/s, Veo ~$0.15/s fast).
    {"id": "seedance_2_0", "label": "Seedance 2.0 — UNLIMITED · enhanced (default)", "kind": "video", "tier": "free"},
    {"id": "kling3_0_turbo", "label": "Kling 3.0 Turbo — storyboard, performance", "kind": "video", "tier": "$$"},
    {"id": "veo3_1_lite", "label": "Veo 3.1 Lite — top quality + audio", "kind": "video", "tier": "$$$"},
    {"id": "minimax_hailuo", "label": "MiniMax Hailuo — motion", "kind": "video", "tier": "$$"},
    {"id": "nano_banana_2", "label": "Nano Banana 2 — image / i2v seed", "kind": "image", "tier": "$"},
]

DEFAULT_PARAMS = {
    "aspect_ratio": "9:16",
    "duration": "5",
    "resolution": "720p",
    "mode": "fast",
}
