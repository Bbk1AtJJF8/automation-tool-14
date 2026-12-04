from typing import Any, Callable, Dict, List, Optional, Union
import time
import functools

def retry_logic(attempts: int = 3, delay: float = 1.0) -> Callable:
    """Decorator for retrying functions with exponential backoff."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex: Optional[Exception] = None
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex or Exception("Retry failed")
        return wrapper
    return decorator

def batch_process(data: List[Any], chunk_size: int = 10) -> List[List[Any]]:
    """Chunking logic for large data iterables."""
    return [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

def safe_get(target: Dict[Any, Any], keys: List[Any], default: Any = None) -> Any:
    """Nested dictionary key retrieval with fallback."""
    cursor: Any = target
    try:
        for key in keys:
            cursor = cursor[key]
        return cursor
    except (KeyError, TypeError):
        return default

def toggle_flag(state: Optional[bool] = None) -> bool:
    """Creative state inversion for toggle flags."""
    return not state if state is not None else True