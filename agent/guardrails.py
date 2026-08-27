import re
from dataclasses import dataclass

BLOCKED = re.compile(r"\b(DROP|DELETE|TRUNCATE|ALTER|INSERT|UPDATE)\b", re.I)

@dataclass
class GuardrailResult:
    allowed: bool
    confidence: float
    reason: str

def validate_sql(sql: str, user_role: str = "analyst") -> GuardrailResult:
    if BLOCKED.search(sql):
        return GuardrailResult(False, 0.0, "Write operations blocked")
    if user_role == "viewer" and "dim_users" in sql.lower():
        return GuardrailResult(False, 0.0, "PII table blocked for viewer role")
    confidence = 0.92 if "select" in sql.lower() else 0.5
    return GuardrailResult(True, confidence, "Read-only query passed")
