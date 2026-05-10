from flask import Flask, render_template, request
import socket
import requests
from pythonping import ping

app = Flask(__name__)

def get_ip_details(domain):
    details = {}

    try:
        # Get IP Address
        ip_address = socket.gethostbyname(domain)
        details['ip'] = ip_address

        # Reverse DNS
        try:
            hostname = socket.gethostbyaddr(ip_address)[0]
        except:
            hostname = "Not available"
        details['hostname'] = hostname

        # NEW: IPINFO API (more accurate)
        try:
            response = requests.get(f"https://ipinfo.io/{ip_address}/json").json()
            details['country'] = response.get("country", "Unknown")
            details['city'] = response.get("city", "Unknown")
            details['region'] = response.get("region", "Unknown")
            details['isp'] = response.get("org", "Unknown")
        except:
            details['country'] = "Unknown"
            details['city'] = "Unknown"
            details['region'] = "Unknown"
            details['isp'] = "Unknown"

        # Ping
        try:
            ping_result = ping(ip_address, count=2)
            details['ping'] = str(ping_result.rtt_avg_ms) + " ms"
        except:
            details['ping'] = "Ping failed"

    except Exception as e:
        details['error'] = f"Unable to fetch details: {e}"

    return details


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        domain = request.form['domain']
        result = get_ip_details(domain)
    return render_template("index.html", result=result)

if __name__ == '__main__':
    app.run(debug=True)
