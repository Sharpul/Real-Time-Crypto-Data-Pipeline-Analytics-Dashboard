from kafka import KafkaConsumer
import json
import psycopg2

# DB connection
conn = psycopg2.connect(
    dbname="crypto",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

consumer = KafkaConsumer(
    'crypto_prices',
    bootstrap_servers='localhost:9092',
    api_version=(3,7,0),
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Consumer + DB started...")

for message in consumer:
    data = message.value

    print("Saving:", data)

    cursor.execute(
        "INSERT INTO crypto_prices (symbol, price, quantity, timestamp) VALUES (%s, %s, %s, %s)",
        (data["symbol"], data["price"], data["quantity"], data["timestamp"])
    )

    conn.commit()