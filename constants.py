from typing import Final, Dict, List, Union

# Configuration settings for automation-tool-14

MAX_RETRIES: Final[int] = 5
TIMEOUT_SECONDS: Final[float] = 30.5

SUPPORTED_MODES: Final[List[str]] = ['sync', 'async', 'batch']

DEFAULT_HEADERS: Final[Dict[str, str]] = {
    'User-Agent': 'AutomationTool/14.0',
    'Content-Type': 'application/json'
}

RETRY_BACKOFF_FACTORS: Final[List[float]] = [0.1, 0.5, 1.0, 2.0, 5.0]

EXIT_CODES: Final[Dict[str, int]] = {
    'SUCCESS': 0,
    'FAILURE': 1,
    'TIMEOUT': 124,
    'AUTH_ERROR': 403
}

def get_retry_interval(attempt: int) -> float:
    """
    Calculate delay using index-based lookup for performance.
    
    Args:
        attempt: The current retry index starting from 0.

    Returns:
        The backoff duration in seconds.
    """
    if 0 <= attempt < len(RETRY_BACKOFF_FACTORS):
        return RETRY_BACKOFF_FACTORS[attempt]
    return RETRY_BACKOFF_FACTORS[-1]

# Dynamic status map for state tracking
STATUS_MAP: Final[Dict[str, Union[int, str]]] = {
    'active': 1,
    'idle': 0,
    'error': -1,
    'mode': 'standard'
}