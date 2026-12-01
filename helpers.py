import functools
from typing import Any, Callable, Dict, List, Union

def cast_recursive(data: Any, target_type: type) -> Any:
    """Recursively casts data structures to target types using a functional approach."""
    if isinstance(data, dict):
        return {k: cast_recursive(v, target_type) for k, v in data.items()}
    if isinstance(data, list):
        return [cast_recursive(i, target_type) for i in data]
    try:
        return target_type(data)
    except (ValueError, TypeError):
        return data

def pipeline(data: Any, *funcs: Callable[[Any], Any]) -> Any:
    """Applies a series of data transformations in sequence."""
    return functools.reduce(lambda acc, f: f(acc), funcs, data)

def pluck(data: List[Dict], key: str, default: Any = None) -> List[Any]:
    """Extracts values from list of dictionaries by key."""
    return [d.get(key, default) for d in data if isinstance(d, dict)]

def flatten(nested: List[Any]) -> List[Any]:
    """Flattens arbitrary nested lists via stack-based traversal."""
    result, stack = [], list(nested)
    while stack:
        item = stack.pop(0)
        if isinstance(item, list):
            stack[0:0] = item
        else:
            result.append(item)
    return result