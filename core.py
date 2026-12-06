from typing import Any, Callable, Dict, List, Union
from functools import reduce
import operator

def deep_extract(data: Dict[str, Any], path: str, default: Any = None) -> Any:
    """navigates complex nested dicts using dot notation"""
    try:
        return reduce(operator.getitem, path.split('.'), data)
    except (KeyError, TypeError, AttributeError):
        return default

def normalize_keys(data: Union[Dict, List]) -> Union[Dict, List]:
    """recursively forces all dictionary keys to lowercase"""
    if isinstance(data, dict):
        return {k.lower(): normalize_keys(v) for k, v in data.items()}
    if isinstance(data, list):
        return [normalize_keys(i) for i in data]
    return data

def batch_process(data: List[Any], transform: Callable, chunk_size: int = 10) -> List[Any]:
    """functional grouping of operations on large lists"""
    results = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i + chunk_size]
        results.extend(map(transform, chunk))
    return results

def coalesce(*args: Any) -> Any:
    """the first non-null value among inputs"""
    return next((arg for arg in args if arg is not None), None)

class DataPipeline:
    """fluent interface for chaining data mutations"""
    def __init__(self, data: Any):
        self.data = data

    def pipe(self, func: Callable) -> 'DataPipeline':
        self.data = func(self.data)
        return self

    def collect(self) -> Any:
        return self.data