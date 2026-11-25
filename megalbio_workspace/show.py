import duckdb

# columns
columns = duckdb.sql("DESCRIBE SELECT * FROM 'silver_website_session.parquet'").fetchall()
print("Columns:", [c[0] for c in columns])
print()

# First 10 rows
rows = duckdb.sql("SELECT * FROM 'silver_website_session.parquet' LIMIT 10").fetchall()
for row in rows:
    print(row)