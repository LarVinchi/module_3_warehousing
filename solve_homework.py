import duckdb

# Connect to an in-memory database
con = duckdb.connect()

print("--- Q1: Count of records for 2024 (Jan-Jun) ---")
# In BigQuery this would be the table. In DuckDB, we just query the files directly using a glob pattern (*).
q1 = con.sql("SELECT COUNT(*) FROM 'data/yellow_tripdata_2024-*.parquet'").fetchall()
print(f"Total Rows: {q1[0][0]:,}")

print("\n--- Q4: Count of zero fare trips ---")
q4 = con.sql("""
    SELECT COUNT(*) 
    FROM 'data/yellow_tripdata_2024-*.parquet' 
    WHERE fare_amount = 0
""").fetchall()
print(f"Zero Fare Trips: {q4[0][0]:,}")

print("\n--- Q6: Distinct VendorIDs (Partitioning Logic) ---")
# We can't see 'Bytes Processed' in DuckDB, but we can verify the result count is correct.
q6 = con.sql("""
    SELECT DISTINCT VendorID 
    FROM 'data/yellow_tripdata_2024-*.parquet'
    WHERE tpep_dropoff_datetime BETWEEN '2024-03-01' AND '2024-03-15'
""").fetchall()
print(f"Distinct VendorIDs found: {[r[0] for r in q6]}")