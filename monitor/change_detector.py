import json
import os

def compare_scans(old_scan, new_scan):
    old_hosts = set(old_scan.keys())
    new_hosts = set(new_scan.keys())

    new_devices = new_hosts - old_hosts

    return list(new_devices)

def save_scan_data(scan_data, filename="data/last_scan.json"):
    os.makedirs("data", exist_ok=True)
    with open(filename, 'w') as f:
        json.dump(scan_data, f)

def load_scan_data(filename="data/last_scan.json"):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return json.load(f)
    return {}