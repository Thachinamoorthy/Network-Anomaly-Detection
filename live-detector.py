from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP
import pandas as pd
import joblib
import os

model_file = "anomaly_model.pkl"

# 1. Load your trained AI model
if not os.path.exists(model_file):
    print(f"❌ Error: {model_file} not found. Did you run the training script?")
    exit()

print("🧠 Loading AI Anomaly Detection Model...")
model = joblib.load(model_file)
print("✅ Model loaded successfully. Starting live monitoring...\n")

def analyze_packet(packet):
    """
    This function intercepts live packets and asks the AI if they are normal.
    """
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto
        size = len(packet)

        # 2. Format the live packet data exactly like our training data
        live_data = pd.DataFrame([{
            'protocol_num': protocol, 
            'packet_size': size
        }])

        # 3. Ask the AI to predict
        # The Isolation Forest returns 1 for normal, and -1 for anomalies
        prediction = model.predict(live_data)[0]

        if prediction == -1:
            print(f"[🚨 ANOMALY DETECTED] Source: {src_ip} -> Dest: {dst_ip} | Size: {size} bytes | Protocol: {protocol}")

# 4. Start sniffing the network continuously
print("🛡️ Intrusion Detection System Active. Listening for threats...")
print("Press Ctrl+C to stop.")

# store=False keeps it from eating up your RAM over time
sniff(prn=analyze_packet, store=False)