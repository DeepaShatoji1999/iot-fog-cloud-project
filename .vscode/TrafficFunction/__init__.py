import logging
import json
from datetime import datetime, timezone
import os

def main(event: str):
    try:
        # Parse the JSON message
        data = json.loads(event)
        device_id = data.get("device_id", "unknown")
        packets = data.get("packets", "N/A")
        jitter = data.get("jitter", "N/A")
        comm_type = data.get("comm_type", "unknown")
        sent_time_str = data.get("timestamp")

        # Parse the sent timestamp as UTC
        sent_time = datetime.fromisoformat(sent_time_str.replace("Z", "+00:00"))
        received_time = datetime.now(timezone.utc)
        latency_ms = (received_time - sent_time).total_seconds() * 1000

        # Format the cloud log
        log_message = (
            f"{received_time.strftime('%Y-%m-%d %H:%M:%S')} → "
            f"[Cloud] Device {device_id} ({comm_type}): packets={packets}, jitter={jitter}ms, "
            f"latency={latency_ms:.2f}ms"
        )

        # Log to console
        logging.info(log_message)

        # Write to cloud_output.txt
        file_path = os.path.join(os.path.dirname(__file__), "cloud_output.txt")
        with open(file_path, "a") as f:
            f.write(log_message + "\n")

    except Exception as e:
        logging.error(f"❌ Error processing event: {str(e)}")
