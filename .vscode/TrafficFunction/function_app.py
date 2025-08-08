import azure.functions as func
import os
import logging
import json
from datetime import datetime, timezone

app = func.FunctionApp()

@app.event_hub_message_trigger(arg_name="azeventhub",
                               event_hub_name="traffichub",
                               connection="EventHubConnectionString")
def eventhub_trigger(azeventhub: func.EventHubEvent):
    try:
        msg = azeventhub.get_body().decode('utf-8')
        data = json.loads(msg)

        device_id = data.get("device_id", "unknown")
        packets = data.get("packets", "N/A")
        jitter = data.get("jitter", "N/A")
        comm_type = data.get("comm_type", "unknown")  # LoRa, Zigbee, WiFi
        sent_time_str = data.get("timestamp")

        # Parse sent timestamp (in UTC) and compute latency
        sent_time = datetime.fromisoformat(sent_time_str.replace("Z", "+00:00"))
        received_time = datetime.now(timezone.utc)
        latency_ms = (received_time - sent_time).total_seconds() * 1000

        log_message = (
            f"{received_time.strftime('%Y-%m-%d %H:%M:%S')} → "
            f"[Cloud][{comm_type}] Device {device_id}: "
            f"packets={packets}, jitter={jitter}ms, latency={latency_ms:.2f}ms"
        )

        logging.info(log_message)

        # Write to cloud_output.txt
        file_path = os.path.join(os.path.dirname(__file__), "cloud_output.txt")
        with open(file_path, "a") as f:
            f.write(log_message + "\n")

    except Exception as e:
        logging.error(f"❌ Error in cloud function: {str(e)}")
