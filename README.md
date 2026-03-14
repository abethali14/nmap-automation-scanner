# 🔐 Nmap Automation Scanner

A Python-based cybersecurity automation tool that scans a network using Nmap, generates security reports, and automatically sends them via email.

## 🚀 Features

- Automated network scanning
- Nmap integration
- HTML report generation
- Email notification system
- Configurable scan targets
- Logging system

## 🛠 Technologies Used

- Python
- Nmap
- SMTP Email
- JSON Configuration
- Git & GitHub

## 📂 Project Structure

```
nmap-automation-scanner
│
├── main.py
├── requirements.txt
├── LICENSE
│
├── config/
│ └── config.json
│
├── scanner/
│ └── nmap_scan.py
│
├── reports/
│ └── report_generator.py
│
├── emailer/
│ └── send_email.py
│
├── scheduler/
│ └── scheduler.py
│
├── monitor/
│ └── change_detector.py
│
├── dashboard/
│ ├── app.py
│ └── templates/
│     └── index.html
│
├── data/
│
└── logs/
```

## ⚙️ How to Run

Install dependencies:

```
pip install -r requirements.txt
```

Run the scanner:

```
python main.py
```

## 📊 Example Output

- Network scan results
- Generated HTML report
- Automatic email notification

## 🔒 Use Case

This tool helps automate security posture evaluation of networks and notify administrators about scan results.

## � Demo

![Project Demo](screenshot.png)
