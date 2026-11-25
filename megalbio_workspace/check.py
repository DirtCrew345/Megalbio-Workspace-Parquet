import duckdb

bronze = duckdb.sql("SELECT count(*) FROM 'bronze_website_session.parquet'").fetchall()
silver = duckdb.sql("SELECT count(*) FROM 'silver_website_session.parquet'").fetchall()

print("bronze rows:", bronze[0][0])
print("silver rows:", silver[0][0])