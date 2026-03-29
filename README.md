# Auto Scaling using GCP and Prometheus

## 📌 Description
This project demonstrates CPU-based auto scaling using a local virtual machine and Google Cloud Platform (GCP).

## ⚙️ Tools Used
- Prometheus
- Node Exporter
- Python (psutil)
- Google Cloud Platform (Compute Engine)

## 🛠️ Implementation Steps
1. Created local VM using VirtualBox
2. Installed Prometheus and Node Exporter
3. Monitored CPU using Python script
4. Set threshold at 75% CPU
5. Triggered GCP VM creation using gcloud CLI

## 🚀 Working
- CPU usage is continuously monitored
- When CPU exceeds 75%
- A new VM is automatically created in GCP

## 📊 Result
Auto scaling successfully implemented and tested.
