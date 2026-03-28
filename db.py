import duckdb

def load_data():

    conn = duckdb.connect("instacart.db")

    conn.execute("""
    CREATE OR REPLACE TABLE orders AS
    SELECT * FROM read_csv_auto('data/orders.csv');
    """)

    conn.execute("""
    CREATE OR REPLACE TABLE order_products AS
    SELECT * FROM read_csv_auto('data/order_products__prior.csv');
    """)

    conn.execute("""
    CREATE OR REPLACE TABLE products AS
    SELECT * FROM read_csv_auto('data/products.csv');
    """)

    conn.execute("""
    CREATE OR REPLACE TABLE aisles AS
    SELECT * FROM read_csv_auto('data/aisles.csv');
    """)

    conn.execute("""
    CREATE OR REPLACE TABLE departments AS
    SELECT * FROM read_csv_auto('data/departments.csv');
    """)

    return conn