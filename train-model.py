import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import os

# 1. Load the baseline dataset you just created
print("Loading baseline network data...")
csv_file = "baseline_traffic.csv"

if not os.path.exists(csv_file):
    print(f"❌ Error: {csv_file} not found. Did you run the capture script?")
    exit()

df = pd.read_csv(csv_file)

# 2. Select the numerical features the AI will learn from
# We drop IPs because they change too much; protocol and size are better indicators of behavior.
X = df[['protocol_num', 'packet_size']]

# 3. Initialize and Train the Model
# 'contamination' is the expected percentage of anomalies in normal traffic (we set it to 1%)
print("Training the Isolation Forest AI model... (This might take a few seconds)")
model = IsolationForest(contamination=0.01, random_state=42)
model.fit(X)

# 4. Save the trained model so our live sniffer can use it later
model_filename = "anomaly_model.pkl"
joblib.dump(model, model_filename)

print(f"✅ Model successfully trained and saved as '{model_filename}'!")
print("Your AI is now ready to detect weird network behavior.")