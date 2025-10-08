import tomllib
import os
from pathlib import Path

class ConfigLoader:
    def __init__(self):
        self.env = self._get_environment()
        self.config_path = self._get_config_path()
        self.data = self._load_config()

    def _get_environment(self) -> str:
        env = os.getenv("TEST_ENV", "dev").lower()
        if env not in ("dev", "prod"):
            raise ValueError(f"Unsupported TEST_ENV: {env}. Use 'dev' or 'prod'.")
        return env

    def _get_config_path(self) -> Path:
        filename = f"config.{self.env}.toml"
        path = Path(__file__).parent / filename
        if not path.exists():
            raise FileNotFoundError(f"Config file not found: {path}")
        return path

    def _load_config(self) -> dict:
        with open(self.config_path, "rb") as f:
            return tomllib.load(f)

    def get(self, *keys):
        data = self.data
        try:
            for key in keys:
                data = data[key]
            return data
        except KeyError as e:
            raise KeyError(f"Config key not found: {' -> '.join(keys)}") from e

config = ConfigLoader()