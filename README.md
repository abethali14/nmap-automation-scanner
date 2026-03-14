# Automated-NMAP-Security-Scanner

Step-by-step automated Nmap security scanner.

Prerequisites
- Install Nmap:
  - Linux: `sudo apt install nmap`
  - Windows: download from https://nmap.org and add to PATH
- Python packages:
  - `pip install -r requirements.txt`

Running
- Quick run:
```
python main.py
```
- Scheduler:
```
python scheduler/scheduler.py
```

Config
- See `config/config.json` to change target, scan args, and email settings.

Notes
- Use an App Password for Gmail and ensure less-secure settings are not required.
