from kafka import KafkaProducer
import websocket
import json
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

def on_message(ws, message):
    data = json.loads(message)

    trade = {
        "symbol": data["s"],
        "price": float(data["p"]),
        "quantity": float(data["q"]),
        "timestamp": datetime.fromtimestamp(data["T"] / 1000).isoformat()
    }

    print("Sending:", trade)   # 👈 ADD THIS

    producer.send('crypto_prices', trade)
    producer.flush()           # 👈 VERY IMPORTANT

socket = "wss://stream.binance.com:9443/ws/btcusdt@trade"
ws = websocket.WebSocketApp(socket, on_message=on_message)
ws.run_forever()