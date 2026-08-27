import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from agent.query_engine import run_query

if __name__ == "__main__":
    for q in ["What is total revenue?", "How many active subscribers?", "What is churn rate?"]:
        print(q, "->", run_query(q))
