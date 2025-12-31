from google.cloud import pubsub_v1
import json
import random
from datetime import datetime
import time

# ---------------- CONFIG ----------------
project_id = "gcp-python-data-project"
topic_id = "orders-topic"
TOTAL_MESSAGES = 20   # 👈 ONLY 50 messages

# ---------------- CLIENT ----------------
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_id)

products = ["Phone", "Laptop", "Keyboard", "Headphones"]

print("🚀 Producer started... Sending 20 messages")

for i in range(1, TOTAL_MESSAGES + 1):
    order = {
        "order_id": str(random.randint(1000, 9999)),
        "product": random.choice(products),
        "price": random.randint(500, 50000),
        "quantity": random.randint(1, 5),
        "order_time": datetime.utcnow().isoformat()
    }

    publisher.publish(topic_path, json.dumps(order).encode("utf-8"))
    print(f"✅ Published {i}/20 :", order)

    time.sleep(2)  # 2 seconds gap (adjust if needed)

print("🛑 Producer completed: 20 messages published successfully")
