# 🛡️ AI-Powered Network Traffic Baseline & Anomaly Detection

An end-to-end Python intrusion detection system (IDS) that bridges Artificial Intelligence and Network Security. This project captures live network packets, establishes a mathematical baseline of normal traffic behavior, and utilizes an Unsupervised Machine Learning model (Isolation Forest) to detect suspicious network activity in real-time.

## 🚀 Features
* **Custom Packet Sniffer:** Built with `scapy` to intercept live network traffic at the packet level.
* **Automated Feature Extraction:** Converts raw packet data (IPs, Ports, Protocols, Sizes) into structured datasets using `pandas`.
* **Machine Learning Engine:** Trains an `IsolationForest` algorithm from `scikit-learn` to identify outliers and zero-day anomalies without needing pre-labeled malicious datasets.
* **Real-Time Alerting:** Live monitoring script that feeds real-time traffic to the AI model, instantly flagging deviations like port scans or unusual bandwidth spikes.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Networking:** Scapy
* **Data Manipulation:** Pandas
* **Machine Learning:** Scikit-Learn, Joblib

## ⚙️ Prerequisites
Because this tool interacts directly with network interface hardware, it requires administrative privileges to run.

Ensure you have Python installed, then install the required dependencies:
```bash
pip install -r requirements.txt
(Note: Npcap or WinPcap must be installed on Windows for Scapy to function properly).

📖 How to Use

Step 1: Capture the Baseline
Run the capture script to record your network's "normal" state. Browse the web normally while this runs. It will automatically stop after 1,000 packets and generate a baseline_traffic.csv file.

Bash
sudo python baseline_capture.py 
# (Use 'Run as Administrator' on Windows cmd)

Step 2: Train the AI Model
Train the Isolation Forest algorithm on your baseline data. This creates the logic brain (anomaly_model.pkl) that understands your specific network habits.

Bash
python train_model.py

Step 3: Start Live Detection
Launch the live intrusion detection monitor. Generate unusual traffic (like running an internet speed test or an Nmap scan against localhost) to test the AI's detection capabilities.

Bash
sudo python live_detector.py



⚠️ Disclaimer
This project is for educational and portfolio purposes only. It is designed to demonstrate the integration of data science and cybersecurity principles. Only monitor networks and interfaces you own or have explicit permission to audit.
