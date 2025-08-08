import json
from datetime import datetime, timezone

def process_fog_output(input_file="output.txt", output_file="fog_output.txt"):
    try:
        with open(input_file, "r") as infile, open(output_file, "a") as outfile:
            for line in infile:
                try:
                    # Extract the JSON part after the arrow
                    json_part = line.strip().split("→")[-1].strip()
                    data = json.loads(json_part)

                    # Parse the original sent timestamp as timezone-aware
                    sent_time = datetime.fromisoformat(data["timestamp"])

                    # Get current (received) time as timezone-aware UTC
                    received_time = datetime.now(timezone.utc)

                    # Calculate latency in milliseconds
                    latency = (received_time - sent_time).total_seconds() * 1000

                    result = (
                        f"{received_time.strftime('%Y-%m-%d %H:%M:%S')} → [Fog] Device {data['device_id']}: "
                        f"packets={data['packets']}, jitter={data['jitter']}ms, latency={latency:.2f}ms"
                    )

                    print(result)
                    outfile.write(result + "\n")

                except Exception as e:
                    print(f"❌ Failed to process line: {line.strip()} | Error: {e}")
    except FileNotFoundError:
        print("❌ input file not found. Make sure output.txt exists.")

if __name__ == "__main__":
    process_fog_output()
