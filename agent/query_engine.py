import yaml
import duckdb
from pathlib import Path
from agent.guardrails import validate_sql

METRICS = Path(__file__).resolve().parents[1] / "semantic_layer" / "metrics.yaml"
DB = Path(__file__).resolve().parents[1] / "data" / "warehouse.duckdb"

KEYWORD_MAP = {
    "revenue": "total_revenue",
    "subscriber": "active_subscribers",
    "churn": "churn_rate",
    "signup": "new_signups",
    "active user": "dau",
    "refund": "refund_amount",
    "failed payment": "failed_payment_count",
    "order value": "avg_order_value",
}

def load_metrics():
    return yaml.safe_load(METRICS.read_text(encoding="utf-8"))["metrics"]

def resolve_metric(question: str):
    q = question.lower()
    for kw, name in KEYWORD_MAP.items():
        if kw in q:
            for m in load_metrics():
                if m["name"] == name:
                    return m
    return None

def run_query(question: str, user_role: str = "analyst"):
    metric = resolve_metric(question)
    if not metric:
        return {"error": "No matching metric in semantic layer", "confidence": 0.0}
    check = validate_sql(metric["sql"], user_role)
    if not check.allowed:
        return {"error": check.reason, "confidence": 0.0}
    con = duckdb.connect(str(DB), read_only=True)
    try:
        value = con.execute(metric["sql"]).fetchone()[0]
    finally:
        con.close()
    return {
        "metric": metric["name"],
        "description": metric["description"],
        "value": value,
        "sql": metric["sql"],
        "confidence": check.confidence,
    }
