# 🌍 Advanced IoT Air Quality Pollution Monitoring Dashboard

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![IoT](https://img.shields.io/badge/IoT-Air%20Quality%20Monitoring-green)
![Status](https://img.shields.io/badge/Status-Active%20Simulation-success)
![Visualization](https://img.shields.io/badge/Matplotlib-Dashboard-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

🔗 GitHub Repository:
https://github.com/vyawaha/advanced-iot-air-quality-pollution-monitoring-dashboard

---

## 🚀 Project Overview

An **end-to-end IoT-based Air Quality Monitoring System** that simulates real-time environmental sensor data and generates intelligent insights such as:

- 🌫️ Air Quality Index (AQI)
- ⚠️ Health-based pollution classification
- 📊 Real-time analytics dashboards
- 📉 Trend visualization (temperature, humidity, pollution)
- 🚨 Automated alert system for public safety

This project mimics real-world **smart city environmental monitoring systems** used in industrial and urban IoT deployments.

---

## 📡 System Workflow
ESP32 / Sensor Simulation
↓
Data Generation (MQ135, PM2.5, Temp, Humidity)
↓
AQI Calculation Engine
↓
Classification Engine
↓
Alert System
↓
Logging (CSV + TXT Reports)
↓
Visualization Dashboard (Matplotlib)

---

## 📊 Live Execution Summary (Real Output)

During execution, the system processed **50 continuous sensor readings**, generating:

- 📈 AQI range: **22 → 154**
- 🟢 Good Air Quality periods detected
- 🟡 Moderate air quality fluctuations
- 🔴 Unhealthy & Sensitive Group warnings triggered
- 🚨 Real-time alerts:
  - "Warning: Children and elderly should avoid exposure"
  - "ALERT: Reduce outdoor activities"

---

## 📷 System Outputs

### 📊 AQI Trend Analysis
![AQI Trend](images/terminal_output_50_readings.png)

### 📉 Pollution Distribution
![Pollution Distribution](outputs/pollution_distribution.png)

### 🌡️ Temperature Trend
![Temperature](outputs/temperature_trend.png)

### 💧 Humidity Trend
![Humidity](outputs/humidity_trend.png)

### 📊 Dashboard Summary
![Dashboard](outputs/dashboard_summary.png)

### 🚨 Alerts Overview
![Alerts](outputs/alerts_summary.png)

---

## 🧠 Core Features

### 🔹 Sensor Simulation Layer
- MQ135 gas sensor simulation
- PM2.5 particulate estimation
- Temperature & humidity tracking

### 🔹 AI-Based Classification
- Good
- Moderate
- Unhealthy for Sensitive Groups
- Unhealthy

### 🔹 Intelligent Alert Engine
- Real-time health warnings
- Risk-based categorization

### 🔹 Data Engineering Pipeline
- CSV logging system (`data/air_quality_logs.csv`)
- Structured reports (`air_quality_report.txt`)

### 🔹 Visualization Engine
- AQI trend graphs
- Environmental parameter charts
- Pollution distribution analytics

---

## 📁 Project Structure
advanced-iot-air-quality-pollution-monitoring-dashboard/
│
├── main.py
├── src/
│ ├── sensors.py
│ ├── simulator.py
│ ├── aqi_calculator.py
│ ├── classifier.py
│ ├── alerts.py
│ ├── logger.py
│ ├── visualizer.py
│ └── dashboard.py
│
├── data/
├── outputs/
├── reports/
├── images/
└── arduino_code/


---

## ⚙️ How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run system
python main.py
📌 Key Engineering Highlights
Real-time IoT simulation pipeline
Modular architecture (clean separation of concerns)
Scalable sensor abstraction layer
Automated visualization generation
Production-style logging & reporting system
🧑‍💻 Tech Stack
Python (Core logic)
Matplotlib (Visualization)
Pandas (Data handling)
IoT Simulation (ESP32-style data generation)
🏆 Impact

This project demonstrates a real-world smart city IoT system prototype capable of:

Environmental monitoring
Public health risk detection
Data-driven decision support
Scalable sensor network simulation
📬 Author

Muktai Vyawahare
Computer Science Engineering (CSE) Student
Passionate about IoT, AI Systems & Smart Infrastructure

⭐ If you like this project

Give it a ⭐ on GitHub and connect for collaboration in:

IoT Systems
AI + Sensor Fusion
Smart City Projects