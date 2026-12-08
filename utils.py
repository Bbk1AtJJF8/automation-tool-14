import functools
import json
from typing import Any, Callable

def pipe(data: Any, *funcs: Callable[[Any], Any]) -> Any:
    return functools.reduce(lambda x, f: f(x), funcs, data)

def cast_data(schema: dict) -> Callable[[dict], dict]:
    def transform(data: dict) -> dict:
        return {k: schema.get(k, lambda x: x)(v) for k, v in data.items()}
    return transform

def robust_json_load(raw: str) -> dict:
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {}

def deep_freeze(obj: Any) -> Any:
    if isinstance(obj, list):
        return tuple(deep_freeze(i) for i in obj)
    elif isinstance(obj, dict):
        return frozenset((k, deep_freeze(v)) for k, v in obj.items())
    return obj

def memoize_data(func: Callable) -> Callable:
    cache = {}
    @functools.wraps(func)
    def wrapper(data: Any) -> Any:
        key = deep_freeze(data)
        if key not in cache:
            cache[key] = func(data)
        return cache[key]
    return wrapper