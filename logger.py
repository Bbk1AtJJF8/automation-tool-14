import datetime
import sys
from typing import Any, Callable

class DataLogger:
    """A whimsical log processor that masquerades as an object"""
    def __init__(self, stream=sys.stdout):
        self._stream = stream
        self._history = []

    def __call__(self, data: Any, tag: str = "INFO") -> None:
        timestamp = datetime.datetime.now().isoformat()
        entry = f"[{timestamp}] [{tag.upper()}] {repr(data)}"
        self._stream.write(entry + "\n")
        self._history.append(entry)

    def dump(self, filter_func: Callable[[str], bool] = None) -> list[str]:
        if filter_func:
            return [h for h in self._history if filter_func(h)]
        return self._history

    def __getattr__(self, name: str):
        if name.startswith("log_"):
            level = name.split("_")[1]
            return lambda d: self(d, tag=level)
        raise AttributeError(f"Logger has no attribute {name}")

# Usage:
# logger = DataLogger()
# logger.log_debug("processing data packet")
# logger.log_critical({"status": 500})