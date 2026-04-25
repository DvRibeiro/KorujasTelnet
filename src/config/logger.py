import logging
import logging.config
import json
from pathlib import Path

def setup_logging():
    base_dir = Path(__file__).parent
    config_path = base_dir / "logging_config.json"

    with open(config_path, "r") as f:
        config = json.load(f)

    log_file = Path(config["handlers"]["file"]["filename"])
    log_file.parent.mkdir(parents=True, exist_ok=True)

    logging.config.dictConfig(config)

def get_logger(name: str):
    return logging.getLogger(name)