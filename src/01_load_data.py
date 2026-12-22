import duckdb
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA = PROJECT_ROOT / "data" / "raw"

DB_PATH = PROJECT_ROOT / "data" / "processed" / "zippto.duckdb"

print("Project root:", PROJECT_ROOT)
print("Raw data path:", RAW_DATA)
print("Database path:", DB_PATH)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

con = duckdb.connect(str(DB_PATH))

print("Database connected successfully")
con.execute("""
    CREATE OR REPLACE TABLE raw_orders AS
    SELECT *
    FROM read_csv_auto(?, all_varchar = true)
""", [str(RAW_DATA / "orders.csv")])

print("Orders table loaded successfully")
source_files = {
    "raw_customers": "customers.csv",
    "raw_stores": "stores.csv",
    "raw_riders": "riders.csv",
    "raw_experiment": "experiment_assignment.csv",
    "raw_rider_costs": "cost_rider_by_hour.csv"
}

for table_name, filename in source_files.items():

    con.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT *
        FROM read_csv_auto(?, all_varchar = true)
    """, [str(RAW_DATA / filename)])

    print(f"{table_name} loaded successfully")
    print("\nAvailable database tables:")

print(con.execute("SHOW TABLES").df())
print("\nData ingestion summary:")

tables = ["raw_orders"] + list(source_files.keys())

for table in tables:

    count = con.execute(f"""
        SELECT COUNT(*)
        FROM {table}
    """).fetchone()[0]

    print(f"{table}: {count:,} rows")
    order_count = con.execute("""
    SELECT COUNT(*)
    FROM raw_orders
""").fetchone()[0]

assert order_count == 340249, "Raw order count mismatch"

print("\nRaw order count validation passed")

con.close()

print("Database connection closed")

# con.close()