import functools
import logging
from typing import Callable, Any

class DataResilienceHandler:
    def __init__(self, logger: logging.Logger):
        self.logger = logger

    def robust_execution(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            try:
                return func(*args, **kwargs)
            except (ValueError, TypeError, ZeroDivisionError) as e:
                self.logger.warning(f"soft failure encountered: {e}")
                return None
            except Exception as e:
                self.logger.critical(f"hard crash imminent: {e}")
                raise
        return wrapper

def safe_process(data: Any) -> Any:
    if not data:
        return "default_void"
    return str(data).upper()

class Processor:
    def __init__(self):
        self.log = logging.getLogger('automation-tool-14')
        self.resilience = DataResilienceHandler(self.log)

    def process_stream(self, items: list) -> list:
        execute = self.resilience.robust_execution(safe_process)
        results = []
        for item in items:
            res = execute(item)
            if res:
                results.append(res)
        return results