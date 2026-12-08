from typing import Any, Callable, Dict, List, Union
from functools import reduce
import operator

def deep_get(data: Dict[str, Any], path: str, default: Any = None) -> Any:
    """Access nested dictionary values via dot notation strings."""
    try:
        return reduce(operator.getitem, path.split('.'), data)
    except (KeyError, TypeError, AttributeError):
        return default

def batch_process(data: List[Any], func: Callable, size: int = 10) -> List[Any]:
    """Chunked processing for large datasets with lazy evaluation."""
    return [func(data[i:i + size]) for i in range(0, len(data), size)]

def sanitize_keys(data: Dict[str, Any], transformer: Callable = str.lower) -> Dict[str, Any]:
    """Recursive dictionary key normalization utility."""
    result = {}
    for k, v in data.items():
        new_key = transformer(k)
        if isinstance(v, dict):
            result[new_key] = sanitize_keys(v, transformer)
        elif isinstance(v, list):
            result[new_key] = [
                sanitize_keys(i, transformer) if isinstance(i, dict) else i 
                for i in v
            ]
        else:
            result[new_key] = v
    return result

def type_coerce(value: Any, target_type: type) -> Any:
    """Resilient type casting for heterogeneous inputs."""
    try:
        return target_type(value)
    except (ValueError, TypeError):
        return None