import smtplib
from email.message import EmailMessage
import logging
import os

logging.basicConfig(filename="logs/scan.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")

def send_report(sender, password, receiver, report_path):
    msg = EmailMessage()
    msg['Subject'] = "Automated NMAP Security Report"
    msg['From'] = sender
    msg['To'] = receiver
    msg.set_content("Please find attached security scan report.")

    with open(report_path, "rb") as f:
        content = f.read()
    msg.add_attachment(content, maintype="text", subtype="html", filename=os.path.basename(report_path))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.send_message(msg)
        logging.info("Report emailed to %s", receiver)
    except Exception as e:
        logging.exception("Failed to send email: %s", e)
        raise
