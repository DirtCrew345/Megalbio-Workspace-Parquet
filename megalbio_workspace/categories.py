import duckdb

categorical_columns = ["device_type", "browser", "os", "session_purchase_made", "store_id"]

for col in categorical_columns:
    print(f"\n{col}:")
    rows = duckdb.sql(f"""
        SELECT {col}, count(*) AS sessions
        FROM 'silver_website_session.parquet'
        GROUP BY {col}
        ORDER BY sessions DESC
    """).fetchall()
    for value, count in rows:
        print(f"  {value}: {count}")