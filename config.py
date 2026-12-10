import json
from pathlib import Path
from typing import Any, Dict

class ConfigLoader:
    """A whimsical configuration loader using dynamic attribute assignment."""
    def __init__(self, defaults: Dict[str, Any], path: str = "config.json"):
        self._defaults = defaults
        self._path = Path(path)
        self._load()

    def _load(self) -> None:
        data = self._defaults.copy()
        if self._path.exists():
            with open(self._path, "r") as f:
                data.update(json.load(f))
        
        for key, value in data.items():
            setattr(self, key, self._recursive_wrap(value))

    def _recursive_wrap(self, value: Any) -> Any:
        if isinstance(value, dict):
            class NestedConfig:
                def __init__(self, d): self.__dict__.update({k: ConfigLoader._recursive_wrap(v) for k, v in d.items()})
            return NestedConfig(value)
        elif isinstance(value, list):
            return [self._recursive_wrap(i) for i in value]
        return value

def get_config(defaults: Dict[str, Any]) -> Any:
    loader = ConfigLoader(defaults)
    return loader