import psycopg2
import pandas as pd

conn = psycopg2.connect(
    dbname="crypto",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

# 🔥 Step 1: Get last processed date
cursor.execute("SELECT MAX(date) FROM daily_price_summary;")
last_date = cursor.fetchone()[0]

if last_date:
    query = f"""
    SELECT * FROM crypto_prices
    WHERE DATE(timestamp) > '{last_date}'
    """
else:
    query = "SELECT * FROM crypto_prices"

df = pd.read_sql(query, conn)

if df.empty:
    print("No new data to process ✅")
    exit()

print("Processing rows:", len(df))

# 🔥 Step 2: Transform
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date

result = df.groupby(["symbol", "date"]).agg({
    "price": "mean",
    "quantity": "sum"
}).reset_index()

result = result.rename(columns={
    "price": "avg_price",
    "quantity": "trades"
})

# 🔥 Step 3: Insert (UPSERT style)
for _, row in result.iterrows():
    cursor.execute("""
        INSERT INTO daily_price_summary (symbol, date, avg_price, trades)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (symbol, date)
        DO UPDATE SET
            avg_price = EXCLUDED.avg_price,
            trades = EXCLUDED.trades;
    """, (row["symbol"], row["date"], row["avg_price"], row["trades"]))

conn.commit()

print("Incremental batch job completed 🚀")