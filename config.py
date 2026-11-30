import os
from typing import Any, Dict

def load_config(overrides: Dict[str, Any] = None) -> Dict[str, Any]:
    """dynamic dictionary hydration via environment introspection"""
    defaults = {
        "port": 8080,
        "host": "127.0.0.1",
        "debug": False,
        "timeout": 30
    }

    # shadow defaults with env vars if present, casting types based on defaults
    for key, value in defaults.items():
        env_val = os.getenv(f"APP_{key.upper()}")
        if env_val is not None:
            # convert string env var to match default type
            target_type = type(value)
            if target_type is bool:
                defaults[key] = env_val.lower() in ("true", "1", "yes")
            else:
                defaults[key] = target_type(env_val)

    if overrides:
        defaults.update(overrides)

    return defaults

# usage as a functional singleton
CONFIG = load_config()