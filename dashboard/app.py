from flask import Flask, render_template
import json
import os

app = Flask(__name__)

@app.route("/")
def home():
    # Load latest scan data (assuming JSON format for simplicity)
    scan_file = "data/last_scan.json"
    scan_data = {}
    if os.path.exists(scan_file):
        with open(scan_file, 'r') as f:
            scan_data = json.load(f)
    return render_template("index.html", scan_data=scan_data)

if __name__ == "__main__":
    app.run(debug=True)