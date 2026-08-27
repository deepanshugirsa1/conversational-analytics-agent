import duckdb
from pathlib import Path

DB = Path(__file__).resolve().parents[1] / "data" / "warehouse.duckdb"

def main():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(DB))
    con.execute("""
        CREATE OR REPLACE TABLE dim_users AS
        SELECT * FROM (VALUES
            ('u1','2024-01-05'),('u2','2024-02-10'),('u3','2024-03-15')
        ) t(user_id, signup_date);
        CREATE OR REPLACE TABLE dim_subscriptions AS
        SELECT * FROM (VALUES
            ('u1','active'),('u2','active'),('u3','cancelled')
        ) t(user_id, status);
        CREATE OR REPLACE TABLE fct_payments AS
        SELECT * FROM (VALUES
            ('p1','u1',49.99,'completed'),('p2','u2',29.99,'completed'),
            ('p3','u3',19.99,'failed'),('p4','u1',49.99,'refunded')
        ) t(payment_id, user_id, amount, status);
        CREATE OR REPLACE TABLE fct_events AS
        SELECT * FROM (VALUES
            ('u1', CURRENT_DATE), ('u2', CURRENT_DATE), ('u1', CURRENT_DATE - 1)
        ) t(user_id, event_date);
    """)
    con.close()
    print(f"Sample data written to {DB}")

if __name__ == '__main__':
    main()
