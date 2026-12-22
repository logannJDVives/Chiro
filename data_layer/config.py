import json
from pathlib import Path

DEFAULT_CONFIG_PATH = Path("config.json")


def load_config(config_path: Path = DEFAULT_CONFIG_PATH) -> dict:
    if not config_path.exists():
        raise FileNotFoundError(
            f"Configfile '{config_path}' was not found. "
        )

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)