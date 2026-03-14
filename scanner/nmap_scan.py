import nmap
import os
import datetime
import logging

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename=os.path.join("logs", "scan.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_scan(target, scan_type):
    logging.info(f"Starting scan on {target}")

    scanner = nmap.PortScanner()
    scanner.scan(hosts=target, arguments=scan_type)

    filename = f"reports/scan_{datetime.date.today()}.xml"

    with open(filename, "wb") as f:   # ✅ binary mode
        f.write(scanner.get_nmap_last_output())

    logging.info(f"Scan completed. Report saved: {filename}")
    return filename