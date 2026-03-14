import xmltodict
import os
import logging
from datetime import datetime

logging.basicConfig(filename="logs/scan.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")

def generate_report(xml_file):
    with open(xml_file, "r", encoding="utf-8") as f:
        data = xmltodict.parse(f.read())

    html_parts = []
    html_parts.append("<html><head><meta charset='utf-8'><title>Security Scan Report</title></head><body>")
    html_parts.append(f"<h1>Security Scan Report - {datetime.now().isoformat()}</h1>")

    try:
        hosts = data.get("nmaprun", {}).get("host", [])
        if not isinstance(hosts, list):
            hosts = [hosts]
        for host in hosts:
            addr = host.get("address", {}).get("@addr", "unknown")
            html_parts.append(f"<h2>Host: {addr}</h2>")
            status = host.get("status", {}).get("@state", "unknown")
            html_parts.append(f"<p>Status: {status}</p>")

            # Ports
            ports = host.get("ports", {}).get("port", [])
            if not isinstance(ports, list):
                ports = [ports]
            if ports:
                html_parts.append("<h3>Open Ports</h3><table border='1' cellpadding='4'><tr><th>Port</th><th>Protocol</th><th>Service</th></tr>")
                for p in ports:
                    portid = p.get("@portid")
                    proto = p.get("@protocol")
                    service = p.get("service", {}).get("@name", "")
                    html_parts.append(f"<tr><td>{portid}</td><td>{proto}</td><td>{service}</td></tr>")
                html_parts.append("</table>")

    except Exception as e:
        logging.exception("Failed to parse XML: %s", e)
        html_parts.append("<p>Error parsing XML report.</p>")

    html_parts.append("</body></html>")
    report_file = xml_file.replace(".xml", ".html")
    with open(report_file, "w", encoding="utf-8") as f:
        f.write("\n".join(html_parts))

    logging.info("Generated HTML report %s", report_file)
    return report_file
