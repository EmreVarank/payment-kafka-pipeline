import json
import psycopg2
from kafka import KafkaConsumer

conn = psycopg2.connect(
    host="localhost",
    database="datawarehouse",
    user="postgres",
    password="postgres",
    port=5432
)
cursor = conn.cursor()

consumer = KafkaConsumer(
    "payments",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

insert_query = """
INSERT INTO fact_payments (
    payment_id, order_id, user_id, amount,
    currency, payment_method, status, event_time
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (payment_id) DO NOTHING;
"""

print("Payment Consumer started")

for message in consumer:
    p = message.value
    cursor.execute(insert_query, (
        p["payment_id"],
        p["order_id"],
        p["user_id"],
        p["amount"],
        p["currency"],
        p["payment_method"],
        p["status"],
        p["event_time"]
    ))
    conn.commit()
    print("Saved:", p["payment_id"])
