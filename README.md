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
