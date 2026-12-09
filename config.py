import os
from typing import Any, Dict

def load_config(overrides: Dict[str, Any] = None) -> Dict[str, Any]:
    defaults = {
        "port": 8080,
        "host": "localhost",
        "debug": False,
        "retry_limit": 3
    }
    
    env_mapping = {
        "APP_PORT": "port",
        "APP_HOST": "host",
        "APP_DEBUG": "debug",
        "APP_RETRIES": "retry_limit"
    }

    final_cfg = defaults.copy()

    for env_key, config_key in env_mapping.items():
        env_val = os.environ.get(env_key)
        if env_val is not None:
            # dynamic casting based on default type
            expected_type = type(defaults[config_key])
            if expected_type is bool:
                final_cfg[config_key] = env_val.lower() in ('true', '1', 'yes')
            else:
                final_cfg[config_key] = expected_type(env_val)

    if overrides:
        final_cfg.update(overrides)

    class ConfigNamespace:
        def __init__(self, data):
            self.__dict__.update(data)
        def __repr__(self):
            return str(self.__dict__)

    return ConfigNamespace(final_cfg)