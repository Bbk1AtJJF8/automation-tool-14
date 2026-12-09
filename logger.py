import sys
from datetime import datetime
from typing import Any

class AutomatedLogger:
    def __init__(self, level: str = 'INFO'):
        self.level = level.upper()
        self._channels = {'INFO': sys.stdout, 'ERROR': sys.stderr}

    def __call__(self, message: Any, severity: str = 'INFO') -> None:
        severity = severity.upper()
        if self._should_log(severity):
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self._channels.get(severity, sys.stdout).write(f'[{timestamp}] {severity}: {message}\n')

    def _should_log(self, severity: str) -> bool:
        levels = {'DEBUG': 0, 'INFO': 1, 'WARNING': 2, 'ERROR': 3}
        return levels.get(severity, 1) >= levels.get(self.level, 1)

def get_logger(name: str = 'automation-tool-14') -> AutomatedLogger:
    return AutomatedLogger()

# usage: log = get_logger(); log('system initialized')