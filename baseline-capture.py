from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP
import pandas as pd
import time

# List to temporarily store the extracted packet features
packet_data = []

# Define how many packets represent your "baseline"
# 1000 is good for a quick test, but 10000+ is better for real ML training
PACKET_COUNT = 1000 

def process_packet(packet):
    """
    This callback function runs every time a new packet is intercepted.
    It extracts the features we need for our dataset.
    """
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto
        size = len(packet)
        
        # Categorize the protocol for better data readability
        if packet.haslayer(TCP):
            proto_name = 'TCP'
        elif packet.haslayer(UDP):
            proto_name = 'UDP'
        else:
            proto_name = 'Other'

        # Append the structured data to our list
        packet_data.append({
            "timestamp": time.time(),
            "source_ip": src_ip,
            "destination_ip": dst_ip,
            "protocol_num": protocol,
            "protocol_type": proto_name,
            "packet_size": size
        })
        
        # Print progress to the terminal
        if len(packet_data) % 100 == 0:
            print(f"Captured {len(packet_data)} / {PACKET_COUNT} packets...")

print("🚨 Starting baseline traffic capture...")
print("Tip: Browse the web or run standard applications to generate normal traffic.")

# Start sniffing! 
# store=False ensures we don't run out of RAM by keeping raw packets in memory
sniff(prn=process_packet, store=False, count=PACKET_COUNT)

print("\n✅ Capture complete! Formatting data for Machine Learning...")

# Convert the raw list of dictionaries into a structured Pandas DataFrame
df = pd.DataFrame(packet_data)

# Save the DataFrame to a CSV file
csv_filename = "baseline_traffic.csv"
df.to_csv(csv_filename, index=False)

print(f"💾 Baseline data successfully saved to {csv_filename}")
print("\n--- Data Preview ---")
print(df.head())