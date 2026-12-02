import os
import json
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                file_data = json.load(f)
                self._data.update({k: v for k, v in file_data.items() if k in self._data})

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f'Config key {name} missing')

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def dump(self) -> Dict[str, Any]:
        return dict(self._data)

def load_configuration(path: str, defaults: Dict[str, Any]) -> ConfigLoader:
    loader = ConfigLoader(defaults)
    loader.load(path)
    return loader

# Usage example logic baked in
if __name__ == '__main__':
    cfg = load_configuration('settings.json', {'port': 8080, 'debug': False})
    print(f'Active config: {cfg.port}')