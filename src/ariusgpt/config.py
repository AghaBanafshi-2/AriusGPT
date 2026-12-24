"""Configuration loading with conservative defaults."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


DEFAULTS: dict[str, Any] = {
    "project_name": "AriusGPT",
    "model": {
        "provider": "huggingface",
        "model_id": "Qwen/Qwen2.5-VL-3B-Instruct",
        "enabled": False,
        "max_new_tokens": 256,
    },
    "game": {
        "name": "Pizza Tycoon",
        "platform": "Aryosense",
        "allow_action_execution": False,
    },
    "chat": {
        "enabled": False,
        "provider": "official_api",
        "base_url": "",
        "messages_path": "/messages",
    },
}


def load_config(path: str | Path = "config.json") -> dict[str, Any]:
    """Load JSON config, falling back to safe defaults when absent."""
    config = json.loads(json.dumps(DEFAULTS))
    config_path = Path(path)
    if not config_path.exists():
        return config

    supplied = json.loads(config_path.read_text(encoding="utf-8"))
    if not isinstance(supplied, dict):
        raise ValueError("Configuration root must be a JSON object.")

    for section in ("model", "game", "chat"):
        values = supplied.get(section, {})
        if not isinstance(values, dict):
            raise ValueError(f"'{section}' must be a JSON object.")
        config[section].update(values)

    if "project_name" in supplied:
        config["project_name"] = str(supplied["project_name"])
    return config
