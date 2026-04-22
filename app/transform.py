import psycopg2

conn = psycopg2.connect(
    dbname="crypto",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

query = """
CREATE TABLE IF NOT EXISTS daily_price_summary AS
SELECT 
    symbol,
    DATE(timestamp) as date,
    AVG(price) as avg_price,
    COUNT(*) as trades
FROM crypto_prices
GROUP BY symbol, DATE(timestamp);
"""

cursor.execute(query)
conn.commit()

print("Transformation complete")