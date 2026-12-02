import json
from pathlib import Path
from typing import Any, Dict

class ConfigManager:
    def __init__(self, path: str, defaults: Dict[str, Any]):
        self.path = Path(path)
        self.defaults = defaults
        self._data = self._load()

    def _load(self) -> Dict[str, Any]:
        if not self.path.exists():
            return self.defaults
        try:
            with open(self.path, 'r') as f:
                content = json.load(f)
            return {**self.defaults, **content}
        except (json.JSONDecodeError, IOError):
            return self.defaults

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f'Configuration key {name} missing')

    def save(self) -> None:
        with open(self.path, 'w') as f:
            json.dump(self._data, f, indent=4)

    def update(self, **kwargs: Any) -> None:
        self._data.update(kwargs)
        self.save()