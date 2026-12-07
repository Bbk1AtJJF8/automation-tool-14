import time
import functools
import random
from typing import Callable, Any

def retry_operation(retries: int = 3, delay: float = 1.0, backoff: float = 2.0) -> Callable:
    """Decorator implementing exponential backoff with jitter for resilient network requests."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == retries - 1:
                        raise e
                    
                    jitter = current_delay * 0.1 * random.random()
                    time.sleep(current_delay + jitter)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

@retry_operation(retries=5, delay=0.5)
def secure_network_fetch(url: str) -> dict:
    """Example function showcasing the retry mechanism."""
    # Imagine actual network IO here
    if random.random() < 0.7:
        raise ConnectionError("Transient network instability")
    return {"status": 200, "payload": "success"}