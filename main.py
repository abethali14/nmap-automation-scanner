import json
from scanner.nmap_scan import run_scan
from reports.report_generator import generate_report
from emailer.send_email import send_report

def execute_scan():
    with open("config/config.json") as f:
        config = json.load(f)

    xml_file = run_scan(config["target"], config["scan_type"])
    report = generate_report(xml_file)

    email = config.get("email")
    if email:
        send_report(email["sender"], email["password"], email["receiver"], report)

if __name__ == "__main__":
    execute_scan()
