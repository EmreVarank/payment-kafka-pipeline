import json
import time
import uuid
import random
from datetime import datetime
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def generate_payment():
    return {
        "payment_id": f"pay_{uuid.uuid4().hex[:8]}",
        "order_id": f"ord_{random.randint(1000,9999)}",
        "user_id": f"usr_{random.randint(100,999)}",
        "amount": round(random.uniform(50, 500), 2),
        "currency": "TRY",
        "payment_method": random.choice(["credit_card", "wallet", "bank_transfer"]),
        "status": random.choice(["SUCCESS", "FAILED"]),
        "event_time": datetime.utcnow().isoformat()
    }

print("Payment Producer started")

while True:
    payment = generate_payment()
    producer.send("payments", payment)
    print("Sent:", payment)
    time.sleep(2)
