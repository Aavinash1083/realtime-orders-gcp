from google.cloud import pubsub_v1, bigquery
import json
from datetime import datetime
import time
import sys

project_id = "gcp-python-data-project"
subscription_id = "orders-sub"
dataset_id = "realtime_sales"
table_id = "orders"

subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(project_id, subscription_id)

bq_client = bigquery.Client(project=project_id)
table_ref = f"{project_id}.{dataset_id}.{table_id}"

def callback(message):
    try:
        data = json.loads(message.data.decode("utf-8"))

        row = [{
            "order_id": data["order_id"],
            "product": data["product"],
            "price": int(data["price"]),
            "quantity": int(data["quantity"]),
            "order_time": datetime.fromisoformat(data["order_time"])
        }]

        errors = bq_client.insert_rows_json(table_ref, row)

        if errors:
            print("❌ BigQuery Insert Error:", errors, flush=True)
        else:
            print("✅ Inserted:", row, flush=True)
            message.ack()

    except Exception as e:
        print("❌ Consumer Error:", str(e), flush=True)

print("🚀 Consumer listening for messages...", flush=True)

streaming_pull_future = subscriber.subscribe(
    subscription_path, callback=callback
)

try:
    while True:
        time.sleep(5)   # 👈 THIS IS THE KEY FIX
except KeyboardInterrupt:
    streaming_pull_future.cancel()
    print("🛑 Consumer stopped gracefully", flush=True)





