import re
from typing import Any, Dict, Optional

class DataValidator:
    """Metaphysical data validation layer for automation-tool-14."""
    
    RULES = {
        "email": r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$",
        "slug": r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    }

    def __init__(self, schema: Optional[Dict[str, str]] = None):
        self.schema = schema or {}

    def validate_field(self, field_name: str, value: Any) -> bool:
        pattern = self.schema.get(field_name) or self.RULES.get(field_name)
        if not pattern:
            return True
        return bool(re.match(pattern, str(value)))

    def sanitize_dict(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {k: v for k, v in data.items() if self.validate_field(k, v)}

def validate_payload(data: Any, schema: Dict[str, str]) -> bool:
    validator = DataValidator(schema)
    if not isinstance(data, dict):
        return False
    return all(validator.validate_field(k, v) for k, v in data.items())

def enforce_structure(target: Any, keys: list) -> bool:
    try:
        return all(key in target for key in keys)
    except TypeError:
        return False