import time
import random
import json
from datetime import datetime, timezone
from azure.iot.device import IoTHubDeviceClient, Message

# Azure IoT Hub connection string
CONNECTION_STRING = "HostName=trafficmonitor-iothub.azure-devices.net;DeviceId=traffic-sim-device;SharedAccessKey=41j1mT8GIwrwrCxwRTV+3rA4uehm2lMEVQRULJdd/4A="

# Simulated latency ranges (ms)
COMM_LATENCIES = {
    "LoRa": (200, 400),
    "Zigbee": (50, 150),
    "WiFi": (10, 50)
}

# Communication type per device
DEVICE_COMM = {
    1: "LoRa",
    2: "Zigbee",
    3: "WiFi"
}

# Connect to Azure IoT Hub
device_client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)
device_client.connect()

fog_output_lines = []

try:
    print("📡 Sending data to Azure IoT Hub + Logging local Fog output...")
    for _ in range(10):  # Simulate 10 messages total (across devices)
        for device_id in [1, 2, 3]:
            packets = random.randint(50, 500)
            jitter = random.randint(1, 10)
            comm_type = DEVICE_COMM[device_id]
            simulated_comm_latency = random.uniform(*COMM_LATENCIES[comm_type])
            timestamp = datetime.now(timezone.utc).isoformat()

            data = {
                "device_id": device_id,
                "packets": packets,
                "jitter": jitter,
                "timestamp": timestamp,
                "comm_type": comm_type
            }

            # Send to cloud (Azure)
            device_client.send_message(Message(json.dumps(data)))

            # Simulate Fog node processing
            fog_received_time = datetime.now(timezone.utc)
            sent_time = datetime.fromisoformat(timestamp)
            total_latency = (fog_received_time - sent_time).total_seconds() * 1000 + simulated_comm_latency

            fog_log = (
                f"{fog_received_time.strftime('%Y-%m-%d %H:%M:%S')} → "
                f"[Fog] Device {device_id} ({comm_type}): packets={packets}, jitter={jitter}ms, "
                f"latency={total_latency:.2f}ms"
            )
            print(fog_log)
            fog_output_lines.append(fog_log + "\n")
            time.sleep(1)

except KeyboardInterrupt:
    print("🛑 Stopped by user.")
finally:
    device_client.disconnect()
    with open("fog_output.txt", "a") as f:
        f.writelines(fog_output_lines)
