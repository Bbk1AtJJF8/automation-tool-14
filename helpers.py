import os
import functools
import time
import logging
from typing import Callable, Any

def retry_on_failure(retries: int = 3, delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex
        return wrapper
    return decorator

def ensure_dir(path: str) -> bool:
    if not os.path.exists(path):
        try:
            os.makedirs(path, exist_ok=True)
            return True
        except OSError:
            return False
    return True

def silent_map(func: Callable, iterable: list) -> list:
    results = []
    for item in iterable:
        try:
            results.append(func(item))
        except Exception:
            results.append(None)
    return results

def memoize_persistent(func: Callable) -> Callable:
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper