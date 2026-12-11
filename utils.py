import functools
import time
import itertools
from typing import Callable, Any, Iterable

def retry_execution(retries: int = 3, delay: float = 1.0):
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

def batch_process(iterable: Iterable, size: int):
    it = iter(iterable)
    return iter(lambda: list(itertools.islice(it, size)), [])

def deep_getattr(obj: Any, path: str, default: Any = None):
    try:
        return functools.reduce(getattr, path.split('.'), obj)
    except (AttributeError, TypeError):
        return default

def memoize_with_expiry(ttl: int):
    cache = {}
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args):
            now = time.time()
            if args in cache and (now - cache[args][1]) < ttl:
                return cache[args][0]
            result = func(*args)
            cache[args] = (result, now)
            return result
        return wrapper
    return decorator