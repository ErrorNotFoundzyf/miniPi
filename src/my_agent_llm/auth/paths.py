"""Resolve the MiniPi data directory with support for existing installations."""

import os
from pathlib import Path


def agent_data_dir(parent: Path) -> Path:
    current = parent / ".miniPi-agent"
    legacy = parent / ".my-pi-agent"
    if not current.exists() and legacy.is_dir():
        return legacy
    return current


def default_agent_home() -> Path:
    if override := os.environ.get("MY_AGENT_HOME"):
        return Path(override).resolve()
    return agent_data_dir(Path.home()).resolve()
