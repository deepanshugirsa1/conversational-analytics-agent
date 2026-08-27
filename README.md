# Conversational Analytics Agent over a Governed Semantic Layer

Natural-language analytics agent that maps business questions to a governed **semantic layer** with validation guardrails, permission checks, and audit trails.

> **Status: ~60% complete.** Core semantic layer, query engine, guardrails, and Streamlit UI run locally on DuckDB. Production Redshift/S3 wiring, LLM provider integration, and feedback-loop retraining are planned.

## Architecture

```
Business question (NL)
        │
        ▼
  Streamlit UI ──► Agent (function calling)
        │              │
        │              ▼
        │         Semantic Layer (30+ metrics YAML)
        │              │
        ▼              ▼
   Guardrails ◄── SQL Generator ──► DuckDB / Redshift
   (validation, confidence, RBAC)
```

## Quickstart

```bash
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
python data/generate_sample_data.py
python run_demo.py
streamlit run app/streamlit_app.py
```

## What's done vs. planned

| Component | Status |
|-----------|--------|
| Sample warehouse + semantic metrics YAML | Done |
| NL → metric mapping (rule-based demo) | Done |
| SQL generation + guardrail validation | Done |
| Confidence scoring + audit log | Done |
| Streamlit self-service UI | Done |
| Redshift + S3 production wiring | Planned |
| OpenAI / Bedrock function calling | Planned |
| Feedback loop + low-confidence review queue | Planned |

See [docs/ROADMAP.md](docs/ROADMAP.md) for the path to 100%.
