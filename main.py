import json
from scanner.nmap_scan import run_scan
from reports.report_generator import generate_report
from emailer.send_email import send_report
from monitor.change_detector import compare_scans, save_scan_data, load_scan_data

def execute_scan():
    with open("config/config.json") as f:
        config = json.load(f)

    xml_file = run_scan(config["target"], config["scan_type"])
    report = generate_report(xml_file)

    # Parse scan data (simplified)
    scan_data = {}  # TODO: parse XML to dict
    old_scan = load_scan_data()
    new_devices = compare_scans(old_scan, scan_data)
    save_scan_data(scan_data)

    email = config.get("email")
    if email:
        if new_devices:
            # Send alert
            send_report(email["sender"], email["password"], email["receiver"], report, alert=True, new_devices=new_devices)
        else:
            send_report(email["sender"], email["password"], email["receiver"], report)

if __name__ == "__main__":
    execute_scan()
