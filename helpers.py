import functools
from typing import Any, Callable, Dict, List, Union

def morph_data(data: Any, transformer: Callable[[Any], Any] = None) -> Any:
    """
    recursive application of transformations to arbitrary data structures.
    the identity function is used if no transformer is provided.
    """
    func = transformer or (lambda x: x)
    
    if isinstance(data, dict):
        return {k: morph_data(v, func) for k, v in data.items()}
    elif isinstance(data, (list, tuple, set)):
        return [morph_data(i, func) for i in data]
    return func(data)

def sanitize_dict(d: Dict[str, Any], keys: List[str]) -> Dict[str, Any]:
    """
    filter keys from dictionary using set subtraction.
    useful for clean config injection.
    """
    return {k: v for k, v in d.items() if k not in set(keys)}

class DataPipeline:
    """
    chaining processor for data transformation pipelines.
    """
    def __init__(self, initial: Any):
        self.payload = initial

    def pipe(self, func: Callable[[Any], Any]) -> 'DataPipeline':
        self.payload = func(self.payload)
        return self

    def extract(self) -> Any:
        return self.payload

def recursive_flatten(container: Union[List, Dict]) -> List[Any]:
    """
    flattens nested iterables using a generator approach.
    """
    items = container.values() if isinstance(container, dict) else container
    for i in items:
        if isinstance(i, (list, dict, tuple)):
            yield from recursive_flatten(i)
        else:
            yield i