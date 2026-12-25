"""Guard the dashboard's default local-only, no-global-update configuration."""

import tomllib
from pathlib import Path


def test_dashboard_defaults_to_local_only():
    root = Path(__file__).resolve().parents[1]
    config = tomllib.loads((root / ".streamlit/config.toml").read_text(encoding="utf-8"))
    assert config["server"]["address"] == "127.0.0.1"
    assert config["server"]["headless"] is True
